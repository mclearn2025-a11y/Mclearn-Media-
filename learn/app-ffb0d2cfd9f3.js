"use strict";
const courses = [
  {
    id:"praxis5358",
    division:"academic",
    category:"Educator preparation",
    title:"Praxis 5358: Gifted Education",
    description:"Explore gifted learner characteristics, identification, differentiation, learning environments, and professional responsibilities.",
    level:"Intermediate",
    duration:10,
    lessons:[
      {
        title:"Development, asynchronous growth, and overexcitabilities",
        content:`Gifted learners often develop at uneven rates across cognitive, emotional, physical, and social domains—a pattern known as asynchronous development. A student may reason at a high-school level while reacting to peer conflict or sudden changes at their chronological age.

Educators also watch for heightened intellectual, emotional, or sensory intensity alongside perfectionism. Avoiding assumptions based solely on compliance or neatness helps prevent overlooking capable learners.`,
        objective:"Explain how asynchronous development and intensity affect gifted learners."
      },
      {
        title:"Twice-exceptional (2e) learners and underachievement",
        content:`A learner can be both gifted and have a disability such as ADHD, dyslexia, dysgraphia, or autism spectrum traits. High ability can mask a disability, while an unsupported disability can mask high intellectual potential.

Underachievement frequently stems from a mismatch between curriculum rigor and learner readiness rather than a lack of ability. Addressing both strength development and targeted accommodations supports balanced growth.`,
        objective:"Identify how twice-exceptionality and underachievement appear in classrooms."
      },
      {
        title:"Identification, assessment, and equity",
        content:`Responsible identification uses multiple sources of evidence—quantitative ability or achievement measures alongside portfolios, performance tasks, nonverbal tools, and structured teacher or family observations.

Relying on a single cutoff score or uncalibrated referrals can under-identify multilingual, low-income, or culturally diverse learners. Assessment data should always be interpreted in context.`,
        objective:"Describe the value of multiple measures and equitable screening practices."
      },
      {
        title:"Instruction, compacting, and differentiation",
        content:`Effective instruction differentiates content (complexity, depth, abstractness), process (open-ended inquiry, pacing), and product (authentic audiences and formats).

Curriculum compacting uses pre-assessment to verify mastered skills so redundant drills are replaced with deeper inquiry or acceleration. Teaching metacognition also helps learners monitor their own thinking strategies.`,
        objective:"Apply curriculum compacting, differentiation, and metacognitive strategies."
      },
      {
        title:"Learning environments and professional practice",
        content:`Programs typically offer a continuum of services—such as cluster grouping, pull-out enrichment, subject or grade acceleration, honors coursework, and mentorships—matched to individual readiness.

Professional practice includes following state and district guidelines, protecting confidentiality, partnering clearly with families, and anchoring advocacy in evidence and standards.`,
        objective:"Match service options to student readiness and uphold professional standards."
      }
    ],
    questions:[
      {
        q:"What does asynchronous development describe?",
        choices:[
          "Identical development in every area",
          "Different rates of development across cognitive, social, and emotional areas",
          "A learner who never needs emotional support",
          "A fixed grade-level placement"
        ],
        answer:1,
        explanation:"Asynchronous development refers to uneven development across areas, such as advanced intellectual reasoning paired with age-typical emotional regulation."
      },
      {
        q:"Why should multiple measures be considered during identification?",
        choices:[
          "One test always provides a complete picture",
          "They eliminate the need for professional judgment",
          "They reduce bias and provide a broader view of learner strengths",
          "They guarantee identical results across all schools"
        ],
        answer:2,
        explanation:"Multiple measures—including nonverbal, performance, and observational evidence—provide a fuller picture than relying on a single score."
      },
      {
        q:"What is curriculum compacting?",
        choices:[
          "Removing all challenging material",
          "Reducing already-mastered material to make room for deeper or accelerated learning",
          "Giving every student the exact same worksheet",
          "Eliminating pre-assessment"
        ],
        answer:1,
        explanation:"Curriculum compacting streamlines material a learner has already demonstrated mastery of and replaces it with purposeful challenge."
      },
      {
        q:"How should an educator support a twice-exceptional (2e) student who excels in verbal reasoning but struggles with written organization?",
        choices:[
          "Withhold advanced topics until handwriting matches grade norms",
          "Provide both advanced intellectual challenge and explicit executive-function or writing scaffolds",
          "Assume high verbal skill means no accommodations are needed",
          "Focus exclusively on repetitive spelling drills"
        ],
        answer:1,
        explanation:"Twice-exceptional learners thrive when programs nurture their advanced strengths while simultaneously supporting areas of challenge."
      },
      {
        q:"A student demonstrates math readiness two grade levels ahead of peers while reading on grade level. Which placement option fits best?",
        choices:[
          "Subject-specific math acceleration paired with grade-level reading",
          "Holding back math enrichment until reading is also two years ahead",
          "Assigning double the number of identical grade-level math worksheets",
          "Removing the student from all peer interaction"
        ],
        answer:0,
        explanation:"Subject-specific acceleration aligns challenge with domain readiness without misplacing the learner in other subjects."
      }
    ]
  },

  {
    id:"praxis5412",
    division:"academic",
    category:"Educator preparation",
    title:"Praxis 5412: Educational Leadership",
    description:"Study instructional leadership, school culture, legal and ethical compliance, categorical budgets, and district program administration.",
    level:"Advanced",
    duration:12,
    lessons:[
      {
        title:"Vision, leadership, and school culture",
        content:`Educational leadership involves establishing a shared vision, communicating clear expectations, supporting staff growth, and fostering safe, inclusive conditions for learning.

A constructive school culture rests on trust, consistent conduct, shared accountability, and collaborative problem-solving.`,
        objective:"Explain how leadership shapes school culture and shared direction."
      },
      {
        title:"Instructional leadership and supervision",
        content:`Instructional leaders strengthen teaching and learning through classroom observation, actionable feedback, job-embedded professional learning, curriculum alignment, and responsible data use.

Evidence should be used to diagnose instructional needs and support teachers rather than merely ranking classrooms.`,
        objective:"Identify leadership practices that improve classroom instruction."
      },
      {
        title:"Ethics, civil rights, and special program compliance",
        content:`School and district leaders must uphold student privacy, civil-rights protections, IDEA procedural safeguards (FAPE in the Least Restrictive Environment), Section 504, and English learner mandates.

Leaders also audit referral patterns to prevent mistaking second-language acquisition for a learning disability or overlooking twice-exceptional learners.`,
        objective:"Recognize legal and ethical duties across general and specialized programs."
      },
      {
        title:"Resource stewardship and master scheduling",
        content:`Managing school and district resources requires aligning budgets, staffing, and master schedules with student priorities.

Categorical funds—such as federal Title III (EL) or IDEA Part B (Special Education)—typically must supplement rather than supplant core local funding owed to all students.`,
        objective:"Apply sound budgeting and scheduling principles across programs."
      },
      {
        title:"School improvement and family partnerships",
        content:`Continuous school improvement follows a clear cycle: analyze multiple data sources, set measurable goals, implement evidence-based strategies, monitor progress, and adjust.

Engaging families and community partners with transparent, accessible communication builds shared trust around student growth.`,
        objective:"Describe the continuous improvement cycle and family engagement practices."
      }
    ],
    questions:[
      {
        q:"What is a central purpose of instructional leadership?",
        choices:[
          "Eliminate teacher collaboration",
          "Support stronger teaching and student learning",
          "Focus exclusively on facility maintenance",
          "Avoid reviewing classroom evidence"
        ],
        answer:1,
        explanation:"Instructional leadership centers on improving conditions, feedback, and support for teaching and learning."
      },
      {
        q:"What should guide an effective school improvement plan?",
        choices:[
          "Unverified assumptions",
          "A single informal opinion",
          "Multiple data sources, clear goals, implementation, and ongoing review",
          "A static document that is never revisited"
        ],
        answer:2,
        explanation:"Effective improvement planning relies on evidence, measurable goals, structured execution, and regular monitoring."
      },
      {
        q:"A principal asks to use federal Title III (EL) funds to buy baseline core math textbooks used by every student in a grade. How should a program leader respond?",
        choices:[
          "Approve it because some English learners take that math class",
          "Deny it because categorical funds generally must supplement, not supplant, core materials provided to all students",
          "Move the funds into an athletics supply account",
          "Approve it only if gifted students do not receive books"
        ],
        answer:1,
        explanation:"Federal categorical grants like Title III are designed to provide supplemental language support rather than replace baseline general-education funding."
      },
      {
        q:"When emergent bilingual students are referred for special education evaluations at disproportionately high rates due to low English reading scores, what is a strong leadership step?",
        choices:[
          "Ban all special education evaluations for English learners",
          "Audit pre-referral interventions and establish a joint EL and special education review process",
          "Exit students from English learner services immediately",
          "Ignore the referral pattern across schools"
        ],
        answer:1,
        explanation:"Reviewing pre-referral supports and coordinating EL and special education expertise helps distinguish language acquisition from a true disability without violating Child Find duties."
      }
    ]
  },

  {
    id:"praxis5362",
    division:"academic",
    category:"Educator preparation",
    title:"Praxis 5362: ESOL Foundations",
    description:"Explore language acquisition, sheltered instruction, WIDA/language standards, fair assessment, and family partnerships.",
    level:"Intermediate",
    duration:10,
    lessons:[
      {
        title:"Second-language acquisition: BICS and CALP",
        content:`Language development spans listening, speaking, reading, and writing, often progressing at uneven speeds.

Basic Interpersonal Communicative Skills (BICS)—everyday social conversation—often develop faster than Cognitive Academic Language Proficiency (CALP), which involves complex vocabulary, syntax, and discourse required for academic subjects.`,
        objective:"Distinguish conversational language (BICS) from academic language (CALP)."
      },
      {
        title:"Sheltered instruction and scaffolding",
        content:`Sheltered instruction makes grade-level content comprehensible while advancing English language development.

Effective scaffolds include visual anchors, explicit vocabulary instruction, sentence frames, modeling, structured peer interaction, and clear content plus language objectives.`,
        objective:"Design scaffolds that support both content mastery and language growth."
      },
      {
        title:"Fair assessment and avoiding misidentification",
        content:`Assessments should distinguish content knowledge from English proficiency so educators know whether a learner needs language scaffolding or concept reteaching.

Normal second-language transfer or silent periods should never be mistaken for a lack of intelligence or an automatic learning disability.`,
        objective:"Evaluate assessment practices for linguistic and cultural fairness."
      },
      {
        title:"Culturally responsive family and community engagement",
        content:`Partnering with multilingual families involves providing translated communications or qualified interpreters, honoring home languages as cognitive assets, and explaining school programs clearly.`,
        objective:"Identify strategies for welcoming and informing multilingual families."
      }
    ],
    questions:[
      {
        q:"A learner speaks comfortably with friends at lunch but struggles to write evidence-based science explanations. What does this illustrate?",
        choices:[
          "Conversational fluency (BICS) and academic language (CALP) develop on different timelines",
          "The learner cannot grasp scientific concepts",
          "The learner should stop using their home language",
          "Language scaffolding is no longer needed"
        ],
        answer:0,
        explanation:"Social communication develops earlier than discipline-specific academic language, so academic scaffolds remain vital."
      },
      {
        q:"Which strategy supports access to rigorous academic content for English learners?",
        choices:[
          "Removing all visual aids and word banks",
          "Using visuals, modeling, explicit vocabulary, and structured peer discussion",
          "Assigning isolated copying drills without interaction",
          "Lowering grade-level conceptual expectations"
        ],
        answer:1,
        explanation:"Visuals, modeling, and structured interaction keep rigor high while making language comprehensible."
      },
      {
        q:"When communicating important program decisions to families whose primary language is not English, what is best practice?",
        choices:[
          "Rely on a younger sibling to translate complex policy details",
          "Provide qualified interpretation or translated materials in a language families understand",
          "Send English-only notices and assume silence means agreement",
          "Avoid scheduling family conferences"
        ],
        answer:1,
        explanation:"Qualified interpreters and translated documents ensure accurate, respectful two-way communication with families."
      }
    ]
  },

  {
    id:"praxis5355",
    division:"academic",
    category:"Educator preparation",
    title:"Praxis 5355: Special Education Foundations",
    description:"Review IDEA principles, IEP development, accommodations vs. modifications, behavior supports, and inclusive collaboration.",
    level:"Intermediate",
    duration:10,
    lessons:[
      {
        title:"Foundations of IDEA, FAPE, and LRE",
        content:`The Individuals with Disabilities Education Act (IDEA) establishes federal protections for eligible students with disabilities, including a Free Appropriate Public Education (FAPE) delivered in the Least Restrictive Environment (LRE).

Placement decisions are made by the IEP team based on individual needs rather than convenience or disability label alone.`,
        objective:"Explain FAPE, LRE, and core IDEA principles."
      },
      {
        title:"Accommodations versus modifications",
        content:`An accommodation changes how a student accesses material or demonstrates learning (such as extended time, audio text, or preferential seating) without lowering grade-level standards.

A modification alters what the student is expected to learn or changes the underlying curriculum standard. Both must follow the student's documented plan.`,
        objective:"Distinguish accommodations from curriculum modifications."
      },
      {
        title:"IEP goals, progress monitoring, and behavior supports",
        content:`Measurable IEP goals specify baseline performance, target skill, conditions, and criteria for mastery, backed by regular data collection.

When behavior interferes with learning, teams use Functional Behavioral Assessments (FBA) to identify the function of the behavior and build positive Behavior Intervention Plans (BIP).`,
        objective:"Describe measurable IEP progress monitoring and positive behavior supports."
      },
      {
        title:"Co-teaching and family collaboration",
        content:`Inclusive classrooms benefit from structured co-teaching models (such as station teaching, parallel teaching, and alternative teaching) and consistent communication with families as equal IEP team partners.`,
        objective:"Identify collaborative practices that support inclusive education."
      }
    ],
    questions:[
      {
        q:"Which is an example of an accommodation rather than a modification?",
        choices:[
          "Reducing eighth-grade algebra standards to basic addition",
          "Providing text-to-speech audio and extended time on the same grade-level history assessment",
          "Removing core grade-level learning objectives",
          "Replacing science coursework with ungraded study hall"
        ],
        answer:1,
        explanation:"Audio access and extended time remove barriers while holding the learner to the same grade-level expectation."
      },
      {
        q:"What is the primary purpose of a Functional Behavioral Assessment (FBA)?",
        choices:[
          "To assign punitive suspensions automatically",
          "To identify triggers and the underlying function maintaining a behavior so positive supports can be taught",
          "To replace academic IEP goals",
          "To exclude families from behavior planning"
        ],
        answer:1,
        explanation:"An FBA examines antecedents, behaviors, and consequences to guide proactive, skill-building behavior interventions."
      },
      {
        q:"Under the Least Restrictive Environment (LRE) principle, how should placement decisions be made?",
        choices:[
          "By placing every student with an IEP in a separate building",
          "By educating students with peers without disabilities to the maximum extent appropriate with supplementary aids and services",
          "By basing placement solely on administrative scheduling ease",
          "By waiting until high school to offer inclusion"
        ],
        answer:1,
        explanation:"LRE requires considering general education settings with appropriate supplementary aids and services before more restrictive placements."
      }
    ]
  },

  {
    id:"for890",
    division:"academic",
    category:"Educator preparation",
    title:"Foundations of Reading (Test 890)",
    description:"Build mastery in phonological and phonemic awareness, phonics, fluency, vocabulary, reading comprehension, and diagnostic reading assessment.",
    level:"Intermediate",
    duration:12,
    lessons:[
      {
        title:"Phonological and phonemic awareness",
        content:`Phonological awareness is the broad ability to recognize and manipulate spoken parts of words, including rhymes, syllables, and onset-rime units.

Phonemic awareness is the most advanced subset—identifying, blending, segmenting, and substituting individual speech sounds (phonemes) in spoken words before print is introduced. Explicit, systematic oral practice builds the foundation for decoding.`,
        objective:"Distinguish broad phonological awareness from phoneme-level manipulation."
      },
      {
        title:"Phonics, decoding, and word analysis",
        content:`Phonics connects spoken phonemes to written letters and spelling patterns (graphemes). Systematic, explicit phonics instruction progresses from simple consonant-vowel-consonant (CVC) words to blends, digraphs, vowel teams, syllable division patterns, and structural analysis (prefixes, suffixes, and roots).

Decodable texts reinforce newly taught sound-spelling correspondences rather than encouraging guessing from pictures.`,
        objective:"Sequence systematic phonics, syllable types, and morphemic word analysis."
      },
      {
        title:"Reading fluency and vocabulary development",
        content:`Reading fluency combines accuracy, automaticity (appropriate rate), and prosody (expression and phrasing). Fluent word recognition frees cognitive attention for understanding meaning.

Vocabulary grows through rich oral language, explicit instruction in high-utility academic words (Tier 2), domain-specific terms (Tier 3), and word-learning strategies using context and morphology.`,
        objective:"Connect reading fluency and tiered vocabulary instruction to comprehension."
      },
      {
        title:"Comprehension of literary and informational texts",
        content:`Reading comprehension requires active meaning-making across narrative and informational structures. Effective instruction models predicting, questioning, summarizing, identifying main ideas and text structures, and citing textual evidence.

Background knowledge and academic language play central roles in helping readers interpret complex texts.`,
        objective:"Apply explicit comprehension strategies across literary and informational genres."
      },
      {
        title:"Diagnostic reading assessment and targeted intervention",
        content:`Educators use universal screening, diagnostic phonics/phonemic inventories, running records, and progress monitoring to pinpoint specific reading gaps.

Data informs flexible small-group instruction—matching intervention directly to whether a learner needs phonemic blending, decoding patterns, fluency practice, or comprehension scaffolding.`,
        objective:"Use reading assessment data to design targeted small-group interventions."
      }
    ],
    questions:[
      {
        q:"A first-grade student can clap syllables in spoken words and identify rhyming pairs, but struggles to isolate the first sound in 'ship' or blend /k/ /a/ /t/. Which skill area needs targeted instruction?",
        choices:[
          "Phonemic awareness",
          "Figurative language analysis",
          "Silent sustained reading speed",
          "Greek and Latin root etymology"
        ],
        answer:0,
        explanation:"Isolating and blending individual speech sounds (phonemes) are core phonemic awareness skills that bridge spoken language to phonics."
      },
      {
        q:"Which classroom practice best supports systematic phonics instruction for beginning readers?",
        choices:[
          "Encouraging students to guess unfamiliar words using cover illustrations",
          "Teaching explicit letter-sound correspondences in a planned sequence and practicing with decodable texts",
          "Skipping consonant digraphs and starting with multisyllabic academic vocabulary",
          "Avoiding oral blending and segmenting routines"
        ],
        answer:1,
        explanation:"Systematic, explicit phonics pairs direct instruction in sound-spelling patterns with decodable reading practice so students rely on print rather than guessing."
      },
      {
        q:"Why is automatic word recognition important for reading comprehension?",
        choices:[
          "It eliminates the need to learn vocabulary",
          "It frees working memory so the reader can focus on meaning rather than sounding out every word",
          "It replaces background knowledge",
          "It means prosody and expression are unnecessary"
        ],
        answer:1,
        explanation:"When word decoding becomes accurate and automatic, cognitive energy shifts from word-by-word effort to comprehension."
      },
      {
        q:"An assessment shows a third-grade student reads grade-level passages accurately at an appropriate pace but struggles to summarize main ideas and infer cause-and-effect relationships. What should instruction prioritize?",
        choices:[
          "Letter-name recognition drills",
          "Explicit comprehension modeling, text-structure analysis, and guided questioning",
          "Only timed nonsense-word fluency drills",
          "Eliminating informational texts"
        ],
        answer:1,
        explanation:"Because decoding and fluency are intact, instruction should target higher-order comprehension strategies and text structure."
      }
    ]
  },

  {
    id:"praxis5205",
    division:"academic",
    category:"Educator preparation",
    title:"Praxis Teaching Reading: Elementary (5205)",
    description:"Prepare for Praxis 5205: phonological awareness, phonics, fluency, vocabulary, comprehension, writing and data-based reading instruction.",
    level:"Intermediate",
    duration:16,
    lessons:[
      {
        title:"Foundations of reading instruction",
        content:`Praxis 5205 tests how well you can teach reading in the elementary grades: phonological and phonemic awareness, phonics, fluency, vocabulary, comprehension and writing, plus how to use assessment data to plan instruction.`,
        objective:"Describe the components of evidence-based reading instruction tested on Praxis 5205."
      }
    ]
  },

  {
    id:"nbpts_ens",
    division:"academic",
    category:"Educator preparation",
    title:"National Board Exceptional Needs Specialist: Component 1",
    description:"Prepare for Component 1 of National Board Certification in Exceptional Needs: the twelve standards, gifted and special education law, assessment, behavior, communication, numeracy and the three written exercises.",
    level:"Advanced",
    duration:20,
    lessons:[
      {
        title:"How Component 1 works",
        content:`Component 1 of National Board Certification in Exceptional Needs has about 45 selected-response items in 60 minutes and three 30-minute written exercises: Numeracy, Assessment and Collaboration.`,
        objective:"Describe the format and scoring of Component 1 for Exceptional Needs."
      }
    ]
  },

  {
    id:"praxis_plt",
    division:"academic",
    category:"Educator preparation",
    title:"Principles of Learning and Teaching (PLT: 5621–5624)",
    description:"Study human development, learning theories, instructional planning, classroom management, assessment, and professional reflection across K–12 grade bands.",
    level:"Intermediate",
    duration:12,
    lessons:[
      {
        title:"Students as learners: cognitive, social, and moral development",
        content:`Effective instruction aligns with how learners grow cognitively, socially, emotionally, and physically across Early Childhood (5621), K–6 (5622), Grades 5–9 (5623), and Grades 7–12 (5624).

Key frameworks include Piaget's stages of cognitive development, Vygotsky's Zone of Proximal Development (ZPD) and scaffolding, Erikson's psychosocial stages, and Bandura's social learning theory.`,
        objective:"Apply developmental and learning theories to classroom scenarios."
      },
      {
        title:"Instructional design, standards, and active engagement",
        content:`Backward design begins with clear, measurable learning objectives aligned to standards, followed by aligned assessments and engaging learning activities.

Instructional strategies range from direct instruction and modeling to inquiry, cooperative learning, and differentiated tasks that adjust content, process, or product for varied readiness levels.`,
        objective:"Align measurable objectives, instructional strategies, and differentiation."
      },
      {
        title:"Classroom environment, motivation, and routines",
        content:`Productive learning environments rely on clear expectations, consistent routines, smooth transitions, and respectful relationships that foster intrinsic motivation and student ownership.

Proactive classroom management prevents disruptions through clear directions, active supervision, and positive reinforcement rather than reactive punishment alone.`,
        objective:"Design proactive routines and motivating classroom environments."
      },
      {
        title:"Formative, summative, and standardized assessment literacy",
        content:`Formative assessments (exit tickets, observations, questioning) guide daily instructional adjustments during learning. Summative assessments evaluate mastery at the end of a unit or course.

Educators also interpret reliability, validity, norm-referenced versus criterion-referenced scores, and rubric design to give fair, actionable feedback.`,
        objective:"Distinguish formative and summative assessments and interpret score concepts."
      },
      {
        title:"Professional development, ethics, and family partnerships",
        content:`Reflective practitioners analyze lesson outcomes, seek peer coaching and professional learning, uphold legal and ethical responsibilities (such as mandated reporting, student privacy, and equity), and build two-way partnerships with families and communities.`,
        objective:"Demonstrate reflective practice, ethical compliance, and family collaboration."
      }
    ],
    questions:[
      {
        q:"According to Vygotsky's concept of the Zone of Proximal Development (ZPD), where does the most productive learning occur?",
        choices:[
          "On tasks the student has already mastered completely without effort",
          "On tasks just beyond independent mastery that the student can accomplish with targeted teacher or peer scaffolding",
          "On tasks far above the student's current readiness even with support",
          "Through unguided memorization without feedback"
        ],
        answer:1,
        explanation:"The ZPD represents the range between what a learner can do alone and what they can achieve with structured guidance and scaffolding."
      },
      {
        q:"During a lesson, a teacher uses quick white-board checks and exit tickets to see whether students understand fractions before moving to the next topic. What type of assessment is this?",
        choices:[
          "Norm-referenced standardized testing",
          "Formative assessment used to guide immediate instructional adjustments",
          "Final end-of-course summative grading",
          "Aptitude placement testing"
        ],
        answer:1,
        explanation:"Formative assessment happens during instruction to diagnose understanding and adjust teaching in real time."
      },
      {
        q:"Which statement accurately distinguishes criterion-referenced tests from norm-referenced tests?",
        choices:[
          "Criterion-referenced tests measure mastery against specific learning standards, whereas norm-referenced tests compare a student's performance to a peer group",
          "Norm-referenced tests never use percentiles",
          "Criterion-referenced tests rank students solely against national averages",
          "Both terms mean the exact same thing"
        ],
        answer:0,
        explanation:"Criterion-referenced assessments evaluate mastery of defined criteria/standards; norm-referenced assessments compare performance relative to a norming sample."
      },
      {
        q:"What is the strongest proactive approach to minimizing transition delays between classroom activities?",
        choices:[
          "Wait until students become off-task and then assign detention",
          "Teach, model, and practice clear transition routines with brief time cues before giving materials",
          "Give multi-step directions after students have already started moving around the room",
          "Eliminate all collaborative activities"
        ],
        answer:1,
        explanation:"Explicitly taught routines and clear signals before movement keep transitions orderly and maximize instructional time."
      }
    ]
  },

  {
    id:"praxis5752",
    division:"academic",
    category:"Educator preparation",
    title:"Praxis Core Academic Skills (5752: Reading, Writing & Math)",
    description:"Build foundational skills across Reading (5713), Writing (5723), and Mathematics (5733) for educator preparation and basic-skills requirements.",
    level:"Beginner to intermediate",
    duration:14,
    lessons:[
      {
        title:"Reading (5713): main ideas, inference, and synthesis",
        content:`The Reading subtest evaluates how well you understand literal and implied meaning across literary and informational passages, paired texts, and visual data such as charts or tables.

Strong answers stay anchored in what the text explicitly states or logically supports rather than bringing in outside assumptions or overreaching generalizations.`,
        objective:"Identify main ideas, textual evidence, and valid inferences across passages and data."
      },
      {
        title:"Writing (5723): conventions, revision, and essays",
        content:`The Writing subtest pairs selected-response items on grammar, usage, sentence structure, and revision with extended written responses (such as argumentative and source-based essays).

Clear thesis statements, logical paragraph transitions, accurate evidence integration, and clean sentence mechanics strengthen both selected-response accuracy and essay scores.`,
        objective:"Apply grammar conventions, revision strategies, and structured essay organization."
      },
      {
        title:"Mathematics (5733): number sense, algebra, geometry, and data",
        content:`The Mathematics subtest covers number and quantity (fractions, ratios, percentages, rates), algebra and geometry (equations, inequalities, area/volume, angles), and data interpretation, statistics, and probability (mean, median, range, likelihood).

Read each problem carefully to confirm what quantity is requested, check units, and verify whether calculations make practical sense.`,
        objective:"Solve foundational quantitative, algebraic, geometric, and data-interpretation problems."
      },
      {
        title:"Test-day pacing and state cut-score awareness",
        content:`Praxis Core (5752) combines three subtests that are scored individually, and passing scores or basic-skills exemptions (such as qualifying ACT, SAT, or GPA rules) depend on your state department of education and educator preparation program.

Confirm current subtest cut scores, testing rules, and score-reporting details with ETS and your local licensing authority before test day.`,
        objective:"Plan subtest pacing and verify current state or program requirements."
      }
    ],
    questions:[
      {
        q:"A passage states that a district expanded tutoring hours for ninth graders and saw improved pass rates in Algebra I, while noting that attendance incentives were introduced the same semester. Which conclusion is most supported by the passage?",
        choices:[
          "Tutoring alone caused every student's grade to increase",
          "Tutoring expansion coincided with improved Algebra I pass rates, alongside another concurrent program change",
          "Attendance incentives had zero effect on student outcomes",
          "Tenth-grade geometry scores declined as a result"
        ],
        answer:1,
        explanation:"Careful reading distinguishes observed co-occurrence and multiple concurrent factors from unsupported single-cause claims."
      },
      {
        q:"Which revision best fixes a comma splice in the sentence: 'The study group met every Tuesday, they reviewed practice questions together.'?",
        choices:[
          "The study group met every Tuesday they reviewed practice questions together.",
          "The study group met every Tuesday, and they reviewed practice questions together.",
          "The study group met every Tuesday, reviewing practice questions together, too.",
          "The study group met every Tuesday; reviewing practice questions together."
        ],
        answer:1,
        explanation:"Joining two independent clauses with a comma plus a coordinating conjunction ('and')—or using a semicolon or period—resolves a comma splice cleanly."
      },
      {
        q:"A workshop participant scores 78, 84, 90, and 88 on four practice sets. What score is needed on the fifth practice set to reach an average (mean) of 85?",
        choices:[
          "83",
          "85",
          "87",
          "90"
        ],
        answer:1,
        explanation:"To average 85 across 5 sets, the total must be 5 × 85 = 425. The first four scores sum to 78 + 84 + 90 + 88 = 340, leaving 425 − 340 = 85."
      },
      {
        q:"A jacket originally priced at $80 is discounted by 20%. What is the sale price?",
        choices:[
          "$60",
          "$64",
          "$72",
          "$96"
        ],
        answer:1,
        explanation:"Twenty percent of $80 is 0.20 × 80 = $16. Subtracting the discount gives $80 − $16 = $64."
      }
    ]
  },

  {
    id:"workkeys",
    division:"academic",
    category:"Career readiness",
    title:"ACT WorkKeys Trainer (NCRC)",
    description:"Train for the three ACT WorkKeys tests behind the National Career Readiness Certificate: Applied Math, Graphic Literacy and Workplace Documents, plus Workplace Observation and Applied Technology trainers.",
    level:"Beginner to advanced",
    duration:12,
    lessons:[
      {
        title:"What ACT WorkKeys is and who uses it",
        content:`ACT WorkKeys tests measure workplace skills. Scoring level 3 or higher on Applied Math, Graphic Literacy and Workplace Documents earns the National Career Readiness Certificate at the Bronze, Silver, Gold or Platinum level.`,
        objective:"Describe the WorkKeys tests and how the NCRC levels are earned."
      }
    ]
  },

  {
    id:"act",
    division:"academic",
    category:"Exam preparation",
    title:"ACT Enhanced Preparation",
    description:"Build skills in English, mathematics, and reading—plus optional science and pacing habits—through structured study and practice.",
    level:"Beginner to advanced",
    duration:14,
    lessons:[
      {
        title:"Understanding the enhanced ACT structure",
        content:`The ACT measures college-readiness skills in English, Mathematics, and Reading, with optional Science and Writing sections. Check the official ACT website before registering to confirm current timing, calculator rules, and test-date policies.

Knowing how sections are paced helps you allocate steady attention without rushing.`,
        objective:"Understand the structure of the ACT and verify current official testing rules."
      },
      {
        title:"English: grammar, punctuation, and rhetoric",
        content:`English items test sentence boundaries (avoiding comma splices and fragments), subject-verb agreement, modifier placement, concise wording, and logical transitions.

When two choices are grammatically correct, the clearer, more concise option that fits the passage tone is usually stronger.`,
        objective:"Apply grammar, conciseness, and transition rules in English passages."
      },
      {
        title:"Mathematics: problem setup and quantitative reasoning",
        content:`Mathematics covers algebra, functions, geometry, statistics, probability, and modeling.

Write down given values, circle what the question actually asks for (such as 2x instead of x), check units, and estimate to catch unreasonable answers.`,
        objective:"Use structured problem setup and estimation on math items."
      },
      {
        title:"Reading: passage mapping and evidence",
        content:`Reading questions ask about central ideas, author purpose, detail location, inference, and vocabulary in context.

Anchor every answer in specific lines from the passage and eliminate choices that introduce outside assumptions or extreme wording.`,
        objective:"Practice evidence-based reading and elimination strategies."
      },
      {
        title:"Pacing, flagging, and review habits",
        content:`Because there is no penalty for guessing, answer every question before time expires. Move through direct items smoothly, flag multi-step problems that stall you, and return with remaining minutes.`,
        objective:"Execute disciplined time management across timed sections."
      }
    ],
    questions:[
      {
        q:"A mathematics problem gives several facts and asks for the value of 3x rather than x. What should you do first?",
        choices:[
          "Guess immediately without reading",
          "Identify the known information and underline the exact target (3x)",
          "Solve for x and stop immediately",
          "Choose the largest number in the choices"
        ],
        answer:1,
        explanation:"Marking the exact target quantity prevents stopping one step early after solving for x."
      },
      {
        q:"What is the strongest basis for answering a reading comprehension question?",
        choices:[
          "Personal opinion alone",
          "Direct evidence and relationships stated or implied in the passage",
          "The longest answer choice",
          "Outside trivia not mentioned in the text"
        ],
        answer:1,
        explanation:"Every defensible reading answer must be supported by the text itself."
      },
      {
        q:"On an ACT English question where two choices are grammatically sound and convey the same meaning, which is generally preferred?",
        choices:[
          "The wordier, repetitive phrasing",
          "The clearer, more concise phrasing that fits the passage style",
          "The choice with extra commas around every noun",
          "A sentence fragment"
        ],
        answer:1,
        explanation:"Standard English conventions favor clear, concise expression without redundancy."
      }
    ]
  },

  {
    id:"sat",
    division:"academic",
    category:"Exam preparation",
    title:"Digital SAT Preparation",
    description:"Practice multistage adaptive Reading & Writing, Math, Desmos graphing strategies, and pacing.",
    level:"Beginner to advanced",
    duration:14,
    lessons:[
      {
        title:"Understanding the multistage adaptive Digital SAT",
        content:`The Digital SAT uses a two-module adaptive structure in both Reading & Writing and Math. Strong accuracy in Module 1 routes you into a higher-difficulty Module 2 with access to the upper 400-1600 score band.

Check current College Board guidelines for Bluebook app setup, approved devices, and test rules.`,
        objective:"Understand multistage adaptive routing and pacing on the Digital SAT."
      },
      {
        title:"Reading and writing: craft, structure, and conventions",
        content:`Short single-paragraph passages test vocabulary in context, central ideas, command of textual/quantitative evidence, rhetorical synthesis (student notes), and Standard English conventions.

Read the question stem first on rhetorical synthesis items so you match the exact goal requested.`,
        objective:"Strengthen evidence-based reading, synthesis, and grammar skills."
      },
      {
        title:"Mathematics: algebra, functions, and graphing",
        content:`Digital SAT Math emphasizes linear equations, systems, nonlinear functions, ratios/percentages, data analysis, and geometry/trigonometry.

Knowing when to solve algebraically versus graphing intersections or checking tables in the built-in calculator saves valuable time.`,
        objective:"Combine algebraic reasoning with graphing verification."
      },
      {
        title:"Accuracy habits and Module 1 discipline",
        content:`There is no guessing penalty on the Digital SAT. Double-check units, negative signs, and question constraints during Module 1 so avoidable slips do not lower your Module 2 routing.`,
        objective:"Apply verification habits to protect accuracy."
      }
    ],
    questions:[
      {
        q:"What is a useful strategy on Digital SAT rhetorical synthesis ('student notes') questions?",
        choices:[
          "Pick the longest bullet point without reading the prompt",
          "Read the question prompt first to see the exact goal (e.g., emphasizing a contrast or similarity) and match the choice that fulfills it",
          "Ignore all the bulleted notes",
          "Choose an option that contradicts the notes"
        ],
        answer:1,
        explanation:"Rhetorical synthesis items reward selecting the option that accurately accomplishes the specific communicative goal stated in the prompt."
      },
      {
        q:"What is a strong approach to a challenging multi-step math question?",
        choices:[
          "Break the problem into known relationships, solve step by step, and verify the result",
          "Skip reading the units or constraints",
          "Leave the question blank because of a guessing penalty",
          "Assume every equation is linear"
        ],
        answer:0,
        explanation:"Step-by-step setup and checking constraints prevent careless errors, and there is no guessing penalty."
      },
      {
        q:"Why does careful pacing in Module 1 matter on the Digital SAT?",
        choices:[
          "Module 1 is unscored warm-up practice",
          "Module 1 performance determines whether you advance to the higher-difficulty Module 2 needed for top scores",
          "Module 2 has no math questions",
          "Calculator tools are disabled in Module 1"
        ],
        answer:1,
        explanation:"In adaptive testing, reaching the upper-difficulty Module 2 unlocks access to the highest score range."
      }
    ]
  },

  {
    id:"entrepreneurship",
    division:"original",
    category:"Business",
    title:"Entrepreneurship & Small Business",
    description:"Validate customer needs, design offers, manage cash flow, and build repeatable small-business operations.",
    level:"Beginner",
    duration:8,
    lessons:[
      {
        title:"Finding and validating a real customer problem",
        content:`A sustainable business begins with a clear problem, need, or outcome that a specific group of people values enough to pay for.

Before spending heavily, test assumptions through customer conversations, small pilot offers, and observation.`,
        objective:"Validate customer demand before making large upfront investments."
      },
      {
        title:"Understanding customers and positioning",
        content:`Customer research clarifies who buys, what triggers their purchase, what alternatives they compare, and what builds trust.

Clear positioning explains in plain words who you serve, what problem you solve, and why your approach is reliable.`,
        objective:"Define target customers and clear value positioning."
      },
      {
        title:"Practical business planning and unit economics",
        content:`A living business plan outlines your offer, pricing, customer acquisition channels, operating costs, and break-even math.

Tracking revenue, direct costs, overhead, and cash flow helps you price profitably rather than guessing.`,
        objective:"Connect pricing, costs, and cash flow in a practical plan."
      },
      {
        title:"Marketing, delivery, and customer retention",
        content:`Marketing earns attention; reliable delivery earns repeat business and referrals.

Documenting simple standard operating procedures (SOPs) and follow-up checklists keeps service quality consistent as you grow.`,
        objective:"Build repeatable service delivery and customer trust."
      }
    ],
    questions:[
      {
        q:"What should a business owner investigate before investing heavily in a new idea?",
        choices:[
          "Whether real customers experience the problem and will pay for the solution",
          "Only decorative logo colors",
          "How to avoid talking to potential buyers",
          "How to ignore operating expenses"
        ],
        answer:0,
        explanation:"Validating real customer demand reduces the risk of building an offer without a paying market."
      },
      {
        q:"What is a practical purpose of a business plan?",
        choices:[
          "Guarantee automatic profit",
          "Organize the offer, target market, operations, and financial assumptions for ongoing decisions",
          "Replace customer feedback permanently",
          "Prevent adapting when market facts change"
        ],
        answer:1,
        explanation:"A business plan clarifies assumptions, pricing, and operations so you can measure and adjust—though no plan can guarantee outcomes."
      },
      {
        q:"Why is understanding break-even math important when pricing a service?",
        choices:[
          "It shows how many sales or hours are needed to cover fixed and variable costs before profit begins",
          "It eliminates taxes and overhead",
          "It means you never need to track expenses",
          "It guarantees every customer buys immediately"
        ],
        answer:0,
        explanation:"Knowing your break-even point keeps pricing grounded in actual costs and sustainable margins."
      }
    ]
  },

  {
    id:"filmmaking",
    division:"original",
    category:"Film and media",
    title:"Filmmaking & Screenwriting",
    description:"Learn story development, screenplay formatting, visual storytelling, sound, and production planning.",
    level:"Beginner",
    duration:10,
    lessons:[
      {
        title:"Story premise, character goals, and conflict",
        content:`Strong stories center on a relatable protagonist pursuing a clear goal against escalating obstacles with meaningful stakes.

Start with a concise logline or premise that identifies who the character is, what they want, what stands in the way, and what happens if they fail.`,
        objective:"Draft a focused story premise with clear goals and stakes."
      },
      {
        title:"Screenplay structure and scene craft",
        content:`A screenplay shows what the audience can see and hear using standard sluglines (INT./EXT. LOCATION - DAY/NIGHT), concise present-tense action lines, character cues, and purposeful dialogue.

Every scene should turn on a change—moving the plot forward, revealing character, or raising tension.`,
        objective:"Apply standard screenplay elements and purposeful scene design."
      },
      {
        title:"Visual storytelling, lighting, and sound",
        content:`Framing, lens choice, camera movement, lighting contrast, and production design communicate mood and subtext without over-explaining in dialogue.

Clean location audio is equally vital—viewers forgive modest camera gear far more readily than muffled or noisy dialogue.`,
        objective:"Align camera, lighting, and audio choices with story meaning."
      },
      {
        title:"Pre-production planning and post-production workflow",
        content:`Pre-production covers script breakdowns, shot lists, schedules, location releases, cast/crew agreements, and safety checks.

In post-production, organize footage bins cleanly, lock picture before final sound mix and color grading, and back up project files in multiple locations.`,
        objective:"Coordinate pre-production logistics and organized post-production."
      }
    ],
    questions:[
      {
        q:"What is a strong starting point for developing a film story?",
        choices:[
          "A clear premise, protagonist goal, and escalating conflict",
          "A random list of camera transitions",
          "Designing end credits before writing scenes",
          "Skipping story structure"
        ],
        answer:0,
        explanation:"Character goal, obstacle, and stakes anchor every scene that follows."
      },
      {
        q:"What should guide a camera movement or framing choice?",
        choices:[
          "Using the flashiest rig on every shot",
          "Supporting story emotion, clarity, and audience focus",
          "Making setup take as long as possible",
          "Avoiding shot lists"
        ],
        answer:1,
        explanation:"Camera choices serve the story by directing attention and reinforcing emotional tone."
      },
      {
        q:"Why is recording clean production audio on set so critical?",
        choices:[
          "Audience comprehension and immersion depend heavily on clear dialogue and sound",
          "Sound never matters in visual storytelling",
          "Background noise always improves dramatic scenes",
          "Audio cannot be monitored during filming"
        ],
        answer:0,
        explanation:"Clear dialogue and clean room tone are foundational to professional storytelling and smooth editing."
      }
    ]
  },

  {
    id:"music",
    division:"original",
    category:"Music production",
    title:"Music Production & Creative Business",
    description:"Explore songwriting, recording, arrangement, mixing, rights administration, and independent release workflows.",
    level:"Beginner",
    duration:10,
    lessons:[
      {
        title:"Songwriting, hooks, and song architecture",
        content:`Effective songs pair memorable melodic and lyrical hooks with dynamic contrast across verses, pre-choruses, choruses, and bridges.

Leaving rhythmic and harmonic space for the lead vocal keeps emotional delivery front and center.`,
        objective:"Structure song sections for dynamic contrast and vocal clarity."
      },
      {
        title:"Recording fundamentals and gain staging",
        content:`Clean tracks start with strong performance, room control, appropriate mic placement, and healthy gain staging—leaving headroom so peaks never clip.

Capturing clean dry takes gives you maximum flexibility during editing and mixing.`,
        objective:"Apply clean recording and gain-staging habits."
      },
      {
        title:"Arrangement, mixing, and mastering basics",
        content:`Arrangement decides which instruments play when so frequencies do not collide. Mixing balances volume, EQ, compression, stereo panning, and spatial effects.

Mastering prepares the final stereo mix for consistent playback across streaming platforms and sound systems.`,
        objective:"Distinguish arrangement, mixing, and mastering roles."
      },
      {
        title:"Copyrights, splits, PROs, and release metadata",
        content:`Every recorded song involves two primary copyrights: the musical composition (lyrics and melody) and the sound recording (master).

Document writer/producer split sheets early, register works with your Performing Rights Organization (PRO) and mechanical/digital royalty societies, and keep accurate ISRC and ISWC metadata.`,
        objective:"Organize split sheets, registrations, and release metadata."
      }
    ],
    questions:[
      {
        q:"What is a primary purpose of mixing?",
        choices:[
          "Balance levels, frequencies, dynamics, and space across recorded tracks",
          "Write initial song lyrics",
          "Replace split-sheet agreements",
          "Guarantee chart placement"
        ],
        answer:0,
        explanation:"Mixing blends and shapes the recorded elements so every part sits clearly in the stereo field."
      },
      {
        q:"Why should songwriters and producers sign split sheets and keep accurate records?",
        choices:[
          "To document ownership percentages, credits, and royalty responsibilities clearly",
          "To avoid registering compositions",
          "To guarantee viral streaming numbers",
          "To skip reviewing distribution terms"
        ],
        answer:0,
        explanation:"Written split agreements prevent disputes and ensure accurate royalty administration."
      },
      {
        q:"What are the two distinct copyrights associated with a released song?",
        choices:[
          "The album cover and the concert ticket",
          "The musical composition (underlying song) and the sound recording (master)",
          "The microphone cable and the studio monitor",
          "The playlist title and the social media handle"
        ],
        answer:1,
        explanation:"Music rights separate the underlying composition (writers/publishers) from the specific recorded master (artists/labels)."
      }
    ]
  },

  {
    id:"publishing",
    division:"original",
    category:"Writing and publishing",
    title:"Writing, Publishing & Storytelling",
    description:"Build writing routines, outline manuscripts, revise structurally, proofread cleanly, and prepare books for publication.",
    level:"Beginner",
    duration:8,
    lessons:[
      {
        title:"Clarifying purpose, genre, and reader promise",
        content:`Every strong book or guide makes a clear promise to a specific reader—whether delivering page-turning tension in fiction or actionable clarity in nonfiction.

Defining your audience and core premise early keeps chapters focused.`,
        objective:"Define reader audience, genre conventions, and core book premise."
      },
      {
        title:"Outlining, drafting, and scene momentum",
        content:`Outlines, chapter summaries, and character or topic trackers help you finish drafts without losing the thread midway.

Separate drafting from perfectionism: getting a complete first draft onto the page gives you raw material to shape.`,
        objective:"Use chapter planning to complete full drafts."
      },
      {
        title:"Structural revision versus line editing and proofreading",
        content:`Revision tackles big-picture structure, pacing, character motivation, and clarity. Line editing refines sentence rhythm and word choice, while proofreading catches typos, punctuation, and formatting slips.

Reading aloud or using beta readers reveals rough spots your eyes skim past.`,
        objective:"Sequence structural revision, line editing, and proofreading effectively."
      },
      {
        title:"Formatting, metadata, and publishing workflows",
        content:`Preparing a manuscript for print and digital publication includes clean interior layout, high-contrast cover typography, accurate book descriptions, BISAC categories, and ISBN/rights verification.

Always review platform terms and keep master source files archived.`,
        objective:"Prepare clean files and metadata for independent publishing."
      }
    ],
    questions:[
      {
        q:"What is the main focus of structural revision?",
        choices:[
          "Improving overall organization, pacing, clarity, and narrative or logical flow",
          "Changing only the margin width",
          "Skipping feedback from readers",
          "Picking a cover font before writing chapters"
        ],
        answer:0,
        explanation:"Structural revision strengthens the foundation and flow of the manuscript before fine-grained proofreading."
      },
      {
        q:"What does proofreading focus on near the end of book preparation?",
        choices:[
          "Inventing a new plot twist",
          "Catching spelling, punctuation, grammar, and layout errors",
          "Replacing the target audience",
          "Writing a first outline"
        ],
        answer:1,
        explanation:"Proofreading is the final quality check for surface correctness and clean formatting."
      },
      {
        q:"Why is separating rough drafting from heavy editing helpful?",
        choices:[
          "It builds momentum so you finish the full manuscript before polishing sentence-level details",
          "It means editing is never required",
          "It eliminates the need for outlines",
          "It prevents saving backup copies"
        ],
        answer:0,
        explanation:"Drafting first and editing in dedicated passes prevents getting stuck on page one."
      }
    ]
  },

  {
    id:"ai",
    division:"original",
    category:"Technology",
    title:"AI & Digital Productivity",
    description:"Master clear prompting, source verification, digital organization, offline backups, and responsible AI habits.",
    level:"Beginner",
    duration:6,
    lessons:[
      {
        title:"How generative AI works—and where it falls short",
        content:`Generative AI tools recognize patterns in language, code, and media to draft text, summarize notes, or brainstorm options.

Because AI models predict plausible patterns rather than verifying truth automatically, they can generate confident-sounding errors or outdated details.`,
        objective:"Explain practical strengths and limitations of generative AI."
      },
      {
        title:"Writing clear, structured prompts",
        content:`Strong prompts specify four elements: role/goal, relevant context, clear constraints (length, tone, format), and examples when helpful.

Iterating in follow-up steps produces cleaner, more accurate work than vague one-line requests.`,
        objective:"Construct clear prompts with context and formatting constraints."
      },
      {
        title:"Verification, privacy, and responsible use",
        content:`Verify dates, legal or policy claims, math, and citations against primary sources before relying on them.

Protect privacy by never pasting passwords, Social Security numbers, student records, or confidential client data into public AI tools.`,
        objective:"Apply verification and data-privacy safeguards."
      },
      {
        title:"Digital file organization and local-first backups",
        content:`Use consistent file naming (project-name-YYYY-MM-DD), keep structured folders, and maintain regular offline or exported backups so your work remains accessible even without internet access.`,
        objective:"Maintain organized files and reliable backups."
      }
    ],
    questions:[
      {
        q:"What should you do with important facts, dates, or policy rules generated by an AI tool?",
        choices:[
          "Assume they are automatically verified",
          "Check them against reliable primary or official sources",
          "Publish them without reading",
          "Treat them as formal legal certification"
        ],
        answer:1,
        explanation:"AI outputs can contain inaccuracies; checking important facts against authoritative sources keeps your work trustworthy."
      },
      {
        q:"What makes a prompt produce more reliable results?",
        choices:[
          "A clear goal, relevant context, and explicit format constraints",
          "One vague word with no context",
          "Contradictory instructions",
          "Pasting private passwords"
        ],
        answer:0,
        explanation:"Clear task definition, context, and output constraints guide the tool toward useful results."
      },
      {
        q:"Which privacy habit is essential when using online AI tools?",
        choices:[
          "Never paste sensitive personal, financial, or confidential records into open tools",
          "Upload private student IDs for formatting",
          "Share login credentials in prompts",
          "Disable all local backups"
        ],
        answer:0,
        explanation:"Keeping confidential and personally identifiable data out of open prompts protects privacy and compliance."
      }
    ]
  },

  {
    id:"leadership",
    division:"original",
    category:"Personal development",
    title:"Leadership & Communication",
    description:"Build clear communication, structured decision-making, team accountability, and calm conflict resolution.",
    level:"Beginner",
    duration:6,
    lessons:[
      {
        title:"Practical leadership and trust",
        content:`Leadership is demonstrated through reliability, fairness, listening, and helping a team move toward a shared goal—regardless of formal title.

People trust leaders whose actions match their stated standards.`,
        objective:"Identify everyday habits that build leadership credibility."
      },
      {
        title:"Active listening and clear communication",
        content:`Clear communication pairs direct, respectful language with active listening—paraphrasing key points, asking clarifying questions, and confirming next steps in writing when stakes are high.`,
        objective:"Practice active listening and clear follow-through."
      },
      {
        title:"Structured decision-making under pressure",
        content:`A calm decision framework defines the real problem, gathers verified facts, weighs realistic options and risks, commits to an action, and reviews outcomes honestly.`,
        objective:"Apply a step-by-step decision process."
      },
      {
        title:"Constructive feedback and conflict resolution",
        content:`Address issues early and privately, focus on observable behaviors and shared goals rather than personal attacks, and agree on concrete next steps.`,
        objective:"Navigate disagreements constructively."
      }
    ],
    questions:[
      {
        q:"Which habit strengthens communication on complex or important tasks?",
        choices:[
          "Active listening and confirming shared understanding of next steps",
          "Interrupting before the other person finishes",
          "Leaving deadlines unspoken",
          "Using vague instructions"
        ],
        answer:0,
        explanation:"Listening carefully and confirming key takeaways prevents misunderstandings and wasted effort."
      },
      {
        q:"What is a sound first step in structured decision-making?",
        choices:[
          "Define the core problem or decision clearly before jumping to solutions",
          "React impulsively without checking facts",
          "Ignore potential consequences",
          "Refuse to consider alternatives"
        ],
        answer:0,
        explanation:"Defining the exact problem ensures you solve the right issue rather than a symptom."
      },
      {
        q:"When giving constructive feedback to a team member, what approach works best?",
        choices:[
          "Focus on specific observable actions, explain the impact, and align on clear improvements",
          "Criticize publicly in front of unrelated peers",
          "Use vague personal labels without examples",
          "Wait months until frustration boils over"
        ],
        answer:0,
        explanation:"Timely, specific, respectful feedback keeps focus on growth and shared standards."
      }
    ]
  }
];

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
  ['writing','Write and publish a book'],['technology','Use AI and digital tools'],['leadership','Lead people and communicate']
];


const CATALOG = {"act":{"categoryTagged":1363,"evidence":{"aligned":"2026-12-10","checked":"Section lengths, scored and field-test item counts, timing, every reporting category and its official range, Science passage formats and Writing scoring were compared with ACT's Preparing for the ACT 2026-2027 guide on 2026-12-10. The practice exam now draws each section in official category proportions; thin Math topics got new items and lesson text.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ACT, Preparing for the ACT Test 2026-2027 (PDF from act.org, downloaded 2026-12-10)"}},"file":"courses/act.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":49,"questions":1363,"quickChecks":102,"rationales":1363,"sources":142,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":28,"topicsCovered":28,"topicsNoLesson":0,"units":7,"workedSolutions":127,"written":2},"ai":{"categoryTagged":72,"evidence":{"aligned":"2026-12-09","checked":"Original McLearn Media course, written to its own published syllabus and rubric. There is no outside standard it claims to match.","reviews":[],"specCompared":null},"file":"courses/ai.json","lessons":24,"listening":0,"media":0,"official":false,"passageSets":0,"questions":72,"quickChecks":72,"rationales":72,"sources":102,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer"]},"topics":0,"topicsCovered":0,"topicsNoLesson":0,"units":6,"workedSolutions":0,"written":0},"entrepreneurship":{"categoryTagged":72,"evidence":{"aligned":"2026-12-09","checked":"Original McLearn Media course, written to its own published syllabus and rubric. There is no outside standard it claims to match.","reviews":[],"specCompared":null},"file":"courses/entrepreneurship.json","lessons":24,"listening":0,"media":0,"official":false,"passageSets":0,"questions":72,"quickChecks":72,"rationales":72,"sources":106,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer"]},"topics":0,"topicsCovered":0,"topicsNoLesson":0,"units":6,"workedSolutions":0,"written":0},"filmmaking":{"categoryTagged":72,"evidence":{"aligned":"2026-12-09","checked":"Original McLearn Media course, written to its own published syllabus and rubric. There is no outside standard it claims to match.","reviews":[],"specCompared":null},"file":"courses/filmmaking.json","lessons":24,"listening":0,"media":0,"official":false,"passageSets":0,"questions":72,"quickChecks":72,"rationales":72,"sources":103,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer"]},"topics":0,"topicsCovered":0,"topicsNoLesson":0,"units":6,"workedSolutions":0,"written":0},"for890":{"categoryTagged":1024,"evidence":{"aligned":"2026-12-10","checked":"Question counts by subarea and objective (45/33/22 of 100), the two open responses, the 4-hour session and the 4-point open-response rubric were compared with Pearson's official Foundations of Reading (890) practice test on 2026-12-10. Items were added for objectives 0006 to 0009; 240 is described as Pearson's benchmark, and states set passing scores.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"Pearson, Foundations of Reading (890) Practice Test, NT890_FOR_PT.pdf (docs.nesinc.com, downloaded 2026-12-10)"}},"file":"courses/for890.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":0,"questions":1024,"quickChecks":102,"rationales":1024,"sources":143,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":12,"topicsCovered":12,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":4},"leadership":{"categoryTagged":72,"evidence":{"aligned":"2026-12-09","checked":"Original McLearn Media course, written to its own published syllabus and rubric. There is no outside standard it claims to match.","reviews":[],"specCompared":null},"file":"courses/leadership.json","lessons":24,"listening":0,"media":0,"official":false,"passageSets":0,"questions":72,"quickChecks":72,"rationales":72,"sources":100,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer"]},"topics":0,"topicsCovered":0,"topicsNoLesson":0,"units":6,"workedSolutions":0,"written":0},"music":{"categoryTagged":72,"evidence":{"aligned":"2026-12-09","checked":"Original McLearn Media course, written to its own published syllabus and rubric. There is no outside standard it claims to match.","reviews":[],"specCompared":null},"file":"courses/music.json","lessons":24,"listening":0,"media":0,"official":false,"passageSets":0,"questions":72,"quickChecks":72,"rationales":72,"sources":103,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer"]},"topics":0,"topicsCovered":0,"topicsNoLesson":0,"units":6,"workedSolutions":0,"written":0},"nbpts_ens":{"categoryTagged":257,"evidence":{"aligned":"2026-12-10","checked":"Format (about 45 selected-response items in 60 minutes and three 30-minute constructed-response exercises: Numeracy, Assessment and Collaboration), the four standard groups with their approximate shares, the specialty areas, the 0.75-4.25 scoring scale and the weight of Component 1 were compared with the official NBPTS Exceptional Needs Component 1 materials, the Assessment Center Policies and Guidelines and the Scoring Guide on 2026-12-10. All items and written tasks are McLearn originals.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"NBPTS, ECYA/ENS Component 1 instructions, sample items and scoring rubrics; Assessment Center Policies and Guidelines; Scoring Guide; Exceptional Needs Standards (second edition). PDFs downloaded from www.nbpts.org on 2026-12-10"}},"file":"courses/nbpts_ens.json","lessons":37,"listening":0,"media":0,"official":true,"passageSets":0,"questions":257,"quickChecks":111,"rationales":257,"sources":130,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer","Practice questions tagged to every official topic (30 of 31 covered)"]},"topics":31,"topicsCovered":30,"topicsNoLesson":0,"units":8,"workedSolutions":0,"written":9},"praxis5205":{"categoryTagged":1014,"evidence":{"aligned":"2026-12-10","checked":"Format (90 selected-response and 3 constructed-response questions in 150 minutes), the five selected-response categories with approximate counts and shares, the 25% constructed-response category and its 0-3 scoring guide, and every topic in the content outline were compared line by line with the official ETS Study Companion for 5205 on 2026-12-10; lessons and items were added for thin topics.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ETS, The Praxis Study Companion: Teaching Reading: Elementary (5205), PDF downloaded from praxis.ets.org on 2026-12-10"}},"file":"courses/praxis5205.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":4,"questions":1014,"quickChecks":102,"rationales":1014,"sources":111,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":32,"topicsCovered":32,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":6},"praxis5355":{"categoryTagged":1016,"evidence":{"aligned":"2026-12-10","checked":"Test format (120 selected-response questions, 2 hours), the four categories with approximate counts and shares, and every subsection and topic in the content outline were compared line by line with the official ETS Study Companion for 5355 on 2026-12-10; lessons and items were added for thin topics, and an unconfirmed recommended passing score was removed.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ETS, The Praxis Study Companion: Special Education: Foundational Knowledge (5355), PDF downloaded from praxis.ets.org on 2026-12-10"}},"file":"courses/praxis5355.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":0,"questions":1016,"quickChecks":102,"rationales":1016,"sources":143,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":25,"topicsCovered":25,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":0},"praxis5358":{"categoryTagged":1046,"evidence":{"aligned":"2026-12-10","checked":"Test format (120 selected-response questions, 2 hours), the five content categories with their approximate counts and shares, and every topic in the content outline were compared line by line with the official ETS Study Companion for 5358 on 2026-12-10. Category order was corrected and lessons and practice items were added for topics with thin coverage.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ETS, The Praxis Study Companion: Gifted Education (5358), PDF downloaded from praxis.ets.org on 2026-12-10"}},"file":"courses/praxis5358.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":0,"questions":1046,"quickChecks":102,"rationales":1046,"sources":141,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":55,"topicsCovered":55,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":0},"praxis5362":{"categoryTagged":1016,"evidence":{"aligned":"2026-12-10","checked":"Test format (120 selected-response questions with embedded listening items, 2 hours), the six categories with approximate counts and shares, and every topic in the content outline were compared line by line with the official ETS Study Companion for 5362 on 2026-12-10; lessons and items were added for thin topics, and an unconfirmed passing-score range was removed.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ETS, The Praxis Study Companion: English to Speakers of Other Languages (5362), PDF downloaded from praxis.ets.org on 2026-12-10"}},"file":"courses/praxis5362.json","lessons":34,"listening":114,"media":0,"official":true,"passageSets":0,"questions":1016,"quickChecks":102,"rationales":1016,"sources":141,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":39,"topicsCovered":39,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":0},"praxis5412":{"categoryTagged":1023,"evidence":{"aligned":"2026-12-10","checked":"Test format (120 selected-response questions, 2 hours 45 minutes), the six categories with approximate counts and shares, and every subsection and topic in the content outline were compared line by line with the official ETS Study Companion for 5412 on 2026-12-10; lessons and items were added for thin topics, and an unconfirmed commonly reported passing score was removed.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ETS, The Praxis Study Companion: Educational Leadership: Administration and Supervision (5412), PDF downloaded from praxis.ets.org on 2026-12-10"}},"file":"courses/praxis5412.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":0,"questions":1023,"quickChecks":102,"rationales":1023,"sources":141,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":27,"topicsCovered":27,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":0},"praxis5752":{"categoryTagged":1016,"evidence":{"aligned":"2026-12-10","checked":"Formats (Reading 56 questions in 85 minutes; Writing 40 selected-response questions in 40 minutes plus argumentative and informative/explanatory essays of 30 minutes each; Math 56 questions in 90 minutes with a four-function calculator), category names, ranges and shares, and every topic in the three content outlines were compared line by line with the official ETS Study Companions on 2026-12-10; the Math category order was corrected and lessons and items were added for thin topics.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ETS, The Praxis Study Companions: Core Academic Skills for Educators: Reading (5713), Writing (5723) and Mathematics (5733), PDFs downloaded from praxis.ets.org on 2026-12-10"}},"file":"courses/praxis5752.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":9,"questions":1016,"quickChecks":102,"rationales":1016,"sources":112,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer","Practice questions tagged to every official topic (30 of 31 covered)"]},"topics":31,"topicsCovered":30,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":4},"praxis_plt":{"categoryTagged":1029,"evidence":{"aligned":"2026-12-10","checked":"Format (70 selected-response and 4 constructed-response questions in 2 hours, scored 0-2 each), the four categories with approximate counts and shares, the 25% case-history share and every topic in the test specifications were compared line by line with the official ETS Study Companion for Grades K-6 (5622) on 2026-12-10, and the Early Childhood (5621), Grades 5-9 (5623) and Grades 7-12 (5624) companions were checked the same day: same format, categories, counts and topic outline.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ETS, The Praxis Study Companions: Principles of Learning and Teaching, Early Childhood (5621), Grades K-6 (5622), Grades 5-9 (5623) and Grades 7-12 (5624), PDFs downloaded from praxis.ets.org on 2026-12-10"}},"file":"courses/praxis_plt.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":0,"questions":1029,"quickChecks":102,"rationales":1029,"sources":144,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":31,"topicsCovered":31,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":4},"publishing":{"categoryTagged":72,"evidence":{"aligned":"2026-12-09","checked":"Original McLearn Media course, written to its own published syllabus and rubric. There is no outside standard it claims to match.","reviews":[],"specCompared":null},"file":"courses/publishing.json","lessons":24,"listening":0,"media":0,"official":false,"passageSets":0,"questions":72,"quickChecks":72,"rationales":72,"sources":103,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer"]},"topics":0,"topicsCovered":0,"topicsNoLesson":0,"units":6,"workedSolutions":0,"written":0},"sat":{"categoryTagged":1053,"evidence":{"aligned":"2026-12-10","checked":"Module lengths and timing, the four Reading and Writing and four Math content domains with their shares and question ranges, question order and student-produced responses were compared with College Board's Assessment Framework for the Digital SAT Suite (version 4) on 2026-12-10. Domain mixes, typed Math answers and new items for thin domains were added; difficulty levels remain McLearn estimates.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"College Board, Assessment Framework for the Digital SAT Suite, version 4 (PDF from satsuite.collegeboard.org, downloaded 2026-12-10)"}},"file":"courses/sat.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":0,"questions":1053,"quickChecks":102,"rationales":1053,"sources":142,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer"]},"topics":20,"topicsCovered":20,"topicsNoLesson":0,"units":7,"workedSolutions":213,"written":0},"workkeys":{"categoryTagged":602,"evidence":{"aligned":"2026-12-10","checked":"Test lengths, delivery, level ranges and level descriptions for Applied Math, Graphic Literacy, Workplace Documents, Applied Technology, Business Writing and Workplace Observation, and the NCRC levels were compared with ACT's own WorkKeys pages and online practice scoring key on 2026-12-10. Business Writing, level ranges and answer-choice counts were corrected; skill levels are McLearn's own tagging from ACT's descriptions.","reviews":[],"specCompared":{"by":"McLearn Media course team (AI-assisted comparison)","date":"2026-12-10","document":"ACT WorkKeys assessment pages on act.org (Applied Math, Graphic Literacy, Workplace Documents, Applied Technology, Business Writing, Workplace Observation, NCRC) and the WorkKeys Online Practice Test Scoring Key, read 2026-12-10"}},"file":"courses/workkeys.json","lessons":34,"listening":0,"media":0,"official":true,"passageSets":84,"questions":602,"quickChecks":102,"rationales":602,"sources":101,"status":{"level":"Preview","missing":["A dated, documented content review that names the reviewer","A subject-matter review by a named, qualified reviewer (name and credential)","An assessment review of the question bank by a named, qualified reviewer","Practice questions tagged to every official topic (14 of 15 covered)"]},"topics":15,"topicsCovered":14,"topicsNoLesson":0,"units":7,"workedSolutions":0,"written":2}};
const EVIDENCE_NEXT_MONTHS = 6;
{
/* ===================== Setup & data merge ===================== */
const STORAGE_KEY = 'mclearn_learning_headquarters_v1';
const APP_NAME = 'McLearn Media Learning Headquarters';
const LESSON_MIN = 5;           // fallback minutes for a lesson with no text
const Q_MIN = 1.5;              // estimated minutes credited per practice question
const ID_MAP = {'praxis-5358':'praxis5358','praxis-5412':'praxis5412','praxis-5362':'praxis5362','praxis-5355':'praxis5355','act-prep':'act','sat-prep':'sat','entrepreneurship':'entrepreneurship','filmmaking':'filmmaking','music':'music','writing':'publishing','ai-productivity':'ai','leadership':'leadership'};
const PUBLISHER = {praxis5358:'ETS',praxis5412:'ETS',praxis5362:'ETS',praxis5355:'ETS',praxis_plt:'ETS',praxis5752:'ETS',praxis5205:'ETS',nbpts_ens:'NBPTS',for890:'Pearson',act:'ACT, Inc.',sat:'College Board',workkeys:'ACT, Inc.'};
const EXTRA_DEFAULTS = {
  workkeys:{tags:['career','workforce','math','reading'],refs:[['ACT WorkKeys assessments','https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-assessments.html'],['ACT WorkKeys National Career Readiness Certificate','https://www.act.org/certificate/'],['CareerOneStop: find an American Job Center','https://www.careeronestop.org/']],
    projects:[{title:'Job posting match',prompt:'Find three job postings you want that mention WorkKeys or the NCRC. Write the level each asks for, your current practice estimate on each test, and the gap you will close first.'},{title:'Workplace math from a real project',prompt:'Plan a real task (painting a room, ordering supplies, a delivery route). Write a level 6 or 7 problem with two options and at least two unit conversions, solve it, and show every step.'},{title:'Read and apply a policy',prompt:'Take a real policy from work or school. Write three situations it does not describe directly and decide each one using its wording and purpose, as in Unit 6.'}]},
  nbpts_ens:{tags:['teaching','educator','special education','gifted'],refs:[['NBPTS: National Board Certification components','https://www.nbpts.org/certification/components/'],['NBPTS: Exceptional Needs Standards (PDF)','https://www.nbpts.org/wp-content/uploads/2021/09/ECYA-ENS.pdf'],['IRIS Center: free special education modules','https://iris.peabody.vanderbilt.edu/']],
    projects:[{title:'Student profile for the written exercises',prompt:'Write a one-page profile of a real or composite student you teach: strengths, needs, interests, communication, and data you have. Then list which measurement concept, which behavior and which medical scenario you could write about for each of the three Component 1 exercises.'},{title:'Two-assessment comparison',prompt:'Choose a behavior that interferes with a student\'s learning. Pick two assessments, and write one advantage and one limitation of each for this student, then the information you expect to gain.'}]},
  praxis5205:{tags:['teaching','educator','reading'],refs:[['ETS Praxis Teaching Reading: Elementary (5205)','https://praxis.ets.org/test/5205.html'],['What Works Clearinghouse: Foundational reading skills practice guide','https://ies.ed.gov/ncee/wwc/PracticeGuide/21']],
    projects:[{title:'Analyze a running record',prompt:'Take a running record of a student (or use one from the course). Calculate accuracy, group the errors by pattern, and write one need and one strategy with steps.'},{title:'Vocabulary routine',prompt:'Choose three Tier 2 words from a read-aloud. Write student-friendly definitions, two examples each and one activity where students use the words.'},{title:'Writing conference plan',prompt:'Read a student writing sample. Name one strength with a quote, the most important need, and the minilesson you would teach next.'}]},
  for890:{tags:['teaching','educator'],refs:[['Pearson Evaluation Systems: Foundations of Reading (find your state\'s testing site)','https://www.evaluationsystems.pearson.com/'],['What Works Clearinghouse: Foundational reading skills practice guide','https://ies.ed.gov/ncee/wwc/PracticeGuide/21']],
    projects:[{title:'Phonemic awareness routine',prompt:'Plan a 10-minute oral phonemic awareness routine for a small group: blending, segmenting and substituting sounds. List the exact words you would use.'},{title:'Decodable text check',prompt:'Choose a decodable text and list three sound-spelling patterns it practices. Note one word a student would have to guess, and how you would pre-teach it.'},{title:'Diagnose and plan',prompt:'Describe a reader who is accurate but slow. Name the likely need, the assessment you would use to confirm it, and a 3-week intervention plan.'}]},
  praxis_plt:{tags:['teaching','educator'],refs:[['ETS Praxis: Principles of Learning and Teaching','https://www.ets.org/praxis.html']],
    projects:[{title:'Backward-designed mini lesson',prompt:'Write one measurable objective, the formative check that proves it, and two activities that lead to it.'},{title:'Transition routine',prompt:'Script a classroom transition routine: the cue, the steps, how you will model it, and how you will reinforce it.'},{title:'Family update',prompt:'Draft a short, positive message to a family about a student\'s progress that includes one next step and invites a reply.'}]},
  praxis5752:{tags:['teaching','educator','college'],refs:[['ETS Praxis Core Academic Skills for Educators','https://www.ets.org/praxis.html']],
    projects:[{title:'Error log',prompt:'Take a timed set of 15 mixed questions. Log each miss by skill (for example, percent, inference, comma use) and the fix you will practice.'},{title:'Argument paragraph',prompt:'Write a 250-word argument with a clear claim, two reasons and evidence. Then revise it for transitions and sentence boundaries.'},{title:'Formula sheet from memory',prompt:'Write every math formula you expect to need from memory, then check it against a trusted source and correct it.'}]}
};
const REVIEW_STATUS = 'Starter outline. A complete course is planned. This outline has not been checked against official sources yet.';
const REVIEWED_ON = '2026-12-07';

// Fix a garbled scoring claim in the prototype's SAT lesson.
(() => {const s = courses.find(c => c.id === 'sat'); if (s) s.lessons[0].content = 'The Digital SAT uses a two-module adaptive structure in both Reading and Writing and Math. Your performance on Module 1 decides whether Module 2 is easier or harder, and the harder Module 2 is needed to reach the top of the 400 to 1600 score range.\n\nCheck current College Board guidelines for Bluebook app setup, approved devices and test rules.';})();

EXTRAS.forEach(x => {
  const c = courses.find(k => k.id === ID_MAP[x.id]); if (!c) return;
  Object.assign(c, {tagline:x.tagline, objectives:x.objectives, refs:x.refs, tags:x.tags,
    examples:x.lessons.map(l => ({title:l.t, text:l.show})),
    projects:x.lessons.map(l => ({title:l.t, prompt:l.apply}))});
  x.quiz.forEach(q => c.questions.push({q:q.q, choices:q.c, answer:q.a, explanation:q.why}));
});
courses.forEach(c => {
  Object.assign(c, EXTRA_DEFAULTS[c.id] || {});
  c.slug = c.id.replace(/_/g, '-');
  c.examples = c.examples || [];
  c.projects = c.projects || [];
  c.objectives = c.objectives || c.lessons.map(l => l.objective);
  c.tags = c.tags || [];
  c.refs = c.refs || [];
  c.questions = c.questions || []; // courses that exist only as full files have no starter questions until opened
  c.reviewed = REVIEWED_ON; c.reviewStatus = REVIEW_STATUS;
  c.publisher = PUBLISHER[c.id] || null;
  c.lessons.forEach(l => l.min = Math.max(2, Math.round((l.content || '').split(/\s+/).length / 150) + 2)); // reading at a study pace plus reflection
  c.readMin = c.lessons.reduce((n, l) => n + l.min, 0);
});
/* Complete courses live in their own JSON file and load when a learner opens them.
   COURSE_VERSIONS is the only hand-kept course data: list each complete course once, in display order. Bump a
   course's version only when its lessons change in a way that should reset learners' lesson progress (adding bank
   questions does not need a bump). Every count (lessons, questions, media, rationales, outline coverage) comes from
   CATALOG, which buildpage.py generates from learn/courses/*.json, so counts can never drift from the course files. */
const COURSE_VERSIONS = {
  praxis5358:2,
  praxis5412:2,
  praxis5362:2,
  praxis5355:2,
  act:2,
  sat:2,
  entrepreneurship:2,
  filmmaking:2,
  music:2,
  publishing:2,
  ai:2,
  leadership:2,
  for890:2,
  praxis_plt:2,
  praxis5752:2,
  praxis5205:2,
  workkeys:1,
  nbpts_ens:1
};
const FULL = Object.fromEntries(Object.keys(COURSE_VERSIONS).filter(id => CATALOG[id]).map(id => [id, {file:CATALOG[id].file, version:COURSE_VERSIONS[id], lessons:CATALOG[id].lessons, questions:CATALOG[id].questions}]));
const loading = {};
function applyFull(c, d){
  c.units = d.units;
  c.lessons = d.units.flatMap(u => u.lessons.map(l => ({...l, unit:u.title})));
  c.questions = d.questions; c.passages = d.passages || null;
  c.objectives = d.objectives || c.objectives;
  c.description = d.description || c.description;
  c.tagline = d.tagline || c.tagline;
  c.refs = d.refs || c.refs;
  c.outline = d.outline || null;
  c.blueprint = d.blueprint || null;
  c.crosswalk = d.crosswalk || null;
  c.syllabus = d.syllabus || null;
  c.finalTest = d.finalTest || null;
  c.written = d.written || null;
  c.writtenIntro = d.writtenIntro || null;
  c.reviewStatus = d.reviewStatus || c.reviewStatus;
  c.reviewed = d.reviewed || c.reviewed;
  c.projects = d.units.flatMap(u => u.lessons.filter(l => l.apply).map(l => ({title:l.title, prompt:l.apply})));
  c.examples = [];
  const lmin = l => Math.max(3, Math.round(((l.content || '') + ' ' + (l.deeper || '')).split(/\s+/).length / 150) + 3 + 4 * (l.practice || []).length);
  d.units.forEach(u => u.lessons.forEach(l => l.min = lmin(l)));
  c.lessons.forEach(l => l.min = lmin(l));
  c.readMin = c.lessons.reduce((n, l) => n + l.min, 0);
  c.full = true;
  if (S.courseVersion[c.id] !== FULL[c.id].version) {
    if (S.progress[c.id]) {
      S.completedLessons = S.completedLessons.filter(k => k.split(':')[0] !== c.id);
      S.progress[c.id] = {started:true, completed:[], startedAt:S.progress[c.id].startedAt || new Date().toISOString()};
      c.rebuilt = true;
    }
    S.courseVersion[c.id] = FULL[c.id].version; save();
  }
}
function ensureFull(c){
  if (!FULL[c.id] || c.full) return null;
  if (!loading[c.id]) loading[c.id] = fetch(FULL[c.id].file).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => typeof withLang === 'function' ? withLang(c, d) : d).then(d => applyFull(c, d)).catch(e => { loading[c.id] = null; throw e; });
  return loading[c.id];
}
const nLessons = c => c.full || !FULL[c.id] ? c.lessons.length : FULL[c.id].lessons;
const nQuestions = c => c.full || !FULL[c.id] ? c.questions.length : FULL[c.id].questions;
const byId = id => courses.find(c => c.id === id);
const bySlug = s => courses.find(c => c.slug === s);
const DIV = {
  academic:{name:'Academic Learning & Exam Readiness', short:'Academic & exam prep', blurb:'School subjects, standardized test preparation, educator development and professional knowledge. Exam programs are independent study materials, not official exam products.'},
  original:{name:'Original McLearn Media Learning', short:'McLearn Media originals', blurb:'Courses created and owned by McLearn Media: entrepreneurship, filmmaking, music, publishing, AI and leadership, built around real projects.'}
};
const PATHS = [
  {id:'teacher-start', name:'Teacher Certification Starter', who:'Future teachers working toward their first license', steps:['praxis5752','praxis_plt','for890','praxis5205','praxis5355'], tags:['teaching']},
  {id:'educator', name:'Educator Advancement', who:'Teachers adding endorsements or moving into leadership', steps:['praxis5362','praxis5358','praxis5412','leadership'], tags:['teaching','leadership']},
  {id:'college', name:'College Bound', who:'Students preparing for entrance tests and college writing', steps:['sat','act','publishing','ai'], tags:['college']},
  {id:'creator', name:'Creator Entrepreneur', who:'Artists turning creative work into a business', steps:['entrepreneurship','music','filmmaking','ai'], tags:['business','music','film']},
  {id:'storyteller', name:'Storyteller', who:'Writers and filmmakers developing their voice', steps:['publishing','filmmaking','entrepreneurship','leadership'], tags:['writing','film']},
  {id:'career-ready', name:'Career Ready (WorkKeys NCRC)', who:'Job seekers, career changers and students earning a National Career Readiness Certificate', steps:['workkeys','ai','leadership','entrepreneurship'], tags:['career','workforce']},
  {id:'future-ready', name:'Future-Ready Professional', who:'Anyone building modern workplace skills', steps:['ai','leadership','entrepreneurship'], tags:['technology','leadership','business']}
];
const VERIFY_STEPS = [
  'Confirm current exam codes, passing scores and score-validity windows directly with your state board, ministry of education or university.',
  'Verify degree, prerequisite coursework or supervised experience rules where you plan to work or study.',
  'Complete your bundled McLearn Media study lessons and practice sets to build familiarity with the content.',
  'Check whether your jurisdiction accepts basic-skills exemptions (for example, qualifying ACT or SAT scores, or GPA rules).',
  'Make sure your legal name and candidate ID match across your testing account and official application.',
  'Arrange official transcripts, experience verification and background checks through authorized channels.',
  'Submit your application to the official licensing agency or admissions office, and note any renewal dates.'
];

/* ===================== State ===================== */
function fresh(){
  return {version:2, name:'', since:new Date().toISOString(), progress:{}, completedLessons:[], lessonDates:{}, questionAttempts:0, correctAnswers:0,
    estimatedMinutes:0, goals:[], notes:[], lessonNotes:{}, lastCourse:null, theme:'system', textSize:'device', speechRate:1, voice:'', keepAwake:true, vibrate:true, activity:[], interests:[], path:null,
    practiceHistory:[], qLast:{}, projects:[], lastBackup:null, courseVersion:{}, examHistory:[], plan:{}, examLive:null,
    srs:{}, examDate:{}, passScore:{}, diag:{}, conf:[], errs:{}, requests:[], tdChecked:{}, reviewDays:[], recall:{},
    regionalPlan:{regionType:'us_state', jurisdictionName:'', targetCredential:'', localBenchmark:'', bundledCourses:[], checked:{}}};
}
function normalize(p){
  const b = fresh(), o = {...b, ...(p && typeof p === 'object' ? p : {})};
  const arr = k => Array.isArray(o[k]) ? o[k] : b[k], obj = k => (o[k] && typeof o[k] === 'object' && !Array.isArray(o[k])) ? o[k] : b[k];
  ['completedLessons','goals','notes','activity','interests','practiceHistory','projects','examHistory','conf','requests','reviewDays'].forEach(k => o[k] = arr(k));
  ['progress','lessonNotes','qLast','lessonDates','courseVersion','plan','srs','examDate','passScore','diag','errs','tdChecked','recall'].forEach(k => o[k] = obj(k));
  const L = o.examLive; o.examLive = L && typeof L === 'object' && L.exam && Array.isArray(L.list) && Array.isArray(L.answers) && Array.isArray(L.exam.secs) ? L : null;
  o.regionalPlan = {...b.regionalPlan, ...obj('regionalPlan')};
  if (!Array.isArray(o.regionalPlan.bundledCourses)) o.regionalPlan.bundledCourses = [];
  if (!o.regionalPlan.checked || typeof o.regionalPlan.checked !== 'object') o.regionalPlan.checked = {};
  ['questionAttempts','correctAnswers','estimatedMinutes'].forEach(k => o[k] = Number.isFinite(+o[k]) ? +o[k] : 0);
  if (!['light','dark','system'].includes(o.theme)) o.theme = 'system';
  if (!['device','large','xlarge'].includes(o.textSize)) o.textSize = 'device';
  o.speechRate = [0.75, 1, 1.25, 1.5, 1.75].includes(+o.speechRate) ? +o.speechRate : 1;
  o.voice = typeof o.voice === 'string' ? o.voice : ''; o.keepAwake = o.keepAwake !== false; o.vibrate = o.vibrate !== false;
  o.name = String(o.name || '').slice(0, 40);
  o.version = 2;
  return o;
}
let storageOK = true, S;
try { S = normalize(JSON.parse(localStorage.getItem(STORAGE_KEY) || 'null')); } catch (e) { storageOK = false; S = fresh(); }
function save(){ try { localStorage.setItem(STORAGE_KEY, JSON.stringify(S)); storageOK = true; } catch (e) { if (storageOK) toast('This browser is not saving your progress. Use Backup in Settings to keep a copy.'); storageOK = false; } }
function persist(){ try { if (navigator.storage && navigator.storage.persist) navigator.storage.persisted().then(p => { if (!p) navigator.storage.persist(); }).catch(() => {}); } catch (e) {} }
function log(message){ if (S.activity.length === 0) persist(); S.activity.unshift({message, date:new Date().toISOString()}); S.activity = S.activity.slice(0, 300); save(); }

/* ===================== Helpers ===================== */
const $ = s => document.querySelector(s);
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
// Paragraphs split on blank lines; lines starting "- " become a bulleted list and "1. " a numbered list.
const paras = t => String(t || '').split(/\n\s*\n/).map(block => {
  if (/^\s*(\||%chart)/.test(block)) return psgBody(block);
  if (/^\s*#{1,3} [^\n]+\s*$/.test(block)) return `<h3>${esc(block.trim().replace(/^#+ /, ''))}</h3>`;
  let out = '', text = [], list = null, items = [];
  const flushText = () => { if (text.length) out += `<p>${esc(text.join(' '))}</p>`; text = []; };
  const flushList = () => { if (list) out += `<${list} class="lesson-list">${items.map(i => `<li>${esc(i)}</li>`).join('')}</${list}>`; list = null; items = []; };
  block.trim().split('\n').forEach(line => {
    const b = line.match(/^\s*[-•]\s+(.*)$/), n = line.match(/^\s*\d+[.)]\s+(.*)$/);
    const kind = b ? 'ul' : n ? 'ol' : null;
    if (kind) { flushText(); if (list !== kind) flushList(); list = kind; items.push((b || n)[1].trim()); }
    else if (line.trim()) { flushList(); text.push(line.trim()); }
  });
  flushText(); flushList();
  return out;
}).join('');
const pct = (a, b) => b ? Math.round(a / b * 100) : 0;
const localDay = d => { d = d ? new Date(d) : new Date(); return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`; };
const fmtDate = d => new Date(d).toLocaleDateString(undefined, {month:'short', day:'numeric', year:'numeric'});
const fmtMin = m => m < 60 ? `${Math.round(m)} min` : `${Math.floor(m/60)}h ${Math.round(m % 60)}m`;
const prog = id => S.progress[id] || {started:false, completed:[], startedAt:null};
const done = (c, i) => prog(c.id).completed.includes(i);
const cpct = c => pct(prog(c.id).completed.length, nLessons(c));
const isDone = c => prog(c.id).completed.length >= nLessons(c) && nLessons(c) > 0;
const nextLesson = c => { for (let i = 0; i < nLessons(c); i++) if (!done(c, i)) return i; return null; };
const lessonTitle = (c, i) => (c.lessons[i] || {title:'Lesson ' + (i + 1)}).title;
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
const autoMin = () => S.completedLessons.reduce((n, k) => { const [cid, i] = k.split(':'), c = byId(cid), l = c && c.lessons[+i]; return n + (l ? l.min : LESSON_MIN); }, 0) + S.questionAttempts * Q_MIN;
const totalMin = () => autoMin() + S.estimatedMinutes;
const accuracy = () => pct(S.correctAnswers, S.questionAttempts);
// Missed questions are keyed by position in the full bank, so for a course not opened yet in this visit they come
// from the saved results rather than the short starter list (which has different positions).
const missedIn = c => c.full || !FULL[c.id] ? c.questions.map((q, i) => i).filter(i => S.qLast[c.id + ':' + i] === 0)
  : Object.keys(S.qLast).filter(k => S.qLast[k] === 0 && k.slice(0, k.lastIndexOf(':')) === c.id).map(k => +k.slice(k.lastIndexOf(':') + 1)).sort((a, b) => a - b);
/* Passage-based questions (q.p names a passage in c.passages): the passage shows above the question.
   Blocks are split on blank lines; a block whose lines start with | is a table (first row is the header). */
/* Passage blocks: "%chart ..." draws a chart (charts.js); lines starting with | form a table; "# " is a heading; other lines are text, and a single line break inside a block is kept. */
const psgTable = rows => `<div class="tblwrap"><table class="psgt">${rows.map((r, k) => `<tr>${r.trim().replace(/^\||\|$/g, '').split('|').map(x => k ? `<td>${esc(x.trim())}</td>` : `<th>${esc(x.trim())}</th>`).join('')}</tr>`).join('')}</table></div>`;
const psgBody = t => t.split(/\n\s*\n/).map(b => { if (/^\s*%chart/.test(b)) return chartSvg(b);
  const out = [], lines = b.trim().split('\n'); let run = [], kind = null;
  const flush = () => { if (run.length) out.push(kind === 't' ? psgTable(run) : `<p>${run.map(esc).join('<br>')}</p>`); run = []; };
  lines.forEach(l => { const ln = l.trim(); if (/^#{1,3} /.test(ln)) { flush(); out.push(`<h3>${esc(ln.replace(/^#+ /, ''))}</h3>`); kind = null; return; }
    const k = /^\|/.test(ln) ? 't' : 'p'; if (k !== kind) flush(); kind = k; run.push(ln); });
  flush(); return out.join(''); }).join('');
const psg = (c, q) => { const x = q && q.p && c && c.passages && c.passages[q.p]; return (x ? `<details class="passage" open><summary>${esc(x.title)}</summary><div class="psgtext" tabindex="0">${psgBody(x.text)}</div></details>` : '') + (q && q.audio ? audioBox(q.audio) : ''); };
/* Listening items (q.audio): played with the device's read-aloud voice; the transcript is there for anyone who can't use audio. */
const audioBox = t => `<div class="passage listen"><div class="row" style="align-items:center;padding:10px 14px">${'speechSynthesis' in window ? `<button class="btn" data-act="playAudio" data-a="${esc(t)}">▶ Play the recording</button><span class="small muted">Listen first, then answer. You can play it again.</span>` : `<span class="small">This device can't play the recording. Read the transcript below.</span>`}</div>
  <details style="padding:0 14px 10px"${'speechSynthesis' in window ? '' : ' open'}><summary class="small">Show the transcript</summary><div class="psgtext">${t.split(/(?=\b(?:Teacher|Student(?: \d)?|Parent|Colleague|Counselor|Speaker):)/).map(l => `<p>${esc(l.trim())}</p>`).join('')}</div></details></div>`;
/* Keep the questions of one passage together and in order, wherever the set landed. */
const keepSets = (list, c) => { const seen = {}, out = []; list.forEach(x => { const p = c.questions[x.qi].p; if (!p) out.push(x); else if (!seen[p]) { seen[p] = list.filter(y => c.questions[y.qi].p === p).sort((a, b) => c.questions[a.qi].pn - c.questions[b.qi].pn); out.push(...seen[p]); } }); return out; };
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
// Answer order is shuffled, except that NO CHANGE stays first, as on the real ACT English test.
/* Student-produced response (the SAT's "type your answer" questions): q.spr items show an answer box instead of
   choices. The typed value is matched by numeric value to the keyed answer (an equal fraction or a decimal to three
   places both count, as on the real test). A value that equals a wrong choice counts as that choice, so its "why not"
   note still applies; anything else is stored as -1 (wrong). */
const sprNum = t => { t = String(t == null ? '' : t).replace(/[\u2212\u2013]/g, '-').replace(/[\s,$%]/g, ''); const f = /^(-?\d*\.?\d+)\/(\d*\.?\d+)$/.exec(t); if (f) return +f[2] ? +f[1] / +f[2] : NaN; return t !== '' && isFinite(+t) ? +t : NaN; };
const sprMatch = (q, t) => { const v = sprNum(t); if (isNaN(v)) return -1; const same = x => { const n = sprNum(x); return !isNaN(n) && Math.abs(n - v) <= Math.max(0.0011, Math.abs(n) * 1e-4); };
  return same(q.choices[q.answer]) ? q.answer : q.choices.findIndex(same); };
const sprBox = (mode, typed, locked) => `<form class="row spr" data-form="spr" data-mode="${mode}" style="margin-top:10px"><label for="sprIn">Your answer</label><input id="sprIn" name="v" inputmode="decimal" autocomplete="off" maxlength="6" value="${esc(typed || '')}" ${locked ? 'disabled' : ''} style="flex:1 1 140px"><button class="btn" ${locked ? 'disabled' : ''}>${mode === 'exam' ? 'Save answer' : 'Check'}</button></form>
  <p class="tiny muted">Type your own answer, up to six characters (a negative sign counts as one): a whole number, a fraction such as 7/2 or a decimal such as 3.5. Equal fractions and decimals both count; if a decimal is too long, round or cut it off to fit (2/3 as .6666 or .6667).</p>`;
const sprShown = (q, a, typed) => a === null || a === undefined ? 'No answer' : a >= 0 ? q.choices[a] : (typed || 'an answer that is not correct');
const choiceOrder = q => { const o = shuffle(q.choices.map((_, k) => k)), i = o.findIndex(k => /^NO CHANGE$/i.test(q.choices[k])); if (i > 0) o.unshift(o.splice(i, 1)[0]); return o; };
const meter = p => `<div class="meter" role="progressbar" aria-valuenow="${p}" aria-valuemin="0" aria-valuemax="100" aria-label="${p}% complete"><i style="width:${p}%"></i></div>`;
const divTag = c => `<span class="tag ${c.division === 'academic' ? 'acad' : 'orig'}">${c.division === 'academic' ? 'Academic' : 'McLearn original'}</span>`;
function bestScore(id){ const h = S.practiceHistory.filter(x => x.course === id); return h.length ? Math.max(...h.map(x => pct(x.score, x.total))) : null; }
function streak(){
  const days = new Set([...S.activity.map(a => localDay(a.date)), ...(S.shieldDays || [])]); let n = 0; const d = new Date();
  if (!days.has(localDay(d))) d.setDate(d.getDate() - 1);
  while (days.has(localDay(d))) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
function startCourse(c){
  const p = prog(c.id);
  if (!p.started) { p.started = true; p.startedAt = new Date().toISOString(); S.progress[c.id] = p; log('Started ' + c.title); }
  S.lastCourse = c.id; save();
}

/* What should I learn next? */
function recommend(){
  const last = S.lastCourse && byId(S.lastCourse);
  if (last && !isDone(last)) { const i = nextLesson(last); return {c:last, i, why:`Continue ${last.title}`, label:`Lesson ${i+1}: ${lessonTitle(last, i)}`}; }
  const path = PATHS.find(p => p.id === S.path);
  if (path) { const c = path.steps.map(byId).find(c => c && !isDone(c)); if (c) { const i = nextLesson(c); return {c, i, why:`Next on your ${path.name} pathway`, label:`${c.title}, lesson ${i+1}`}; } }
  const inProg = courses.find(c => prog(c.id).started && !isDone(c));
  if (inProg) { const i = nextLesson(inProg); return {c:inProg, i, why:`Pick up ${inProg.title}`, label:`Lesson ${i+1}: ${lessonTitle(inProg, i)}`}; }
  const fin = courses.find(c => isDone(c) && bestScore(c.id) === null);
  if (fin) return {c:fin, practice:true, why:'You finished the lessons. Now check yourself', label:`Practice ${fin.title}`};
  const pool = courses.filter(c => !prog(c.id).started);
  if (!S.interests.length && !S.aim && pool.length === courses.length) return null;
  const match = pool.find(c => c.tags.some(t => S.interests.includes(t))) || pool[0];
  if (match) return {c:match, i:0, why:S.interests.length ? 'Matches your interests' : 'A good place to start', label:`Start ${match.title}`};
  return null;
}
function recList(n){
  const started = new Set(courses.filter(c => prog(c.id).started).map(c => c.id));
  const path = PATHS.find(p => p.id === S.path);
  const score = c => (path && path.steps.includes(c.id) ? 3 : 0) + c.tags.filter(t => S.interests.includes(t)).length;
  const ranked = courses.filter(c => !started.has(c.id)).sort((a, b) => score(b) - score(a));
  /* Without a pathway or goal, show both divisions side by side instead of a list of exam courses. */
  if (path || ranked.length < 2 || score(ranked[0]) > 0) return ranked.slice(0, n);
  const a = ranked.filter(c => c.division === 'academic'), o = ranked.filter(c => c.division !== 'academic'), out = [];
  while (out.length < n && (a.length || o.length)) { if (o.length) out.push(o.shift()); if (out.length < n && a.length) out.push(a.shift()); }
  return out;
}
/* Goal-first start: what the learner wants to accomplish, mapped to interests in both divisions. */
const AIMS = [['academic', 'Academic success', 'College entrance tests and teacher licensing exams', ['college', 'teaching']],
  ['career', 'Career preparation', 'Workplace skills, AI tools and leading people', ['career', 'technology', 'leadership']],
  ['business', 'Business ownership', 'Start, run and grow a business', ['business', 'leadership']],
  ['creative', 'Creative development', 'Film, music, writing and publishing', ['film', 'music', 'writing']]];
const aimBox = () => { const a = AIMS.find(x => x[0] === S.aim);
  if (a) return `<p class="small aim-now">Your goal: <b>${esc(a[1])}</b>. <button class="link ilink" data-act="aimClear">Change goal</button></p>`;
  return `<section class="band aims" aria-labelledby="aimh"><h2 id="aimh">What would you like to accomplish?</h2><p class="muted">Choose a destination and we'll match courses from both divisions. You can change it any time.</p>
    <div class="aimgrid">${AIMS.map(([k, t, d]) => `<button class="aim" data-act="aim" data-k="${k}"><b>${esc(t)}</b><span>${esc(d)}</span></button>`).join('')}</div></section>`; };

/* ===================== Icons & picture ===================== */
const I = {
  home:'<path d="M3 11 12 4l9 7v9h-6v-6H9v6H3z"/>', explore:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  academic:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 3 9 3 12 0v-5"/>', original:'<path d="M12 3l2.5 6 6.5.5-5 4.2 1.6 6.3L12 16.6 6.4 20l1.6-6.3-5-4.2 6.5-.5z"/>',
  learning:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>', practice:'<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
  pathway:'<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6a4 4 0 0 0 0-8h-4a4 4 0 0 1 0-8h6"/>',
  portfolio:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/>',
  settings:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
  menu:'<path d="M4 6h16M4 12h16M4 18h16"/>', moon:'<path d="M20 15A8 8 0 1 1 9 4a7 7 0 0 0 11 11z"/>'
};
const ico = k => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[k]}</svg>`;
const HQ = `<svg viewBox="0 0 420 260" role="img" aria-label="Drawing of the McLearn Media headquarters: an academic wing and an original-courses wing joined by a central tower">
<defs><pattern id="win" width="22" height="26" patternUnits="userSpaceOnUse"><rect x="4" y="5" width="12" height="15" rx="2" fill="var(--paper)" opacity=".9"/></pattern></defs>
<circle cx="340" cy="52" r="26" fill="var(--brand-soft)"/>
<ellipse cx="210" cy="236" rx="200" ry="14" fill="var(--clay)"/>
<rect x="30" y="118" width="130" height="112" rx="6" fill="var(--brand)"/><rect x="30" y="118" width="130" height="10" fill="#000" opacity=".12"/>
<rect x="40" y="134" width="112" height="84" fill="url(#win)"/>
<rect x="260" y="118" width="130" height="112" rx="6" fill="var(--sage)"/><rect x="260" y="118" width="130" height="10" fill="#000" opacity=".12"/>
<rect x="270" y="134" width="112" height="84" fill="url(#win)"/>
<rect x="155" y="60" width="110" height="170" rx="6" fill="var(--ink)"/><rect x="155" y="60" width="14" height="170" fill="#fff" opacity=".08"/>
<rect x="168" y="96" width="88" height="80" fill="url(#win)" opacity=".85"/>
<rect x="194" y="186" width="32" height="44" rx="16" fill="var(--paper)"/>
<line x1="210" y1="60" x2="210" y2="22" stroke="var(--ink)" stroke-width="3"/><path d="M210 22h30l-8 8 8 8h-30z" fill="var(--brand)"/>
<text x="210" y="84" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="var(--paper)">M</text>
<text x="95" y="112" text-anchor="middle" font-size="13" fill="var(--muted)">Academic</text><text x="325" y="112" text-anchor="middle" font-size="13" fill="var(--muted)">Original</text>
</svg>`;

/* ===================== Shared components ===================== */
function card(c){
  const p = cpct(c), st = prog(c.id).started;
  return `<article class="card"><div>${divTag(c)}<span class="tag">${esc(c.category)}</span></div>
  <h3>${esc(c.title)}</h3><p>${esc(c.tagline || c.description)}</p>${FULL[c.id] ? '<span class="tag orig">Complete course</span>' + statusBadge(c) : ''}${meter(p)}
  <div class="meta"><span>${nLessons(c)} lessons · ${nQuestions(c)} questions</span><span>${p}%</span></div>
  <a class="btn ${st ? '' : 'quiet'}" href="#course-${c.slug}" aria-label="${isDone(c) ? 'Review course' : st ? 'Continue' : 'View course'}: ${esc(c.title)}">${isDone(c) ? 'Review course' : st ? 'Continue' : 'View course'}</a></article>`;
}
function goalForm(){ return `<form class="row" data-form="goal" style="margin-top:10px"><label class="sr" for="gText">New learning goal</label><input id="gText" name="text" maxlength="140" placeholder="Add a learning goal, such as: finish ESOL lessons by March" style="flex:3 1 220px" required><label class="sr" for="gDue">Target date</label><input id="gDue" name="due" type="date" style="flex:1 1 150px"><button class="btn">Add goal</button></form>`; }
function goalList(limit){
  const g = limit ? S.goals.slice(0, limit) : S.goals;
  if (!g.length) return `<p class="muted">No goals yet. A goal with a date is easier to keep.</p>`;
  return `<ul class="list">${g.map(x => `<li class="goal"><input type="checkbox" aria-label="Mark goal done: ${esc(x.text)}" data-act="goal" data-id="${esc(x.id)}" ${x.done ? 'checked' : ''}>
  <span class="t ${x.done ? 'done' : ''}">${esc(x.text)}${x.due ? `<small class="muted tiny"> · by ${esc(fmtDate(x.due + 'T12:00'))}</small>` : ''}</span>
  <button class="link" data-act="delgoal" data-id="${esc(x.id)}" aria-label="Remove goal ${esc(x.text)}">Remove</button></li>`).join('')}</ul>`;
}

/* ===================== Views ===================== */
const V = {};
V.home = () => {
  const r = recommend(), started = courses.filter(c => prog(c.id).started && !isDone(c)), hi = S.name ? `Welcome back, ${esc(S.name)}.` : 'Welcome to your learning headquarters.';
  const nextBtn = r ? (r.practice ? `<a class="btn" href="#practice-${r.c.slug}">Start practice</a>` : `<a class="btn" href="#lesson-${r.c.slug}-${r.i}">${prog(r.c.id).started ? 'Continue' : 'Start'}</a>`) : '';
  const goalsDone = S.goals.filter(g => g.done).length;
  const daysSince = S.lastBackup ? (Date.now() - new Date(S.lastBackup)) / 864e5 : Infinity;
  const remind = S.activity.length >= 5 && daysSince > 14, isNew = !S.completedLessons.length && !S.questionAttempts;
  const divs = `<section class="sec"><div class="sech"><div><h2>Two learning divisions</h2><p>One headquarters, two ways to grow.</p></div></div><div class="divs">
    ${['academic','original'].map(d => `<div class="div ${d === 'academic' ? 'acad' : 'orig'}"><h3>${DIV[d].name}</h3><p>${DIV[d].blurb}</p><a class="btn quiet" href="#${d}">Browse ${courses.filter(c => c.division === d).length} courses</a></div>`).join('')}
  </div></section>`;
  return `${remind ? `<p class="note row" style="justify-content:space-between;margin-bottom:16px"><span><b>Protect your progress.</b> ${S.lastBackup ? 'Your last backup was ' + Math.floor(daysSince) + ' days ago.' : 'You have not made a backup yet.'} Progress is saved only in this browser.</span><a class="btn sm" href="#preferences">Back up now</a></p>` : ''}<section class="hero"><div>
    <h1 tabindex="-1">${hi}</h1>
    <p class="muted">Discover what to learn, follow a clear path, practice with explanations and keep a record of what you build.</p>
    ${S.name ? '' : `<form class="namef" data-form="name"><label class="sr" for="nm">Your first name</label><input id="nm" name="name" maxlength="40" placeholder="What should we call you?" autocomplete="given-name"><button class="btn quiet">Save</button></form>`}
    ${r ? `<div class="next"><b>${esc(r.why)}</b>${esc(r.label)}<div class="row">${nextBtn}<a class="btn ghost" href="#pathway">See my pathway</a></div></div>` : courses.some(c => !isDone(c)) ? `<div class="next"><b>Your next step: choose your goal</b>Tell us what you want to accomplish below, and we'll point you to your first lesson.</div>` : `<div class="next"><b>You've finished every course here.</b>Review your portfolio or retake practice sets to stay sharp.</div>`}
  </div>${HQ}</section>
  ${aimBox()}${isNew ? divs : ''}
  <div class="stats">${isNew ? '' : `
    <div class="stat"><span>Lessons completed</span><b>${S.completedLessons.length}</b><small>of ${courses.reduce((n, c) => n + nLessons(c), 0)} in ${courses.length} courses</small></div>
    <div class="stat"><span>Estimated study time</span><b>${fmtMin(totalMin())}</b><small>${streak() ? `${streak()}-day streak` : 'Start a streak today'}</small></div>
    <div class="stat"><span>Practice questions</span><b>${S.questionAttempts}</b><small>${S.questionAttempts ? accuracy() + '% correct' : 'None answered yet'}</small></div>
    <div class="stat"><span>Learning goals</span><b>${goalsDone}/${S.goals.length}</b><small>completed</small></div>`}
  </div>
  ${!S.activity.length ? `<section class="band"><h2>Get started in three steps</h2><ol class="steps">
    <li class="${S.name ? 'done' : 'cur'}"><span class="dot">${S.name ? '✓' : 1}</span><span><b>Tell us your name</b><br><span class="tiny muted">Use the box at the top of this page.</span></span><span></span></li>
    <li class="${S.interests.length ? 'done' : S.name ? 'cur' : ''}"><span class="dot">${S.interests.length ? '✓' : 2}</span><span><b>Choose what you want to do</b><br><span class="tiny muted">We'll match courses and a pathway.</span></span><a class="btn sm ${S.interests.length ? 'quiet' : ''}" href="#explore">Choose interests</a></li>
    <li class="${S.path ? 'done' : ''}"><span class="dot">${S.path ? '✓' : 3}</span><span><b>Pick a pathway or a first course</b><br><span class="tiny muted">You can change it any time.</span></span><a class="btn sm quiet" href="#pathway">See pathways</a></li></ol></section>` : ''}
  ${started.length ? `<section class="sec"><div class="sech"><div><h2>Continue learning</h2><p>Pick up where you left off.</p></div><a class="link" href="#learning">My learning</a></div><div class="grid">${started.slice(0, 3).map(card).join('')}</div></section>` : ''}
  <section class="sec"><div class="sech"><div><h2>Recommended for you</h2><p>${S.path || S.interests.length ? 'Based on your pathway and interests.' : 'Tell us your interests on the Explore page for better picks.'}</p></div><a class="link" href="#explore">Full catalog</a></div><div class="grid">${recList(3).map(card).join('') || '<p class="muted">You have started every course.</p>'}</div></section>
  ${isNew ? '' : divs}
  <section class="sec two"><div class="band"><div class="sech"><h2>My goals</h2><a class="link" href="#pathway">All goals</a></div>${goalList(4)}${goalForm()}</div>
  <div class="band"><div class="sech"><h2>My portfolio</h2><a class="link" href="#portfolio">Open</a></div>
    <p>${courses.filter(isDone).length} course records · ${S.projects.length} project${S.projects.length === 1 ? '' : 's'} · ${S.practiceHistory.length} practice set${S.practiceHistory.length === 1 ? '' : 's'}</p>
    <h3 style="margin-top:14px">Recent activity</h3>${S.activity.length ? `<ul class="list small">${S.activity.slice(0, 4).map(a => `<li>${esc(a.message)}<br><span class="muted tiny">${esc(fmtDate(a.date))}</span></li>`).join('')}</ul>` : '<p class="muted">Your activity will appear here.</p>'}
  </div></section>`;
};

const UI = {q:'', div:'all', cat:'all', level:'all', sort:'default'};
function filtered(){
  const q = UI.q.trim().toLowerCase();
  let list = courses.filter(c => (UI.div === 'all' || c.division === UI.div) && (UI.cat === 'all' || c.category === UI.cat) && (UI.level === 'all' || c.level === UI.level)
    && (!q || [c.title, c.description, c.category, c.level, c.tagline, ...c.lessons.map(l => l.title + ' ' + l.objective + ' ' + l.content), ...c.projects.map(p => p.title)].join(' ').toLowerCase().includes(q)));
  if (UI.sort === 'interest') list.sort((a, b) => b.tags.filter(t => S.interests.includes(t)).length - a.tags.filter(t => S.interests.includes(t)).length);
  if (UI.sort === 'progress') list.sort((a, b) => cpct(b) - cpct(a));
  if (UI.sort === 'az') list.sort((a, b) => a.title.localeCompare(b.title));
  return list;
}
function catalogList(){ const l = filtered(); return `<p class="muted small" aria-live="polite">${l.length} of ${courses.length} courses</p>${l.length ? `<div class="grid">${l.map(card).join('')}</div>` : '<div class="empty">No courses match. Try a shorter search or clear a filter.</div>'}`; }
const opt = (v, cur, t) => `<option value="${esc(v)}" ${v === cur ? 'selected' : ''}>${esc(t)}</option>`;
V.explore = () => {
  const cats = [...new Set(courses.map(c => c.category))], levels = [...new Set(courses.map(c => c.level))];
  return `<h1 tabindex="-1">Explore learning</h1><p class="muted">Not sure where to start? Choose what you want to do, and we'll point you to courses and a pathway.</p>
  <div class="band"><h2>What do you want to do?</h2><div class="chips" role="group" aria-label="Your interests">
    ${INTERESTS.map(([k, t]) => `<button class="chip" data-act="interest" data-k="${k}" aria-pressed="${S.interests.includes(k)}">${esc(t)}</button>`).join('')}</div>
    ${S.interests.length ? (() => { const p = PATHS.map(p => ({p, s:p.tags.filter(t => S.interests.includes(t)).length})).sort((a, b) => b.s - a.s)[0]; return p.s ? `<p style="margin-top:14px">Suggested pathway: <b>${esc(p.p.name)}</b>. ${esc(p.p.who)}. <a href="#pathway">See the pathway</a></p>` : ''; })() : ''}
  </div>
  <div class="filters"><div class="q"><label class="sr" for="fq">Search courses</label><input id="fq" type="search" data-ui="q" value="${esc(UI.q)}" placeholder="Search courses, subjects or skills"></div>
    <div><label class="sr" for="fd">Division</label><select id="fd" data-ui="div">${opt('all', UI.div, 'All divisions')}${opt('academic', UI.div, 'Academic & exam prep')}${opt('original', UI.div, 'McLearn originals')}</select></div>
    <div><label class="sr" for="fc">Category</label><select id="fc" data-ui="cat">${opt('all', UI.cat, 'All categories')}${cats.map(c => opt(c, UI.cat, c)).join('')}</select></div>
    <div><label class="sr" for="fs">Sort</label><select id="fs" data-ui="sort">${opt('default', UI.sort, 'Default order')}${opt('interest', UI.sort, 'Best match for me')}${opt('progress', UI.sort, 'My progress')}${opt('az', UI.sort, 'A to Z')}</select></div></div>
  <div id="clist">${catalogList()}</div>`;
};
function divisionView(d){ const l = courses.filter(c => c.division === d);
  return `<h1 tabindex="-1">${DIV[d].name}</h1><p class="muted reading">${DIV[d].blurb}</p>
  ${d === 'academic' ? `<p class="note">Exam programs here are independent study materials. They are not affiliated with or endorsed by ETS, Pearson, ACT or College Board, and practice results are not official scores. Always confirm current test requirements with the official organization.</p>` : ''}
  <div class="grid" style="margin-top:18px">${l.map(card).join('')}</div>`; }
V.academic = () => divisionView('academic');
V.original = () => divisionView('original');

V.course = c => {
  const p = prog(c.id), n = nextLesson(c), miss = missedIn(c).length, best = bestScore(c.id);
  const acad = c.division === 'academic';
  return `<p><a href="#${c.division}" class="small">${esc(DIV[c.division].name)}</a></p>
  <div class="band chead"><div>${divTag(c)}<span class="tag">${esc(c.category)}</span>${acad ? '<span class="tag warn">Study prep · not an official exam product</span>' : ''}
    <h1 tabindex="-1">${esc(c.title)}</h1><p>${esc(c.description)}</p>
    <h3>You will be able to</h3><ul>${c.objectives.map(o => `<li>${esc(o)}</li>`).join('')}</ul>
    <div class="row" style="margin-top:14px">${n === null ? `<a class="btn" href="#practice-${c.slug}">Practice this course</a>` : `<a class="btn" href="#lesson-${c.slug}-${n}">${p.started ? 'Continue with lesson ' + (n + 1) : 'Start lesson 1'}</a>`}
    <button class="btn quiet" data-act="startSet" data-k="${c.slug}">Practice all ${c.questions.length}</button><button class="btn quiet" data-act="startSet" data-k="${c.slug}" data-n="5">Quick 5</button>${miss ? `<button class="btn ghost" data-act="practiceMissed" data-c="${c.slug}">Retry ${miss} missed</button>` : ''}</div></div>
    <dl class="facts"><div><dt>Progress</dt><dd>${cpct(c)}%${meter(cpct(c))}</dd></div>
      <div><dt>Lessons</dt><dd>${p.completed.length} of ${nLessons(c)}</dd></div>
      <div><dt>Reading time</dt><dd>about ${c.readMin} min</dd></div>
      <div><dt>Practice questions</dt><dd>${c.questions.length}</dd></div>
      <div><dt>Best practice score</dt><dd>${best === null ? 'Not yet' : best + '%'}</dd></div>
      <div><dt>Level</dt><dd>${esc(c.level)}</dd></div>
      <div><dt>Last checked</dt><dd>${esc(fmtDate(c.reviewed + 'T12:00'))}</dd></div></dl></div>
  <div class="capgrid">
    <button class="cap" data-act="jump" data-id="lessons"><b>Teach me</b><span>${nLessons(c)} guided lessons</span></button>
    <button class="cap" data-act="jump" data-id="examples"><b>Show me</b><span>${c.full ? 'A worked example in every lesson' : c.examples.length ? c.examples.length + ' worked examples' : 'Coming in the next content update'}</span></button>
    <a class="cap" href="#practice-${c.slug}"><b>Let me practice</b><span>${c.questions.length} questions with explanations</span></a>
    <button class="cap" data-act="jump" data-id="projects"><b>Apply it</b><span>${c.projects.length} applied task${c.projects.length === 1 ? '' : 's'}</span></button></div>
  <section class="sec band" id="lessons"><h2>${c.units ? 'Course outline' : 'Lessons'}</h2>${c.units ? (() => { let n = -1; return c.units.map((u, ui) => { const idx = u.lessons.map(() => ++n), ud = idx.filter(i => done(c, i)).length;
    const nx = nextLesson(c); return `<details ${nx !== null && idx.includes(nx) ? 'open' : ''}><summary>Unit ${ui + 1}: ${esc(u.title)} <span class="muted small">· ${ud}/${idx.length} lessons</span>${typeof masteryChip === 'function' ? masteryChip(c, ui) : ''}</summary>
    <p class="muted small" style="margin:10px 0">${esc(u.summary || '')}</p><ol class="lessons">${u.lessons.map((l, k) => { const i = idx[k]; return `<li class="${done(c, i) ? 'done' : ''}"><span class="n" aria-hidden="true">${done(c, i) ? '✓' : i + 1}</span>
      <div><a href="#lesson-${c.slug}-${i}">${esc(l.title)}</a><small>${esc(l.objective)}</small></div><span class="tiny muted">${l.min} min</span></li>`; }).join('')}</ol>${typeof unitMasteryHTML === 'function' ? unitMasteryHTML(c, ui) : ''}${typeof aidsHTML === 'function' ? aidsHTML(c, u, ui, false) : ''}</details>`; }).join(''); })()
    : `<ol class="lessons">${c.lessons.map((l, i) => `<li class="${done(c, i) ? 'done' : ''}"><span class="n" aria-hidden="true">${done(c, i) ? '✓' : i + 1}</span>
    <div><a href="#lesson-${c.slug}-${i}">${esc(l.title)}</a><small>${esc(l.objective)}</small></div><span class="tiny muted">${done(c, i) ? 'Completed' : 'Not started'}</span></li>`).join('')}</ol>`}</section>
  ${EXAMS[c.id] ? readinessView(c) + writtenView(c) + planView(c) : c.finalTest ? `<section class="sec band"><h2>Final practice test</h2><p>${esc(c.finalTest.note)}</p><button class="btn" data-act="startSet" data-k="${c.slug}" data-n="${c.finalTest.count}">Start the ${c.finalTest.count}-question practice test</button></section>` : ''}
  ${c.full ? `<section class="sec" id="examples"><h2>Show me</h2><div class="empty">Every lesson in this course contains a worked example, shown after the explanation. Open any lesson above.</div></section>`
    : c.examples.length ? `<section class="sec" id="examples"><h2>Show me: worked examples</h2>${c.examples.map(e => `<details><summary>${esc(e.title)}</summary><p style="margin-top:10px">${esc(e.text)}</p></details>`).join('')}</section>`
    : `<section class="sec" id="examples"><h2>Show me</h2><div class="empty">Worked examples for this course are planned for the Phase 2 content update.</div></section>`}
  <section class="sec" id="projects"><h2>Apply it: projects</h2><p class="muted">Your work saves on this device and appears in your portfolio.</p>
    ${c.full ? (() => { const mine = S.projects.filter(p => p.course === c.id);
      return `<div class="empty">Each of the ${nLessons(c)} lessons ends with an applied task. Open a lesson and write your work there.</div>
      ${mine.length ? `<h3 style="margin-top:16px">My saved work (${mine.length})</h3><ul class="list">${mine.map(p => `<li><b>${esc(p.title)}</b> <span class="muted tiny">· ${esc(fmtDate(p.date))}</span><br><a class="small" href="#portfolio">Open in my portfolio</a></li>`).join('')}</ul>` : ''}`; })()
    : c.projects.map((pr, i) => { const ex = S.projects.find(x => x.course === c.id && x.title === pr.title); return `<details ${ex ? '' : ''}><summary>${esc(pr.title)}${ex ? ' · saved' : ''}</summary>
    <p style="margin-top:10px">${esc(pr.prompt)}</p><label for="pj${i}">My work</label><textarea id="pj${i}" maxlength="5000">${esc(ex ? ex.text : '')}</textarea>
    <div class="row" style="margin-top:8px"><button class="btn sm" data-act="saveProject" data-c="${c.id}" data-i="${i}">Save to portfolio</button></div></details>`; }).join('')}</section>
  ${c.syllabus ? syllabusView(c) : ''}
  <section class="sec band"><h2>About this course</h2>
    <h3>What completion means</h3><p>${acad ? `Completing this program means you recorded every lesson as finished on this device. It is a personal study record. It is not an official score, license, certification, endorsement or academic credit, and McLearn Media is not affiliated with ${esc(c.publisher || 'the test publisher')}.` : 'Completing this course means you recorded every lesson as finished and can show your applied projects in your portfolio. It is a personal learning record from McLearn Media, not a certification, license or academic credit.'}</p>
    ${c.crosswalk ? crosswalkView(c) : c.blueprint ? `<h3>How this course maps to the test</h3><p class="muted small">${esc(c.outline || '')}</p><table class="stack"><thead><tr><th>Official content category</th><th class="num">Share of the test</th><th>Units here</th></tr></thead><tbody>
    ${c.blueprint.map(b => `<tr><td>${esc(b.category)}</td><td class="num" data-l="Share of the test">${esc(b.share)}</td><td data-l="Units here">${esc(b.units)}</td></tr>`).join('')}</tbody></table>` : ''}
    <h3>Content status</h3><p>${esc(c.reviewStatus)}</p><p class="small"><b>Last checked against official sources:</b> ${esc(fmtDate(c.reviewed + 'T12:00'))}.</p>
    <h3>Sources and official information</h3>${c.refs.length ? `<ul>${c.refs.map(([t, u]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}</ul>` : '<p class="muted">Sources will be added during content review.</p>'}
  </section>`;
};

/* Syllabus for original courses: outcomes, a week-by-week schedule built from the units, how work is weighted,
   the capstone project and its rubric (data in src<tag>/syllabus.py). */
function syllabusView(c){
  const Y = c.syllabus; let n = -1;
  const weeks = c.units.map((u, k) => { const idx = u.lessons.map(() => ++n), min = idx.reduce((a, i) => a + (c.lessons[i].min || 0), 0);
    return `<tr><td>Week ${k + 1}</td><td data-l="Unit"><b>${esc(u.title)}</b><br><span class="tiny">${idx.map(i => `<a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a>`).join('; ')}</span></td><td class="num" data-l="Study time">about ${fmtMin(min)}</td></tr>`; });
  weeks.push(`<tr><td>Week ${c.units.length + 1}</td><td data-l="Unit"><b>Capstone and final test</b><br><span class="tiny">Finish the capstone project, score it with the rubric, then take the ${c.finalTest ? c.finalTest.count : 30}-question final practice test.</span></td><td class="num" data-l="Study time">3 to 5 hours</td></tr>`);
  return `<section class="sec band" id="syllabus"><h2>Syllabus and grading rubric</h2>
    <h3>What you will be able to do</h3><ul class="list">${(c.objectives || []).map(o => `<li>${esc(o)}</li>`).join('')}</ul>
    <h3>Schedule</h3><p class="muted small">One unit a week at about 3 to 5 hours a week. Go faster or slower as you like; your progress saves on this device.</p>
    <table class="stack"><thead><tr><th>When</th><th>Unit and lessons</th><th class="num">Study time</th></tr></thead><tbody>${weeks.join('')}</tbody></table>
    <h3>How your work is weighted</h3><table class="stack"><thead><tr><th>Part</th><th class="num">Weight</th><th>What it involves</th></tr></thead><tbody>${Y.assessment.map(([a, w, d]) => `<tr><td>${esc(a)}</td><td class="num" data-l="Weight">${esc(w)}</td><td data-l="What it involves">${esc(d)}</td></tr>`).join('')}</tbody></table>
    <h3>Capstone project</h3><p>${esc(Y.capstone)}</p>
    <h3>Capstone rubric</h3><div class="tablewrap"><table class="stack"><thead><tr><th>Criterion</th>${Y.levels.map(l => `<th>${esc(l)}</th>`).join('')}</tr></thead><tbody>${Y.rubric.map(([k, ds]) => `<tr><td><b>${esc(k)}</b></td>${ds.map((d, j) => `<td data-l="${esc(Y.levels[j])}">${esc(d)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
    <p class="tiny muted">${esc(Y.note)} Score each criterion from 1 to 4; ${Y.rubric.length * 3} of ${Y.rubric.length * 4} points or more meets the course standard.</p></section>`;
}

/* Official outline crosswalk: each official category with its share of the real test, the practice questions here
   that are tagged to it, and each official topic with links to the lessons that teach it (built by merge.py). */
function crosswalkView(c){
  const X = c.crosswalk, n = c.questions.length, rows = X.rows.filter(r => !r.group), groups = [...new Set(X.rows.filter(r => r.group).map(r => r.group))];
  const lk = t => t.lessons.map(i => c.lessons[i] ? `<a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a>` : '').filter(Boolean).join('; ');
  return `<h3 id="crosswalk">Official outline crosswalk</h3><p class="small"><b>Checked against:</b> ${esc(X.source)}.</p><p class="muted small">${esc(X.note)} McLearn Media is not affiliated with the test maker.</p>
    <div class="tablewrap"><table class="stack"><thead><tr><th>Official category</th><th class="num">Share of the real test</th><th class="num">Practice questions here</th><th>Official topics and the lessons that teach them</th></tr></thead><tbody>
    ${rows.map(r => `<tr><td><b>${esc(r.cat)}</b>${r.status ? `<br><span class="tiny muted">${esc(r.status)}</span>` : ''}</td><td class="num" data-l="Share of the real test">${esc(r.weight)}</td><td class="num" data-l="Practice questions here">${r.bank.length ? `${r.bankCount} (${pct(r.bankCount, n)}%)` : 'Written practice'}</td>
      <td data-l="Topics and lessons"><ul class="list tight">${r.topics.map(t => `<li>${esc(t.t)}<br><span class="tiny">${lk(t) || '<span class="muted">No lesson yet</span>'}${t.q ? ` <span class="muted">· ${t.q} related questions</span>` : ''}</span></li>`).join('')}</ul></td></tr>`).join('')}</tbody></table></div>
    ${groups.map(g => `<h4>Also aligned to: ${esc(g)}</h4><table class="stack"><thead><tr><th>Standard</th><th>Lessons that address it</th></tr></thead><tbody>${X.rows.filter(r => r.group === g).map(r => `<tr><td>${esc(r.cat)}</td><td data-l="Lessons">${r.topics.map(lk).join('; ')}</td></tr>`).join('')}</tbody></table>`).join('')}
    <p class="tiny muted">"Related questions" counts practice items whose text mentions the topic's key terms, so one question can count toward more than one topic.</p>`;
}

V.lesson = (c, i) => {
  const l = c.lessons[i], d = done(c, i), key = c.id + ':' + i;
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a>${l.unit ? ' · ' + esc(l.unit) : ''} · Lesson ${i + 1} of ${c.lessons.length} · about ${l.min} min</p>
  ${meter(pct(i, c.lessons.length))}
  <article class="band reading"><h1 tabindex="-1">${esc(l.title)}</h1>
    ${l.legal ? `<div class="legal-note" role="note"><b>Legal accuracy notice:</b> ${esc(l.legal)}</div>` : ''}
    ${typeof masteryBanner === 'function' ? masteryBanner(c, i) : ''}
    ${typeof goalsHTML === 'function' ? goalsHTML(c, l) : `<div class="objective"><b>${l.lang === 'es' ? 'Objetivo de aprendizaje:' : 'Learning objective:'}</b> ${esc(l.objective)}</div>`}
    <h2 class="sr">Teach me</h2>${paras(l.content)}
    ${l.example ? `<section class="ok" style="margin:22px 0"><h2 style="margin-top:0">Show me</h2>${paras(l.example)}</section>` : ''}
    ${l.deeper ? `<section style="margin:22px 0"><h2>Go deeper</h2>${paras(l.deeper)}</section>` : ''}
    ${l.terms && l.terms.length ? `<section style="margin:22px 0"><h2>Key terms</h2><ul class="list">${l.terms.map(t => `<li><b>${esc(t.t)}</b> — ${esc(t.d)}</li>`).join('')}</ul></section>` : ''}
    ${l.practice && l.practice.length ? `<section style="margin:22px 0"><h2>Practice exercises</h2><p class="muted small">Work each one on paper or in your notes below, then open the model answer to check your thinking.</p>
      ${l.practice.map((p, k) => `<div class="band" style="box-shadow:none;margin-bottom:10px"><p style="font-weight:600">${l.lang === 'es' ? 'Ejercicio' : 'Exercise'} ${k + 1}</p>${paras(p.task)}<details><summary>Show the model answer</summary><div style="margin-top:8px">${paras(p.answer)}</div></details></div>`).join('')}</section>` : ''}
    ${l.quiz && l.quiz.length ? `<section style="margin:22px 0" id="qc"><h2>Quick check</h2><p class="muted small">Answer to see the explanation. These count toward your practice total.</p>
      ${l.quiz.map((q, k) => { const picked = LQ[key + ':' + k]; return `<div class="band" style="box-shadow:none;margin-bottom:10px"><p style="font-weight:600">${k + 1}. ${esc(q.q)}</p><div class="opts">
      ${q.choices.map((ch, n) => { const cls = picked === undefined ? '' : (n === q.answer ? 'right' : n === picked ? 'wrong' : ''); return `<button class="opt ${cls}" data-act="lessonAnswer" data-key="${esc(key + ':' + k)}" data-n="${n}" data-c="${c.id}" data-i="${i}" data-k="${k}" ${picked === undefined ? '' : 'disabled'}><span class="k">${'ABCDE'[n]}</span><span>${esc(ch)}</span></button>`; }).join('')}</div>
      ${picked === undefined ? '' : `<div class="fb ${picked === q.answer ? 'good' : 'bad'}" role="status" tabindex="-1"><b>${picked === q.answer ? 'Correct.' : 'Not quite.'}</b> ${picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 0">${esc(q.explanation)}</p>${solveHTML(q)}</div>`}</div>`; }).join('')}</section>` : ''}
    ${l.apply ? `<section style="margin:22px 0"><h2>Apply it</h2><p>${esc(l.apply)}</p><label class="sr" for="ap">My work for this task</label><textarea id="ap" data-note="apply:${esc(key)}" maxlength="5000" placeholder="Write your work here. It saves on this device.">${esc(S.lessonNotes['apply:' + key] || '')}</textarea>
      <div class="row" style="margin-top:8px"><button class="btn sm quiet" data-act="saveApply" data-c="${c.id}" data-i="${i}">Save to my portfolio</button></div></section>` : ''}
    ${typeof lessonAidsHTML === 'function' ? lessonAidsHTML(c, i) : ''}
    ${typeof lessonClearHTML === 'function' ? lessonClearHTML(c, i) : ''}
    ${l.sources && l.sources.length ? `<section style="margin:22px 0"><h2>Sources and further reading</h2><ul class="list small">${l.sources.map(s => `<li><a href="${esc(s[1])}" target="_blank" rel="noopener">${esc(s[0])}</a></li>`).join('')}</ul></section>` : ''}
    <div class="row" style="margin-top:18px"><button class="btn ${d ? 'quiet' : ''}" data-act="toggleLesson" data-c="${c.id}" data-i="${i}" aria-pressed="${d}">${d ? '✓ Completed (undo)' : 'Mark lesson complete'}</button>
    ${l.quiz && l.quiz.length ? '' : `<button class="btn ghost" data-act="startSet" data-k="${c.slug}" data-n="3">Quick check: 3 questions</button>`}</div>
    <p class="tiny muted" style="margin-top:8px">You record your own progress. This does not verify attendance or mastery.${l.quiz && l.quiz.length ? '' : ' The quick check draws from this course\'s question bank.'}</p></article>
  <section class="band reading"><h2>My notes</h2><label class="sr" for="ln">Notes for this lesson</label><textarea id="ln" data-note="${esc(key)}" maxlength="5000" placeholder="Write what you want to remember. Notes save automatically on this device.">${esc(S.lessonNotes[key] || '')}</textarea></section>
  <nav class="lessonnav" aria-label="Lesson navigation">${i > 0 ? `<a class="btn quiet" href="#lesson-${c.slug}-${i - 1}">Previous lesson</a>` : `<a class="btn quiet" href="#course-${c.slug}">Course overview</a>`}
  ${i + 1 < c.lessons.length ? `<a class="btn" href="#lesson-${c.slug}-${i + 1}">Next lesson</a>` : `<a class="btn" href="#practice-${c.slug}">Practice this course</a>`}</nav>`;
};

/* Practice */
let P = null;
const LQ = {};
function newSession(key, items, n){
  let list = items;
  if (!list) {
    if (key === 'mixed') { const all = c => c.questions.map((q, i) => ({c:c.id, qi:i})), mine = shuffle(courses.filter(c => prog(c.id).started).flatMap(all)), rest = shuffle(courses.filter(c => !prog(c.id).started).flatMap(all)); list = [...mine, ...rest].slice(0, n || 10); }
    else { const c = bySlug(key); list = shuffle(c.questions.map((q, i) => ({c:c.id, qi:i}))); }
  }
  if (n) list = list.slice(0, n);
  return {key, list:list.map(x => ({...x, order:choiceOrder(byId(x.c).questions[x.qi])})), i:0, score:0, picked:null, missed:[], done:false};
}
V.practiceHome = () => `<h1 tabindex="-1">Practice lab</h1><p class="muted reading">Answer questions, get an explanation for every answer, and retry the ones you miss. Answer order is shuffled each time. Results are informal practice, not official exam scores.</p>
  <div class="band row" style="justify-content:space-between"><div><h2 style="margin:0">Mixed review</h2><p class="muted" style="margin:4px 0 0">Questions mixed from the courses you've started (or all courses if you haven't started one).</p></div><div class="row"><button class="btn" data-act="startSet" data-k="mixed" data-n="10">10 questions</button><button class="btn quiet" data-act="startSet" data-k="mixed" data-n="20">20 questions</button></div></div>
  <table class="stack"><thead><tr><th>Course</th><th class="num">Questions</th><th class="num">Best</th><th class="num">To retry</th><th></th></tr></thead><tbody>
  ${courses.map(c => { const b = bestScore(c.id), m = missedIn(c).length; return `<tr><td>${esc(c.title)}</td><td class="num" data-l="Questions">${nQuestions(c)}</td><td class="num" data-l="Best">${b === null ? '–' : b + '%'}</td><td class="num" data-l="To retry">${m || '–'}</td>
  <td class="num" data-l=""><a class="btn sm" href="#practice-${c.slug}">Practice</a>${m ? ` <button class="btn sm ghost" data-act="practiceMissed" data-c="${c.slug}">Retry missed</button>` : ''}</td></tr>`; }).join('')}</tbody></table>`;
V.practice = key => {
  if (P && P.exam && P.key === key) return P.done ? V.examResult() : V.exam();
  if (S.examLive && S.examLive.key === key) { P = S.examLive; return V.exam(); }
  if (!P || P.key !== key || P.exam) P = newSession(key);
  const title = key === 'mixed' ? 'Mixed review' : bySlug(key).title, back = key === 'mixed' ? '#practice' : '#course-' + key;
  if (P.done) {
    const p = pct(P.score, P.list.length);
    return `<p class="small"><a href="${back}">${key === 'mixed' ? 'Practice lab' : esc(title)}</a></p><div class="band qbox"><h1 tabindex="-1">Practice set complete</h1><p class="muted">${esc(title)}</p>
    <div class="score">${P.score}/${P.list.length}</div><p>${p}% correct. ${p >= 80 ? 'Strong work. Try a new course or a mixed review next.' : p >= 50 ? 'Good progress. Review the missed questions below, then retry them.' : 'Revisit the lessons, then retry the questions you missed.'}</p>
    <p class="tiny muted">Informal practice result. Not an official exam score or a measure of professional qualification.</p>
    <div class="row">${P.missed.length ? `<button class="btn" data-act="retrySet">Retry ${P.missed.length} missed</button>` : ''}<button class="btn quiet" data-act="restartSet">Start a new set</button><a class="btn ghost" href="${back}">Done</a></div></div>
    ${P.missed.length ? `<section class="sec qbox"><h2>Review what you missed</h2>${P.missed.map(m => { const q = byId(m.c).questions[m.qi]; return `<details><summary>${esc(q.q)}</summary><p style="margin-top:10px"><b>Answer:</b> ${esc(q.choices[q.answer])}</p><p>${esc(q.explanation)}</p>${solveHTML(q)}</details>`; }).join('')}</section>` : ''}`;
  }
  const it = P.list[P.i], c = byId(it.c), q = c.questions[it.qi], ans = P.picked !== null;
  return `<p class="small"><a href="${back}">${key === 'mixed' ? 'Practice lab' : esc(title)}</a></p><div class="band qbox">
    <div class="row" style="justify-content:space-between"><span class="muted small">Question ${P.i + 1} of ${P.list.length}${key === 'mixed' ? ' · ' + esc(c.title) : ''}</span><span class="muted small">${P.score} correct so far</span></div>
    ${meter(pct(P.i, P.list.length))}
    <p class="tiny muted kbd" style="margin:8px 0 0">Tip: on a keyboard, press A, B, C or D to answer.</p>
    ${psg(c, q)}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1>
    ${q.spr ? sprBox('practice', ans ? P.typed : '', ans) : `<div class="opts" role="group" aria-label="Answer choices">${it.order.map((k, n) => { const cls = ans ? (k === q.answer ? 'right' : k === P.picked ? 'wrong' : '') : ''; return `<button class="opt ${cls}" data-act="answer" data-k="${k}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`; }).join('')}</div>`}
    ${!ans && typeof hintHTML === 'function' ? hintHTML(q, it) : ''}
    ${ans ? `<div class="fb ${P.picked === q.answer ? 'good' : 'bad'}" role="status"><b>${P.picked === q.answer ? 'Correct.' : 'Not quite.'}</b>${it.hint ? ` <span class="muted small">(${it.hint === 1 ? 'with 1 hint' : 'with ' + it.hint + ' hints'})</span>` : ''} ${P.picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 12px">${esc(q.explanation)}</p>${solveHTML(q)}
    <button class="btn" data-act="nextQ" id="nextq">${P.i + 1 === P.list.length ? 'See results' : 'Next question'}</button></div>` : ''}</div>`;
};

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
function buildExam(c, half){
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
  for (const s of E.sections) {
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
  if (W && (c.written || []).length) {
    const slots = half ? W.slots.slice(0, Math.ceil(W.slots.length / 2)) : W.slots;
    for (const [, kind] of slots) { const pool = shuffle(c.written.map((t, i) => i).filter(i => c.written[i].kind === kind && !wr.includes(i))); if (!pool.length) return null; wr.push(pool[0]); }
    secs.push({name:W.name, from:list.length, to:list.length, minutes:Math.max(1, Math.round(W.minutes * (half ? slots.length / W.slots.length : 1))), wr:true});
  }
  return {list:list.map(x => ({...x, order:choiceOrder(c.questions[x.qi])})), secs, wr};
}
/* SAT Reading and Writing: questions appear grouped by content domain in College Board's order (s.order). */
const rcOrder = (got, order, c) => got.map((x, n) => [x, n]).sort((a, b) => (order.indexOf(c.questions[a[0].qi].rc) - order.indexOf(c.questions[b[0].qi].rc)) || a[1] - b[1]).map(a => a[0]);
const examAvailable = c => !!(EXAMS[c.id] && (c.full || !FULL[c.id]) && buildExam(c, false));

function startExam(c, half){
  const b = buildExam(c, half); if (!b) return null;
  const xt = typeof extTime === 'function' ? extTime() : 1; if (xt !== 1) b.secs.forEach(s => s.minutes = Math.round(s.minutes * xt));
  P = {key:c.slug, exam:{half, secs:b.secs, sec:0, secStart:Date.now(), started:Date.now(), used:0, timeUp:false}, list:b.list, answers:b.list.map(() => null), flags:[], i:0, done:false, wr:b.wr, wrText:b.wr.map(() => '')};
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
  const x = P.exam; x.used += Math.min(x.secs[x.sec].minutes * 60, Math.round((Date.now() - x.secStart) / 1000)); if (auto) x.timeUp = true;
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
  if ((P.wr || []).length) { rec.wr = P.wr.map((t, k) => ({t, title:c.written[t].title, words:wordCount(P.wrText[k]), score:null, points:c.written[t].points}));
    /* Keep each timed response in the portfolio so the learner can revise it later. */
    P.wr.forEach((t, k) => { const text = (P.wrText[k] || '').trim(); if (text) S.projects.unshift({id:uid(), course:c.id, title:'Timed written response: ' + c.written[t].title, text, date:rec.date}); }); }
  /* Level-scored tests (WorkKeys): tally right answers by test and by the item's level (q.d, 3 to 7). */
  const EX = EXAMS[c.id]; if (EX && EX.levels) { rec.levels = {}; P.list.forEach((it, n) => { const q = c.questions[it.qi]; if (!q.d) return; const k = it.cat || 'General', t = rec.levels[k] = rec.levels[k] || {}; t[q.d] = t[q.d] || [0, 0]; t[q.d][1]++; if (P.answers[n] === q.answer) t[q.d][0]++; }); }
  S.examHistory.unshift(rec); S.examHistory = S.examHistory.slice(0, 100);
  S.practiceHistory.unshift({course:c.id, date:rec.date, score, total:rec.total}); S.practiceHistory = S.practiceHistory.slice(0, 200);
  S.examLive = null; P.done = true; P.score = score; P.result = rec; startCourse(c);
  log(`${P.exam.half ? 'Half-length' : 'Full-length'} timed exam: ${c.title}, ${score}/${rec.total}`);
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
  const c = bySlug(P.key), E = EXAMS[c.id], x = P.exam, s = x.secs[x.sec], it = P.list[P.i], q = c.questions[it.qi], pick = P.answers[P.i];
  const inSec = [...Array(s.to - s.from)].map((_, k) => s.from + k), left = inSec.filter(n => P.answers[n] === null).length, last = x.sec + 1 === x.secs.length;
  return `<div class="band qbox exam"><div class="row" style="justify-content:space-between;align-items:center">
    <div><span class="tag warn">Timed ${x.half ? 'half-length' : 'full-length'} practice exam</span><div class="muted small" style="margin-top:6px">${esc(E.name)}${x.secs.length > 1 ? ' · Section ' + (x.sec + 1) + ' of ' + x.secs.length + ': ' + esc(s.name) : ''}</div></div>
    <div class="timer" aria-live="off"><span class="sr">Time left in this section</span><b id="timer">${clock(secLeft())}</b></div></div>
    <div class="row" style="justify-content:space-between;margin-top:10px"><span class="muted small">Question ${P.i - s.from + 1} of ${s.to - s.from}</span><span class="muted small">${left} unanswered in this section</span></div>
    ${meter(pct(P.i - s.from, s.to - s.from))}
    ${psg(c, q)}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1>
    ${q.spr ? sprBox('exam', (P.typed || {})[P.i], false) + (pick !== null ? '<p class="small" role="status">Answer saved. You can change it until you finish this section.</p>' : '') : `<div class="opts" role="radiogroup" aria-label="Answer choices">${it.order.map((k, n) => `<button class="opt ${pick === k ? 'sel' : ''}" role="radio" aria-checked="${pick === k}" data-act="examPick" data-k="${k}"><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`).join('')}</div>`}
    <div class="row" style="margin-top:14px"><button class="btn quiet" data-act="examMove" data-d="-1" ${P.i === s.from ? 'disabled' : ''}>Previous</button>
      <button class="btn quiet" data-act="examFlag" aria-pressed="${P.flags.includes(P.i)}">${P.flags.includes(P.i) ? '⚑ Flagged' : 'Flag for review'}</button>
      ${P.i + 1 < s.to ? `<button class="btn" data-act="examMove" data-d="1">Next</button>` : ''}
      <button class="btn ${P.i + 1 < s.to ? 'ghost' : ''}" data-act="examEnd">${last ? 'Submit exam' : 'Finish this section'}</button></div>
    <details style="margin-top:16px"><summary>Review screen: all questions in this section</summary><div class="qgrid">${inSec.map(n => `<button class="${P.answers[n] !== null ? 'done' : ''} ${P.flags.includes(n) ? 'flag' : ''} ${n === P.i ? 'cur' : ''}" data-act="examGo" data-i="${n}" aria-label="Question ${n - s.from + 1}${P.answers[n] !== null ? ', answered' : ''}${P.flags.includes(n) ? ', flagged' : ''}">${n - s.from + 1}</button>`).join('')}</div>
      <p class="tiny muted">Filled boxes are answered. ⚑ marks flagged questions.</p></details>
    <p class="tiny muted" style="margin-top:12px">Like the real test: no feedback until you submit, and the clock keeps running if you leave this page. Unanswered questions count as wrong, and there is no penalty for guessing. This is independent practice, not an official ${esc(c.publisher || '')} test or score.</p></div>`;
};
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
    ${P.missed.length ? `<section class="sec qbox"><h2>Review every miss</h2><p class="muted small">For each one, write down why you missed it: you didn't know the content, misread the question, picked a good answer that wasn't the first step, or missed a legal trigger.</p>${P.missed.map(m => { const q = c.questions[m.qi], a = P.answers[m.n]; return `<details><summary>${esc(q.q)}</summary><p style="margin-top:10px"><b>Your answer:</b> ${esc(sprShown(q, a, (P.typed || {})[m.n]))}</p><p><b>Correct answer:</b> ${esc(q.choices[q.answer])}</p><p>${esc(q.explanation)}</p>${solveHTML(q)}</details>`; }).join('')}</section>` : ''}`;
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
  const exams = S.examHistory.filter(h => h.course === c.id), full = exams.filter(h => !h.half);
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
    <p class="tiny muted">These details come from public summaries of the official test pages as of December 2026. Confirm them with ${esc(c.publisher || 'the test publisher')} before you register.</p>
    ${officialView(c, E)}
    <h3>Timed practice exam</h3>
    ${avail ? `<p>Same number of questions, same time limit, the same mix of categories${E.sections.length > 1 ? ' and the same sections in order' : ''}. No answers are shown until you submit.</p>
      <div class="row">${live ? `<a class="btn" href="#practice-${c.slug}">Resume the exam in progress</a>` : `<button class="btn" data-act="startExam" data-k="${c.slug}">Start the full-length exam (${examQ(E)} questions, ${fmtMin(examMin(E))})</button><button class="btn quiet" data-act="startExam" data-k="${c.slug}" data-half="1">Half-length practice (${Math.round(examQ(E) / 2)} questions, shorter than the real test)</button>`}</div>`
      : `<div class="empty">The full-length timed exam opens once the complete version of this course is built, because it needs at least ${examQ(E)} questions in the right mix. This course has ${nQuestions(c)} right now.</div>`}
    <h3>Readiness estimate</h3>
    <div class="ready ${status[1]}"><b>${esc(status[0])}</b>${g ? `<div class="meter" role="img" aria-label="Likely range ${g.lo} to ${g.hi} percent"><i style="margin-left:${g.lo}%;width:${Math.max(2, g.hi - g.lo)}%"></i></div>` : ''}<span class="small">${esc(status[2] + cover)}</span></div>
    <table class="stack"><thead><tr><th>${R.groups.length > 1 ? 'Category on the real test' : 'Section'}</th><th class="num">Real-test questions</th><th class="num">You've answered</th><th class="num">Your accuracy</th></tr></thead><tbody>
    ${R.groups.map(g => `<tr><td>${esc(g.label)}</td><td class="num" data-l="Real-test questions">${g.w}</td><td class="num" data-l="You've answered">${g.answered} of ${g.rows.length}</td><td class="num" data-l="Your accuracy">${g.acc === null ? '–' : g.acc + '%'}</td></tr>`).join('')}</tbody></table>
    <p class="tiny muted">How this works: no estimate appears until you have answered at least ${READY_MIN} practice questions and taken one full-length timed exam. Then it blends your most recent answer to each practice question (weighted by how many questions each category has on the real test) with your latest full-length exam, and shows a likely range rather than one number, because a few dozen answers can't pin down a score exactly. ${E.noPass ? '' : `Testing programs don't publish a fixed percentage needed to pass, and the cut differs by state and test form. For one Praxis test, ETS's recommended cut was about 56% of raw points. This program uses ${TARGET}% as a cautious target and ${CLOSE}% as close, so a range at or above ${TARGET}% leaves a margin for a harder test form.`} It is an estimate, not a predicted official score.</p>
    <h3>Readiness checklist</h3><ul class="checks">${checks.map(([t, ok]) => `<li class="${ok ? 'ok' : ''}"><span aria-hidden="true">${ok ? '✓' : '○'}</span> ${esc(t)}<span class="sr">${ok ? ' (done)' : ' (not yet)'}</span></li>`).join('')}</ul>
    ${R.exams.length ? `<h3>My practice exams</h3><table class="stack"><thead><tr><th>Date</th><th>Length</th><th class="num">Score</th><th class="num">Time used</th></tr></thead><tbody>${R.exams.slice(0, 8).map(h => `<tr><td>${esc(fmtDate(h.date))}</td><td data-l="Length">${h.half ? 'Half' : 'Full'}</td><td class="num" data-l="Score">${h.score}/${h.total} (${pct(h.score, h.total)}%)</td><td class="num" data-l="Time used">${fmtMin(h.used / 60)}${h.timeUp ? ', ran out' : ''}</td></tr>`).join('')}</tbody></table>` : ''}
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
  const bestPractice = (S.examHistory || []).filter(h => h.course === c.id && !h.half).map(h => Math.round(h.score / h.total * 100));
  log(`Saved real ${c.title} score`); save(); redraw();
  if (!d.consent) { toast('Saved on this device. Tick the box if you want to share it.'); return; }
  if (typeof REQUEST_EMAIL === 'undefined' || !REQUEST_EMAIL) { toast('Saved on this device.'); return; }
  const body = [`Course: ${c.title}`, `Official score: ${score}`, d.date ? `Test date: ${d.date}` : '', d.passed ? `Result: ${d.passed}` : '',
    `Full-length practice exams taken here: ${bestPractice.length}${bestPractice.length ? ` (best ${Math.max(...bestPractice)}% correct, last ${bestPractice[0]}% correct)` : ''}`,
    '', 'I agree to share this score with McLearn Media to improve the course.'].filter((x, k) => x || k === 5).join('\n');
  location.href = `mailto:${REQUEST_EMAIL}?subject=${encodeURIComponent('Real score report: ' + c.title)}&body=${encodeURIComponent(body)}`;
});

/* Each state sets its own Praxis passing score, and they change. The app stores none of them: the learner
   looks theirs up on the official ETS page and saves it here, so it is never out of date or guessed. */
const US_STATES = ['Alabama','Alaska','Arizona','Arkansas','California','Colorado','Connecticut','Delaware','District of Columbia','Florida','Georgia','Guam','Hawaii','Idaho','Illinois','Indiana','Iowa','Kansas','Kentucky','Louisiana','Maine','Maryland','Massachusetts','Michigan','Minnesota','Mississippi','Missouri','Montana','Nebraska','Nevada','New Hampshire','New Jersey','New Mexico','New York','North Carolina','North Dakota','Ohio','Oklahoma','Oregon','Pennsylvania','Puerto Rico','Rhode Island','South Carolina','South Dakota','Tennessee','Texas','U.S. Virgin Islands','Utah','Vermont','Virginia','Washington','West Virginia','Wisconsin','Wyoming','Department of Defense Education Activity','Other or not sure'];
function passScoreView(c){
  S.passScore = S.passScore || {}; const m = S.passScore[c.id] || {};
  return `<div class="band" style="padding:14px 18px;margin:12px 0"><h3 style="margin-top:0">Your state's passing score</h3>
    <p class="small">Each state or licensing agency sets its own passing score for this test, and scores change, so this app doesn't guess them. Look yours up on the official <a href="https://praxis.ets.org/scores" target="_blank" rel="noopener">ETS Passing Score Requirements page</a> (choose this test and your state), confirm it with your state's educator licensing office, then save it here.</p>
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
    <div><span class="tag warn">Timed ${x.half ? 'half-length' : 'full-length'} practice exam</span><div class="muted small" style="margin-top:6px">${esc(E.name)} · Section ${x.sec + 1} of ${x.secs.length}: ${esc(W.name)}</div></div>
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

V.learning = () => {
  const days = [...Array(7)].map((_, k) => { const d = new Date(); d.setDate(d.getDate() - (6 - k)); return d; });
  const counts = days.map(d => S.activity.filter(a => localDay(a.date) === localDay(d)).length), mx = Math.max(1, ...counts);
  const started = courses.filter(c => prog(c.id).started);
  return `<h1 tabindex="-1">My learning</h1><p class="muted">Your progress, practice and study time, saved on this device.</p>
  <div class="stats"><div class="stat"><span>Courses started</span><b>${started.length}</b><small>${courses.filter(isDone).length} completed</small></div>
  <div class="stat"><span>Lessons completed</span><b>${S.completedLessons.length}</b><small>credited at reading time</small></div>
  <div class="stat"><span>Practice accuracy</span><b>${S.questionAttempts ? accuracy() + '%' : '–'}</b><small>${S.questionAttempts} answered</small></div>
  <div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>${fmtMin(autoMin())} tracked + ${fmtMin(S.estimatedMinutes)} logged</small></div></div>
  <section class="sec two"><div class="band"><h2>This week</h2><p class="muted small">Learning actions per day</p><div class="bars">${days.map((d, k) => `<div><b>${counts[k] || ''}</b><i style="height:${Math.round(counts[k] / mx * 100)}%"></i>${esc(d.toLocaleDateString(undefined, {weekday:'short'}))}</div>`).join('')}</div></div>
  <div class="band"><h2>Log study time</h2><p class="muted small">Add time you spent studying away from the app, such as reading or practice tests.</p><div class="row">${[15, 30, 60].map(m => `<button class="btn quiet sm" data-act="addTime" data-m="${m}">+${m} min</button>`).join('')}</div>
  <form class="row" data-form="time" style="margin-top:10px"><label class="sr" for="tm">Minutes</label><input id="tm" name="m" type="number" min="1" max="600" placeholder="Minutes" style="flex:1 1 120px"><button class="btn sm">Add</button></form></div></section>
  <section class="sec band"><h2>Course progress</h2>${started.length ? `<table class="stack"><thead><tr><th>Course</th><th class="num">Lessons</th><th class="num">Best practice</th><th class="num">Started</th></tr></thead><tbody>
  ${started.map(c => `<tr><td><a href="#course-${c.slug}">${esc(c.title)}</a></td><td class="num" data-l="Lessons">${prog(c.id).completed.length}/${nLessons(c)}</td><td class="num" data-l="Best practice">${bestScore(c.id) === null ? '–' : bestScore(c.id) + '%'}</td><td class="num" data-l="Started">${prog(c.id).startedAt ? esc(fmtDate(prog(c.id).startedAt)) : '–'}</td></tr>`).join('')}</tbody></table>` : '<div class="empty">You have not started a course yet. <a href="#explore">Explore courses</a></div>'}</section>
  <section class="sec band"><h2>My notes</h2>${(() => { const ns = Object.entries(S.lessonNotes).filter(([k, v]) => v && v.trim()); return ns.length ? `<ul class="list">${ns.map(([k, v]) => { const [cid, i] = k.split(':'), c = byId(cid); if (!c || !c.lessons[+i]) return ''; return `<li><a href="#lesson-${c.slug}-${i}">${esc(c.title)} · ${esc(c.lessons[+i].title)}</a><p class="small muted" style="margin:4px 0 0;white-space:pre-line">${esc(v.length > 280 ? v.slice(0, 280) + '…' : v)}</p></li>`; }).join('')}</ul>` : '<p class="muted">Notes you write in lessons collect here.</p>'; })()}</section>
  <section class="sec two"><div class="band"><h2>Practice history</h2>${S.practiceHistory.length ? `<ul class="list">${S.practiceHistory.slice(0, 10).map(h => `<li><b>${esc(h.course === 'mixed' ? 'Mixed review' : (byId(h.course) || {title:'Course'}).title)}</b>: ${h.score}/${h.total} (${pct(h.score, h.total)}%)<br><span class="muted tiny">${esc(fmtDate(h.date))}</span></li>`).join('')}</ul>` : '<p class="muted">No practice sets yet.</p>'}</div>
  <div class="band"><h2>Activity</h2>${S.activity.length ? `<ul class="list small">${S.activity.slice(0, 12).map(a => `<li>${esc(a.message)}<br><span class="muted tiny">${esc(new Date(a.date).toLocaleString())}</span></li>`).join('')}</ul>` : '<p class="muted">No activity yet.</p>'}</div></section>`;
};

V.pathway = () => {
  const rp = S.regionalPlan, sel = courses.filter(c => rp.bundledCourses.includes(c.id));
  const cur = PATHS.find(p => p.id === S.path);
  return `<h1 tabindex="-1">My pathway</h1><p class="muted reading">Choose a guided pathway, set goals, and plan the official steps toward your target. Pathways are planning tools; they do not decide admission, eligibility, licensure or certification.</p>
  ${cur ? (() => { const firstOpen = cur.steps.findIndex(id => !isDone(byId(id))); return `<section class="band"><div class="sech"><div><h2>${esc(cur.name)}</h2><p>${esc(cur.who)}</p></div><button class="link" data-act="setPath" data-id="">Leave pathway</button></div>
    ${meter(pct(cur.steps.filter(id => isDone(byId(id))).length, cur.steps.length))}
    <ol class="steps">${cur.steps.map((id, k) => { const c = byId(id), d = isDone(c); return `<li class="${d ? 'done' : k === firstOpen ? 'cur' : ''}"><span class="dot">${d ? '✓' : k + 1}</span><span><b>${esc(c.title)}</b><br><span class="tiny muted">${cpct(c)}% complete</span></span><a class="btn sm ${k === firstOpen ? '' : 'quiet'}" href="#course-${c.slug}">${d ? 'Review' : k === firstOpen ? 'Next step' : 'Open'}</a></li>`; }).join('')}</ol></section>`; })() : ''}
  <section class="sec"><h2>${cur ? 'Switch pathway' : 'Choose a pathway'}</h2><div class="grid">${PATHS.map(p => `<article class="card pathcard${p.id === S.path ? ' cur' : ''}"><h3>${esc(p.name)}</h3><p>${esc(p.who)}</p>
    <p class="tiny">${p.steps.map(id => esc(byId(id).title)).join(' → ')}</p><button class="btn ${p.id === S.path ? 'quiet' : ''}" data-act="setPath" data-id="${p.id}" ${p.id === S.path ? 'disabled' : ''}>${p.id === S.path ? 'Current pathway' : 'Follow this pathway'}</button></article>`).join('')}</div></section>
  <section class="sec band"><h2>Learning goals</h2>${goalList()}${goalForm()}</section>
  <section class="sec band"><h2>Credential and admissions planner</h2><p class="muted">Record your own target and bundle the courses that help you prepare. McLearn Media does not look up official requirements for you: rules differ by state, country and institution, so confirm everything with the official authority.</p>
    <form data-form="plan" class="form"><div><label for="rt">Planning for</label><select id="rt" name="regionType">${opt('us_state', rp.regionType, 'U.S. state or territory license')}${opt('international', rp.regionType, 'Country or ministry requirement')}${opt('admissions', rp.regionType, 'College or university admission')}${opt('professional', rp.regionType, 'Career skill growth')}</select></div>
    <div><label for="jn">State, country or institution</label><input id="jn" name="jurisdictionName" maxlength="80" value="${esc(rp.jurisdictionName)}" placeholder="For example, Mississippi"></div>
    <div><label for="tc">Target credential or goal</label><input id="tc" name="targetCredential" maxlength="80" value="${esc(rp.targetCredential)}" placeholder="For example, gifted endorsement"></div>
    <div><label for="lb">Official target score (from the authority)</label><input id="lb" name="localBenchmark" maxlength="40" value="${esc(rp.localBenchmark)}" placeholder="Optional"></div>
    <div style="grid-column:1/-1"><button class="btn">Save plan</button></div></form>
    <h3 style="margin-top:20px">Courses in my plan</h3><div class="bundle">${courses.map(c => `<label><input type="checkbox" data-act="bundle" data-id="${c.id}" ${rp.bundledCourses.includes(c.id) ? 'checked' : ''}><span><b>${esc(c.title)}</b><br><span class="muted tiny">${nLessons(c)} lessons · ${nQuestions(c)} questions · ${cpct(c)}% done</span></span></label>`).join('')}</div>
    ${rp.jurisdictionName || rp.targetCredential || sel.length ? `<div class="ok" style="margin-top:14px"><b>${esc(rp.jurisdictionName || 'My plan')}${rp.targetCredential ? ': ' + esc(rp.targetCredential) : ''}</b>${rp.localBenchmark ? ` · target ${esc(rp.localBenchmark)}` : ''}<br>${sel.length} courses · ${sel.reduce((n, c) => n + c.lessons.length, 0)} lessons · ${sel.reduce((n, c) => n + c.questions.length, 0)} practice questions · ${pct(sel.reduce((n, c) => n + prog(c.id).completed.length, 0), sel.reduce((n, c) => n + c.lessons.length, 0))}% of lessons done</div>` : ''}
    <h3 style="margin-top:20px">Official verification checklist</h3>${VERIFY_STEPS.map((s, k) => `<label class="check"><input type="checkbox" data-act="verify" data-k="${k}" ${rp.checked[k] ? 'checked' : ''}><span>${esc(s)}</span></label>`).join('')}
  </section>`;
};

function portfolioText(){
  const L = [`${S.name || 'Learner'}: McLearn Media learning portfolio (${localDay()})`, '', `Lessons completed: ${S.completedLessons.length}`, `Estimated study time: ${fmtMin(totalMin())}`, `Practice: ${S.questionAttempts} questions, ${accuracy()}% correct`, ''];
  const fin = courses.filter(isDone); if (fin.length) { L.push('Course completion records (personal):'); fin.forEach(c => L.push('- ' + c.title)); L.push(''); }
  if (S.projects.length) { L.push('Projects:'); S.projects.forEach(p => L.push(`- ${p.title} (${(byId(p.course) || {title:'Independent'}).title})`)); L.push(''); }
  const g = S.goals.filter(x => x.done); if (g.length) { L.push('Goals achieved:'); g.forEach(x => L.push('- ' + x.text)); L.push(''); }
  L.push('Personal learning record. Not an official transcript, certification, license or academic credit.');
  return L.join('\n');
}
V.portfolio = () => {
  const fin = courses.filter(isDone), started = courses.filter(c => prog(c.id).started && !isDone(c));
  return `<div class="sech"><div><h1 tabindex="-1">${S.name ? esc(S.name) + '’s' : 'My'} learning portfolio</h1><p>Learning since ${esc(fmtDate(S.since))}. A personal record of what you studied, practiced and built.</p></div>
  <div class="row noprint"><button class="btn quiet" data-act="copyPortfolio">Copy summary</button><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note">This portfolio is a personal record saved on this device. It is not an official transcript, certification, license or academic credit.</p>
  <div class="stats" style="margin-top:16px"><div class="stat"><span>Course records</span><b>${fin.length}</b><small>${started.length} in progress</small></div><div class="stat"><span>Projects</span><b>${S.projects.length}</b><small>applied work</small></div>
  <div class="stat"><span>Practice</span><b>${S.questionAttempts}</b><small>${S.questionAttempts ? accuracy() + '% correct' : 'questions answered'}</small></div><div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>estimated</small></div></div>
  <section class="sec band"><h2>Course completion records</h2>${fin.length ? `<ul class="list">${fin.map(c => { const ds = c.lessons.map((_, i) => S.lessonDates[c.id + ':' + i]).filter(Boolean).sort(); return `<li><b>${esc(c.title)}</b> ${divTag(c)}<br><span class="muted small">All ${nLessons(c)} lessons recorded${ds.length ? ' · finished ' + esc(fmtDate(ds[ds.length - 1])) : ''}${bestScore(c.id) !== null ? ' · best practice ' + bestScore(c.id) + '%' : ''}</span></li>`; }).join('')}</ul>` : '<p class="muted">Finish every lesson in a course to add a record here.</p>'}
  ${started.length ? `<h3>In progress</h3><ul class="list">${started.map(c => `<li><a href="#course-${c.slug}">${esc(c.title)}</a> <span class="muted small">· ${cpct(c)}%</span></li>`).join('')}</ul>` : ''}</section>
  <section class="sec band"><h2>Projects and applied work</h2>${S.projects.length ? S.projects.map(p => `<details><summary>${esc(p.title)} <span class="muted small">· ${esc((byId(p.course) || {title:'Independent project'}).title)} · ${esc(fmtDate(p.date))}</span></summary>
    <label class="sr" for="pe-${esc(p.id)}">Edit project</label><textarea id="pe-${esc(p.id)}" maxlength="5000" style="margin-top:10px">${esc(p.text)}</textarea>
    <div class="row noprint" style="margin-top:8px"><button class="btn sm" data-act="updProject" data-id="${esc(p.id)}">Save changes</button><button class="btn sm ghost" data-act="delProject" data-id="${esc(p.id)}">Delete</button></div></details>`).join('') : '<p class="muted">Projects you save from a course\'s Apply it section appear here.</p>'}
    <details class="noprint"><summary>Add an independent project</summary><form data-form="project" class="form" style="margin-top:10px"><div><label for="np">Title</label><input id="np" name="title" maxlength="100" required></div>
    <div><label for="nc">Related course</label><select id="nc" name="course">${opt('', '', 'None')}${courses.map(c => opt(c.id, '', c.title)).join('')}</select></div>
    <div style="grid-column:1/-1"><label for="nt">Description</label><textarea id="nt" name="text" maxlength="5000" required></textarea></div><div><button class="btn">Add project</button></div></form></details></section>
  <section class="sec two"><div class="band"><h2>Goals achieved</h2>${S.goals.filter(g => g.done).length ? `<ul class="list">${S.goals.filter(g => g.done).map(g => `<li>✓ ${esc(g.text)}</li>`).join('')}</ul>` : '<p class="muted">Completed goals will appear here.</p>'}</div>
  <div class="band"><h2>Practice summary</h2>${courses.filter(c => bestScore(c.id) !== null).length ? `<ul class="list">${courses.filter(c => bestScore(c.id) !== null).map(c => `<li>${esc(c.title)} <span class="muted">· best ${bestScore(c.id)}%</span></li>`).join('')}</ul>` : '<p class="muted">Complete a practice set to see results.</p>'}</div></section>`;
};

V.preferences = () => `<h1 tabindex="-1">Settings and backup</h1>
  ${storageOK ? '' : '<p class="note">This browser is not saving your progress right now. Download or copy a backup before you close the page.</p>'}
  <section class="band"><h2>Profile and appearance</h2><form data-form="name" class="form"><div><label for="sn">Your name</label><input id="sn" name="name" maxlength="40" value="${esc(S.name)}" autocomplete="given-name"></div><div style="align-self:end"><button class="btn quiet">Save name</button></div></form>
  <div style="margin-top:14px;max-width:320px"><label for="th">Appearance</label><select id="th" data-act="theme">${opt('system', S.theme, 'Match my device')}${opt('light', S.theme, 'Light')}${opt('dark', S.theme, 'Dark')}</select></div></section>
  ${deviceSettings()}
  <section class="band"><h2>Back up your progress</h2><p>Your progress lives only in this browser on this device. Clearing browser data, or not visiting for a while on iPhone and iPad, can erase it. Keep a backup file, especially before switching devices.</p>
  <p class="muted small">Last backup: ${S.lastBackup ? esc(fmtDate(S.lastBackup)) : 'never'}</p>
  <div class="row"><button class="btn" data-act="exportDl">Download backup file</button><button class="btn quiet" data-act="exportCopy">Copy backup text</button></div>
  <textarea id="bk" class="sr" readonly aria-hidden="true" tabindex="-1"></textarea></section>
  <section class="band"><h2>Restore from a backup</h2><p class="muted">Restoring replaces the progress saved in this browser. Backups from the earlier version of the app also work.</p>
  <label for="rf">Choose a backup file</label><input id="rf" type="file" accept="application/json,.json" data-act="restoreFile">
  <label for="rtxt" style="margin-top:12px">Or paste backup text</label><textarea id="rtxt" placeholder='{"application": "McLearn Media Learning Headquarters", ...}'></textarea>
  <div class="row" style="margin-top:8px"><button class="btn quiet" data-act="restoreText">Restore pasted backup</button></div></section>
  <section class="band"><h2>Course content file</h2><p class="muted">For McLearn Media staff: a copy of every course, lesson and question in one file. To write or edit courses, use the <a href="#instructor">Instructor Studio</a>.</p>
  <div class="row"><button class="btn quiet" data-act="exportCatalog">Download course content</button><button class="btn quiet" data-act="copyCatalog">Copy course content</button></div></section>
  <section class="band"><h2>Start over</h2><p class="muted">Erase all progress, goals, notes and projects in this browser.</p><button class="btn ghost" data-act="reset">Erase everything</button></section>
  <section class="band"><h2>About</h2><p>${APP_NAME}. Everything runs in your browser; nothing is sent to a server.</p>
  <p class="small muted">Exam preparation programs are independent study materials and are not affiliated with or endorsed by ETS, Pearson, ACT or College Board. Practice results are not official scores. Course Completion Records are personal records from McLearn Media, which is not an accredited institution: they are not certifications, licenses or academic credit. McLearn Media Learning Headquarters is free and is not affiliated with other similarly named services or apps.</p></section>`;

/* ===================== Router ===================== */
const NAV = [['home','Home'],['explore','Explore'],['academic','Academic & exam prep'],['original','McLearn originals'],['learning','My learning'],['practice','Practice lab'],['pathway','My pathway'],['portfolio','My portfolio'],['preferences','Settings']];
const TABS = ['home','explore','practice','learning','account'];
const CV = {};   // course tools reached as #<name>-<course slug>, such as #cards-praxis5358
const PV = {};   // screens with a parameter, reached as #<name>/<value>, such as #group/abc or #cert/123
const courseRoute = h => { const m = h.match(/^course-(.+)$/) || h.match(/^lesson-(.+)-\d+$/) || h.match(/^practice-(.+)$/); if (m) return m[1]; const t = h.match(/^([a-z]+)-(.+)$/); return t && CV[t[1]] ? t[2] : null; };
// A screen that fails to draw (for example, an exam link opened after the exam ended) shows a plain message with a
// way out, instead of leaving the previous screen on view.
function render(){
  try { renderScreen(); }
  catch (e) {
    console.error(e); render.ready = true;
    const m = $('#main'); if (m) m.innerHTML = `<div class="band"><h1 tabindex="-1">This page could not be opened</h1><p class="muted">The link may be out of date, or the page needs something you have not started yet. Your progress is safe.</p><div class="row"><a class="btn" href="#home">Go to Home</a><a class="btn quiet" href="#explore">Browse courses</a></div></div>`;
  }
}
function renderScreen(){
  const h = decodeURIComponent(location.hash.slice(1)) || 'home';
  let html, nav = h, title;
  let m;
  if (V[h] && !['course','lesson','practice'].includes(h)) { html = V[h](); }
  else if (h === 'practice') html = V.practiceHome();
  else if ((m = [0, courseRoute(h)]) && m[1] && bySlug(m[1]) && FULL[bySlug(m[1]).id] && !bySlug(m[1]).full) {
    const c = bySlug(m[1]); nav = c.division; title = c.title;
    html = `<div class="band"><h1 tabindex="-1">${esc(c.title)}</h1><p class="muted" role="status">Opening the full course…</p>${meter(40)}</div>`;
    const p = ensureFull(c); if (p) p.then(() => render(), () => { $('#main').innerHTML = `<div class="band"><h1 tabindex="-1">${esc(c.title)}</h1><p class="note">This course could not be loaded. Check your connection and try again.</p><div class="row"><button class="btn" onclick="location.reload()">Try again</button><a class="btn quiet" href="#explore">Back to courses</a></div></div>`; });
  }
  else if ((m = h.match(/^course-(.+)$/)) && bySlug(m[1])) { const c = bySlug(m[1]); html = V.course(c); nav = c.division; title = c.title; }
  else if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1]) && bySlug(m[1]).lessons[+m[2]]) { const c = bySlug(m[1]); startCourse(c); html = V.lesson(c, +m[2]); nav = c.division; title = c.title; }
  else if ((m = h.match(/^practice-(.+)$/)) && (m[1] === 'mixed' || bySlug(m[1]))) { html = V.practice(m[1]); nav = 'practice'; }
  else if ((m = h.match(/^([a-z]+)-(.+)$/)) && CV[m[1]] && bySlug(m[2])) { const c = bySlug(m[2]); html = CV[m[1]](c); nav = m[1] === 'professor' ? 'professor' : ['tutor','voicequiz'].includes(m[1]) ? 'tutor' : 'coach'; title = c.title; }
  else if ((m = h.match(/^([a-z]+)\/(.+)$/)) && PV[m[1]]) { html = PV[m[1]](m[2]); nav = ({group:'groups', join:'groups', org:'school', orgjoin:'school', cert:'achievements', bonus:'rewards', p:'portfolio', instructor:'instructor'})[m[1]] || 'home'; }
  else { html = V.home(); nav = 'home'; }
  const main = $('#main'); main.innerHTML = html;
  document.querySelectorAll('.nav a,.tabs a').forEach(a => a.getAttribute('href') === '#' + nav ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const label = (NAV.find(n => n[0] === nav) || [0, ''])[1];
  $('#crumb').textContent = title || label || 'Learning Headquarters';
  document.title = (title || label || 'Home') + ' · McLearn Media Learning Headquarters';
  $('#who').innerHTML = `<span class="av" aria-hidden="true">${esc((S.name || 'L')[0].toUpperCase())}</span><span>${esc(S.name || 'Learner')}</span>`; $('#who').setAttribute('aria-label', (S.name || 'Learner') + ': profile and settings');
  closeMenu();
  if (render.ready) { window.scrollTo(0, 0); const h1 = main.querySelector('h1'); if (h1) h1.focus({preventScroll:true}); }
  render.ready = true;
  afterRender();
}
const redraw = () => { const y = window.scrollY, a = document.activeElement, f = a && a.id, sig = !f && typeof focusSig === 'function' ? focusSig(a) : null; render.ready = false; render(); render.ready = true; window.scrollTo(0, y); if (f && document.getElementById(f)) document.getElementById(f).focus({preventScroll:true}); else if (sig) refocus(sig); };

/* ===================== UI chrome ===================== */
function toast(msg){ const t = document.createElement('div'); t.className = 'toast'; t.setAttribute('role', 'status'); t.textContent = msg; document.body.appendChild(t); setTimeout(() => t.remove(), 3200); }
function ask(msg, yes, label){
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="mt"><h2 id="mt">Are you sure?</h2><p>${esc(msg)}</p><div class="row"><button class="btn" data-y>${esc(label || 'Yes, continue')}</button><button class="btn quiet" data-n>Cancel</button></div></div>`;
  const from = document.activeElement, close = back => { m.remove(); document.removeEventListener('keydown', key); if (back && from && from.isConnected) from.focus(); };
  const key = e => { if (e.key === 'Escape') close(true); };
  m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-n]')) close(true); if (e.target.closest('[data-y]')) { close(); yes(); } });
  document.addEventListener('keydown', key); document.body.appendChild(m); m.querySelector('[data-y]').focus();
}
/* Keyboard focus stays inside an open dialog (Tab and Shift+Tab wrap); Escape still closes it. */
document.addEventListener('keydown', e => { if (e.key !== 'Tab') return; const ds = document.querySelectorAll('.modal [aria-modal="true"]'), d = ds[ds.length - 1]; if (!d) return;
  const f = [...d.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select,textarea,summary,[tabindex]:not([tabindex="-1"])')].filter(x => x.offsetParent !== null); if (!f.length) return;
  const i = f.indexOf(document.activeElement);
  if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && (i === -1 || i === f.length - 1)) { e.preventDefault(); f[0].focus(); } });
function applyTheme(){
  const dark = S.theme === 'dark' || (S.theme === 'system' && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  const mc = document.querySelector('meta[name=theme-color]'); if (mc) mc.content = dark ? '#161412' : '#8a3a1a';
}
function closeMenu(){ $('#side').classList.remove('open'); $('#scrim').classList.remove('open'); $('#menuBtn').setAttribute('aria-expanded', 'false'); }

/* ===================== Backup ===================== */
const catalogJSON = () => JSON.stringify({application:APP_NAME, kind:'course-catalog', schema:1, exportedAt:new Date().toISOString(), courses:courses.map(({slug, readMin, ...c}) => ({...c, lessons:c.lessons.map(({min, ...l}) => l)}))}, null, 2);
const backupJSON = () => JSON.stringify({application:APP_NAME, version:2, exportedAt:new Date().toISOString(), data:S}, null, 2);
function restoreFrom(text){
  let parsed; try { parsed = JSON.parse(text); } catch (e) { toast('That is not valid backup text.'); return; }
  const d = parsed && (parsed.data || parsed);
  if (!d || typeof d !== 'object' || typeof d.progress !== 'object' || !Array.isArray(d.completedLessons)) { toast('This does not look like a McLearn learning backup.'); return; }
  ask('Restoring replaces the progress saved in this browser.', () => { S = normalize(d); save(); applyTheme(); applyTextSize(); redraw(); toast('Backup restored.'); }, 'Restore backup');
}

/* ===================== Actions ===================== */
const A = {
  aim(b){ const a = AIMS.find(x => x[0] === b.dataset.k); if (!a) return; S.aim = a[0]; S.interests = [...new Set([...S.interests, ...a[3]])]; UI.sort = 'interest'; log('Chose a goal: ' + a[1]); save(); redraw(); const r = $('.next'); if (r) r.scrollIntoView({block:'center'}); },
  aimClear(){ S.aim = null; redraw(); },
  interest(b){ const k = b.dataset.k; S.interests = S.interests.includes(k) ? S.interests.filter(x => x !== k) : [...S.interests, k]; UI.sort = S.interests.length ? 'interest' : 'default'; save(); redraw(); },
  goal(b){ const g = S.goals.find(x => String(x.id) === b.dataset.id); if (!g) return; g.done = b.checked; if (g.done) log('Achieved goal: ' + g.text); save(); redraw(); },
  delgoal(b){ const g = S.goals.find(x => String(x.id) === b.dataset.id); ask(`Remove the goal "${g ? g.text : ''}"?`, () => { S.goals = S.goals.filter(x => String(x.id) !== b.dataset.id); save(); redraw(); }, 'Remove goal'); },
  toggleLesson(b){ const c = byId(b.dataset.c), i = +b.dataset.i, p = prog(c.id), key = c.id + ':' + i;
    if (p.completed.includes(i)) { p.completed = p.completed.filter(x => x !== i); S.completedLessons = S.completedLessons.filter(x => x !== key); delete S.lessonDates[key]; toast('Marked not complete.'); }
    else { p.completed.push(i); if (!S.completedLessons.includes(key)) S.completedLessons.push(key); S.lessonDates[key] = new Date().toISOString(); log('Completed lesson: ' + c.lessons[i].title);
      if (isDone(c)) { log('Finished all lessons in ' + c.title); toast('Course lessons complete. A record was added to your portfolio.'); } else toast('Lesson recorded complete.'); }
    S.progress[c.id] = p; save(); redraw(); },
  practiceMissed(b){ const c = bySlug(b.dataset.c), go = () => { P = newSession(c.slug, missedIn(c).map(qi => ({c:c.id, qi}))); if (location.hash === '#practice-' + c.slug) redraw(); else location.hash = 'practice-' + c.slug; }, w = ensureFull(c); if (w) w.then(go, () => toast('This course could not be loaded. Check your connection and try again.')); else go(); },
  answer(b){ if (!P || P.picked !== null) return; const it = P.list[P.i], q = byId(it.c).questions[it.qi], k = +b.dataset.k, ok = k === q.answer;
    P.picked = k; S.questionAttempts++; if (ok) { P.score++; S.correctAnswers++; } else P.missed.push({c:it.c, qi:it.qi}); S.qLast[it.c + ':' + it.qi] = ok ? 1 : 0; save(); redraw(); const n = $('#nextq'); if (n) n.focus(); },
  nextQ(){ P.i++; P.picked = null; P.typed = ''; if (P.i >= P.list.length) { P.done = true; S.practiceHistory.unshift({course:P.key === 'mixed' ? 'mixed' : bySlug(P.key).id, date:new Date().toISOString(), score:P.score, total:P.list.length}); S.practiceHistory = S.practiceHistory.slice(0, 200); if (P.key !== 'mixed') startCourse(bySlug(P.key));
    log(`Practice: ${P.key === 'mixed' ? 'Mixed review' : bySlug(P.key).title}, ${P.score}/${P.list.length}`); }
    save(); render(); },
  startExam(b){ const c = bySlug(b.dataset.k), half = !!b.dataset.half, E = EXAMS[c.id], n = half ? Math.round(examQ(E) / 2) : examQ(E), m = (half ? examMin(E) / 2 : examMin(E)) * (typeof extTime === 'function' ? extTime() : 1);
    ask(`This is timed like the real test${typeof extTime === 'function' && extTime() !== 1 ? ', with your ' + extTime() + '× extra-time setting' : ''}: ${n} questions in ${fmtMin(m)}. The clock keeps running if you leave this page, and answers are shown only after you submit.`, () => { if (!startExam(c, half)) { toast('There are not enough questions for this exam yet.'); return; } const h = '#practice-' + c.slug; if (location.hash === h) render(); else location.hash = h; }, 'Start the clock'); },
  examPick(b){ if (!P || !P.exam || P.done) return; P.answers[P.i] = +b.dataset.k; save(); redraw(); },
  examMove(b){ const s = P.exam.secs[P.exam.sec]; P.i = Math.min(s.to - 1, Math.max(s.from, P.i + +b.dataset.d)); save(); render(); },
  examGo(b){ const s = P.exam.secs[P.exam.sec], n = +b.dataset.i; if (n >= s.from && n < s.to) { P.i = n; save(); render(); } },
  examFlag(){ P.flags = P.flags.includes(P.i) ? P.flags.filter(x => x !== P.i) : [...P.flags, P.i]; save(); redraw(); },
  examEnd(){ const x = P.exam, s = x.secs[x.sec], last = x.sec + 1 === x.secs.length, left = P.answers.slice(s.from, s.to).filter(a => a === null).length;
    ask(`${left ? left + ' question' + (left === 1 ? ' is' : 's are') + ' still unanswered and will count as wrong. ' : ''}${last ? 'Submit the exam and see your results?' : 'You cannot come back to this section once you move on.'}`, () => endSection(false), last ? 'Submit exam' : 'Finish this section'); },
  saveWritten(b){ const c = byId(b.dataset.c), i = +b.dataset.i, T = c.written[i], text = ((S.wrDraft || {})[c.id + ':' + i] || '').trim();
    if (!text) { toast('Write something first.'); return; }
    const title = 'Written response: ' + T.title, ex = S.projects.find(x => x.course === c.id && x.title === title);
    if (ex) { ex.text = text; ex.date = new Date().toISOString(); } else { S.projects.unshift({id:uid(), course:c.id, title, text, date:new Date().toISOString()}); log('Saved written response: ' + T.title); }
    save(); toast('Saved to your portfolio.'); },
  planWeek(t){ const id = t.dataset.c, w = +t.dataset.w, a = (S.plan[id] || []).filter(x => x !== w); if (t.checked) { a.push(w); log(`Finished study plan week ${w + 1}: ${byId(id).title}`); } S.plan[id] = a; save(); redraw(); },
  startSet(b){ const k = b.dataset.k, go = () => { P = newSession(k, null, +b.dataset.n || 0); const h = '#practice-' + k; if (location.hash === h) redraw(); else location.hash = h; };
    // Mixed review uses the full banks of the courses the learner has started, so load those first.
    const waits = (k === 'mixed' ? courses.filter(c => prog(c.id).started) : [bySlug(k)]).map(c => c && ensureFull(c)).filter(Boolean);
    if (waits.length) Promise.allSettled(waits).then(go); else go(); },
  lessonAnswer(b){ const key = b.dataset.key, n = +b.dataset.n, c = byId(b.dataset.c), l = c.lessons[+b.dataset.i], q = l.quiz[+b.dataset.k];
    if (LQ[key] !== undefined) return; LQ[key] = n; S.questionAttempts++; if (n === q.answer) S.correctAnswers++; save(); redraw(); },
  saveApply(b){ const c = byId(b.dataset.c), i = +b.dataset.i, l = c.lessons[i], ta = $('#ap'), text = ta.value.trim();
    if (!text) { toast('Write something first.'); ta.focus(); return; }
    const title = l.title, ex = S.projects.find(x => x.course === c.id && x.title === title);
    if (ex) { ex.text = text; ex.date = new Date().toISOString(); } else { S.projects.unshift({id:uid(), course:c.id, title, text, date:new Date().toISOString()}); log('Saved applied work: ' + title); }
    save(); toast('Saved to your portfolio.'); },
  retrySet(){ P = newSession(P.key, P.missed); redraw(); },
  restartSet(){ P = newSession(P.key, null, P.list.length < 10 ? P.list.length : 0); redraw(); },
  setPath(b){ S.path = b.dataset.id || null; if (S.path) log('Chose the ' + PATHS.find(p => p.id === S.path).name + ' pathway'); save(); redraw(); if (S.path) window.scrollTo(0, 0); },
  saveProject(b){ const c = byId(b.dataset.c), pr = c.projects[+b.dataset.i], ta = $('#pj' + b.dataset.i), text = ta.value.trim();
    if (!text) { toast('Write something first.'); ta.focus(); return; }
    const ex = S.projects.find(x => x.course === c.id && x.title === pr.title);
    if (ex) { ex.text = text; ex.date = new Date().toISOString(); } else { S.projects.unshift({id:uid(), course:c.id, title:pr.title, text, date:new Date().toISOString()}); log('Saved project: ' + pr.title); }
    startCourse(c); save(); toast('Saved to your portfolio.'); },
  updProject(b){ const p = S.projects.find(x => x.id === b.dataset.id), ta = document.getElementById('pe-' + b.dataset.id); if (!p || !ta) return; p.text = ta.value.trim(); p.date = new Date().toISOString(); save(); toast('Project updated.'); },
  delProject(b){ ask('Delete this project from your portfolio?', () => { S.projects = S.projects.filter(x => x.id !== b.dataset.id); save(); redraw(); }, 'Delete project'); },
  addTime(b){ const m = +b.dataset.m; S.estimatedMinutes += m; log(`Logged ${m} minutes of study`); redraw(); toast(`Added ${m} minutes.`); },
  bundle(b){ const rp = S.regionalPlan, id = b.dataset.id; rp.bundledCourses = b.checked ? [...new Set([...rp.bundledCourses, id])] : rp.bundledCourses.filter(x => x !== id); save(); redraw(); },
  verify(b){ S.regionalPlan.checked[b.dataset.k] = b.checked; save(); },
  jump(b){ const el = document.getElementById(b.dataset.id); if (el) { el.scrollIntoView({behavior:'smooth'}); const d = el.querySelector('details'); if (d) d.open = true; } },
  copyPortfolio(){ copy(portfolioText(), 'Portfolio summary copied.'); },
  print(){ try { window.print(); } catch (e) { toast('Printing is not available here.'); } },
  theme(b){ S.theme = b.value; save(); applyTheme(); },
  exportDl(){ const blob = new Blob([backupJSON()], {type:'application/json'}), url = URL.createObjectURL(blob), a = document.createElement('a');
    a.href = url; a.download = `mclearn-learning-backup-${localDay()}.json`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000);
    S.lastBackup = new Date().toISOString(); save(); toast('Backup file created. If nothing downloaded, use Copy backup text.'); },
  exportCopy(){ copy(backupJSON(), 'Backup text copied. Paste it somewhere safe, such as an email to yourself.', () => { S.lastBackup = new Date().toISOString(); save(); }); },
  exportCatalog(){ const blob = new Blob([catalogJSON()], {type:'application/json'}), url = URL.createObjectURL(blob), a = document.createElement('a'); a.href = url; a.download = `mclearn-course-content-${localDay()}.json`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000); toast('Course file created. If nothing downloaded, use Copy course content.'); },
  copyCatalog(){ copy(catalogJSON(), 'Course content copied.'); },
  restoreText(){ const t = $('#rtxt').value.trim(); if (!t) { toast('Paste your backup text first.'); return; } restoreFrom(t); },
  reset(){ ask('This erases all progress, goals, notes and projects in this browser. Download a backup first if you might want them.', () => { const th = S.theme; S = fresh(); S.theme = th; P = null; save(); location.hash = 'home'; redraw(); toast('Everything was erased.'); }, 'Erase everything'); }
};
function copy(text, msg, after){
  const fallback = () => { const t = $('#bk') || document.createElement('textarea'); t.value = text; t.classList.remove('sr'); t.removeAttribute('aria-hidden'); t.style.minHeight = '160px'; if (!t.parentNode) $('#main').appendChild(t); t.focus(); t.select(); toast('Select all and copy the text in the box.'); };
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(() => { toast(msg); after && after(); }, fallback); else fallback();
}

document.addEventListener('click', e => {
  const b = e.target.closest('[data-act]'); if (!b) return;
  if (b.tagName === 'SELECT' || (b.tagName === 'INPUT' && b.type !== 'checkbox' && b.type !== 'button')) return;
  if (b.type === 'checkbox') return; // handled on change
  e.preventDefault(); A[b.dataset.act] && A[b.dataset.act](b, e);
});
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.act === 'restoreFile') { const f = t.files[0]; if (!f) return; if (f.size > 5e6) { toast('That file is too large to be a backup.'); return; } f.text().then(restoreFrom); t.value = ''; return; }
  if (t.dataset.act && (t.type === 'checkbox' || t.tagName === 'SELECT')) { A[t.dataset.act](t, e); return; }
  if (t.dataset.ui) { UI[t.dataset.ui] = t.value; $('#clist').innerHTML = catalogList(); }
});
let noteTimer;
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.ui === 'q') { UI.q = t.value; $('#clist').innerHTML = catalogList(); }
  if (t.dataset.note) { S.lessonNotes[t.dataset.note] = t.value; clearTimeout(noteTimer); noteTimer = setTimeout(save, 400); }
});
document.addEventListener('submit', e => {
  const f = e.target, k = f.dataset.form; if (!k) return; e.preventDefault(); const d = Object.fromEntries(new FormData(f));
  if (k === 'name') { S.name = String(d.name || '').trim().slice(0, 40); save(); redraw(); toast(S.name ? `Nice to meet you, ${S.name}.` : 'Name cleared.'); }
  if (k === 'goal') { const text = String(d.text || '').trim(); if (!text) return; S.goals.unshift({id:uid(), text, due:d.due || '', done:false, created:new Date().toISOString()}); log('Added goal: ' + text); redraw(); toast('Goal added.'); }
  if (k === 'time') { const m = Math.round(+d.m); if (!(m > 0 && m <= 600)) { toast('Enter between 1 and 600 minutes.'); return; } S.estimatedMinutes += m; log(`Logged ${m} minutes of study`); redraw(); toast(`Added ${m} minutes.`); }
  if (k === 'plan') { Object.assign(S.regionalPlan, {regionType:d.regionType, jurisdictionName:String(d.jurisdictionName).trim(), targetCredential:String(d.targetCredential).trim(), localBenchmark:String(d.localBenchmark).trim()}); log('Saved credential plan'); redraw(); toast('Plan saved.'); }
  if (k === 'spr' && P && !P.done) { const v = String(d.v || '').trim(); if (!v) { toast('Type an answer first.'); return; }
    if (f.dataset.mode === 'exam' && P.exam) { const q = bySlug(P.key).questions[P.list[P.i].qi]; P.answers[P.i] = sprMatch(q, v); P.typed = P.typed || {}; P.typed[P.i] = v; save(); redraw(); toast('Answer saved.'); }
    else if (P.picked === null) { const it = P.list[P.i], q = byId(it.c).questions[it.qi]; P.typed = v; A.answer({dataset:{k:sprMatch(q, v)}}); } }
  if (k === 'project') { S.projects.unshift({id:uid(), course:d.course || null, title:String(d.title).trim(), text:String(d.text).trim(), date:new Date().toISOString()}); log('Added project: ' + d.title); redraw(); toast('Project added.'); }
});
document.addEventListener('keydown', e => {
  if (!location.hash.startsWith('#practice-') || !P || P.done || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || document.querySelector('.modal')) return;
  const n = 'abcde'.indexOf(e.key.toLowerCase()); const btns = document.querySelectorAll('.opt');
  if (n >= 0 && btns[n] && !btns[n].disabled) btns[n].click();
});

/* ===================== Device adaptation =====================
   Follows each learner's own device: text size, voices, volume and mute, screen sleep,
   network state, install method, keyboard, touch and vibration. No external services. */
const DEV = (() => {
  const ua = navigator.userAgent || '', touchMac = navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1;
  return {
    ios: /iPhone|iPad|iPod/.test(ua) || touchMac, android: /Android/i.test(ua), mac: /Macintosh/.test(ua) && !touchMac,
    safari: /Safari/.test(ua) && !/Chrome|Chromium|CriOS|FxiOS|EdgiOS|Edg\/|SamsungBrowser/.test(ua), firefox: /Firefox|FxiOS/.test(ua),
    installed: () => !!((window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true),
    speech: 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window,
    wake: 'wakeLock' in navigator, vibrate: typeof navigator.vibrate === 'function',
    lang: (navigator.languages && navigator.languages[0]) || navigator.language || 'en-US'
  };
})();
const mq = q => !!(window.matchMedia && matchMedia(q).matches);
function applyTextSize(){ const d = document.documentElement; if (S.textSize === 'large' || S.textSize === 'xlarge') d.dataset.text = S.textSize; else delete d.dataset.text; }

/* ---- Read aloud: the device's own voices; volume and mute stay with the device ---- */
const SPK = {on:false, paused:false, q:[], i:0, hash:'', gen:0, collect:null};
function voiceList(){
  if (!DEV.speech) return [];
  const all = speechSynthesis.getVoices(), en = all.filter(v => /^en([-_]|$)/i.test(v.lang));
  return (en.length ? en : all).slice().sort((a, b) => (b.localService - a.localService) || a.name.localeCompare(b.name));
}
const sentences = t => (String(t).replace(/\s+/g, ' ').trim().match(/[^.!?;:]+[.!?;:]*["')\]]*\s*|.+$/g) || [])
  .reduce((out, s) => { const last = out[out.length - 1]; if (last && (last + s).length < 220) out[out.length - 1] = last + s; else out.push(s); return out; }, []);
function speakStart(collect){
  if (!DEV.speech) return;
  speechSynthesis.cancel(); SPK.gen++;
  SPK.collect = collect; SPK.hash = location.hash; SPK.q = [];
  collect().forEach((el, b) => sentences((el.innerText || el.textContent).replace(/\s*\n+\s*/g, '. ')).forEach(text => text.trim() && SPK.q.push({b, text})));
  SPK.i = 0; SPK.on = true; SPK.paused = false; speakNext(); syncSpeak(); syncWake();
}
function speakNext(){
  const g = SPK.gen;
  document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking'));
  if (!SPK.on || SPK.paused) return;
  if (SPK.i >= SPK.q.length) { speakStop(); return; }
  const item = SPK.q[SPK.i], el = SPK.collect()[item.b];
  if (el) { el.classList.add('speaking'); const r = el.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight - 70) el.scrollIntoView({block:'center', behavior:mq('(prefers-reduced-motion: reduce)') ? 'auto' : 'smooth'}); }
  const u = new SpeechSynthesisUtterance(item.text);
  const v = S.voice && speechSynthesis.getVoices().find(x => x.voiceURI === S.voice), lt = el && el.closest('[lang]'), lg = ((lt && lt.getAttribute('lang')) || 'en').toLowerCase();
  if (lg.startsWith('es')) { const sv = v && /^es/i.test(v.lang) ? v : speechSynthesis.getVoices().find(x => /^es/i.test(x.lang)); if (sv) { u.voice = sv; u.lang = sv.lang; } else u.lang = 'es-US'; }   // Spanish text: a Spanish voice
  else if (v) { u.voice = v; u.lang = v.lang; } else u.lang = /^en/i.test(DEV.lang) ? DEV.lang : 'en-US';
  u.rate = S.speechRate; // volume is never set: the device's own volume and mute apply
  u.onend = () => { if (g !== SPK.gen) return; SPK.i++; speakNext(); };
  u.onerror = e => { if (g !== SPK.gen || /interrupted|canceled/.test(e.error)) return; speakStop(); toast('This device could not read aloud. Check its speech or text-to-speech settings.'); };
  speechSynthesis.speak(u);
}
function speakPause(){ SPK.gen++; SPK.paused = true; speechSynthesis.cancel(); document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); syncSpeak(); syncWake(); }
function speakResume(){ SPK.paused = false; SPK.gen++; speakNext(); syncSpeak(); syncWake(); }
function speakStop(){ if (DEV.speech) { SPK.gen++; speechSynthesis.cancel(); } SPK.on = false; SPK.paused = false; document.querySelectorAll('.speaking').forEach(e => e.classList.remove('speaking')); syncSpeak(); syncWake(); }
const lessonBlocks = () => [...document.querySelectorAll('#main article.reading :is(h1, .objective, h2, p, li)')]
  .filter(e => !e.closest('#qc, .row, .objective p') && !e.classList.contains('sr') && !e.classList.contains('tiny') && !(e.closest('.objective') && e !== e.closest('.objective')));
const questionBlocks = () => [document.querySelector('#main .qtext'), ...document.querySelectorAll('#main .opts .opt')].filter(Boolean);
const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>';
function speakBar(){
  const rates = [[0.75,'Slower'],[1,'Normal speed'],[1.25,'Faster'],[1.5,'Fast'],[1.75,'Fastest']];
  const sel = `<label class="sr" for="spRate">Reading speed</label><select id="spRate" data-act="rate" style="width:auto">${rates.map(([v, t]) => `<option value="${v}" ${+S.speechRate === v ? 'selected' : ''}>${t}</option>`).join('')}</select>`;
  if (!SPK.on) return `<button class="btn sm quiet" data-act="listen">${PLAY}Listen to this lesson</button>${sel}`;
  return `${SPK.paused ? `<button class="btn sm" data-act="spResume">${PLAY}Resume</button>` : '<button class="btn sm" data-act="spPause">Pause</button>'}<button class="btn sm quiet" data-act="spStop">Stop</button>${sel}<span class="tiny muted" role="status">${SPK.paused ? 'Paused' : 'Reading aloud'}</span>`;
}
function syncSpeak(){ const bar = document.getElementById('speak'); if (bar) bar.innerHTML = speakBar(); const q = document.querySelector('.qread'); if (q) q.textContent = SPK.on ? 'Stop reading' : 'Read question aloud'; }

/* ---- Keep the screen awake during timed exams and while listening ---- */
let WL = null, WLbusy = false;
function syncWake(){
  if (!DEV.wake) return;
  const want = S.keepAwake && document.visibilityState === 'visible' && ((P && P.exam && !P.done) || (SPK.on && !SPK.paused));
  if (want && !WL && !WLbusy) { WLbusy = true; navigator.wakeLock.request('screen').then(l => { WL = l; l.addEventListener('release', () => { WL = null; }); }).catch(() => {}).finally(() => { WLbusy = false; }); }
  if (!want && WL) { WL.release().catch(() => {}); WL = null; }
}
document.addEventListener('visibilitychange', syncWake);

/* ---- Timed exam: five-minute warning, with vibration where the device allows it ---- */
let warned = '';
setInterval(() => {
  if (!P || !P.exam || P.done) return;
  const k = P.exam.sec + ':' + P.exam.secStart, t = secLeft();
  if (t > 0 && t <= 300 && warned !== k) { warned = k; toast('5 minutes left in this section.'); if (S.vibrate && DEV.vibrate) try { navigator.vibrate([200, 100, 200]); } catch (e) {} }
}, 1000);

/* ---- Online and offline ---- */
function netState(){ document.documentElement.classList.toggle('offline', navigator.onLine === false); }
addEventListener('online', () => { netState(); toast('You are back online.'); });
addEventListener('offline', () => { netState(); toast('You are offline. Lessons you have opened still work, and progress keeps saving on this device.'); });

/* ---- Install on any platform ---- */
let installEvt = null;
addEventListener('beforeinstallprompt', e => { e.preventDefault(); installEvt = e; if (location.hash === '#preferences') redraw(); });
addEventListener('appinstalled', () => { installEvt = null; document.documentElement.classList.add('installed'); toast('Installed. Open McLearn Media from your home screen, dock or app list.'); });
function installHelp(){
  if (DEV.installed()) return '<p class="ok">You are using the installed app. It opens from your home screen, dock or app list and works offline.</p>';
  if (installEvt) return '<p>Add McLearn Media to this device as an app, with its own icon and window. It works offline.</p><button class="btn" data-act="install">Install the app</button>';
  if (DEV.ios) return '<p><b>iPhone or iPad:</b> tap the <b>Share</b> button, then <b>Add to Home Screen</b>. This works in Safari, and in Chrome and Edge on iOS 16.4 or later.</p>';
  if (DEV.mac && DEV.safari) return '<p><b>Safari on a Mac:</b> choose <b>File</b>, then <b>Add to Dock</b> (macOS Sonoma or later).</p>';
  if (DEV.firefox && DEV.android) return '<p><b>Firefox on Android:</b> open the menu (⋮), then choose <b>Install</b> or <b>Add to Home screen</b>.</p>';
  if (DEV.firefox) return '<p>Firefox on computers may not offer to install web apps. Bookmark this page, or open it in Chrome or Edge and choose <b>Install</b>. It still works offline here after your first visit.</p>';
  return '<p>Look for the <b>Install</b> icon at the right end of the address bar, or open the browser menu and choose <b>Install app</b> or <b>Add to Home screen</b>. This works in Chrome, Edge and Samsung Internet on Windows, Mac, Linux, Chromebook and Android.</p>';
}

/* ---- Settings: "This device" ---- */
function deviceSettings(){
  const vs = voiceList(), sys = [mq('(prefers-color-scheme: dark)') ? 'dark appearance' : 'light appearance'];
  if (mq('(prefers-reduced-motion: reduce)')) sys.push('reduced motion');
  if (mq('(prefers-contrast: more)')) sys.push('higher contrast');
  if (mq('(forced-colors: active)')) sys.push('high contrast colors');
  sys.push(mq('(pointer: coarse)') ? 'touch screen' : 'mouse or trackpad');
  return `<section class="band"><h2>This device</h2>
  <p class="muted small">McLearn Media follows this device's own settings. Right now it is using: ${esc(sys.join(', '))}, and ${esc(DEV.lang)} for dates and times.</p>
  <div class="form"><div><label for="tsz">Text size</label><select id="tsz" data-act="textSize">${opt('device', S.textSize, 'Match my device')}${opt('large', S.textSize, 'Larger')}${opt('xlarge', S.textSize, 'Largest')}</select>
  <p class="tiny muted" style="margin-top:6px">Your device's text size and zoom always apply too.</p></div>
  ${DEV.speech ? `<div><label for="vc">Read-aloud voice</label><select id="vc" data-act="voice">${opt('', S.voice, 'My device default')}${vs.map(v => opt(v.voiceURI, S.voice, v.name + ' (' + v.lang + ')')).join('')}</select></div>
  <div><label for="rt">Read-aloud speed</label><select id="rt" data-act="rate">${[[0.75,'Slower'],[1,'Normal'],[1.25,'Faster'],[1.5,'Fast'],[1.75,'Fastest']].map(([v, t]) => `<option value="${v}" ${+S.speechRate === v ? 'selected' : ''}>${t}</option>`).join('')}</select></div>` : ''}</div>
  ${DEV.speech ? `<p class="small" style="margin-top:12px">Read-aloud uses the voices installed on this device and follows its volume buttons, mute switch and audio output, including headphones and Bluetooth. Add more voices in your device's speech or text-to-speech settings.</p><button class="btn sm quiet" data-act="testVoice">${PLAY}Test the voice</button>`
    : '<p class="small muted" style="margin-top:12px">This browser does not offer read-aloud. Most current browsers on phones, tablets and computers do.</p>'}
  ${DEV.wake ? `<label class="check"><input type="checkbox" data-act="keepAwake" ${S.keepAwake ? 'checked' : ''}><span>Keep the screen on during timed exams and while listening</span></label>` : ''}
  ${DEV.vibrate ? `<label class="check"><input type="checkbox" data-act="vibrate" ${S.vibrate ? 'checked' : ''}><span>Vibrate for the 5-minute exam warning (follows your device's vibration settings)</span></label>` : ''}
  <h3 style="margin-top:18px">Install as an app</h3>${installHelp()}</section>`;
}

/* ---- Actions ---- */
Object.assign(A, {
  textSize(t){ S.textSize = t.value; save(); applyTextSize(); },
  voice(t){ S.voice = t.value; save(); },
  rate(t){ S.speechRate = +t.value; save(); document.querySelectorAll('[data-act=rate]').forEach(s => s.value = t.value); if (SPK.on && !SPK.paused) { speakPause(); speakResume(); } },
  keepAwake(t){ S.keepAwake = t.checked; save(); syncWake(); },
  vibrate(t){ S.vibrate = t.checked; save(); if (t.checked && DEV.vibrate) try { navigator.vibrate(120); } catch (e) {} },
  install(){ if (!installEvt) return; const e = installEvt; installEvt = null; e.prompt(); Promise.resolve(e.userChoice).catch(() => {}).then(() => redraw()); },
  listen(){ speakStart(lessonBlocks); },
  spPause(){ speakPause(); }, spResume(){ speakResume(); }, spStop(){ speakStop(); },
  readQ(){ if (SPK.on) speakStop(); else speakStart(questionBlocks); },
  testVoice(){ speakStop(); const t = document.createElement('p'); t.textContent = `Hello${S.name ? ' ' + S.name : ''}. This is how McLearn lessons sound on this device.`; speakStart(() => [t]); }
});

/* ---- After every screen is drawn ---- */
function afterRender(){
  if (SPK.on && location.hash !== SPK.hash) speakStop();
  if (DEV.speech) {
    const art = document.querySelector('#main article.reading'), h1 = art && art.querySelector('h1');
    if (h1 && /^#lesson-/.test(location.hash) && !document.getElementById('speak')) h1.insertAdjacentHTML('afterend', `<div class="speak noprint" id="speak">${speakBar()}</div>`);
    const q = document.querySelector('#main .qtext');
    if (q && !document.querySelector('.qread')) q.insertAdjacentHTML('afterend', `<button class="btn sm quiet qread noprint" data-act="readQ">${SPK.on ? 'Stop reading' : 'Read question aloud'}</button>`);
    if (SPK.on && !SPK.paused) { const it = SPK.q[SPK.i], el = it && SPK.collect()[it.b]; if (el) el.classList.add('speaking'); }
  }
  syncWake();
  helpAfterRender();
  if (typeof coachAfterRender === 'function') coachAfterRender();
  if (typeof scienceAfterRender === 'function') scienceAfterRender();
  if (typeof qualityAfterRender === 'function') qualityAfterRender();
  if (typeof extraAfterRender === 'function') extraAfterRender();
  if (typeof i18nAfterRender === 'function') i18nAfterRender();   // last: translates the finished screen
}
if (DEV.speech && speechSynthesis.addEventListener) speechSynthesis.addEventListener('voiceschanged', () => { if (location.hash === '#preferences' && !document.activeElement.closest('select')) redraw(); });
addEventListener('pagehide', () => { if (SPK.on) speakStop(); });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') { if ($('#side').classList.contains('open')) { closeMenu(); $('#menuBtn').focus(); } else if (SPK.on) speakStop(); }
  if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.altKey || e.ctrlKey || e.metaKey) return;
  if (P && P.exam && !P.done && location.hash.startsWith('#practice-') && (e.key === 'ArrowRight' || e.key === 'ArrowLeft')) {
    const b = document.querySelector(`[data-act=examMove][data-d="${e.key === 'ArrowRight' ? 1 : -1}"]`); if (b && !b.disabled) { e.preventDefault(); b.click(); }
  }
});
if (DEV.installed()) document.documentElement.classList.add('installed');
netState();

/* Play a listening item. Lines that start with a speaker label are read in turn; when the device has a second
   English voice, the second speaker uses it, so a conversation sounds like two people. */
Object.assign(A, {
  playAudio(b){
    if (!DEV.speech) return;
    speakStop(); speechSynthesis.cancel();
    const parts = b.dataset.a.split(/(?=\b(?:Teacher|Student(?: \d)?|Parent|Colleague|Counselor|Speaker):)/).map(x => x.trim()).filter(Boolean);
    const vs = voiceList(), mine = S.voice && vs.find(v => v.voiceURI === S.voice), v1 = mine || vs[0], v2 = vs.find(v => v !== v1 && v.lang === (v1 && v1.lang)) || vs.find(v => v !== v1) || v1, who = [];
    parts.forEach(p => { const m = p.match(/^([A-Z][a-z]+(?: \d)?):\s*/), name = m ? m[1] : '', text = (m ? p.slice(m[0].length) : p).replace(/\[[^\]]*\]/g, ' ').replace(/\.\.\./g, ', ');
      if (name && !who.includes(name)) who.push(name);
      const u = new SpeechSynthesisUtterance(text), v = who.indexOf(name) % 2 === 1 ? v2 : v1;
      if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-US';
      u.rate = Math.min(1, S.speechRate || 1); speechSynthesis.speak(u); });
    b.textContent = '▶ Play it again';
  }
});

/* ===================== Charts inside passages (Graphic Literacy and any course) =====================
   A passage block that starts with "%chart bar", "%chart line" or "%chart pie" is drawn as an SVG chart.
   Lines after the first:  title: ...   y: axis label   series: A, B   then one data row per line, "Label: 12, 15".
   Every chart also carries the same numbers as a hidden table for screen readers. Course authors edit the
   numbers as plain text in the bank files, so a chart is as easy to update as a table. */
const CHART_COLORS = ['#2f6fb3', '#d9822b', '#3a9a5b', '#8a5cc2'];
const CHART_DASH = ['', '6 4', '2 3', '10 3 2 3'];
function chartSvg(block){
  const lines = block.trim().split('\n').map(x => x.trim()).filter(Boolean), type = (lines[0].split(/\s+/)[1] || 'bar').toLowerCase();
  let title = '', yl = '', series = [];
  const rows = [];
  lines.slice(1).forEach(l => { const m = l.match(/^(title|y|series):\s*(.*)$/i);
    if (m) { const k = m[1].toLowerCase(); if (k === 'title') title = m[2]; else if (k === 'y') yl = m[2]; else series = m[2].split(',').map(s => s.trim()); return; }
    const i = l.lastIndexOf(':'); if (i < 0) return;
    rows.push({label:l.slice(0, i).trim(), v:l.slice(i + 1).split(',').map(s => parseFloat(s.replace(/[^\d.\-]/g, '')) || 0)}); });
  if (!rows.length) return `<p>${esc(block)}</p>`;
  const ns = Math.max(...rows.map(r => r.v.length)); if (!series.length) series = ns > 1 ? [...Array(ns)].map((_, k) => 'Series ' + (k + 1)) : [];
  const fmt = n => (Math.round(n * 100) / 100).toLocaleString('en-US');
  const table = `<table class="sr"><caption>${esc(title)}${yl ? ' (' + esc(yl) + ')' : ''}</caption><tr><th>Item</th>${(series.length ? series : ['Value']).map(s => `<th>${esc(s)}</th>`).join('')}</tr>${rows.map(r => `<tr><td>${esc(r.label)}</td>${r.v.map(v => `<td>${fmt(v)}</td>`).join('')}</tr>`).join('')}</table>`;
  const legend = series.length > 1 ? `<div class="chartkey">${series.map((s, k) => `<span><i style="background:${CHART_COLORS[k % 4]}"></i>${esc(s)}</span>`).join('')}</div>` : '';
  let svg = '';
  if (type === 'pie') {
    const tot = rows.reduce((n, r) => n + r.v[0], 0) || 1; let a0 = -Math.PI / 2;
    const cx = 120, cy = 120, R = 100, parts = rows.map((r, k) => { const a1 = a0 + 2 * Math.PI * r.v[0] / tot, big = a1 - a0 > Math.PI ? 1 : 0;
      const p = `M${cx},${cy} L${(cx + R * Math.cos(a0)).toFixed(1)},${(cy + R * Math.sin(a0)).toFixed(1)} A${R},${R} 0 ${big} 1 ${(cx + R * Math.cos(a1)).toFixed(1)},${(cy + R * Math.sin(a1)).toFixed(1)} Z`;
      a0 = a1; return `<path d="${p}" fill="${CHART_COLORS[k % 4]}" fill-opacity="${1 - Math.floor(k / 4) * .35}" stroke="var(--paper,#fff)" stroke-width="2"/>`; });
    const key = rows.map((r, k) => `<g transform="translate(260,${30 + k * 26})"><rect width="14" height="14" fill="${CHART_COLORS[k % 4]}" fill-opacity="${1 - Math.floor(k / 4) * .35}"/><text x="20" y="12">${esc(r.label)}: ${fmt(r.v[0])}${/%/.test(yl) ? '%' : ''}</text></g>`).join('');
    svg = `<svg viewBox="0 0 560 ${Math.max(250, 40 + rows.length * 26)}" class="chart" aria-hidden="true">${parts.join('')}${key}</svg>`;
  } else {
    const W = 560, H = 300, L = 56, B = 52, T = 14, Rr = 12, max0 = Math.max(...rows.flatMap(r => r.v), 0), min0 = Math.min(...rows.flatMap(r => r.v), 0);
    const step = (() => { const raw = (max0 - min0) / 5 || 1, p = Math.pow(10, Math.floor(Math.log10(raw))); return [1, 2, 2.5, 5, 10].map(m => m * p).find(s => s >= raw); })();
    const lo = Math.floor(min0 / step) * step, hi = Math.ceil(max0 / step) * step || step, y = v => T + (H - T - B) * (1 - (v - lo) / (hi - lo));
    const pw = W - L - Rr, bw = pw / rows.length;
    let g = '';
    for (let v = lo; v <= hi + 1e-9; v += step) g += `<line x1="${L}" x2="${W - Rr}" y1="${y(v).toFixed(1)}" y2="${y(v).toFixed(1)}" class="grid"/><text x="${L - 6}" y="${(y(v) + 4).toFixed(1)}" text-anchor="end">${fmt(v)}</text>`;
    const xl = rows.map((r, k) => `<text x="${(L + bw * (k + .5)).toFixed(1)}" y="${H - B + 18}" text-anchor="middle">${esc(r.label)}</text>`).join('');
    let marks = '';
    if (type === 'line') {
      for (let s = 0; s < ns; s++) { const pts = rows.map((r, k) => [L + bw * (k + .5), y(r.v[s] || 0)]);
        marks += `<polyline points="${pts.map(p => p.map(n => n.toFixed(1)).join(',')).join(' ')}" fill="none" stroke="${CHART_COLORS[s % 4]}" stroke-width="3" stroke-dasharray="${CHART_DASH[s % 4]}"/>` + pts.map(p => `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="4" fill="${CHART_COLORS[s % 4]}"/>`).join(''); }
    } else {
      const gw = bw * .72, one = gw / ns;
      rows.forEach((r, k) => r.v.forEach((v, s) => { const x = L + bw * k + (bw - gw) / 2 + one * s, y0 = y(Math.max(0, lo)), y1 = y(v);
        marks += `<rect x="${x.toFixed(1)}" y="${Math.min(y0, y1).toFixed(1)}" width="${(one - 2).toFixed(1)}" height="${Math.abs(y0 - y1).toFixed(1)}" fill="${CHART_COLORS[s % 4]}"/>`; }));
    }
    svg = `<svg viewBox="0 0 ${W} ${H}" class="chart" aria-hidden="true">${g}<line x1="${L}" x2="${W - Rr}" y1="${y(Math.max(0, lo)).toFixed(1)}" y2="${y(Math.max(0, lo)).toFixed(1)}" class="axis"/>${marks}${xl}${yl ? `<text x="14" y="${(H - B) / 2}" transform="rotate(-90 14 ${(H - B) / 2})" text-anchor="middle" class="yl">${esc(yl)}</text>` : ''}</svg>`;
  }
  return `<figure class="chartbox" role="img" aria-label="${esc((type === 'pie' ? 'Pie chart' : type === 'line' ? 'Line graph' : 'Bar graph') + ': ' + title + '. The data table follows.')}">${title ? `<figcaption>${esc(title)}</figcaption>` : ''}${legend}${svg}${table}</figure>`;
}
(() => { const st = document.createElement('style'); st.textContent = `.chartbox{margin:.4em 0 1em;font-family:var(--sans,inherit)}.chartbox figcaption{font-weight:700;font-size:.95rem;margin-bottom:4px}
.chart{width:100%;max-width:620px;height:auto;display:block}.chart text{font-size:12px;fill:currentColor}.chart .grid{stroke:var(--line,#ccc);stroke-width:1}.chart .axis{stroke:currentColor;stroke-width:1.5}.chart .yl{font-weight:600}
.chartkey{display:flex;flex-wrap:wrap;gap:12px;font-size:.85rem;margin:2px 0 4px}.chartkey i{display:inline-block;width:12px;height:12px;margin-right:5px;vertical-align:-1px}`; document.head.appendChild(st); })();

/* ===================== Help: how-to guide, questions and answers, Ask AI =====================
   Everything here is part of the page, so it works offline. Ask AI hands the learner's question to a
   free tool of their choosing in their own browser or apps; nothing is sent until they choose one. */
I.help = '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><circle cx="12" cy="17" r=".6" fill="currentColor"/>';
NAV.splice(NAV.findIndex(n => n[0] === 'preferences'), 0, ['help', 'Help and how-to']);

const GUIDE = [
  ['Start here', 'Find your way around', [
    'The app has five areas: Home, Learn, Practice, My progress and My account. On a phone they are the tabs at the bottom of the screen; the menu button (☰) at the top left lists everything in each area. On a tablet or computer, the menu is on the left. Teachers and course authors will find their tools under Instructor workspace at the bottom of the menu.',
    'Home is your dashboard. It shows your next step, your progress and the two learning divisions: Academic and exam prep, and McLearn originals.',
    'Add your name in Settings if you want the app to greet you. You do not need an account. Without one, everything you do stays on this device. The one exception is the optional cloud tutor (ages 13 and up), which you switch on yourself: it sends your question and the related lesson text to McLearn\'s server and Cloudflare Workers AI to write an answer. See the Privacy notice.']],
  ['Discover and choose', 'Find a course', [
    'Open Explore to see every course. Type in the search box, or filter by division, level or topic.',
    'Pick the topics you care about on the Home page, and Explore will list matching courses first.',
    'Open a course to see what it covers, how long it takes, its lessons and, for exam courses, how it maps to the real test.']],
  ['Learn', 'Study a lesson', [
    'Each lesson starts with a learning objective, then teaches the idea, shows a worked example and lists key terms.',
    'Press Listen to this lesson to hear it read aloud in your device\'s own voice. Your device\'s volume buttons, mute switch and headphones control the sound. Pause or stop at any time, and change the speed beside the button.',
    'Answer the quick check questions to see an explanation for each one.',
    'Write in My notes to keep your own notes. They save on this device as you type.',
    'When you finish, press Mark lesson complete. Then use Next lesson to keep going.']],
  ['Practice', 'Practice and take timed exams', [
    'Open the Practice lab to answer questions from any course, or choose Mixed review to practice across courses.',
    'After each answer you see whether it was right and why. On a keyboard, press A, B, C or D to answer.',
    'Exam courses have a full-length timed practice exam with the same number of questions and sections as the real test and no feedback until you submit. There is also a half-length version, clearly labeled as shorter than the real test. Where the real test gives one shared time block for everything, the course page says how the practice splits that time. The clock keeps running if you leave the page. On a keyboard, use the left and right arrow keys to move between questions.',
    'After any practice set, choose Practice the ones you missed to review your weak spots.']],
  ['Apply', 'Build your portfolio', [
    'Most lessons end with an Apply it task. Write your work there and press Save to my portfolio.',
    'My portfolio collects your finished courses, projects, goals and practice results. Use Print or save PDF to keep or share a copy.']],
  ['Track', 'Track your progress', [
    'My learning shows your courses in progress, study time and activity for the week.',
    'On an exam course, the readiness panel estimates how ready you are, based on your latest answers and weighted like the real test. The study plan breaks the course into weeks you can tick off.']],
  ['Continue', 'Set goals and plan what comes next', [
    'My pathway lets you choose a learning path, set goals with due dates, log study time and plan for a credential in your state or country.',
    'Home always shows your next step, so you can pick up where you left off.']],
  ['Keep it safe', 'Back up and move to a new device', [
    'Your progress lives in this browser on this device. In Settings, press Download backup file every so often, and always before you switch devices or clear your browser.',
    'On the new device, open Settings, choose the backup file under Restore from a backup, and confirm.']],
  ['Your device', 'Use it on any phone, tablet or computer', [
    'The app follows your device\'s light or dark mode, text size, zoom, reduced motion and contrast settings. Settings, This device lets you make the text larger, choose a reading voice and speed, and keep the screen on during exams.',
    'Install it as an app for its own icon and window. Settings, This device shows the exact steps for your phone, tablet or computer.',
    'After your first visit, the whole app works without the internet, including these help pages.']],
  ['Get help', 'Find answers and ask AI', [
    'Search this page for any word, such as backup, timer or listen. Search works offline.',
    'When you are online, use Ask AI to send a question to a free AI assistant or search engine of your choice. It opens in your own browser or app. Ask AI is also on every lesson and after every practice answer.']]
];

const FAQ = [
  ['Is McLearn Media Learning Headquarters free?', 'Yes. There is no subscription and no payment, and you never need to enter card details. An account is optional and free. McLearn Media Learning Headquarters is not affiliated with other similarly named services or apps.'],
  ['Where is my progress saved?', 'In this browser on this device. Without an account it is not sent anywhere. With a free account, a copy is kept in your account so it syncs between devices. If you use another device or browser, it starts empty until you restore a backup there.'],
  ['How do I move my progress to a new phone or computer?', 'On the old device, open Settings and press Download backup file (or Copy backup text). On the new device, open Settings and use Restore from a backup.'],
  ['My progress disappeared. What happened?', 'Progress is erased when browser data is cleared, in private or incognito windows, and on iPhone and iPad when a website is not visited for several weeks. Installing the app to your home screen protects it on iPhone and iPad. Restore your latest backup file from Settings.'],
  ['Does it work without the internet?', 'Yes. After your first visit while online, the app and these help pages are saved on your device, and each course is saved the first time you open it. To save every course at once, open Settings and press Save every course for offline use. Progress keeps saving offline. An Offline badge appears at the top while you are disconnected. Ask AI needs the internet.'],
  ['How do I install it as an app?', 'Open Settings and look under This device, Install as an app. It shows the steps for your device: Share then Add to Home Screen on iPhone and iPad, Install in the menu on Android, Chromebook, Windows and Linux, and File then Add to Dock in Safari on a Mac.'],
  ['The read-aloud has no sound.', 'Turn up your device\'s volume and check the mute or silent switch. On iPhone, the ring/silent switch can silence it. Check that a voice is installed in your device\'s speech or text-to-speech settings, then try Test the voice in Settings.'],
  ['Can I change the reading voice or speed?', 'Yes. In Settings, This device, choose any voice installed on your device and a speed. You can also change the speed beside the Listen button in each lesson.'],
  ['The text is too small or too large.', 'The app follows your device\'s text size and zoom. You can also choose Larger or Largest under Settings, This device.'],
  ['How do I switch between light and dark?', 'The moon button at the top switches it. In Settings, Appearance, choose Match my device to follow your device again.'],
  ['How do timed practice exams work?', 'The full-length exam has the real test\'s number of questions and sections and a matching time limit; the half-length version is labeled as shorter. A few tests (PLT, Teaching Reading 5205 and Foundations of Reading) give one shared time block on test day, so the course page says how the practice splits it. You can flag questions and move around within a section. Answers and explanations appear only after you submit. Unanswered questions count as wrong, and the clock keeps running if you leave the page. You get a warning with 5 minutes left.'],
  ['Is my practice score my real exam score?', 'No. It is a practice estimate. Real exams convert points to a scaled score that changes by test form and state.'],
  ['Are these courses official or accredited?', 'No. Exam programs are independent study materials, not affiliated with or endorsed by ETS, Pearson, ACT or College Board. Completion records are personal records, not certifications, licenses or academic credit. Always confirm requirements with the official organization.'],
  ['How do I mark a lesson complete, or undo it?', 'Press Mark lesson complete at the end of the lesson. Press it again to undo.'],
  ['What does the readiness estimate mean?', 'It uses your most recent answer to each practice question in an exam course, weighted by how much each category counts on the real test. It updates as you practice.'],
  ['What keyboard shortcuts are there?', 'A, B, C and D answer a question. In a timed exam, the left and right arrow keys move between questions. Escape closes the menu or stops read-aloud. Tab moves between buttons and links.'],
  ['What happens when I use Ask AI?', 'Nothing is sent until you choose a service. Then your question opens in that service in your browser or app, under its own terms and privacy policy. Only the text in the box is sent, and you can edit it first. AI answers can be wrong, so check important facts against your lesson and official sources.'],
  ['Can I use Ask AI during a timed exam?', 'No. It is turned off during timed exams, as it would be on the real test. Use it while you study and after you check your answers.'],
  ['I forgot my account password.', 'Open Account, press Forgot your password, and enter your username, one of the recovery codes you saved when you made the account, and a new password. Each code works once. You can make a new set of codes on the Account page at any time. Without a code, nobody can reset it, because accounts have no email: make a new account and restore a backup file.'],
  ['Can children use the cloud tutor?', 'No. The cloud tutor is for learners 13 and older, and accounts made for children under 13 cannot turn it on. The offline tutor, which answers only from the course lessons and sends nothing, works for everyone.'],
  ['How do I start over?', 'Open Settings and press Erase everything. Download a backup first if you might want your progress later.']
];

const AI = [
  ['google', 'Google', 'https://www.google.com/search?q='],
  ['perplexity', 'Perplexity', 'https://www.perplexity.ai/search?q='],
  ['chatgpt', 'ChatGPT', 'https://chatgpt.com/?q='],
  ['claude', 'Claude', 'https://claude.ai/new?q=']
];
const aiPanel = (text, id) => `<div class="aipanel"><label for="${id}">Your question</label><textarea id="${id}" class="aiq" maxlength="1500" placeholder="Type a question, for example: explain the difference between a mean and a median.">${esc(text || '')}</textarea>
  <p class="ai-offline note small">You are offline, so Ask AI is unavailable. You can still search McLearn help, or copy your question and ask it when you are back online.</p>
  <div class="row aigo-row" style="margin-top:8px">${AI.map(([k, t]) => `<button class="btn sm quiet aigo" data-act="aiGo" data-p="${k}">Ask ${t}</button>`).join('')}
  ${navigator.share ? '<button class="btn sm quiet aigo" data-act="aiShare">Send to an app on this device</button>' : ''}</div>
  <div class="row" style="margin-top:8px"><button class="btn sm ghost" data-act="aiHelp">Search McLearn help</button><button class="btn sm ghost" data-act="aiCopy">Copy question</button></div>
  <p class="tiny muted" style="margin-top:8px">Free and optional. Your question opens in the service you choose, in your own browser or app, under its terms. Nothing is sent before you choose. AI can be wrong: check important facts against your lesson and official sources.</p></div>`;
const aiText = b => { const t = b.closest('.aipanel') && b.closest('.aipanel').querySelector('.aiq'); return t ? t.value.trim() : ''; };
function aiOnline(){ if (navigator.onLine === false) { toast('You are offline. Ask AI works when you are back online.'); return false; } return true; }
function openAsk(text){
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="aih" style="max-width:560px"><h2 id="aih">Ask AI</h2>${aiPanel(text, 'aim')}<div class="row" style="margin-top:12px"><button class="btn quiet" data-close>Close</button></div></div>`;
  const prev = document.activeElement, close = () => { m.remove(); document.removeEventListener('keydown', key); if (prev && prev.focus) prev.focus({preventScroll:true}); };
  const key = e => { if (e.key === 'Escape') close(); };
  m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-close]')) close(); if (e.target.closest('[data-act=aiHelp]')) close(); });
  document.addEventListener('keydown', key); document.body.appendChild(m);
  const t = m.querySelector('textarea'); t.focus(); t.setSelectionRange(t.value.length, t.value.length);
}
const UIH = {q:''};
const helpMatch = (text, q) => q.toLowerCase().split(/\s+/).filter(Boolean).every(w => text.toLowerCase().includes(w));
function filterHelp(){
  const q = UIH.q.trim(); let n = 0;
  document.querySelectorAll('#main [data-hs]').forEach(el => { const hit = !q || helpMatch(el.textContent, q); el.hidden = !hit; if (hit) n++; if (q && hit && el.tagName === 'DETAILS') el.open = true; });
  const c = document.getElementById('hcount'); if (c) c.textContent = q ? (n ? `${n} result${n === 1 ? '' : 's'} for "${q}"` : `No results for "${q}". Try a shorter word${navigator.onLine === false ? '' : ', or use Ask AI below'}.`) : '';
}
V.help = () => `<h1 tabindex="-1">Help and how-to</h1>
  <p class="muted">How to use McLearn Media Learning Headquarters, answers to common questions, and AI help. These pages work offline.</p>
  <div class="band" style="padding:14px 18px"><label for="hq">Search help</label><input id="hq" type="search" data-help="q" value="${esc(UIH.q)}" placeholder="For example: backup, timer, listen, install" autocomplete="off" enterkeyhint="search">
  <p id="hcount" class="small muted" role="status" style="margin:6px 0 0"></p></div>
  <nav class="chips" aria-label="Help sections" style="margin:4px 0 18px"><a class="chip" href="#help" data-jump="guide">How to use the app</a><a class="chip" href="#help" data-jump="faq">Questions and answers</a><a class="chip" href="#help" data-jump="askai">Ask AI</a></nav>
  <section class="sec" id="guide"><h2>How to use the app</h2><p class="muted">Follow the McLearn learning cycle: discover, choose, learn, practice, apply, track and continue.</p>
  <ol class="guide">${GUIDE.map(([step, title, items], i) => `<li class="band" data-hs><span class="tag ${i % 2 ? 'orig' : 'acad'}">${esc(step)}</span><h3>${esc(title)}</h3><ul>${items.map(t => `<li>${esc(t)}</li>`).join('')}</ul></li>`).join('')}</ol></section>
  <section class="sec" id="faq"><h2>Questions and answers</h2>${FAQ.map(([q, a]) => `<details data-hs><summary>${esc(q)}</summary><p style="margin-top:10px">${esc(a)}</p></details>`).join('')}</section>
  <section class="sec band" id="askai"><h2>Ask AI</h2><p>Get extra help from a free AI assistant or search engine of your choice when you are online. It opens in your own browser or app, so it uses whatever you already have on this device.</p>${aiPanel('', 'aih2')}</section>`;

Object.assign(A, {
  aiGo(b){ const t = aiText(b); if (!t) { toast('Type a question first.'); return; } if (!aiOnline()) return;
    const p = AI.find(x => x[0] === b.dataset.p); window.open(p[2] + encodeURIComponent(t), '_blank', 'noopener'); },
  aiShare(b){ const t = aiText(b); if (!t) { toast('Type a question first.'); return; } if (!aiOnline()) return; navigator.share({text:t}).catch(() => {}); },
  aiCopy(b){ const t = aiText(b); if (!t) { toast('Type a question first.'); return; } copy(t, 'Question copied.'); },
  aiHelp(b){ UIH.q = aiText(b).split(/\s+/).filter(w => w.length > 3).slice(0, 3).join(' '); if (location.hash === '#help') { const i = $('#hq'); i.value = UIH.q; filterHelp(); $('#guide').scrollIntoView(); } else location.hash = 'help'; },
  askAI(b){ if (P && P.exam && !P.done) return; openAsk(b.dataset.q || ''); }
});
document.addEventListener('input', e => { if (e.target.dataset.help === 'q') { UIH.q = e.target.value; filterHelp(); } });
document.addEventListener('click', e => { const j = e.target.closest('[data-jump]'); if (j && location.hash === '#help') { e.preventDefault(); const t = document.getElementById(j.dataset.jump); if (t) { t.scrollIntoView(); const h = t.querySelector('h2'); if (h) { h.tabIndex = -1; h.focus({preventScroll:true}); } } } });

/* Ask AI buttons on lessons and after practice answers (never during a timed exam). */
function helpAfterRender(){
  if (location.hash === '#help') filterHelp();
  const examOn = P && P.exam && !P.done;
  const art = document.querySelector('#main article.reading'), h1 = art && art.querySelector('h1');
  if (h1 && /^#lesson-/.test(location.hash) && !art.querySelector('.askai')) {
    const course = (document.querySelector('#main > p.small a') || {}).textContent || '';
    const q = `I am studying "${h1.textContent}"${course ? ' in ' + course : ''}. Explain this topic simply, with an example: `;
    (document.getElementById('speak') || h1).insertAdjacentHTML('afterend', `<button class="btn sm quiet askai noprint" data-act="askAI" data-q="${esc(q)}">Ask AI about this lesson</button>`);
  }
  const next = document.getElementById('nextq'), qt = document.querySelector('#main .qtext');
  if (!examOn && next && qt && !document.querySelector('.fb .askai')) {
    const right = document.querySelector('.opt.right'), q = `Practice question: ${qt.textContent} The correct answer is: ${right ? right.textContent.replace(/^[A-D]/, '').trim() : ''}. Explain why, and why the other choices are wrong.`;
    next.insertAdjacentHTML('afterend', ` <button class="btn quiet askai noprint" data-act="askAI" data-q="${esc(q)}">Ask AI to explain</button>`);
  }
}

/* ===================== Study coach: spaced review, flashcards, diagnostic, planner, insights =====================
   Everything runs on the device. Review items use a Leitner-style schedule: each correct recall moves an item
   to a longer gap (1, 3, 7, 16, 35, 80 days); a miss sends it back to the start. Item keys:
   q|course|bank index   l|course|lesson|quiz index   t|course|lesson|term index */
I.coach = '<path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="5"/><path d="M12 9.5V12l1.8 1.2"/>';
I.review = '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v5h-5"/>';
I.insights = '<path d="M4 19h16"/><path d="M6 15l4-5 3 3 5-7"/>';
I.cards = '<rect x="3" y="6" width="14" height="12" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v10"/>';
NAV.push(['coach', 'Study coach'], ['review', 'Daily review'], ['insights', 'Insights']);

const GAPS = [0, 1, 3, 7, 16, 35, 80];           // days to wait in each box
const REVIEW_MAX = 20;                            // items per review session
const DAY = 864e5;
const today0 = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d.getTime(); };
const daysUntil = ymd => Math.round((new Date(ymd + 'T00:00').getTime() - today0()) / DAY);

function srsGrade(key, g){ // g: 0 again, 1 hard, 2 good, 3 easy
  const it = S.srs[key] || {b:0, n:0, l:0};
  if (g === 0) { it.b = 0; it.l++; } else if (g === 1) it.b = Math.max(1, it.b); else it.b = Math.min(GAPS.length - 1, it.b + (g === 3 ? 2 : 1));
  it.n++; it.last = Date.now();
  it.due = g === 0 ? Date.now() : today0() + Math.max(1, Math.round(GAPS[it.b] * (g === 1 ? 0.6 : 1))) * DAY;
  S.srs[key] = it;
}
/* Turn a key into something we can show. Returns null when its course is not loaded yet. */
function srsItem(key){
  const [k, cid, a, b] = key.split('|'), c = byId(cid); if (!c || (FULL[cid] && !c.full)) return null;
  if (k === 'q') { const q = c.questions[+a]; return q ? {key, kind:'q', c, q, src:q.category || 'Question bank'} : null; }
  const l = c.lessons[+a]; if (!l) return null;
  if (k === 'l') { const q = l.quiz && l.quiz[+b]; return q ? {key, kind:'q', c, q, src:'Lesson ' + (+a + 1) + ': ' + l.title, li:+a} : null; }
  if (k === 't') { const t = l.terms && l.terms[+b]; return t ? {key, kind:'t', c, t, src:'Lesson ' + (+a + 1) + ': ' + l.title, li:+a} : null; }
  return null;
}
/* Everything due now: scheduled items whose time has come, plus bank questions answered wrong that are not scheduled yet. */
function dueKeys(cid){
  const now = Date.now(), keys = Object.entries(S.srs).filter(([k, v]) => v.due <= now && (!cid || k.split('|')[1] === cid)).sort((a, b) => a[1].due - b[1].due).map(([k]) => k);
  Object.entries(S.qLast).forEach(([k, v]) => { if (v !== 0) return; const [c, i] = k.split(':'), key = `q|${c}|${i}`; if ((!cid || c === cid) && !S.srs[key]) keys.push(key); });
  return keys;
}
const dueCount = cid => dueKeys(cid).length;
const srsCourses = () => [...new Set([...Object.keys(S.srs), ...Object.keys(S.qLast).filter(k => S.qLast[k] === 0).map(k => 'q|' + k.split(':')[0])].map(k => k.split('|')[1]))].filter(byId);
/* Load any complete course that a list of keys needs, then redraw. Returns true while loading. */
function needCourses(ids){
  const waits = ids.map(byId).filter(c => c && FULL[c.id] && !c.full).map(c => ensureFull(c)).filter(Boolean);
  if (!waits.length) return false;
  Promise.allSettled(waits).then(() => render());
  return true;
}

/* ---------- Category groups for a course, from the real exam's categories ---------- */
function catGroups(c){
  const E = EXAMS[c.id]; if (!E) return [];
  const sec = E.sections.some(s => s.cats) ? {cats:E.sections.filter(s => s.cats && !s.optional).flatMap(s => s.cats).concat(E.extraCats || [])} : null;
  const all = c.questions.map((q, i) => ({q, i}));
  return sec ? sec.cats.map(([label, w, names]) => ({label, w, idx:all.filter(x => inCat(x.q, names)).map(x => x.i)}))
    : E.sections.filter(s => !s.optional && !/module 2/.test(s.name)).map(s => ({label:s.name.replace(/, module \d/, ''), w:s.count, idx:all.filter(x => inMatch(x.q, s.match)).map(x => x.i)}));
}
function catStats(c, g){
  const a = g.idx.filter(i => S.qLast[c.id + ':' + i] !== undefined), r = a.filter(i => S.qLast[c.id + ':' + i] === 1).length;
  return {answered:a.length, right:r, acc:a.length ? pct(r, a.length) : null};
}
/* Mastery levels, similar to what learners know from mastery-based sites. */
function mastery(st, total){
  if (!st.answered) return ['Not started', 0];
  if (st.answered < Math.min(5, total)) return ['Attempted', 1];
  if (st.acc >= 85 && st.answered >= Math.min(CAT_MIN, total)) return ['Mastered', 4];
  if (st.acc >= 70) return ['Proficient', 3];
  if (st.acc >= 50) return ['Familiar', 2];
  return ['Attempted', 1];
}
const LEVEL_CLS = ['', 'low', 'mid', 'good', 'good'];
/* Which units teach a category, read from the course's blueprint ("Units 5 and 6"). */
function unitsFor(c, label){
  if (!c.blueprint || !c.units) return [];
  const words = s => lc(s).split(/[^a-z]+/).filter(w => w.length > 3);
  const lw = words(label); let best = null, bs = 0;
  c.blueprint.forEach(b => { const s = words(b.category).filter(w => lw.includes(w)).length; if (s > bs) { bs = s; best = b; } });
  if (!best) return [];
  return (String(best.units).match(/\d+/g) || []).map(n => +n - 1).filter(n => c.units[n]);
}
const firstLessonOfUnit = (c, u) => c.units.slice(0, u).reduce((n, x) => n + x.lessons.length, 0);

/* ---------- Practice hooks: misses go into review; a category-only set ---------- */
const CONF = {v:null, at:''};
const _answer = A.answer;
A.answer = (b, e) => {
  if (!P || P.picked !== null || P.exam) return _answer(b, e);
  const it = P.list[P.i], q = byId(it.c).questions[it.qi], key = `q|${it.c}|${it.qi}`, ok = +b.dataset.k === q.answer, sure = CONF.v;
  if (!ok) srsGrade(key, 0); else if (sure === 'guess') srsGrade(key, 1); else if (S.srs[key]) srsGrade(key, 2);
  if (sure) { S.conf.unshift({c:it.c, sure:sure === 'sure', ok, d:Date.now()}); S.conf = S.conf.slice(0, 1000); }
  _answer(b, e);
};
const _lessonAnswer = A.lessonAnswer;
A.lessonAnswer = (b, e) => {
  const key = b.dataset.key; if (LQ[key] !== undefined) return;
  const c = byId(b.dataset.c), q = c.lessons[+b.dataset.i].quiz[+b.dataset.k], sk = `l|${c.id}|${b.dataset.i}|${b.dataset.k}`;
  if (+b.dataset.n !== q.answer) srsGrade(sk, 0); else if (S.srs[sk]) srsGrade(sk, 2);
  _lessonAnswer(b, e);
};
Object.assign(A, {
  practiceCat(b){ const c = bySlug(b.dataset.c), g = catGroups(c)[+b.dataset.g]; if (!g || !g.idx.length) return;
    const unseen = shuffle(g.idx.filter(i => S.qLast[c.id + ':' + i] === undefined)), rest = shuffle(g.idx.filter(i => S.qLast[c.id + ':' + i] !== undefined));
    P = newSession(c.slug, [...unseen, ...rest].slice(0, +b.dataset.n || 15).map(qi => ({c:c.id, qi}))); const h = '#practice-' + c.slug; if (location.hash === h) redraw(); else location.hash = h; },
  conf(b){ CONF.v = CONF.v === b.dataset.v ? null : b.dataset.v; document.querySelectorAll('.conf [data-v]').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.v === CONF.v))); }
});

/* ---------- Daily review ---------- */
let RV = null;
function newReview(cid){
  const keys = dueKeys(cid), items = keys.map(srsItem).filter(Boolean);
  // Interleave: alternate courses and kinds instead of blocking them.
  const byGroup = {}; items.forEach(x => (byGroup[x.c.id + x.kind] = byGroup[x.c.id + x.kind] || []).push(x));
  const lists = Object.values(byGroup), out = [];
  while (out.length < REVIEW_MAX && lists.some(l => l.length)) lists.forEach(l => { if (l.length && out.length < REVIEW_MAX) out.push(l.shift()); });
  return {cid:cid || null, list:out.map(x => ({...x, order:x.kind === 'q' ? choiceOrder(x.q) : null})), i:0, shown:false, picked:null, right:0, again:0, done:!out.length};
}
V.review = () => {
  const ids = srsCourses(); if (needCourses(ids)) return `<div class="band"><h1 tabindex="-1">Daily review</h1><p class="muted" role="status">Gathering your review cards…</p>${meter(40)}</div>`;
  if (!RV || RV.stale) RV = newReview(RV && RV.cid);
  const head = `<h1 tabindex="-1">Daily review</h1><p class="muted reading">Short, spaced reviews are one of the best-proven ways to remember for test day. Each item comes back after a longer gap every time you get it right, and sooner when you miss it. Questions you miss anywhere in the app, and flashcards you study, land here.</p>`;
  if (RV.done) {
    const n = dueCount(), next = Object.values(S.srs).filter(v => v.due > Date.now()).sort((a, b) => a.due - b.due)[0];
    return `${head}<div class="band qbox">${RV.list.length ? `<h2>Review done</h2><div class="score">${RV.right}/${RV.list.length}</div><p>${RV.again ? `${RV.again} missed item${RV.again === 1 ? '' : 's'} can be relearned right away.` : 'Everything you reviewed moved to a longer gap.'}</p>` : `<h2>Nothing is due right now</h2>`}
      <p class="muted">${n ? `${n} more item${n === 1 ? ' is' : 's are'} due.` : next ? `Your next review is due ${esc(new Date(next.due).toLocaleString(undefined, {weekday:'long', hour:'numeric', minute:'2-digit'}))}.` : 'Study flashcards or answer practice questions to fill your review deck.'}</p>
      <div class="row">${n ? `<button class="btn" data-act="reviewAgain">Review ${Math.min(n, REVIEW_MAX)} more</button>` : ''}<a class="btn quiet" href="#coach">Back to my study coach</a></div></div>
      ${memoryTable()}`;
  }
  const it = RV.list[RV.i];
  const top = `${head}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Item ${RV.i + 1} of ${RV.list.length} · ${esc(it.c.title)}</span><span class="muted small">${esc(it.src)}</span></div>${meter(pct(RV.i, RV.list.length))}`;
  if (it.kind === 't') return `${top}<p class="tiny muted" style="margin-top:8px">Say or write the meaning before you turn the card. Trying to recall is what builds memory.</p>
    <div class="flash ${RV.shown ? 'on' : ''}"><div class="front"><span class="tag">Term</span><h2 class="qtext" tabindex="-1">${esc(it.t.t)}</h2></div>${RV.shown ? `<div class="back"><p>${esc(it.t.d)}</p></div>` : ''}</div>
    ${RV.shown ? rateRow('rvRate') : `<button class="btn" data-act="rvShow" id="rvshow">Show the answer</button>`}</div>`;
  const q = it.q, ans = RV.picked !== null;
  return `${top}${psg(it.c, q)}<h2 class="qtext" tabindex="-1" style="margin-top:12px">${esc(q.q)}</h2>
    <div class="opts" role="group" aria-label="Answer choices">${it.order.map((k, n) => { const cls = ans ? (k === q.answer ? 'right' : k === RV.picked ? 'wrong' : '') : ''; return `<button class="opt ${cls}" data-act="rvPick" data-k="${k}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`; }).join('')}</div>
    ${ans ? `<div class="fb ${RV.picked === q.answer ? 'good' : 'bad'}" role="status"><b>${RV.picked === q.answer ? 'Correct.' : 'Not quite.'}</b> ${RV.picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 12px">${esc(q.explanation)}</p>${solveHTML(q)}
      ${RV.picked === q.answer ? `<div class="row"><button class="btn" data-act="rvNext" data-g="2" id="rvnext">Next</button><button class="btn quiet" data-act="rvNext" data-g="1">I got it, but it was a guess</button><button class="btn quiet" data-act="rvNext" data-g="3">Too easy</button></div>` : `<button class="btn" data-act="rvNext" data-g="0" id="rvnext">Next</button>`}
      ${it.li !== undefined ? ` <a class="small" href="#lesson-${it.c.slug}-${it.li}">Reread the lesson</a>` : ''}</div>` : ''}</div>`;
};
const rateRow = act => `<p class="small muted" style="margin:12px 0 6px">How well did you remember it?</p><div class="row rate" role="group" aria-label="How well did you remember it?">
  <button class="btn quiet" data-act="${act}" data-g="0"><b>1</b> Didn't know</button><button class="btn quiet" data-act="${act}" data-g="1"><b>2</b> Hard</button><button class="btn" data-act="${act}" data-g="2" id="rategood"><b>3</b> Knew it</button><button class="btn quiet" data-act="${act}" data-g="3"><b>4</b> Easy</button></div>`;
function rvAdvance(g){
  const it = RV.list[RV.i]; srsGrade(it.key, g); if (g >= 1) RV.right++; else { RV.again++; }
  S.questionAttempts += it.kind === 'q' ? 1 : 0; if (it.kind === 'q' && g >= 1) S.correctAnswers++;
  if (it.kind === 'q' && it.key[0] === 'q') S.qLast[it.c.id + ':' + it.key.split('|')[2]] = g >= 1 ? 1 : 0;
  RV.i++; RV.shown = false; RV.picked = null;
  if (RV.i >= RV.list.length) { RV.done = true; S.reviewDays = [...new Set([localDay(), ...(S.reviewDays || [])])].slice(0, 400); log(`Daily review: ${RV.right} of ${RV.list.length} remembered`); }
  save(); render();
}
Object.assign(A, {
  rvShow(){ RV.shown = true; redraw(); const g = $('#rategood'); if (g) g.focus(); },
  rvRate(b){ rvAdvance(+b.dataset.g); },
  rvPick(b){ if (RV.picked !== null) return; RV.picked = +b.dataset.k; redraw(); const n = $('#rvnext'); if (n) n.focus(); },
  rvNext(b){ rvAdvance(+b.dataset.g); },
  reviewAgain(){ RV = newReview(RV && RV.cid); render(); },
  startReview(b){ RV = newReview(b.dataset.c || null); if (location.hash === '#review') render(); else location.hash = 'review'; }
});
function memoryTable(){
  const rows = {}; Object.entries(S.srs).forEach(([k, v]) => { const c = k.split('|')[1]; rows[c] = rows[c] || [0, 0, 0]; rows[c][v.b <= 1 ? 0 : v.b <= 3 ? 1 : 2]++; });
  const ids = Object.keys(rows).filter(byId); if (!ids.length) return '';
  return `<section class="sec band"><h2>My memory bank</h2><p class="muted small">Learning: seen recently or missed. Strengthening: remembered across days. Long-term: remembered after a week or more.</p><table class="stack"><thead><tr><th>Course</th><th class="num">Learning</th><th class="num">Strengthening</th><th class="num">Long-term</th><th class="num">Due now</th></tr></thead><tbody>
    ${ids.map(id => `<tr><td>${esc(byId(id).title)}</td><td class="num" data-l="Learning">${rows[id][0]}</td><td class="num" data-l="Strengthening">${rows[id][1]}</td><td class="num" data-l="Long-term">${rows[id][2]}</td><td class="num" data-l="Due now">${dueCount(id) || '–'}</td></tr>`).join('')}</tbody></table></section>`;
}

/* ---------- Flashcards (built from each lesson's key terms; older courses use their questions) ---------- */
const FC = {cid:null, unit:'all', mode:'study', i:0, shown:false, list:[], quiz:null};
function deck(c, unit){
  const out = [];
  c.lessons.forEach((l, li) => { if (unit !== 'all' && l.unit !== unit) return; (l.terms || []).forEach((t, k) => out.push({key:`t|${c.id}|${li}|${k}`, front:t.t, back:t.d, li})); });
  if (!out.length && unit === 'all') c.questions.forEach((q, i) => out.push({key:`q|${c.id}|${i}`, front:q.q, back:q.choices[q.answer] + '. ' + (q.explanation || ''), li:null}));
  return out;
}
function fcStart(c, unit, mode){
  const d = deck(c, unit);
  // New cards and cards due come first; then the rest, so a session is always useful.
  const pri = x => { const s = S.srs[x.key]; return !s ? 0 : s.due <= Date.now() ? 1 : 2; };
  Object.assign(FC, {cid:c.id, unit, mode, i:0, shown:false, right:0, list:shuffle(d).sort((a, b) => pri(a) - pri(b)).slice(0, 20), quiz:null, picked:null, all:d});
  if (mode === 'quiz') FC.list = FC.list.map(x => { const others = shuffle(d.filter(y => y.key !== x.key)).slice(0, 3); const ch = shuffle([x, ...others]); return {...x, choices:ch.map(y => y.back), answer:ch.indexOf(x)}; });
}
CV.cards = c => {
  if (FC.cid !== c.id) fcStart(c, 'all', 'study');
  const units = c.units ? c.units.map(u => u.title) : [], d = deck(c, 'all'), known = d.filter(x => S.srs[x.key] && S.srs[x.key].b >= 2).length;
  const head = `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p><h1 tabindex="-1">Flashcards</h1>
    <p class="muted reading">${d.length} cards from the key terms in every lesson. ${known} are in your long-term memory bank. Cards you rate go into your daily review on a spaced schedule.</p>
    <div class="band row" style="padding:14px 18px"><div style="flex:2 1 220px"><label for="fcu">Cards from</label><select id="fcu" data-act="fcUnit">${opt('all', FC.unit, 'Every unit')}${units.map((u, k) => opt(u, FC.unit, 'Unit ' + (k + 1) + ': ' + u)).join('')}</select></div>
    <div class="row" role="group" aria-label="Mode" style="align-self:end"><button class="chip" data-act="fcMode" data-m="study" aria-pressed="${FC.mode === 'study'}">Flip cards</button><button class="chip" data-act="fcMode" data-m="quiz" aria-pressed="${FC.mode === 'quiz'}">Quiz me</button></div></div>`;
  if (!FC.list.length) return head + '<div class="empty">No cards here yet.</div>';
  if (FC.i >= FC.list.length) return `${head}<div class="band qbox"><h2>Set complete</h2><div class="score">${FC.right}/${FC.list.length}</div><p>Cards you found hard will come back first in your daily review.</p><div class="row"><button class="btn" data-act="fcRestart">Another 20 cards</button><a class="btn quiet" href="#review">Go to daily review</a><a class="btn ghost" href="#course-${c.slug}">Back to the course</a></div></div>`;
  const x = FC.list[FC.i], top = `${head}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Card ${FC.i + 1} of ${FC.list.length}</span>${x.li !== null ? `<a class="small" href="#lesson-${c.slug}-${x.li}">From lesson ${x.li + 1}</a>` : ''}</div>${meter(pct(FC.i, FC.list.length))}`;
  if (FC.mode === 'quiz') { const ans = FC.picked !== null;
    return `${top}<h2 class="qtext" tabindex="-1">${esc(x.front)}</h2><p class="muted small">Choose its meaning.</p>
    <div class="opts">${x.choices.map((t, n) => `<button class="opt ${ans ? (n === x.answer ? 'right' : n === FC.picked ? 'wrong' : '') : ''}" data-act="fcPick" data-n="${n}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(t)}</span></button>`).join('')}</div>
    ${ans ? `<div class="fb ${FC.picked === x.answer ? 'good' : 'bad'}"><b>${FC.picked === x.answer ? 'Correct.' : 'Not quite.'}</b><div class="row" style="margin-top:10px"><button class="btn" data-act="fcNext" id="fcnext">Next card</button></div></div>` : ''}</div>`; }
  return `${top}<p class="tiny muted" style="margin-top:8px">Recall the meaning out loud or in your head, then turn the card. Keyboard: space turns the card, 1 to 4 rates it.</p>
    <div class="flash ${FC.shown ? 'on' : ''}"><div class="front"><span class="tag">Term</span><h2 class="qtext" tabindex="-1">${esc(x.front)}</h2></div>${FC.shown ? `<div class="back"><p>${esc(x.back)}</p></div>` : ''}</div>
    ${FC.shown ? rateRow('fcRate') : `<button class="btn" data-act="fcShow" id="fcshow">Turn the card</button>`}</div>`;
};
Object.assign(A, {
  fcShow(){ FC.shown = true; redraw(); const g = $('#rategood'); if (g) g.focus(); },
  fcRate(b){ const g = +b.dataset.g; srsGrade(FC.list[FC.i].key, g); if (g >= 2) FC.right++; FC.i++; FC.shown = false; if (FC.i >= FC.list.length) log(`Flashcards: ${FC.right} of ${FC.list.length} known, ${byId(FC.cid).title}`); save(); render(); },
  fcPick(b){ if (FC.picked !== null) return; FC.picked = +b.dataset.n; const ok = FC.picked === FC.list[FC.i].answer; if (ok) FC.right++; srsGrade(FC.list[FC.i].key, ok ? 2 : 0); S.questionAttempts++; if (ok) S.correctAnswers++; save(); redraw(); const n = $('#fcnext'); if (n) n.focus(); },
  fcNext(){ FC.i++; FC.picked = null; if (FC.i >= FC.list.length) log(`Flashcard quiz: ${FC.right} of ${FC.list.length}, ${byId(FC.cid).title}`); render(); },
  fcRestart(){ fcStart(byId(FC.cid), FC.unit, FC.mode); render(); },
  fcMode(b){ fcStart(byId(FC.cid), FC.unit, b.dataset.m); render(); },
  fcUnit(t){ fcStart(byId(FC.cid), t.value, FC.mode); render(); }
});

/* ---------- Diagnostic: a short, untimed check across every category, then a personal starting plan ---------- */
let DG = null;
function newDiag(c){
  const groups = catGroups(c), total = groups.reduce((n, g) => n + g.w, 0), list = [];
  /* About 36 questions, each category sampled in proportion to its weight on the real test (at least 3 each),
     so every category gets a score of its own. Questions already used in the learner's last diagnostic go last,
     so a retake is mostly new questions. */
  const seen = new Set(((S.diag[c.id] || {}).qs) || []), N = 36;
  groups.forEach((g, gi) => { const n = Math.min(g.idx.length, Math.max(3, Math.round(g.w / total * N)));
    const pool = shuffle(g.idx); pool.sort((a, b) => seen.has(a) - seen.has(b)); pool.slice(0, n).forEach(qi => list.push({qi, g:gi})); });
  return {cid:c.id, list:shuffle(list).map(x => ({...x, order:choiceOrder(c.questions[x.qi])})), i:0, ans:[], done:false, groups};
}
CV.diagnostic = c => {
  if (!EXAMS[c.id] || !catGroups(c).some(g => g.idx.length)) return `<div class="band"><h1 tabindex="-1">Diagnostic</h1><p>A diagnostic is available for exam courses once their full question bank is built.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const back = `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p>`;
  if (!DG || DG.cid !== c.id) {
    const prev = S.diag[c.id];
    return `${back}<div class="band reading"><h1 tabindex="-1">Diagnostic: where should you start?</h1>
      <p>About 36 questions spread across every category of the real test, in proportion to how much each counts on the real exam, with at least 3 from each category. It is untimed and you won't see answers until the end, so it measures what you already know. It takes most people 30 to 45 minutes.</p>
      <p>You'll get a score for each category and a study order, weakest category first, with the units to open for each. Taking it before you study is normal, so don't worry about the score.</p>
      ${prev ? `<p class="ok">You took the diagnostic on ${esc(fmtDate(prev.date))}. Taking it again shows how far you've come.</p>` : ''}
      <div class="row"><button class="btn" data-act="dgStart" data-c="${c.slug}">Start the diagnostic</button><a class="btn quiet" href="#course-${c.slug}">Not now</a></div></div>`;
  }
  if (DG.done) return back + diagResult(c, S.diag[c.id]);
  const it = DG.list[DG.i], q = c.questions[it.qi], a = DG.ans[DG.i];
  return `${back}<div class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Diagnostic question ${DG.i + 1} of ${DG.list.length}</span><span class="muted small">${esc(DG.groups[it.g].label)}</span></div>${meter(pct(DG.i, DG.list.length))}
    ${psg(c, q)}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1><div class="opts">${it.order.map((k, n) => `<button class="opt ${a === k ? 'sel' : ''}" data-act="dgPick" data-k="${k}" aria-pressed="${a === k}"><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`).join('')}</div>
    <div class="row" style="margin-top:14px"><button class="btn" data-act="dgNext" ${a === undefined ? 'disabled' : ''}>${DG.i + 1 === DG.list.length ? 'See my results' : 'Next'}</button><button class="btn ghost" data-act="dgSkip">I don't know this yet</button></div></div>`;
};
function diagResult(c, R){
  const rows = R.cats.map(x => ({...x, p:x.t ? pct(x.r, x.t) : 0})).sort((a, b) => a.p - b.p || b.w - a.w);
  const units = l => unitsFor(c, l).map(u => `<a href="#lesson-${c.slug}-${firstLessonOfUnit(c, u)}">Unit ${u + 1}</a>`).join(', ');
  const level = p => p < 50 ? '<b>Study first.</b> Read the lessons closely.' : p < 75 ? 'Study, then practice.' : 'Move faster; practice to confirm.';
  return `<div class="band"><h1 tabindex="-1">Your diagnostic results</h1><div class="score">${R.r}/${R.t}</div><p class="muted">Taken ${esc(fmtDate(R.date))}. With 3 to 10 questions per category, each category score is a rough signal, good for choosing where to start but not a prediction of your test score.</p>
    <table class="stack"><thead><tr><th>Category</th><th class="num">Correct</th><th class="num">Score</th><th>What to do</th></tr></thead><tbody>
    ${rows.map(x => `<tr><td>${esc(x.label)}</td><td class="num" data-l="Correct">${x.r}/${x.t}</td><td class="num" data-l="Score">${x.p}%</td><td data-l="What to do">${level(x.p)} ${units(x.label)}</td></tr>`).join('')}</tbody></table>
    <h2>Your study order</h2><p class="muted small">Weakest category first. When two categories tie, the one with more questions on the real test comes first.</p><ol>${rows.map(x => `<li><b>${esc(x.label)}</b> (${x.p}%)${units(x.label) ? ': ' + units(x.label) : ''}. ${x.p < 75 ? 'Read the lessons, do every quick check and exercise, then practice 15 questions in this category.' : 'Skim the lessons, then practice 15 questions to confirm.'}</li>`).join('')}</ol>
    <p>Then set your test date so the coach can spread the rest over the days you have, and do your daily review. The questions you missed here are already in it.</p>
    <div class="row"><a class="btn" href="#coach">Set my test date</a><a class="btn quiet" href="#review">Review what I missed</a><a class="btn ghost" href="#course-${c.slug}">Back to the course</a></div></div>`;
}
Object.assign(A, {
  dgStart(b){ DG = newDiag(bySlug(b.dataset.c)); render(); },
  dgPick(b){ DG.ans[DG.i] = +b.dataset.k; redraw(); },
  dgSkip(){ DG.ans[DG.i] = -1; A.dgNext(); },
  dgNext(){ if (DG.ans[DG.i] === undefined) return; DG.i++;
    if (DG.i >= DG.list.length) { const c = byId(DG.cid), cats = DG.groups.map(g => ({label:g.label, w:g.w, r:0, t:0})); let r = 0;
      DG.list.forEach((it, n) => { const ok = DG.ans[n] === c.questions[it.qi].answer; cats[it.g].t++; if (ok) { cats[it.g].r++; r++; } S.qLast[c.id + ':' + it.qi] = ok ? 1 : 0; if (!ok) srsGrade(`q|${c.id}|${it.qi}`, 0); });
      S.questionAttempts += DG.list.length; S.correctAnswers += r;
      S.diag[c.id] = {date:new Date().toISOString(), r, t:DG.list.length, cats:cats.filter(x => x.t), qs:DG.list.map(it => it.qi)}; DG.done = true; startCourse(c); log(`Diagnostic: ${c.title}, ${r}/${DG.list.length}`); save(); }
    render(); }
});

/* ---------- Test-date planner: spreads what's left over the days until the test ---------- */
function planFor(c){
  const ymd = S.examDate[c.id]; if (!ymd) return null;
  const days = daysUntil(ymd); if (days < 0) return {days, past:true};
  const left = c.lessons.map((l, i) => i).filter(i => !done(c, i));
  const reserve = days > 21 ? 7 : days > 10 ? 4 : days > 4 ? 2 : 0, studyDays = Math.max(1, days - reserve), per = Math.ceil(left.length / studyDays);
  const weak = (() => { const g = catGroups(c).map(g => ({g, s:catStats(c, g)})).filter(x => x.g.idx.length).sort((a, b) => (a.s.acc ?? -1) - (b.s.acc ?? -1)); return g[0] ? g[0].g.label : null; })();
  const sched = [];
  for (let k = 0; k <= Math.min(days, 13); k++) {
    const t = [], ls = left.slice(k * per, (k + 1) * per), d = new Date(today0() + k * DAY);
    if (k === days) t.push(['Test day. Eat, arrive early, bring your ID, and trust your preparation.', 0]);
    else if (k === days - 1) t.push(['Light review of your one-page sheet only. Confirm your test time, location and ID. Sleep well.', 30]);
    else {
      ls.forEach(i => t.push([`Lesson ${i + 1}: ${c.lessons[i].title}`, c.lessons[i].min, `#lesson-${c.slug}-${i}`]));
      t.push(['Daily review (spaced flashcards and missed questions)', 15, '#review']);
      if (EXAMS[c.id] && days >= 10 && k === days - 7) t.push([`Full-length timed practice exam (${fmtMin(examMin(EXAMS[c.id]))}), then review every miss`, examMin(EXAMS[c.id]) + 30, `#course-${c.slug}`]);
      else if (EXAMS[c.id] && days >= 4 && k === days - 3) t.push(['Half-length timed practice exam, then review every miss', examMin(EXAMS[c.id]) / 2 + 20, `#course-${c.slug}`]);
      else if (!ls.length || k % 3 === 2) t.push([weak ? `Practice 15 questions in your weakest category: ${weak}` : 'Practice 15 mixed questions', 25, `#course-${c.slug}`]);
    }
    sched.push({d, k, t, min:t.reduce((n, x) => n + x[1], 0)});
  }
  const avg = Math.round(sched.filter(s => s.k < days - 1).reduce((n, s) => n + s.min, 0) / Math.max(1, sched.filter(s => s.k < days - 1).length));
  return {days, left:left.length, per, sched, avg, weak};
}
function todayTasks(){
  const out = [], n = dueCount();
  if (n) out.push([`Daily review: ${n} item${n === 1 ? '' : 's'} due`, Math.min(30, Math.ceil(n * 0.75)), '#review']);
  courses.filter(c => S.examDate[c.id]).forEach(c => { const p = planFor(c); if (!p || p.past || !p.sched.length) return; p.sched[0].t.filter(x => x[2] !== '#review').forEach(x => out.push([`${c.title}: ${x[0]}`, x[1], x[2]])); });
  if (!out.length) { const r = recommend(); if (r) out.push([r.label, 20, r.practice ? `#practice-${r.c.slug}` : `#lesson-${r.c.slug}-${r.i}`]); }
  return out;
}

/* ---------- Focus timer: a simple study block that logs its own time ---------- */
const FT = {end:0, min:0, t:null};
function ftTick(){ const el = document.getElementById('ft'); const left = Math.max(0, Math.round((FT.end - Date.now()) / 1000));
  if (el) el.textContent = FT.end ? `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}` : '';
  if (FT.end && left <= 0) { S.estimatedMinutes += FT.min; log(`Focus session: ${FT.min} minutes`); save(); toast(`Focus session done. ${FT.min} minutes added to your study time. Take a short break.`); if (S.vibrate && DEV.vibrate) try { navigator.vibrate([200, 100, 200]); } catch (e) {} FT.end = 0; clearInterval(FT.t); if (location.hash === '#coach') redraw(); } }
Object.assign(A, {
  ftStart(b){ FT.min = +b.dataset.m; FT.end = Date.now() + FT.min * 6e4; clearInterval(FT.t); FT.t = setInterval(ftTick, 1000); redraw(); toast(`Focus session started: ${FT.min} minutes.`); },
  ftStop(){ const used = Math.round((Date.now() - (FT.end - FT.min * 6e4)) / 6e4); FT.end = 0; clearInterval(FT.t); if (used > 0) { S.estimatedMinutes += used; log(`Focus session: ${used} minutes`); save(); } redraw(); toast(used > 0 ? `Stopped. ${used} minutes added.` : 'Stopped.'); },
  setExamDate(t){ const id = t.dataset.c; if (t.value) { S.examDate[id] = t.value; log(`Set test date for ${byId(id).title}: ${t.value}`); } else delete S.examDate[id]; save(); redraw(); }
});

/* ---------- Study coach page ---------- */
V.coach = () => {
  const tasks = todayTasks(), mins = tasks.reduce((n, t) => n + t[1], 0), n = dueCount();
  const exams = courses.filter(c => c.division === 'academic' && (prog(c.id).started || S.examDate[c.id] || S.regionalPlan.bundledCourses.includes(c.id)));
  const pending = exams.map(c => c.id); if (needCourses(pending)) return `<div class="band"><h1 tabindex="-1">My study coach</h1><p class="muted" role="status">Building today's plan…</p>${meter(40)}</div>`;
  return `<h1 tabindex="-1">My study coach</h1><p class="muted reading">Today's plan, spaced review, flashcards and a focus timer in one place. Set a test date and the coach spreads what's left over the days you have.</p>
  <section class="band"><div class="sech"><div><h2>Today</h2><p>${tasks.length ? `About ${fmtMin(mins)} of study` : 'Nothing scheduled yet'}</p></div>${n ? `<button class="btn" data-act="startReview">Start daily review (${n})</button>` : ''}</div>
    ${tasks.length ? `<ul class="checks">${tasks.map(t => `<li><span aria-hidden="true">○</span> ${t[2] ? `<a href="${t[2]}">${esc(t[0])}</a>` : esc(t[0])}${t[1] ? ` <small class="muted">· ${fmtMin(t[1])}</small>` : ''}</li>`).join('')}</ul>` : '<p class="muted">Pick a course and set a test date below, or use the <a href="#counselor">course counselor</a> to choose one.</p>'}</section>
  <section class="sec two"><div class="band"><h2>Focus timer</h2><p class="muted small">Study in short, focused blocks with breaks. When the timer ends, the time is added to your study record.</p>
    ${FT.end ? `<div class="score" id="ft" role="timer" aria-live="off"></div><button class="btn quiet" data-act="ftStop">Stop and log time</button>` : `<div class="row">${[25, 45, 60].map(m => `<button class="btn ${m === 25 ? '' : 'quiet'}" data-act="ftStart" data-m="${m}">${m} minutes</button>`).join('')}</div>`}</div>
    <div class="band"><h2>Memory</h2><p>${n ? `<b>${n}</b> item${n === 1 ? ' is' : 's are'} due for review.` : 'Nothing is due right now.'} ${Object.keys(S.srs).length} item${Object.keys(S.srs).length === 1 ? '' : 's'} in your memory bank.</p><p class="muted small">You have reviewed on ${(S.reviewDays || []).length} day${(S.reviewDays || []).length === 1 ? '' : 's'}. A few minutes every day beats one long session.</p><a class="btn quiet" href="#review">Open daily review</a></div></section>
  <section class="sec band"><h2>Test dates and plans</h2>${exams.length ? exams.map(c => { const p = c.full || !FULL[c.id] ? planFor(c) : null; return `<div class="planbox"><h3><a href="#course-${c.slug}">${esc(c.title)}</a></h3>
    <div class="row"><label for="ed-${c.id}" style="margin:0">My test date</label><input id="ed-${c.id}" type="date" data-act="setExamDate" data-c="${c.id}" value="${esc(S.examDate[c.id] || '')}" min="${localDay()}" style="max-width:200px">
    ${EXAMS[c.id] ? `<a class="btn sm quiet" href="#diagnostic-${c.slug}">${S.diag[c.id] ? 'Retake' : 'Take'} the diagnostic</a>` : ''}<a class="btn sm quiet" href="#cards-${c.slug}">Flashcards</a><a class="btn sm quiet" href="#professor-${c.slug}">Ask the professor</a></div>
    ${!p ? '' : p.past ? '<p class="note small">That date has passed. Set your next test date, or clear it.</p>' : `<p class="small">${p.days} day${p.days === 1 ? '' : 's'} to go · ${p.left} lesson${p.left === 1 ? '' : 's'} left${p.left ? ` · about ${p.per} a day` : ''} · about <b>${fmtMin(p.avg)}</b> a day.${p.avg > 150 ? ' <span class="tag warn">That is a heavy load. Consider a later test date if you can.</span>' : ''}</p>
    <details><summary>Next ${p.sched.length} days</summary><ol class="plan">${p.sched.map(s => `<li><b>${esc(s.d.toLocaleDateString(undefined, {weekday:'short', month:'short', day:'numeric'}))}</b>${s.min ? ` <span class="muted small">· ${fmtMin(s.min)}</span>` : ''}<ul>${s.t.map(x => `<li>${x[2] ? `<a href="${x[2]}">${esc(x[0])}</a>` : esc(x[0])}</li>`).join('')}</ul></li>`).join('')}</ol></details>`}</div>`; }).join('')
    : '<div class="empty">Start an exam course, or add one to your plan with the <a href="#counselor">course counselor</a>, to set a test date.</div>'}</section>
  ${memoryTable()}`;
};

/* ---------- Insights ---------- */
const spark = vals => { if (vals.length < 2) return ''; const w = 220, h = 60, mx = 100, pts = vals.map((v, i) => `${Math.round(i / (vals.length - 1) * w)},${Math.round(h - v / mx * h)}`).join(' ');
  return `<svg class="spark" viewBox="-4 -4 ${w + 8} ${h + 8}" role="img" aria-label="Scores over time: ${vals.join('%, ')}%"><line x1="0" x2="${w}" y1="${h - TARGET / 100 * h}" y2="${h - TARGET / 100 * h}" class="tgt"/><polyline points="${pts}"/></svg>`; };
function heatmap(){
  const days = {}; S.activity.forEach(a => { const d = localDay(a.date); days[d] = (days[d] || 0) + 1; }); Object.values(S.lessonDates).forEach(x => { const d = localDay(x); days[d] = (days[d] || 0) + 1; });
  const start = new Date(today0() - 83 * DAY); start.setDate(start.getDate() - start.getDay());
  const cells = []; for (let t = start.getTime(); t <= today0(); t += DAY) { const d = localDay(new Date(t)), n = days[d] || 0; cells.push(`<i class="h${n ? Math.min(4, Math.ceil(n / 2)) : 0}" title="${esc(d)}: ${n} action${n === 1 ? '' : 's'}"></i>`); }
  const active = Object.keys(days).filter(d => d >= localDay(start)).length;
  return `<div class="heat" role="img" aria-label="Study activity over the last 12 weeks: active on ${active} days">${cells.join('')}</div><p class="muted small">Active on ${active} of the last 84 days. Darker squares mean more study actions.</p>`;
}
V.insights = () => {
  const list = courses.filter(c => EXAMS[c.id] && (prog(c.id).started || S.diag[c.id]));
  if (needCourses(list.map(c => c.id))) return `<div class="band"><h1 tabindex="-1">Insights</h1><p class="muted" role="status">Crunching your results…</p>${meter(40)}</div>`;
  return `<h1 tabindex="-1">Insights</h1><p class="muted reading">What your practice says about what you know. Categories use your most recent answer to each question, so retrying a miss counts.</p>
  <section class="band"><h2>Study rhythm</h2>${heatmap()}<div class="stats"><div class="stat"><span>Day streak</span><b>${streak()}</b><small>days in a row</small></div><div class="stat"><span>Memory bank</span><b>${Object.keys(S.srs).length}</b><small>${Object.values(S.srs).filter(v => v.b >= 4).length} long-term</small></div><div class="stat"><span>Accuracy</span><b>${S.questionAttempts ? accuracy() + '%' : '–'}</b><small>${S.questionAttempts} answers</small></div><div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>estimated</small></div></div></section>
  ${list.length ? list.map(c => { const gs = catGroups(c).map((g, gi) => ({...g, gi})).filter(g => g.idx.length), ex = S.examHistory.filter(h => h.course === c.id).slice().reverse();
    return `<section class="sec band"><div class="sech"><div><h2>${esc(c.title)}</h2><p>Mastery by category on the real test</p></div><a class="link" href="#course-${c.slug}">Open course</a></div>
    <table class="stack"><thead><tr><th>Category</th><th class="num">Answered</th><th class="num">Accuracy</th><th>Level</th><th></th></tr></thead><tbody>
    ${gs.map(g => { const s = catStats(c, g), m = mastery(s, g.idx.length), gi = g.gi; return `<tr><td>${esc(g.label)}</td><td class="num" data-l="Answered">${s.answered} of ${g.idx.length}</td><td class="num" data-l="Accuracy">${s.acc === null ? '–' : s.acc + '%'}</td><td data-l="Level"><span class="lvl l${m[1]}">${m[0]}</span></td><td class="num" data-l=""><button class="btn sm quiet" data-act="practiceCat" data-c="${c.slug}" data-g="${gi}">Practice 15</button></td></tr>`; }).join('')}</tbody></table>
    ${ex.length ? `<h3>Timed exam scores</h3>${spark(ex.map(h => pct(h.score, h.total)))}<p class="muted small">${ex.length} exam${ex.length === 1 ? '' : 's'}. The line across is the ${TARGET}% target.</p>` : '<p class="muted small">Take a timed practice exam to see your score trend.</p>'}</section>`; }).join('')
  : '<div class="empty">Start an exam course or take a diagnostic to see your category mastery.</div>'}`;
};

/* ---------- Put the new tools on existing screens ---------- */
const _home = V.home;
V.home = () => { const html = _home(), t = todayTasks(), n = dueCount();
  if (!S.activity.length) return html;
  const band = `<section class="band today"><div class="sech"><div><h2>Today's study</h2><p>${t.length ? `About ${fmtMin(t.reduce((a, x) => a + x[1], 0))}` : 'Your coach is ready'}</p></div><a class="link" href="#coach">Study coach</a></div>
    <ul class="checks">${t.slice(0, 4).map(x => `<li><span aria-hidden="true">○</span> ${x[2] ? `<a href="${x[2]}">${esc(x[0])}</a>` : esc(x[0])}</li>`).join('')}</ul>${n ? `<button class="btn sm" data-act="startReview">Review ${Math.min(n, REVIEW_MAX)} now</button>` : ''}</section>`;
  return html.replace('<div class="stats">', band + '<div class="stats">'); };
const _course = V.course;
V.course = c => { const html = _course(c), ex = !!EXAMS[c.id] && c.full, gs = ex ? catGroups(c).map((g, gi) => ({...g, gi})).filter(g => g.idx.length) : [];
  const tools = `<section class="band tools"><h2>Study tools for this course</h2><div class="capgrid">
    <a class="cap" href="#professor-${c.slug}"><b>Virtual professor</b><span>Ask a question; get the lesson passage that answers it</span></a>
    <a class="cap" href="#cards-${c.slug}"><b>Flashcards</b><span>${deck(c, 'all').length} cards with spaced review</span></a>
    ${ex ? `<a class="cap" href="#diagnostic-${c.slug}"><b>Diagnostic</b><span>${S.diag[c.id] ? 'Last: ' + S.diag[c.id].r + '/' + S.diag[c.id].t : 'Find where to start'}</span></a>` : ''}
    <a class="cap" href="#coach"><b>Test date plan</b><span>${S.examDate[c.id] ? daysUntil(S.examDate[c.id]) + ' days to go' : 'Set your test date'}</span></a>
    ${dueCount(c.id) ? `<button class="cap" data-act="startReview" data-c="${c.id}"><b>Review</b><span>${dueCount(c.id)} due now</span></button>` : ''}</div>
    ${gs.length ? `<h3>Practice one category</h3><div class="row">${gs.map(g => `<button class="btn sm quiet" data-act="practiceCat" data-c="${c.slug}" data-g="${g.gi}">${esc(g.label)}</button>`).join('')}</div>` : ''}</section>`;
  return html.replace('<div class="capgrid">', tools + '<div class="capgrid">'); };

/* Confidence before answering a practice question (not in timed exams). */
function coachAfterRender(){
  const qt = document.querySelector('#main .qbox .qtext'), opts = document.querySelector('#main .qbox .opts');
  if (P && !P.exam && !P.done && /^#practice-/.test(location.hash) && qt && opts && P.picked === null && !document.querySelector('.conf')) {
    const at = P.key + ':' + P.i + ':' + P.list.length; if (CONF.at !== at) { CONF.at = at; CONF.v = null; }
    opts.insertAdjacentHTML('beforebegin', `<div class="conf row noprint" role="group" aria-label="Before you answer, how sure are you?"><span class="small muted">Before you answer:</span><button class="chip" data-act="conf" data-v="sure" aria-pressed="${CONF.v === 'sure'}">I know this</button><button class="chip" data-act="conf" data-v="guess" aria-pressed="${CONF.v === 'guess'}">I'd be guessing</button></div>`);
  }
  if (location.hash === '#coach' && FT.end) ftTick();
}
document.addEventListener('keydown', e => {
  if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.altKey || e.ctrlKey || e.metaKey) return;
  const h = location.hash;
  if (/^#(cards-|review$)/.test(h)) {
    const show = $('#fcshow') || $('#rvshow');
    if (e.key === ' ' && show) { e.preventDefault(); show.click(); return; }
    const r = document.querySelectorAll('.rate .btn'); if (/^[1-4]$/.test(e.key) && r.length) { e.preventDefault(); r[+e.key - 1].click(); return; }
    const n = 'abcde'.indexOf(e.key.toLowerCase()), o = document.querySelectorAll('#main .opt'); if (n >= 0 && o[n] && !o[n].disabled) o[n].click();
  }
  if (/^#diagnostic-/.test(h) && DG && !DG.done) { const n = 'abcde'.indexOf(e.key.toLowerCase()), o = document.querySelectorAll('#main .opt'); if (n >= 0 && o[n]) o[n].click(); if (e.key === 'Enter' && !/BUTTON|A/.test(e.target.tagName)) { const b = document.querySelector('[data-act=dgNext]'); if (b && !b.disabled) b.click(); } }
});
document.addEventListener('change', e => { if (e.target.dataset.act === 'setExamDate') A.setExamDate(e.target); });

/* ===================== Virtual professor and course counselor =====================
   The professor answers from the course's own lessons, examples, key terms and explanations, so it works
   offline and never makes things up. When a question is outside the course, it offers the free Ask AI hand-off.
   The counselor matches a goal and a state to courses, and links to the official places to confirm requirements. */
I.professor = '<path d="M3 8l9-4 9 4-9 4z"/><path d="M7 10v5c2.5 2 7.5 2 10 0v-5"/><path d="M21 8v6"/>';
I.counselor = '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/>';
NAV.push(['counselor', 'Course counselor'], ['professor', 'Virtual professor']);

const STOP = new Set('a an and are as at be been but by can do does for from has have how i if in into is it its me my of on or our should so than that the their them then there these they this to was what when where which who why will with would you your about also more most other such not no only same very just'.split(' '));
const stem = w => w.length > 5 && w.endsWith('ies') ? w.slice(0, -3) + 'y' : w.length > 5 && w.endsWith('ing') ? w.slice(0, -3) : w.length > 4 && w.endsWith('ed') ? w.slice(0, -2) : w.length > 4 && w.endsWith('es') ? w.slice(0, -2) : w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w;
const toks = t => lc(t).replace(/[^a-z0-9\s-]/g, ' ').split(/[\s-]+/).filter(w => w.length > 1 && !STOP.has(w)).map(stem);
const firstSentence = p => (String(p).match(/^[\s\S]*?[.!?](?=\s|$)/) || [p])[0].trim();
/* "Lesson in 60 seconds": the opening sentence of each paragraph, which is where these lessons put the main idea. */
const keyIdeas = (l, n) => String(l.content || '').split(/\n\s*\n/).map(p => p.trim()).filter(p => p.length > 60 && !/^(%chart|\||#)/.test(p)).map(firstSentence).slice(0, n || 6);

const PIDX = {};
function profIndex(c){
  if (PIDX[c.id] && PIDX[c.id].n === c.lessons.length + c.questions.length) return PIDX[c.id];
  const docs = [];
  c.lessons.forEach((l, li) => {
    String(l.content || '').split(/\n\s*\n/).forEach(p => p.trim() && docs.push({kind:'Lesson', li, text:p.trim(), title:l.title}));
    if (l.example) docs.push({kind:'Worked example', li, text:String(l.example).replace(/\n\s*\n/g, ' '), title:l.title});
    (l.terms || []).forEach(t => docs.push({kind:'Key term', li, text:`${t.t}: ${t.d}`, title:l.title, boost:1.4}));
  });
  c.questions.forEach((q, qi) => q.explanation && docs.push({kind:'Practice explanation', qi, text:`${q.q} Answer: ${q.choices[q.answer]}. ${q.explanation}`, title:q.category || 'Question bank', boost:0.8}));
  const df = {}; docs.forEach(d => { d.tt = new Set(toks(d.kind === 'Key term' ? d.text.split(':')[0] : d.title)); d.tk = toks(d.title + ' ' + d.text); d.tf = {}; d.tk.forEach(w => d.tf[w] = (d.tf[w] || 0) + 1); Object.keys(d.tf).forEach(w => df[w] = (df[w] || 0) + 1); });
  const avg = docs.reduce((n, d) => n + d.tk.length, 0) / Math.max(1, docs.length);
  return PIDX[c.id] = {docs, df, avg, N:docs.length, n:c.lessons.length + c.questions.length};
}
function profSearch(c, query, k){
  const X = profIndex(c), qt = [...new Set(toks(query))]; if (!qt.length) return [];
  const scored = X.docs.map(d => { let s = 0, hit = 0;
    qt.forEach(w => { const f = d.tf[w]; if (!f) return; hit++; const idf = Math.log(1 + (X.N - X.df[w] + 0.5) / (X.df[w] + 0.5)); s += idf * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * d.tk.length / X.avg)); });
    const th = qt.filter(w => d.tt.has(w)).length; return {d, s:s * (d.boost || 1) * (0.5 + hit / qt.length) * (1 + th / qt.length)}; }).filter(x => x.s > 0).sort((a, b) => b.s - a.s);
  const out = [], seen = new Set();
  for (const x of scored) { const key = x.d.kind + (x.d.li ?? 'q' + x.d.qi) + x.d.text.slice(0, 40); if (seen.has(key)) continue; seen.add(key); out.push(x); if (out.length >= (k || 4)) break; }
  return out;
}

const PROF = {cid:null, q:'', res:null};
CV.professor = c => {
  if (PROF.cid !== c.id) Object.assign(PROF, {cid:c.id, q:'', res:null});
  const R = PROF.res, strong = R && R.length && R[0].s > 4;
  const gs = EXAMS[c.id] && c.full ? catGroups(c).filter(g => g.idx.length).map(g => ({g, s:catStats(c, g)})) : [];
  const weak = gs.filter(x => x.s.answered >= 5).sort((a, b) => a.s.acc - b.s.acc)[0];
  const n = nextLesson(c);
  const advice = [
    n === null ? 'You have finished every lesson. Now your job is retrieval: daily review, category practice and timed exams.' : `Your next lesson is <a href="#lesson-${c.slug}-${n}">Lesson ${n + 1}: ${esc(c.lessons[n].title)}</a>. Read it once for the big picture, then do the quick check before you reread.`,
    weak ? `Your weakest category right now is <b>${esc(weak.g.label)}</b> at ${weak.s.acc}%. ${unitsFor(c, weak.g.label).length ? 'It is taught in ' + unitsFor(c, weak.g.label).map(u => `<a href="#lesson-${c.slug}-${firstLessonOfUnit(c, u)}">Unit ${u + 1}</a>`).join(' and ') + '. ' : ''}Reread those lessons, then <button class="link ilink" data-act="practiceCat" data-c="${c.slug}" data-g="${catGroups(c).indexOf(weak.g)}">practice 15 questions in it</button>.`
      : gs.length ? `Once you have answered at least 5 questions in a category, I'll tell you which one needs the most work. ${S.diag[c.id] ? '' : `The <a href="#diagnostic-${c.slug}">diagnostic</a> is the fastest way to find out.`}` : '',
    dueCount(c.id) ? `You have ${dueCount(c.id)} review item${dueCount(c.id) === 1 ? '' : 's'} due in this course. <button class="link ilink" data-act="startReview" data-c="${c.id}">Review them now</button>. Spaced review is how today's learning lasts until test day.` : ''
  ].filter(Boolean);
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p><h1 tabindex="-1">Virtual professor</h1>
  <p class="muted reading">Ask anything about this course. The professor answers from the course's own lessons, worked examples, key terms and practice explanations, and shows you where to read more. It works offline. For questions the course doesn't cover, you can hand the question to a free AI assistant when you're online.</p>
  <section class="band"><h2>Office hours: my advice for you</h2><ul class="list">${advice.map(a => `<li>${a}</li>`).join('')}</ul></section>
  <section class="band" id="ask"><h2>Ask the professor</h2><form data-form="prof" class="row"><label class="sr" for="pq">Your question</label><input id="pq" name="q" maxlength="300" value="${esc(PROF.q)}" placeholder="For example: what is the difference between acceleration and enrichment?" style="flex:3 1 260px" enterkeyhint="search"><button class="btn">Ask</button></form>
  <div class="chips" style="margin-top:10px">${c.lessons.flatMap(l => (l.terms || []).slice(0, 1).map(t => t.t)).slice(0, 6).map(t => `<button class="chip" data-act="profAsk" data-q="What is ${esc(t)}?">What is ${esc(t)}?</button>`).join('')}</div>
  <div id="profans" aria-live="polite">${R ? (R.length ? `${strong ? '' : '<p class="note small">I found only loosely related material in this course. If it doesn\'t answer you, try other words or use Ask AI below.</p>'}
    <div class="row noprint" style="margin:12px 0">${DEV.speech ? `<button class="btn sm quiet" data-act="profListen">${PLAY}Listen to the answer</button>` : ''}</div>
    ${R.map((x, k) => `<article class="ans ${k ? '' : 'top'}"><span class="tag ${x.d.kind === 'Key term' ? 'acad' : ''}">${esc(x.d.kind)}</span>${paras(x.d.text)}<p class="small muted">${x.d.li !== undefined ? `From <a href="#lesson-${c.slug}-${x.d.li}">Lesson ${x.d.li + 1}: ${esc(x.d.title)}</a>` : `From the question bank (${esc(x.d.title)})`}</p></article>`).join('')}
    ${(() => { const qs = R.filter(x => x.d.qi !== undefined).map(x => x.d.qi), more = profSearch(c, PROF.q, 12).filter(x => x.d.qi !== undefined).map(x => x.d.qi); const ids = [...new Set([...qs, ...more])].slice(0, 5);
      return ids.length ? `<p><button class="btn sm" data-act="profPractice" data-c="${c.slug}" data-ids="${ids.join(',')}">Practice ${ids.length} related question${ids.length === 1 ? '' : 's'}</button></p>` : ''; })()}`
    : `<p class="note">This course doesn't cover that directly. Try different words, browse the review below, or ask an AI assistant.</p>`) : ''}
  ${R ? `<details style="margin-top:12px"><summary>Ask AI for a different explanation</summary>${aiPanel(`I am studying ${c.title}. ${PROF.q} Please explain simply with an example.`, 'pai')}</details>` : ''}</div></section>
  <section class="sec band"><h2>Lecture review: every lesson in 60 seconds</h2><p class="muted small">The main idea of each paragraph, the key terms and the objective. Use it to preview a lesson before reading, or to review after. Try to recall each lesson's ideas before you open it.</p>
  ${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => { const base = c.units ? firstLessonOfUnit(c, ui) : 0; return `<h3>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h3>${u.lessons.map((l, k) => { const i = base + k, ideas = keyIdeas(l); return `<details><summary>Lesson ${i + 1}: ${esc(l.title)}${done(c, i) ? ' ✓' : ''}</summary>
    <p class="small" style="margin-top:10px"><b>Objective:</b> ${esc(l.objective)}</p>${ideas.length ? `<ul>${ideas.map(t => `<li>${esc(t)}</li>`).join('')}</ul>` : paras(l.content)}
    ${l.terms && l.terms.length ? `<p class="small"><b>Key terms:</b> ${l.terms.map(t => esc(t.t)).join(' · ')}</p>` : ''}<a class="btn sm quiet" href="#lesson-${c.slug}-${i}">Open the full lesson</a></details>`; }).join('')}`; }).join('')}</section>`;
};
V.professor = () => `<h1 tabindex="-1">Virtual professor</h1><p class="muted reading">Pick a course. The professor answers your questions from that course's lessons, gives you personal study advice, and walks you through every lesson in 60 seconds.</p>
  <div class="grid">${courses.slice().sort((a, b) => !!FULL[b.id] - !!FULL[a.id]).map(c => `<article class="card"><div>${divTag(c)}</div><h3>${esc(c.title)}</h3><p>${FULL[c.id] ? 'Complete course' : 'Starter course'} · ${nLessons(c)} lessons</p><a class="btn quiet" href="#professor-${c.slug}">Ask the professor</a></article>`).join('')}</div>`;
Object.assign(A, {
  profAsk(b){ PROF.q = b.dataset.q; PROF.res = profSearch(byId(PROF.cid), PROF.q); log(`Asked the professor: ${PROF.q.slice(0, 80)}`); redraw(); const a = $('#profans'); if (a) a.scrollIntoView({block:'start'}); },
  profListen(){ if (SPK.on) { speakStop(); return; } speakStart(() => [...document.querySelectorAll('#profans .ans p:not(.small)')]); },
  profPractice(b){ const c = bySlug(b.dataset.c); P = newSession(c.slug, b.dataset.ids.split(',').map(qi => ({c:c.id, qi:+qi}))); location.hash = 'practice-' + c.slug; }
});
document.addEventListener('submit', e => { if (e.target.dataset.form !== 'prof') return; const q = String(new FormData(e.target).get('q') || '').trim(); if (!q) { toast('Type a question first.'); return; }
  A.profAsk({dataset:{q}}); });

/* ---------- Course counselor ---------- */
const GOALS = [
  {id:'teach', label:'Earn my first teaching license', courses:['praxis5752', 'praxis_plt', 'for890', 'praxis5205'], exam:true,
    why:'Most states that use Praxis ask new teachers for a basic skills test (or an approved alternative, such as qualifying ACT or SAT scores), a content test for the subject and grade you will teach, and often a teaching-principles test. Elementary and reading licenses often add a reading test such as Foundations of Reading.'},
  {id:'gifted', label:'Add a gifted education endorsement', courses:['praxis5358'], exam:true, why:'Praxis 5358 is the test many Praxis states use for a gifted and talented endorsement. Some states require coursework or experience instead of, or as well as, a test.'},
  {id:'esol', label:'Teach English learners (ESOL or ESL)', courses:['praxis5362'], exam:true, why:'Praxis 5362 is used by many states for an ESOL or ESL endorsement or license.'},
  {id:'sped', label:'Teach special education', courses:['praxis5355'], exam:true, why:'Praxis 5355 covers foundational special education knowledge. Many states also require a separate test for the specific special education area or a reading test.'},
  {id:'lead', label:'Become a principal or school administrator', courses:['praxis5412', 'leadership'], exam:true, why:'Praxis 5412 is used by many states for school leader or administrator licensure, usually alongside a master\'s degree and years of teaching experience.'},
  {id:'college', label:'Get into college (ACT or SAT)', courses:['sat', 'act', 'publishing'], exam:false, why:'Most colleges accept either the SAT or the ACT, and many are test-optional. Check the admissions page of each college on your list for what it requires and the score range it admits.'},
  {id:'business', label:'Start or grow a creative business', courses:['entrepreneurship', 'music', 'filmmaking', 'ai'], exam:false, why:'These McLearn originals are project-based: you finish with a plan and real work in your portfolio.'},
  {id:'write', label:'Write and publish', courses:['publishing', 'ai'], exam:false, why:'Start with storytelling and publishing, then use AI tools to speed up research and editing, carefully.'},
  {id:'career', label:'Grow at work (leadership, AI, communication)', courses:['leadership', 'ai', 'entrepreneurship'], exam:false, why:'Practical skills you can apply this week, each ending with an applied project.'}
];
const STATES = ['Alabama','Alaska','Arizona','Arkansas','California','Colorado','Connecticut','Delaware','District of Columbia','Florida','Georgia','Hawaii','Idaho','Illinois','Indiana','Iowa','Kansas','Kentucky','Louisiana','Maine','Maryland','Massachusetts','Michigan','Minnesota','Mississippi','Missouri','Montana','Nebraska','Nevada','New Hampshire','New Jersey','New Mexico','New York','North Carolina','North Dakota','Ohio','Oklahoma','Oregon','Pennsylvania','Rhode Island','South Carolina','South Dakota','Tennessee','Texas','Utah','Vermont','Virginia','Washington','West Virginia','Wisconsin','Wyoming','Guam','Puerto Rico','U.S. Virgin Islands'];
/* States widely known to run their own educator test programs for most licenses. Others may too: always confirm. */
const OWN_TESTS = {Arizona:'the AEPA/NES tests', California:'CBEST, CSET and RICA', Florida:'the FTCE tests', Georgia:'the GACE tests', Illinois:'the ILTS tests', Massachusetts:'the MTEL tests', Michigan:'the MTTC tests', 'New York':'the NYSTCE tests', Oklahoma:'the OSAT, OGET and OPTE tests', Texas:'the TExES tests', Washington:'the WEST tests'};
const OFFICIAL = {
  ets:['ETS: find your state\'s Praxis requirements', 'https://praxis.ets.org/state-requirements.html'],
  scores:['ETS: compare Praxis passing scores by state', 'https://praxis.ets.org/scores'],
  act:['ACT: official test information', 'https://www.act.org/'],
  sat:['College Board: official SAT information', 'https://satsuite.collegeboard.org/sat']
};
const CS = {goal:'', state:'', date:'', hours:6};
function courseHours(c){ return Math.round(((c.readMin || 0) + nQuestions(c) * Q_MIN + (EXAMS[c.id] ? examMin(EXAMS[c.id]) * 2 : 0) + (FULL[c.id] ? FULL[c.id].lessons * 25 : 0)) / 60); }
V.counselor = () => {
  const g = GOALS.find(x => x.id === CS.goal), list = g ? g.courses.map(byId).filter(Boolean) : [];
  const hrs = list.reduce((n, c) => n + courseHours(c), 0), weeks = CS.date ? Math.max(0, Math.round(daysUntil(CS.date) / 7)) : null, need = weeks ? Math.ceil(hrs / Math.max(1, weeks)) : null;
  const own = OWN_TESTS[CS.state];
  return `<h1 tabindex="-1">Course counselor</h1><p class="muted reading">Tell me what you're working toward. I'll suggest the courses that fit, estimate the study time, and point you to the official places to confirm what your state or school requires. I can't confirm licensing rules for you: they change, and only your state or school can say for sure.</p>
  <section class="band"><form data-form="counsel" class="form">
    <div style="grid-column:1/-1"><label for="cg">What is your goal?</label><select id="cg" name="goal" required>${opt('', CS.goal, 'Choose a goal')}${GOALS.map(x => opt(x.id, CS.goal, x.label)).join('')}</select></div>
    <div><label for="cst">Where will you use it?</label><select id="cst" name="state">${opt('', CS.state, 'Choose a state or territory')}${STATES.map(s => opt(s, CS.state, s)).join('')}${opt('Outside the U.S.', CS.state, 'Outside the U.S.')}</select></div>
    <div><label for="cdt">Target test or finish date (optional)</label><input id="cdt" name="date" type="date" value="${esc(CS.date)}" min="${localDay()}"></div>
    <div><label for="chr">Hours a week I can study</label><input id="chr" name="hours" type="number" min="1" max="60" value="${esc(CS.hours)}"></div>
    <div style="align-self:end"><button class="btn">Get my recommendation</button></div></form></section>
  ${g ? `<section class="sec band" id="crec" tabindex="-1"><h2>My recommendation</h2><p>${esc(g.why)}</p>
    <ol class="steps">${list.map((c, k) => `<li class="${k ? '' : 'cur'}"><span class="dot">${k + 1}</span><span><b>${esc(c.title)}</b><br><span class="tiny muted">${FULL[c.id] ? 'Complete course' : 'Starter course'} · about ${courseHours(c)} hours with practice</span></span><a class="btn sm quiet" href="#course-${c.slug}">Open</a></li>`).join('')}</ol>
    <p>All together: about <b>${hrs} hours</b> of study. ${need !== null ? (weeks < 1 ? 'Your date is less than a week away: focus on the diagnostic, your weakest category and one timed practice exam.' : `With ${weeks} week${weeks === 1 ? '' : 's'} to go, that is about <b>${need} hours a week</b>${need > CS.hours ? `, more than the ${CS.hours} you have. Consider a later date, or start with the first course only.` : `, which fits the ${CS.hours} you have.`}`) : `At ${CS.hours} hours a week, that is about ${Math.ceil(hrs / Math.max(1, CS.hours))} weeks.`}</p>
    ${g.exam ? `<h3>Confirm with the official sources${CS.state ? ' for ' + esc(CS.state) : ''}</h3>
      ${own ? `<p class="note small">${esc(CS.state)} is known for using its own educator tests (${esc(own)}) for many licenses, so Praxis may not be what you need. Check with the state before you register for anything.</p>` : ''}
      ${CS.state === 'Outside the U.S.' ? '<p class="small">Outside the U.S., teaching requirements are set by each country\'s ministry or licensing body. Praxis scores are sometimes accepted for international schools: ask the school or authority directly.</p>' : ''}
      <ul>${[OFFICIAL.ets, OFFICIAL.scores].map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}
      ${CS.state && CS.state !== 'Outside the U.S.' ? `<li><a href="https://www.google.com/search?q=${encodeURIComponent(CS.state + ' department of education educator certification requirements')}" target="_blank" rel="noopener">Search for the ${esc(CS.state)} educator certification office</a> (look for the official state .gov site)</li>` : ''}</ul>`
      : g.id === 'college' ? `<h3>Official sources</h3><ul>${[OFFICIAL.sat, OFFICIAL.act].map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}</ul>` : ''}
    <p class="tiny muted">Guidance only. McLearn Media is not affiliated with ETS, ACT or College Board, and does not decide eligibility, licensure or admission.</p>
    <div class="row"><button class="btn" data-act="counselSave">Make this my plan</button><a class="btn quiet" href="#testday">Get the test-day toolkit</a></div></section>` : ''}`;
};
document.addEventListener('submit', e => { if (e.target.dataset.form !== 'counsel') return; const d = Object.fromEntries(new FormData(e.target));
  Object.assign(CS, {goal:d.goal, state:d.state, date:d.date, hours:Math.min(60, Math.max(1, +d.hours || 6))}); redraw(); const r = $('#crec'); if (r) { r.scrollIntoView(); r.focus({preventScroll:true}); } });
A.counselSave = () => { const g = GOALS.find(x => x.id === CS.goal); if (!g) return; const rp = S.regionalPlan;
  rp.regionType = g.id === 'college' ? 'admissions' : CS.state === 'Outside the U.S.' ? 'international' : 'us_state';
  rp.jurisdictionName = CS.state && CS.state !== 'Outside the U.S.' ? CS.state : rp.jurisdictionName; rp.targetCredential = g.label;
  rp.bundledCourses = [...new Set([...rp.bundledCourses, ...g.courses.filter(byId)])];
  if (CS.date) { const first = g.courses.map(byId).find(c => c && EXAMS[c.id]); if (first) S.examDate[first.id] = CS.date; }
  if (!S.goals.some(x => x.text === g.label)) S.goals.unshift({id:uid(), text:g.label, due:CS.date || '', done:false, created:new Date().toISOString()});
  log('Counselor plan: ' + g.label + (CS.state ? ', ' + CS.state : '')); save(); toast('Saved to your pathway, goals and study coach.'); location.hash = 'coach'; };

/* ===================== Test-day toolkit, Request a class, Terms of Use, Privacy =====================
   Plain text that McLearn Media can edit here. REQUEST_EMAIL: put the address class requests should go to
   between the quotes. While it is empty, requests are saved on the learner's device and can be copied or shared. */
const REQUEST_EMAIL = 'mclearn2025@gmail.com';
const LEGAL_DATE = 'December 10, 2026';
I.testday = '<rect x="4" y="4" width="16" height="17" rx="2"/><path d="M8 2v4M16 2v4M4 10h16M9 15l2 2 4-4"/>';
I.request = '<path d="M4 4h16v12H8l-4 4z"/><path d="M12 7v6M9 10h6"/>';
I.legal = '<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 12h6M10 16h6"/>';
NAV.push(['testday', 'Test-day toolkit'], ['request', 'Request a class'], ['terms', 'Terms of Use'], ['privacy', 'Privacy']);

/* ---------- Test-day toolkit ---------- */
const STRATEGIES = [
  ['Answer every question', 'Praxis, the ACT and the SAT count only right answers. A wrong answer costs nothing extra, so never leave a question blank. Guess, flag it, and come back if time allows.'],
  ['Read the last line of the question first', 'Long scenario questions bury the actual question at the end. Read it first so you know what to look for, then read the scenario.'],
  ['Predict, then look', 'Before you read the choices, say what the answer should be. Then pick the choice closest to your prediction. This stops tempting wrong answers from steering you.'],
  ['Eliminate', 'Cross out choices that are clearly wrong. Watch for absolute words like always and never, for choices that are true but don\'t answer this question, and for two choices that say the same thing (both are usually wrong).'],
  ['Look for the first or best step', 'Many educator questions ask what to do first or what is most appropriate. Several choices may be good ideas; pick the one that should happen first, follows the law, or centers the student.'],
  ['Keep moving', 'If a question takes more than about twice your per-question time, choose your best guess, flag it and move on. One hard question is worth the same as an easy one.'],
  ['Change an answer only for a reason', 'Change it when you find evidence you misread or misremembered, not because of a vague feeling.'],
  ['Use your checkpoints', 'Know where you should be at each quarter of the time (see the pacing calculator). If you are behind, speed up on long passages, not on short questions.']
];
const CALM = [
  ['Box breathing', 'Breathe in for 4 counts, hold for 4, out for 4, hold for 4. Repeat four times. Slow breathing calms the body\'s stress response within a minute.'],
  ['Write your worries down', 'Before the test, spend about 10 minutes writing what you are worried about. Studies of students before exams found this freed up attention and improved scores for anxious test takers.'],
  ['Call it excitement', 'A racing heart is your body getting ready to perform. Telling yourself "I\'m excited" works better than "calm down" for many people.'],
  ['Reset in the room', 'If your mind goes blank, put the pencil down, take three slow breaths, flag the question and go to the next one. Memory often returns once you settle.'],
  ['Practice under pressure', 'Taking timed full-length practice exams makes the real one feel familiar, which lowers anxiety on the day.']
];
const TESTDAY_CHECK = [
  'One week before: confirm your test date, time and location (or online testing setup) in your official account.',
  'One week before: check the ID rules on the official site. The name on your ID must match your registration exactly.',
  'Two nights before: get a full night of sleep. Sleep two nights out matters as much as the night before.',
  'The day before: light review only. Pack ID, admission ticket if required, approved calculator if allowed, water and a snack for the break.',
  'Online test: run the official equipment check, clear your desk and close other apps.',
  'Test morning: eat a normal breakfast and arrive 30 minutes early, or log in early for online testing.',
  'After the test: write down the topics that felt hardest while they are fresh, in case you retest.'
];
V.testday = () => {
  const ex = courses.filter(c => EXAMS[c.id]), cur = byId(TD.cid) || ex.find(c => prog(c.id).started) || ex[0], E = EXAMS[cur.id];
  const secs = E.sections.filter(s => !s.optional);
  return `<h1 tabindex="-1">Test-day toolkit</h1><p class="muted reading">Strategy, pacing and calm. Knowing the content is most of the work; these habits make sure the score shows it.</p>
  <section class="band"><h2>Pacing calculator</h2><label for="tdc">My test</label><select id="tdc" data-act="tdPick" style="max-width:420px">${ex.map(c => opt(c.id, cur.id, EXAMS[c.id].name)).join('')}</select>
    <table class="stack" style="margin-top:12px"><thead><tr><th>Section</th><th class="num">Questions</th><th class="num">Time</th><th class="num">Per question</th><th>Checkpoints</th></tr></thead><tbody>
    ${secs.map(s => { const per = s.minutes * 60 / s.count; return `<tr><td>${esc(s.name)}</td><td class="num" data-l="Questions">${s.count}</td><td class="num" data-l="Time">${s.minutes} min</td><td class="num" data-l="Per question">${per >= 60 ? Math.floor(per / 60) + ' min ' + Math.round(per % 60) + ' s' : Math.round(per) + ' s'}</td>
      <td data-l="Checkpoints">${[0.25, 0.5, 0.75].map(f => `question ${Math.round(s.count * f)} by ${Math.round(s.minutes * f)} min`).join('; ')}</td></tr>`; }).join('')}</tbody></table>
    <p class="tiny muted">From the official format summaries used for this program's timed exams. Confirm the current format with ${esc(cur.publisher || 'the test publisher')}.</p></section>
  <section class="sec band"><h2>Question strategies</h2>${STRATEGIES.map(([t, d]) => `<details><summary>${esc(t)}</summary><p style="margin-top:10px">${esc(d)}</p></details>`).join('')}</section>
  <section class="sec band"><h2>Calm under pressure</h2>${CALM.map(([t, d]) => `<details><summary>${esc(t)}</summary><p style="margin-top:10px">${esc(d)}</p></details>`).join('')}</section>
  <section class="sec band"><h2>Test-week checklist</h2>${TESTDAY_CHECK.map((t, k) => `<label class="check"><input type="checkbox" data-act="tdCheck" data-k="${k}" ${S.tdChecked[k] ? 'checked' : ''}><span>${esc(t)}</span></label>`).join('')}</section>`;
};
const TD = {cid:null};
Object.assign(A, { tdPick(t){ TD.cid = t.value; redraw(); }, tdCheck(t){ S.tdChecked[t.dataset.k] = t.checked; save(); } });

/* ---------- Request a class ---------- */
const reqText = r => `Class request for McLearn Media Learning Headquarters\n\nClass or exam: ${r.topic}\nType: ${r.kind}\nLevel: ${r.level || 'Not given'}\nDetails: ${r.why || 'None'}\n${r.name ? 'From: ' + r.name + '\n' : ''}${r.contact ? 'Contact: ' + r.contact + '\n' : ''}Date: ${fmtDate(r.date)}`;
V.request = () => `<h1 tabindex="-1">Request a class</h1><p class="muted reading">Tell McLearn Media what you want to learn next: a certification exam, a school subject, a creative skill or a career topic. Requests help decide which courses get built first.</p>
  <section class="band"><form data-form="request" class="form">
    <div style="grid-column:1/-1"><label for="rqt">What class or exam do you want?</label><input id="rqt" name="topic" maxlength="120" required placeholder="For example: Praxis 5205 Teaching Reading, or podcast production"></div>
    <div><label for="rqk">Type</label><select id="rqk" name="kind">${['Certification or exam prep', 'School or college subject', 'Creative skill', 'Career or business skill', 'Other'].map(k => opt(k, '', k)).join('')}</select></div>
    <div><label for="rql">Level</label><select id="rql" name="level">${['', 'Beginner', 'Intermediate', 'Advanced'].map(k => opt(k, '', k || 'Any level')).join('')}</select></div>
    <div style="grid-column:1/-1"><label for="rqw">Anything we should know? (optional)</label><textarea id="rqw" name="why" maxlength="1000" placeholder="Your goal, your test date, the state you're in, what other courses were missing"></textarea></div>
    <div><label for="rqn">Your name (optional)</label><input id="rqn" name="name" maxlength="60" autocomplete="name"></div>
    <div><label for="rqc">Email or phone for a reply (optional)</label><input id="rqc" name="contact" maxlength="100" autocomplete="email"></div>
    <div style="grid-column:1/-1"><button class="btn">${REQUEST_EMAIL ? 'Save and email my request' : 'Save my request'}</button></div></form>
  <p class="tiny muted" style="margin-top:10px">${REQUEST_EMAIL ? 'Your request is saved on this device and opens in your own email app, addressed to McLearn Media. Nothing is sent until you press send there.' : 'Your request is saved on this device. Use Share or Copy below to send it to McLearn Media.'} See the <a href="#privacy">privacy notice</a>.</p></section>
  ${S.requests.length ? `<section class="sec band"><h2>My requests</h2><ul class="list">${S.requests.map(r => `<li><b>${esc(r.topic)}</b> <span class="muted tiny">· ${esc(r.kind)} · ${esc(fmtDate(r.date))}</span>
    <div class="row" style="margin-top:6px">${REQUEST_EMAIL ? `<button class="btn sm quiet" data-act="reqMail" data-id="${esc(r.id)}">Email</button>` : ''}${navigator.share ? `<button class="btn sm quiet" data-act="reqShare" data-id="${esc(r.id)}">Share</button>` : ''}<button class="btn sm quiet" data-act="reqCopy" data-id="${esc(r.id)}">Copy</button><button class="btn sm ghost" data-act="reqDel" data-id="${esc(r.id)}">Delete</button></div></li>`).join('')}</ul></section>` : ''}`;
const reqById = id => S.requests.find(r => r.id === id);
const reqMail = r => { location.href = `mailto:${REQUEST_EMAIL}?subject=${encodeURIComponent('Class request: ' + r.topic)}&body=${encodeURIComponent(reqText(r))}`; };
Object.assign(A, {
  reqMail(b){ const r = reqById(b.dataset.id); if (r) reqMail(r); },
  reqShare(b){ const r = reqById(b.dataset.id); if (r) navigator.share({title:'Class request', text:reqText(r)}).catch(() => {}); },
  reqCopy(b){ const r = reqById(b.dataset.id); if (r) copy(reqText(r), 'Request copied.'); },
  reqDel(b){ ask('Delete this request from this device?', () => { S.requests = S.requests.filter(r => r.id !== b.dataset.id); save(); redraw(); }, 'Delete request'); }
});
document.addEventListener('submit', e => { if (e.target.dataset.form !== 'request') return; const d = Object.fromEntries(new FormData(e.target));
  const r = {id:uid(), topic:String(d.topic).trim(), kind:d.kind, level:d.level, why:String(d.why || '').trim(), name:String(d.name || '').trim(), contact:String(d.contact || '').trim(), date:new Date().toISOString()};
  if (!r.topic) return; S.requests.unshift(r); S.requests = S.requests.slice(0, 50); log('Requested a class: ' + r.topic); save(); redraw(); toast('Request saved. Thank you.'); if (REQUEST_EMAIL) reqMail(r); });

/* ---------- Terms of Use and Privacy ---------- */
const legalPage = (title, intro, items) => `<article class="band reading legal"><h1 tabindex="-1">${title}</h1><p class="muted">Effective ${LEGAL_DATE}</p><p>${intro}</p>${items.map(([h, t]) => `<h2>${h}</h2>${paras(t)}`).join('')}
  <p class="small muted" style="margin-top:20px">See also: <a href="#terms">Terms of Use</a> · <a href="#privacy">Privacy notice</a> · <a href="#request">Request a class</a></p></article>`;
V.terms = () => legalPage('Terms of Use', 'These terms apply to McLearn Media Learning Headquarters (the "app"), a free learning app from McLearn Media. By using the app you agree to them.', [
  ['Educational use', 'The app provides lessons, practice questions, flashcards, study plans and related tools for learning and test preparation. You may use it free for your own learning, and teachers, tutors, schools, districts and other organizations may use it free with their learners, including the class, group and school features and the printable class kit. You may print or save your own portfolio and notes, and teachers may print and copy the class kit for their own teaching. You may not sell, resell or charge for access to McLearn Media content, or republish it as your own.'],
  ['Not affiliated with testing organizations', 'McLearn Media is independent. The app is not affiliated with, endorsed by or sponsored by ETS, Pearson, ACT, Inc. or College Board. Praxis is a registered trademark of ETS. ACT is a registered trademark of ACT Education Corp. SAT is a registered trademark of College Board. These names are used only to describe the tests our courses help you prepare for.\n\nPractice questions are original McLearn Media questions written to match the published topics and format of each test. They are not real test questions.'],
  ['No guarantee of results', 'Practice scores, readiness estimates, diagnostics and study plans are estimates to guide your study. They are not official scores and do not predict or guarantee any result on an official exam, admission decision or license. McLearn Media does not offer a pass guarantee.'],
  ['Not a credential', 'Completing a course or earning a completion record in the app is a personal learning record. It is not a license, certification, endorsement, transcript or academic credit, and should not be presented as one.'],
  ['Check official requirements', 'Test formats, passing scores and licensing rules change and differ by state, country and institution. Always confirm requirements with the official testing organization, your state licensing office or your school. Links to outside sites are provided for convenience; McLearn Media does not control them.'],
  ['Accuracy', 'We work to keep content accurate and up to date, and we review it against official sources. Mistakes can still happen. If you find one, please tell us through Request a class. The app is provided "as is", without warranties of any kind, to the extent the law allows.'],
  ['AI tutor', 'The AI tutor is a study aid. It answers from the course\'s own lessons, either on your device or, if you turn it on, through McLearn\'s free cloud tutor. Its answers can be wrong or incomplete. Check important facts against your lessons and official sources, and do not rely on it for legal, medical or licensing decisions.'],
  ['Optional accounts', 'You can use the app without an account. If you create one, keep your password and recovery codes private. Accounts have no email, so a forgotten password can be reset only with one of your recovery codes. Each account states at sign-up whether the learner is 13 or older; accounts for children under 13 must be set up with a parent, guardian or teacher, and keep the cloud tutor and public portfolio switched off. Teachers, schools and districts are responsible for following their own rules and the laws that apply to them, including any parent consent required for students under 13. Messages in groups must be respectful and must not include personal information. McLearn Media may remove content or accounts that break these terms.'],
  ['Course Completion Records', 'A McLearn Media Course Completion Record shows that the learner completed every lesson of a McLearn Media course, as recorded in their account. It is a record of course completion only. McLearn Media is not an accredited institution, and a completion record is not a professional certification, license, endorsement, transcript or academic credit. Anyone with a record\'s link can view it.'],
  ['AI hand-off', 'Ask AI buttons open a question you typed in an outside service you choose, such as a search engine or an AI assistant. That service\'s own terms and privacy policy apply. AI answers can be wrong; check them against your lessons and official sources.'],
  ['Your content', 'Notes, projects, goals and requests you write stay yours and stay on your device unless you choose to copy, share, print or email them.'],
  ['Acceptable use', 'Please do not copy and resell the course content, try to break the app, or use it to harm others. McLearn Media content is protected by copyright.'],
  ['Young learners', 'Learners under 13 should use the app with a parent, guardian or teacher. The cloud tutor is for ages 13 and up.'],
  ['About the name', 'McLearn Media Learning Headquarters is free and never asks for payment details. It is not affiliated with other similarly named services or apps.'],
  ['Changes', 'We may update the app and these terms. The effective date above shows the latest version. Continuing to use the app after a change means you accept the updated terms.']
]);
V.privacy = () => legalPage('Privacy notice', 'Short version: without an account, your learning data stays on your device and McLearn Media never sees it. If you choose to create a free account or turn on the cloud tutor, only what is described below is stored or sent. We never sell or share it for advertising.', [
  ['What the app stores, and where', 'Your name (if you enter one), progress, practice answers, notes, projects, goals, study plans, flashcard schedule, class requests and settings are saved in your browser\'s local storage on this device. They are not sent to McLearn Media or anyone else. Course files are cached on your device so the app works offline.'],
  ['Optional account', 'If you create a free account, McLearn Media stores your username, display name, a hashed (scrambled) password, and a copy of your learning data so it can sync between your devices. It also keeps whether the account was made for a learner under 13, and your recovery codes as one-way hashes (scrambled, so nobody can read them). It does not ask for an email, phone number or payment details. Groups and classes you join show their members your display name and username; study groups also show your weekly effort, streak and badge count; a class teacher also sees your progress in their assigned courses. Course Completion Records you claim and a portfolio you publish are public to anyone with the link. Accounts for children under 13 cannot publish a portfolio. You can unpublish your portfolio, leave groups and delete your whole account at any time from the Account page, which removes this data from our database.'],
  ['AI tutor', 'The tutor works offline from the course content. If your browser has a built-in AI model, it runs on your device and nothing is sent. If you turn on the free cloud tutor (ages 13 and up; it stays off for accounts made for children under 13), your question and the related lesson text are sent to McLearn\'s server and processed by Cloudflare Workers AI to write the answer. Before anything is sent to the AI, the server removes personal details it can recognize, such as email addresses, phone numbers, street addresses and long ID numbers, and a safety filter answers clearly unsafe requests itself without calling the AI. McLearn Media does not store your questions or the answers. A daily count per network is kept for one day to stay inside the free limits. Voice answers use your browser\'s speech recognition, which in some browsers (such as Chrome) sends audio to the browser maker to turn it into text.'],
  ['Videos', 'Lesson videos are hosted on YouTube and load only when you press play, using YouTube\'s privacy-enhanced mode. YouTube\'s privacy policy applies once a video plays.'],
  ['Visit counting', 'To see how many people use the app, McLearn Media uses Cloudflare Web Analytics, a free, privacy-first visit counter from our web host. It sets no cookies, does not use local storage, does not fingerprint your device and does not follow you across other websites. It counts page views and records general information such as the page visited, the referring site, browser type, country and page load speed. McLearn Media only sees totals, never who you are, and it never sees your learning data. A browser that blocks the counter still works normally.'],
  ['What we do not do', 'The app does not use advertising, tracking cookies or advertising trackers, and it does not sell your information or collect payment information.'],
  ['Hosting', 'The app is delivered by our web host, Cloudflare. Like any website host, it processes technical information such as your IP address and browser type to deliver the pages and protect the site from attacks. See Cloudflare\'s privacy policy for details.'],
  ['When you choose to share', 'Information leaves your device only when you choose: downloading or copying a backup, printing your portfolio, sharing or emailing a class request, or opening Ask AI in an outside service. Those services handle the information under their own privacy policies.'],
  ['Your control', 'You can view and change everything you entered inside the app. To delete it from this device, use Settings, then Erase everything, or clear this site\'s data in your browser. To delete your account and its cloud copy, use Account, then Delete my account. Without an account we never receive your data and cannot recover it for you: keep a backup if it matters to you.'],
  ['Children', 'Learners under 13 should use the app with a parent, guardian or teacher, and should create an account only with their permission. Accounts collect no email or contact details. When an account is made for a child under 13, the cloud tutor and public portfolio stay switched off and the account cannot become a teacher account. A parent or teacher can delete a child\'s account at any time from the Account page, or ask us through Request a class.'],
  ['Contact and changes', 'Questions about privacy can be sent through Request a class. If this notice changes, the effective date above will change too.']
]);

/* ===================== Learning science layer (makeover round 2) =====================
   Each tool here applies a well-studied way of learning:
   - Advance organizer and pretesting: preview the main ideas, and try questions before reading.
   - Free recall ("explain it back") and elaborative questions after reading.
   - Unit quizzes from the lesson quick checks, scheduled for spaced retrieval.
   - Interleaved practice that mixes categories, which helps learners tell problem types apart.
   - Error log and confidence calibration, so learners see why they miss questions and when they are overconfident.
   - A printable study guide and a personal completion record. */
const ERR = [['know', 'I didn\'t know the content', 'Reread the lesson behind it and add the key term to your flashcards. Content gaps close with study, then spaced review.'],
  ['misread', 'I misread the question', 'Read the last line of the question first, and underline words like NOT, FIRST, MOST and EXCEPT before you look at the choices.'],
  ['two', 'I narrowed it to two and picked wrong', 'Ask which choice answers exactly what was asked, happens first, or follows the law or policy. Compare the two choices word by word.'],
  ['slip', 'Careless slip', 'Slow down on the final check: predict the answer before reading choices, then confirm your pick matches your prediction.'],
  ['rush', 'I rushed or ran out of time', 'Use the pacing checkpoints in the test-day toolkit and practice timed sets.']];

/* ---------- Lessons: preview before, recall after ---------- */
const _lesson = V.lesson;
V.lesson = (c, i) => {
  const html = _lesson(c, i), l = c.lessons[i], key = c.id + ':' + i, ideas = keyIdeas(l), r = S.recall[key];
  const pre = ideas.length > 2 ? `<section class="band reading preview noprint"><details ${done(c, i) ? '' : 'open'}><summary><b>Lesson in 60 seconds</b> <span class="muted small">· preview the main ideas before you read</span></summary>
    <ul style="margin-top:10px">${ideas.map(t => `<li>${esc(t)}</li>`).join('')}</ul>
    ${l.quiz && l.quiz.length ? `<p class="small">Try the quick check <i>before</i> you read: <a href="#qc" data-act="jump" data-id="qc">go to the quick check</a>. Guessing first, even wrongly, helps you notice and remember the answers when you meet them in the lesson.</p>` : ''}</details></section>` : '';
  const post = ideas.length > 2 ? `<section class="band reading recall noprint" id="recall"><h2>Explain it back</h2>
    <p>Close the lesson in your mind and write the main ideas from memory, in your own words. Recalling is harder than rereading, and that effort is what makes it stick.</p>
    <label class="sr" for="rc">What I remember from this lesson</label><textarea id="rc" data-recall="${esc(key)}" maxlength="4000" placeholder="Write what you remember, without looking back.">${esc(r ? r.text : '')}</textarea>
    <div class="row" style="margin-top:8px"><button class="btn sm" data-act="recallCheck" data-c="${c.id}" data-i="${i}">Check against the main ideas</button></div>
    ${r && r.checked ? `<div class="ok" style="margin-top:12px"><p class="small" style="margin-top:0"><b>Tick each idea you got.</b> Missed ideas are your study list.</p>${ideas.map((t, k) => `<label class="check"><input type="checkbox" data-act="recallTick" data-key="${esc(key)}" data-k="${k}" ${r.got && r.got.includes(k) ? 'checked' : ''}><span>${esc(t)}</span></label>`).join('')}
      <p class="small" style="margin-bottom:0">${r.got ? `You recalled ${r.got.length} of ${ideas.length}.` : ''} ${r.got && r.got.length < ideas.length ? 'Reread the parts you missed, then try again tomorrow.' : ''}</p></div>` : ''}
    <h3>Think deeper</h3><ul class="small"><li>Why is this true, and what would happen if it were ignored? Answer in one or two sentences.</li><li>How does this connect to a lesson you finished earlier?</li><li>Describe a real situation where you would use this. ${c.division === 'academic' ? 'Test questions are often written as exactly that kind of scenario.' : ''}</li></ul></section>` : '';
  return html.replace('<article class="band reading">', pre + '<article class="band reading">').replace('<section class="band reading"><h2>My notes</h2>', post + '<section class="band reading"><h2>My notes</h2>');
};
document.addEventListener('input', e => { const k = e.target.dataset.recall; if (!k) return; S.recall[k] = {...(S.recall[k] || {}), text:e.target.value, d:Date.now()}; clearTimeout(noteTimer); noteTimer = setTimeout(save, 400); });
A.recallTick = t => { const r = S.recall[t.dataset.key]; if (!r) return; const k = +t.dataset.k;
  r.got = (r.got || []).filter(x => x !== k); if (t.checked) r.got.push(k); save(); redraw(); };
A.recallCheck = b => { const key = b.dataset.c + ':' + b.dataset.i, t = ($('#rc') || {}).value || '';
  if (t.trim().length < 20) { toast('Write what you remember first. A few sentences is enough.'); $('#rc').focus(); return; }
  S.recall[key] = {...(S.recall[key] || {}), text:t, checked:true, got:(S.recall[key] && S.recall[key].got) || [], d:Date.now()};
  log('Explained back: ' + byId(b.dataset.c).lessons[+b.dataset.i].title); save(); redraw(); const r = $('#recall .ok'); if (r) r.scrollIntoView({block:'nearest'}); };

/* ---------- Error log: why did you miss it? (practice only, not timed exams) ---------- */
A.errWhy = b => { const it = P && P.list[P.i]; if (!it) return; S.errs[`${it.c}|${it.qi}`] = {r:b.dataset.r, d:Date.now()}; save();
  document.querySelectorAll('.why [data-r]').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.r === b.dataset.r)));
  const tip = document.querySelector('.why .tip'), e = ERR.find(x => x[0] === b.dataset.r); if (tip && e) tip.textContent = e[2]; };

/* ---------- Interleaved practice and unit quizzes ---------- */
Object.assign(A, {
  practiceMix(b){ const c = bySlug(b.dataset.c), gs = catGroups(c).filter(g => g.idx.length).map(g => shuffle(g.idx)), out = [];
    while (out.length < 20 && gs.some(g => g.length)) gs.forEach(g => { if (g.length && out.length < 20) out.push(g.shift()); });
    P = newSession(c.slug, out.map(qi => ({c:c.id, qi}))); const h = '#practice-' + c.slug; if (location.hash === h) redraw(); else location.hash = h; },
  unitQuiz(b){ const c = bySlug(b.dataset.c), u = +b.dataset.u, from = firstLessonOfUnit(c, u), keys = [];
    c.units[u].lessons.forEach((l, k) => (l.quiz || []).forEach((_, n) => keys.push(`l|${c.id}|${from + k}|${n}`)));
    const items = shuffle(keys.map(srsItem).filter(Boolean));
    RV = {cid:c.id, list:items.map(x => ({...x, order:choiceOrder(x.q)})), i:0, shown:false, picked:null, right:0, again:0, done:!items.length, title:`Unit ${u + 1} quiz`};
    if (location.hash === '#review') render(); else location.hash = 'review'; }
});

/* ---------- Printable study guide ---------- */
CV.guide = c => `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a></p><div class="sech"><div><h1 tabindex="-1">${esc(c.title)}: study guide</h1><p>Every lesson's objective, main ideas and key terms in one place.</p></div>
  <div class="row noprint"><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note small">Use it actively: cover the main ideas and try to recall them from each objective, then check. Rereading alone feels productive but builds less memory than recalling.</p>
  ${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => { const base = c.units ? firstLessonOfUnit(c, ui) : 0; return `<section class="band guide"><h2>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h2>${u.summary ? `<p class="muted">${esc(u.summary)}</p>` : ''}
    ${u.lessons.map((l, k) => { const ideas = keyIdeas(l, 8); return `<h3>${base + k + 1}. ${esc(l.title)}</h3><p class="small"><b>Objective:</b> ${esc(l.objective)}</p>${ideas.length ? `<ul>${ideas.map(t => `<li>${esc(t)}</li>`).join('')}</ul>` : paras(l.content)}
      ${l.terms && l.terms.length ? `<dl class="gloss">${l.terms.map(t => `<dt>${esc(t.t)}</dt><dd>${esc(t.d)}</dd>`).join('')}</dl>` : ''}`; }).join('')}</section>`; }).join('')}
  <p class="tiny muted">McLearn Media study guide. Independent study material, not affiliated with or endorsed by ${esc(c.publisher || 'any testing organization')}.</p>`;

/* ---------- Personal completion record (printable) ---------- */
CV.certificate = c => { if (!isDone(c)) return `<div class="band"><h1 tabindex="-1">Completion record</h1><p>Finish all ${nLessons(c)} lessons in ${esc(c.title)} to print your personal completion record.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const ds = c.lessons.map((_, i) => S.lessonDates[c.id + ':' + i]).filter(Boolean).sort(), best = S.examHistory.filter(h => h.course === c.id && !h.half).map(h => pct(h.score, h.total));
  return `<div class="row noprint" style="justify-content:flex-end;margin-bottom:12px"><button class="btn" data-act="print">Print or save PDF</button></div>
  <div class="cert"><p class="small">McLearn Media Learning Headquarters</p><h1 tabindex="-1">Course Completion Record</h1><p>This records that</p><p class="cname">${esc(S.name || 'Learner')}</p>
  <p>completed all ${nLessons(c)} lessons of</p><p class="ctitle">${esc(c.title)}</p>
  <p class="small">${ds.length ? `Studied ${esc(fmtDate(ds[0]))} to ${esc(fmtDate(ds[ds.length - 1]))}. ` : ''}${best.length ? `Best full-length practice exam: ${Math.max(...best)}%. ` : ''}About ${fmtMin(c.readMin)} of lessons.</p>
  <p class="tiny muted">A personal learning record kept on the learner's own device. It is not a license, certification, endorsement, transcript or academic credit, and it is not issued or endorsed by ${esc(c.publisher || 'any testing or licensing organization')}.</p></div>`; };

/* ---------- Course page: add the round-2 tools to the study tools band ---------- */
const _course2 = V.course;
V.course = c => { const html = _course2(c), ex = !!EXAMS[c.id] && c.full && catGroups(c).filter(g => g.idx.length).length > 1;
  const extra = `<h3>Learn it deeper</h3><div class="row">
    ${ex ? `<button class="btn sm" data-act="practiceMix" data-c="${c.slug}">Interleaved set: 20 questions mixing every category</button>` : ''}
    <a class="btn sm quiet" href="#guide-${c.slug}">Printable study guide</a>${isDone(c) ? `<a class="btn sm quiet" href="#certificate-${c.slug}">My completion record</a>` : ''}</div>
    ${c.units && c.units.some(u => u.lessons.some(l => l.quiz && l.quiz.length)) ? `<h3>Unit quizzes</h3><p class="muted small">Quick checks from a whole unit, mixed up. Take one a few days after finishing a unit: spaced retrieval beats rereading.</p><div class="row">${c.units.map((u, k) => `<button class="btn sm quiet" data-act="unitQuiz" data-c="${c.slug}" data-u="${k}" title="${esc(u.title)}">Unit ${k + 1}</button>`).join('')}</div>` : ''}</section>`;
  return html.replace(/(<section class="band tools">[\s\S]*?)<\/section>/, (m, a) => a + extra); };

/* ---------- Insights: calibration and error patterns ---------- */
const _insights = V.insights;
V.insights = () => { const html = _insights(); if (html.includes('role="status"')) return html;
  const sure = S.conf.filter(x => x.sure), guess = S.conf.filter(x => !x.sure), acc = a => a.length ? pct(a.filter(x => x.ok).length, a.length) : null;
  const errs = Object.values(S.errs), counts = ERR.map(([k, t, tip]) => ({k, t, tip, n:errs.filter(e => e.r === k).length})).filter(x => x.n).sort((a, b) => b.n - a.n);
  const cal = S.conf.length >= 10 ? `<p>When you said <b>"I know this"</b>, you were right <b>${acc(sure) ?? '–'}%</b> of the time (${sure.length} answers). When you said <b>"I'd be guessing"</b>, you were right <b>${acc(guess) ?? '–'}%</b> (${guess.length} answers).</p>
    <p class="small">${acc(sure) !== null && acc(sure) < 80 ? '<b>Watch for overconfidence.</b> Some things you feel sure about are wrong. Those are the most dangerous misses on test day, so review them first and read explanations even when you get a question right.' : acc(sure) !== null ? 'Your confidence is well calibrated: when you feel sure, you are usually right.' : ''}
    ${acc(guess) !== null && acc(guess) >= 60 ? ' You know more than you think when guessing; trust your first reasoned pick.' : ''}</p>` : `<p class="muted">Tap "I know this" or "I'd be guessing" before answering practice questions. After 10 answers, you'll see how well your confidence matches your accuracy.</p>`;
  return html + `<section class="sec two"><div class="band"><h2>Confidence check</h2>${cal}</div>
    <div class="band"><h2>Why I miss questions</h2>${counts.length ? `<ul class="list">${counts.map(x => `<li><b>${esc(x.t)}</b>: ${x.n}<br><span class="small muted">${esc(x.tip)}</span></li>`).join('')}</ul>` : '<p class="muted">After a wrong practice answer, tap the reason you missed it. Your pattern and what to do about it appear here.</p>'}</div></section>
    <section class="sec band"><h2>How McLearn helps you remember</h2><ul class="small">
    <li><b>Retrieval practice:</b> quick checks, flashcards, unit quizzes and "explain it back" make you pull ideas from memory, which strengthens them far more than rereading.</li>
    <li><b>Spacing:</b> daily review brings each item back just as you are about to forget it, at longer and longer gaps.</li>
    <li><b>Interleaving:</b> mixed sets make you decide what kind of question each one is, as the real test does.</li>
    <li><b>Feedback and reflection:</b> every answer is explained, and the error log and confidence check show your patterns.</li>
    <li><b>Preview and elaboration:</b> "Lesson in 60 seconds" and "Think deeper" connect new ideas to what you already know.</li></ul></section>`; };

function scienceAfterRender(){
  const fb = document.querySelector('#main .qbox .fb.bad'), next = document.getElementById('nextq');
  if (fb && next && P && !P.exam && /^#practice-/.test(location.hash) && !fb.querySelector('.why')) {
    const it = P.list[P.i], cur = S.errs[`${it.c}|${it.qi}`], e = cur && ERR.find(x => x[0] === cur.r);
    next.insertAdjacentHTML('beforebegin', `<div class="why noprint" role="group" aria-label="Why did you miss it?"><p class="small" style="margin:0 0 6px"><b>Why did you miss it?</b> <span class="muted">Optional. It builds your error log.</span></p><div class="row">${ERR.map(([k, t]) => `<button class="chip" data-act="errWhy" data-r="${k}" aria-pressed="${!!cur && cur.r === k}">${esc(t)}</button>`).join('')}</div><p class="small tip" style="margin:8px 0 12px">${e ? esc(e[2]) : ''}</p></div>`);
  }
  if (location.hash === '#review' && RV && RV.title && !RV.done) { const h = document.querySelector('#main h1'); if (h && !h.dataset.t) { h.dataset.t = 1; h.textContent = RV.title; } }
}

/* ===================== Quality and accessibility (quality.js) =====================
   Added after science.js by buildpage.py. Holds:
   - Accessibility helpers (WCAG 2.2 AA): focus kept in place after an answer, arrow keys in answer groups,
     timed-exam warnings for screen readers, extended exam time, extra text spacing, underlined links.
   - Report a problem (see REPORT_KINDS below).
   - Step-by-step solutions (questions with a "steps" list) and the course glossary (#glossary-<slug>). */

/* ---------- Focus: put keyboard and screen reader users back where they were after a screen redraw ---------- */
function focusSig(el){
  if (!el || el === document.body || !el.dataset) return null;
  const d = {...el.dataset}; if (!Object.keys(d).length) return null;
  return {tag:el.tagName, d};
}
function refocus(sig){
  if (!sig) return;
  const same = [...document.querySelectorAll(`#main ${sig.tag}[data-act]`)].find(e => Object.keys(sig.d).every(k => e.dataset[k] === sig.d[k]));
  if (same && !same.disabled) { same.focus({preventScroll:true}); return; }
  const box = same && same.closest('.band, .qbox'), fb = box && box.querySelector('.fb');
  const target = fb || document.getElementById('nextq');
  if (target) { if (!target.hasAttribute('tabindex') && !/BUTTON|A/.test(target.tagName)) target.setAttribute('tabindex', '-1'); target.focus({preventScroll:true}); }
}

/* ---------- Arrow keys move between answer choices in a radio group (timed exams) ---------- */
document.addEventListener('keydown', e => {
  const g = e.target.closest && e.target.closest('[role=radiogroup]'); if (!g || e.altKey || e.ctrlKey || e.metaKey) return;
  const d = {ArrowDown:1, ArrowRight:1, ArrowUp:-1, ArrowLeft:-1}[e.key]; if (!d) return;
  const r = [...g.querySelectorAll('[role=radio]')], i = r.indexOf(e.target); if (i < 0) return;
  e.preventDefault(); e.stopImmediatePropagation(); r[(i + d + r.length) % r.length].click();
}, true);

/* ---------- Timed exams: spoken warnings, and extended time for learners who need it ---------- */
const EXT_TIME = [[1, 'Standard time'], [1.25, 'Time and a quarter (1.25×)'], [1.5, 'Time and a half (1.5×)'], [2, 'Double time (2×)']];
const extTime = () => EXT_TIME.some(x => x[0] === S.extTime) ? S.extTime : 1;
let examWarned = '';
setInterval(() => {
  if (!P || !P.exam || P.done || typeof secLeft !== 'function') return;
  const t = secLeft(), key = P.exam.sec + ':' + (t <= 60 ? 1 : t <= 300 ? 5 : 0);
  if ((t <= 300 && t > 295) || (t <= 60 && t > 55)) { if (examWarned !== key) { examWarned = key; toast(t <= 60 ? 'One minute left in this section.' : 'Five minutes left in this section.'); } }
}, 1000);

/* ---------- Reading settings: extra text spacing (WCAG 1.4.12) and underlined links ---------- */
function applyA11y(){
  const d = document.documentElement;
  d.classList.toggle('spacious', !!S.spacious);
  d.classList.toggle('ulinks', !!S.ulinks);
}
Object.assign(A, {
  extTime(t){ S.extTime = +t.value; save(); toast(S.extTime === 1 ? 'Timed exams use the standard time.' : `Timed exams now give ${S.extTime}× the standard time.`); },
  spacious(t){ S.spacious = t.checked; save(); applyA11y(); },
  ulinks(t){ S.ulinks = t.checked; save(); applyA11y(); }
});
const a11ySettings = () => `<section class="band" id="a11y"><h2>Accessibility</h2>
  ${typeof langSetting === 'function' ? langSetting() : ''}
  <p class="muted small">These settings stay on this device. The app also follows your device's own settings for text size, dark mode, reduced motion, high contrast and screen readers.</p>
  <div class="form"><div><label for="extTime">Extra time on timed exams</label><select id="extTime" data-act="extTime">${EXT_TIME.map(([v, t]) => opt(v, extTime(), t)).join('')}</select>
  <p class="tiny muted" style="margin-top:6px">Use this if you have, or plan to request, testing accommodations. The real test gives extra time only when the testing company approves it, so practice at the time you will actually get.</p></div></div>
  <label class="check"><input type="checkbox" data-act="spacious" ${S.spacious ? 'checked' : ''}><span><b>Extra text spacing</b><br><span class="muted small">More space between lines, words and letters. Helpful for dyslexia and low vision.</span></span></label>
  <label class="check"><input type="checkbox" data-act="ulinks" ${S.ulinks ? 'checked' : ''}><span><b>Underline all links</b><br><span class="muted small">Makes links easy to spot without relying on color.</span></span></label>
  <p class="small" style="margin-top:10px">Keyboard: Tab moves between controls, Enter or Space presses a button, A to D answers a practice question, arrow keys move between answer choices and between timed-exam questions, and Escape closes menus and dialogs. Something hard to use? <a href="#request">Tell us</a> or use Report a problem.</p></section>`;

function qualityAfterRender(){
  applyA11y();
  const h = location.hash.slice(1) || 'home';
  if (h === 'preferences' && !document.getElementById('a11y')) { const dv = [...document.querySelectorAll('#main h2')].find(x => x.textContent === 'This device'), sec = dv && dv.closest('section'); if (sec) sec.insertAdjacentHTML('afterend', a11ySettings()); else $('#main').insertAdjacentHTML('beforeend', a11ySettings()); }
  if (typeof reportAfterRender === 'function') reportAfterRender();
  if (typeof studyAfterRender === 'function') studyAfterRender();
}

/* ===================== Report a problem =====================
   Free and simple: the report is saved on the learner's device and opens in their own email app,
   addressed to REQUEST_EMAIL (info.js) and filled in. Nothing is sent until the learner presses send. */
const REPORT_KINDS = ['The marked answer is wrong', 'Two answers could be right', 'The explanation does not match the answer', 'Typo, unclear wording or a missing word', 'A link does not work', 'Hard to use with my device, screen reader or keyboard', 'Translation (Spanish wording)', 'Something else'];
const reportList = () => Array.isArray(S.reports) ? S.reports : (S.reports = []);
function reportBtn(where, data){
  const attrs = Object.entries(data).map(([k, v]) => `data-${k}="${esc(v)}"`).join(' ');
  return `<button class="rpt noprint" data-act="report" data-where="${where}" ${attrs}>Report a problem${where === 'lesson' ? ' with this lesson' : ' with this question'}</button>`;
}
function reportTarget(b){
  const c = byId(b.dataset.c); if (!c) return null;
  const d = b.dataset, L = ['Course: ' + c.title];
  const qText = q => { L.push('Question: ' + q.q); q.choices.forEach((ch, n) => L.push(`  ${'ABCDE'[n]}. ${ch}${n === q.answer ? '   <- marked correct' : ''}`)); };
  if (d.where === 'lesson') { const l = c.lessons[+d.i]; L.push(`Lesson ${+d.i + 1}: ${l ? l.title : ''}`); }
  if (d.where === 'bank') { const q = c.questions[+d.qi]; if (!q) return null; L.push(`Practice question #${+d.qi + 1}${q.category ? ' (' + q.category + ')' : ''}`); qText(q); }
  if (d.where === 'quiz') { const l = c.lessons[+d.i], q = l && l.quiz && l.quiz[+d.k]; if (!q) return null; L.push(`Lesson ${+d.i + 1} quick check, question ${+d.k + 1}: ${l.title}`); qText(q); }
  return {c, text:L.join('\n'), label:d.where === 'lesson' ? 'lesson' : 'question'};
}
const reportMail = r => { if (REQUEST_EMAIL) location.href = `mailto:${REQUEST_EMAIL}?subject=${encodeURIComponent('Problem report: ' + r.course + ' (' + r.kind + ')')}&body=${encodeURIComponent(reportText(r))}`; };
const reportText = r => `Problem: ${r.kind}\n\n${r.where}\n\nWhat I noticed:\n${r.note || '(no details given)'}\n\nPage: ${r.page}\nReported: ${new Date(r.date).toLocaleString()}\nSent from McLearn Media Learning Headquarters.`;
function reportDialog(b){
  const t = reportTarget(b); if (!t) return;
  const m = document.createElement('div'); m.className = 'modal';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="rpth"><h2 id="rpth">Report a problem with this ${t.label}</h2>
    <p class="small muted">Thank you. Reports help us fix mistakes quickly. ${REQUEST_EMAIL ? 'Your report is saved on this device and opens in your email app, ready to send to McLearn Media. Nothing is sent until you press send.' : 'Your report is saved on this device.'}</p>
    <form class="form" data-rpt><div style="grid-column:1/-1"><label for="rptk">What is wrong?</label><select id="rptk" name="kind">${REPORT_KINDS.map(k => `<option>${esc(k)}</option>`).join('')}</select></div>
    <div style="grid-column:1/-1"><label for="rptn">Details (optional)</label><textarea id="rptn" name="note" maxlength="2000" placeholder="For example: I think C is also correct because…"></textarea></div>
    <div class="row" style="grid-column:1/-1"><button class="btn">${REQUEST_EMAIL ? 'Save and email report' : 'Save report'}</button><button class="btn quiet" type="button" data-n>Cancel</button></div></form>
    <p class="tiny muted">Please don't include private information. See the <a href="#privacy">privacy notice</a>.</p></div>`;
  const close = () => { m.remove(); document.removeEventListener('keydown', key, true); if (document.body.contains(b)) b.focus(); };
  const key = e => { if (e.key === 'Escape') { e.stopPropagation(); close(); }
    if (e.key === 'Tab') { const f = [...m.querySelectorAll('select,textarea,button,a[href]')], first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); } } };
  m.addEventListener('click', e => { if (e.target === m || e.target.closest('[data-n]')) close(); });
  m.querySelector('form').addEventListener('submit', e => { e.preventDefault(); e.stopPropagation(); const fd = new FormData(e.target);
    const r = {id:uid(), course:t.c.title, kind:String(fd.get('kind')), note:String(fd.get('note') || '').trim(), where:t.text, page:location.hash || '#home', date:new Date().toISOString()};
    reportList().unshift(r); S.reports = S.reports.slice(0, 100); log('Reported a problem: ' + r.kind); save(); close(); toast('Report saved. Thank you.'); reportMail(r); });
  document.addEventListener('keydown', key, true); document.body.appendChild(m); m.querySelector('select').focus();
}
Object.assign(A, {
  report(b){ reportDialog(b); },
  rptMail(b){ const r = reportList().find(x => x.id === b.dataset.id); if (r) reportMail(r); },
  rptCopy(b){ const r = reportList().find(x => x.id === b.dataset.id); if (r) copy(reportText(r), 'Report copied.'); },
  rptDel(b){ ask('Delete this report from this device?', () => { S.reports = reportList().filter(x => x.id !== b.dataset.id); save(); redraw(); }, 'Delete report'); }
});
function reportAfterRender(){
  const h = location.hash.slice(1), main = $('#main'); let m;
  if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1]) && bySlug(m[1]).full) {
    const c = bySlug(m[1]), i = +m[2], art = main.querySelector('article.reading');
    if (art && !art.querySelector('.rpt[data-where=lesson]')) art.insertAdjacentHTML('beforeend', `<p style="margin:6px 0 0">${reportBtn('lesson', {c:c.id, i})}</p>`);
    main.querySelectorAll('#qc > .band').forEach((box, k) => { if (!box.querySelector('.rpt')) box.insertAdjacentHTML('beforeend', reportBtn('quiz', {c:c.id, i, k})); });
  }
  if (/^practice-/.test(h) && P && !P.exam && !P.done && P.list && P.list[P.i]) {
    const it = P.list[P.i], opts = main.querySelector('.qbox .opts');
    if (opts && !main.querySelector('.qbox .rpt')) (main.querySelector('.qbox .fb') || opts).insertAdjacentHTML('afterend', reportBtn('bank', {c:it.c, qi:it.qi}));
  }
  if (h === 'request' && reportList().length && !document.getElementById('myreports')) main.insertAdjacentHTML('beforeend', `<section class="sec band" id="myreports"><h2>My problem reports</h2><p class="muted small">Saved on this device. Email or copy one again if it didn't send.</p><ul class="list">${reportList().map(r => `<li><b>${esc(r.kind)}</b> <span class="muted tiny">· ${esc(r.course)} · ${esc(fmtDate(r.date))}</span>${r.note ? `<p class="small" style="margin:4px 0">${esc(r.note)}</p>` : ''}
    <div class="row" style="margin-top:6px">${REQUEST_EMAIL ? `<button class="btn sm quiet" data-act="rptMail" data-id="${esc(r.id)}">Email</button>` : ''}<button class="btn sm quiet" data-act="rptCopy" data-id="${esc(r.id)}">Copy</button><button class="btn sm ghost" data-act="rptDel" data-id="${esc(r.id)}">Delete</button></div></li>`).join('')}</ul></section>`);
}

/* ===================== Step-by-step solutions =====================
   Questions with a "steps" list (from src<test>/steps*.py) show a worked solution under the explanation. */
function solveHTML(q){
  if (!q) return '';
  /* q.whyNot = [[wrong choice text, why it is wrong], ...] (from src<tag>/why*.py). Keyed by choice text, so it stays
     right when choices are shuffled on screen. */
  const wn = Array.isArray(q.whyNot) ? q.whyNot.filter(x => x && x[1]) : [];
  const why = wn.length ? `<div class="whynot"><p class="small" style="margin:0 0 4px"><b>Why the other choices are wrong</b></p><ul class="small" lang="en">${wn.map(([ch, w]) => `<li><i>${esc(ch)}</i>: ${esc(w)}</li>`).join('')}</ul></div>` : '';
  if (!Array.isArray(q.steps) || !q.steps.length) return why;
  return why + `<details class="steps-sol"><summary>Show the step-by-step solution</summary><ol>${q.steps.map(s => `<li>${esc(s)}</li>`).join('')}</ol></details>`;
}

/* ===================== Glossary and printable practice pack (offline and paper use) =====================
   #glossary-<slug>: every key term in the course, A to Z, searchable, each linked to its lesson.
   #printset-<slug>: a printable practice set with an answer key (explanations and worked steps) at the end. */
function glossaryTerms(c){
  const seen = new Map();
  c.lessons.forEach((l, i) => (l.terms || []).forEach(t => { const k = String(t.t || '').trim().toLowerCase(); if (k && !seen.has(k)) seen.set(k, {t:String(t.t).trim(), d:t.d, i, lesson:l.title}); }));
  return [...seen.values()].sort((a, b) => a.t.localeCompare(b.t, undefined, {sensitivity:'base'}));
}
const glossLetter = t => { const ch = t.t.normalize('NFD').replace(/[^A-Za-z0-9]/g, '').charAt(0).toUpperCase(); return /[A-Z]/.test(ch) ? ch : '#'; };
CV.glossary = c => {
  const terms = glossaryTerms(c), groups = {};
  terms.forEach(t => (groups[glossLetter(t)] = groups[glossLetter(t)] || []).push(t));
  const letters = Object.keys(groups).sort();
  return `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a></p><div class="sech"><div><h1 tabindex="-1">${esc(c.title)}: glossary</h1><p>${terms.length} key terms from the course, A to Z. Each one links to the lesson that teaches it.</p></div>
    <div class="row noprint"><button class="btn quiet" data-act="print">Print or save PDF</button><a class="btn quiet" href="#guide-${c.slug}">Study guide</a></div></div>
    ${terms.length ? `<div class="noprint" style="margin:10px 0 16px"><label for="glq">Find a term</label><input id="glq" type="search" data-gloss autocomplete="off" placeholder="Type a word, such as ${esc(terms[Math.floor(terms.length / 2)].t)}">
    <p class="small muted" id="glcount" aria-live="polite" style="margin-top:6px"></p>
    <nav aria-label="Glossary letters" class="row" style="gap:4px;margin-top:8px">${letters.map(L => `<a class="btn sm quiet" href="#glossary-${c.slug}" data-act="jump" data-id="gl-${L}" aria-label="Terms starting with ${L === '#' ? 'a number' : L}">${L}</a>`).join('')}</nav></div>
    ${letters.map(L => `<section class="band guide glgroup" id="gl-${L}"><h2>${L}</h2><dl class="gloss">${groups[L].map(t => `<div class="glterm" data-t="${esc((t.t + ' ' + t.d).toLowerCase())}"><dt>${esc(t.t)}</dt><dd>${esc(t.d)} <a class="small noprint" href="#lesson-${c.slug}-${t.i}">Lesson ${t.i + 1}: ${esc(t.lesson)}</a><span class="printonly small"> (Lesson ${t.i + 1})</span></dd></div>`).join('')}</dl></section>`).join('')}`
    : '<div class="empty">This course has no key terms yet.</div>'}
    <p class="tiny muted">McLearn Media glossary. Independent study material${c.publisher ? `, not affiliated with or endorsed by ${esc(c.publisher)}` : ''}.</p>`;
};
document.addEventListener('input', e => {
  if (!e.target.matches('[data-gloss]')) return;
  const q = e.target.value.trim().toLowerCase(); let n = 0;
  document.querySelectorAll('.glterm').forEach(el => { const hit = !q || el.dataset.t.includes(q); el.hidden = !hit; if (hit) n++; });
  document.querySelectorAll('.glgroup').forEach(g => g.hidden = !g.querySelector('.glterm:not([hidden])'));
  const out = document.getElementById('glcount'); if (out) out.textContent = q ? `${n} term${n === 1 ? '' : 's'} found` : '';
});

const PS = {n:20};
function printSet(c, n){
  const pool = c.questions.map((q, i) => ({q, i})).filter(x => !x.q.p), cats = {};
  pool.forEach(x => (cats[x.q.category || 'General'] = cats[x.q.category || 'General'] || []).push(x));
  const keys = Object.keys(cats), pick = [], seed = new Date().getDate();
  for (let r = 0; pick.length < Math.min(n, pool.length); r++) keys.forEach(k => { const a = cats[k], x = a[(r * 7 + seed) % a.length]; if (pick.length < n && r < a.length && !pick.includes(x)) pick.push(x); });
  return pick;
}
CV.printset = c => {
  const n = PS.n, set = printSet(c, n === 'all' ? Infinity : n), total = c.questions.filter(q => !q.p).length;
  return `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a></p><div class="sech"><div><h1 tabindex="-1">${esc(c.title)}: practice on paper</h1><p>${set.length} questions with an answer key at the end. Print it, or save it as a PDF to use offline.</p></div>
    <div class="row noprint"><label class="sr" for="psn">Number of questions</label><select id="psn" data-act="psSize" style="width:auto">${[10, 20, 40].map(v => opt(v, n, v + ' questions')).join('')}${opt('all', n, 'All ' + total + ' questions')}</select><button class="btn" data-act="print">Print or save PDF</button></div></div>
    <p class="note small noprint">Answer on paper first, then check the key. Mark the ones you miss and practice them again in the app. ${c.questions.some(q => q.p) ? 'Reading-passage sets are left out here; practice them in the app.' : ''}</p>
    <section class="band guide"><p class="small">Name: ____________________ &nbsp; Date: ____________ &nbsp; Score: ______ / ${set.length}</p>
    <ol class="pset">${set.map(({q}) => `<li><p>${esc(q.q)}</p><ol type="A">${q.choices.map(ch => `<li>${esc(ch)}</li>`).join('')}</ol></li>`).join('')}</ol></section>
    <section class="band guide pkey"><h2>Answer key</h2><ol>${set.map(({q}) => `<li><b>${'ABCDE'[q.answer]}. ${esc(q.choices[q.answer])}</b> ${esc(q.explanation)}${q.steps ? `<ol class="small">${q.steps.map(s => `<li>${esc(s)}</li>`).join('')}</ol>` : ''}</li>`).join('')}</ol></section>
    <p class="tiny muted">McLearn Media practice set. Practice results are not official scores.${c.publisher ? ` Not affiliated with or endorsed by ${esc(c.publisher)}.` : ''}</p>`;
};
A.psSize = t => { PS.n = t.value === 'all' ? 'all' : +t.value; redraw(); };
function studyAfterRender(){
  const h = location.hash.slice(1), m = h.match(/^course-(.+)$/) || h.match(/^guide-(.+)$/);
  if (!m || !bySlug(m[1]) || !bySlug(m[1]).full) return;
  const c = bySlug(m[1]);
  if (h.startsWith('course-')) { const g = document.querySelector(`#main a[href="#guide-${c.slug}"]`); if (g && !document.querySelector(`#main a[href="#glossary-${c.slug}"]`)) g.insertAdjacentHTML('afterend', `<a class="btn sm quiet" href="#glossary-${c.slug}">Glossary A to Z</a><a class="btn sm quiet" href="#printset-${c.slug}">Practice on paper</a><a class="btn sm quiet" href="#pack-${c.slug}">Study pack</a>`); }
  else { const r = document.querySelector('#main .sech .row'); if (r && !r.querySelector('[href^="#glossary-"]')) r.insertAdjacentHTML('beforeend', `<a class="btn quiet" href="#glossary-${c.slug}">Glossary A to Z</a><a class="btn quiet" href="#printset-${c.slug}">Practice on paper</a><a class="btn quiet" href="#pack-${c.slug}">Study pack</a>`); }
}

/* ===================== Languages (i18n.js) =====================
   The app interface in Spanish (Español). Course content (lessons, questions, explanations) stays in
   English unless the course has a Spanish overlay (ES_COURSES below), and is marked with its language so
   screen readers and read-aloud pronounce it correctly. Overlays: learn/courses/<id>.es.json, built by
   es_build.py from src<TAG>/es/. The overlay holds text only; answer keys always come from the English course.

   How it works: after each screen is drawn, every piece of interface text that exactly matches an entry
   in ES (or a pattern in ES_PATTERNS) is replaced. Anything not listed stays in English, so a missing
   entry never breaks the app. To translate a new button or heading, add its exact English text here.
   To add another language later, add a dictionary like ES and an entry to LANGS. */
const LANGS = [['en', 'English'], ['es', 'Español']];
const ES = {
  'Translation (Spanish wording)':'Traducción (redacción en español)',
  // Navigation, header, footer
  'Home':'Inicio', 'Explore':'Explorar', 'Academic & exam prep':'Académico y preparación de exámenes', 'McLearn originals':'Originales de McLearn',
  'My learning':'Mi aprendizaje', 'Practice lab':'Laboratorio de práctica', 'My pathway':'Mi ruta', 'My portfolio':'Mi portafolio', 'Settings':'Configuración',
  'Today':'Hoy', 'Practice':'Práctica', 'Portfolio':'Portafolio', 'Pathway':'Ruta', 'Help':'Ayuda', 'Request a class':'Pedir una clase',
  'Terms of Use':'Términos de uso', 'Privacy':'Privacidad', 'Virtual professor':'Profesor virtual', 'Course counselor':'Consejero de cursos',
  'AI tutor':'Tutor de IA', 'Daily review':'Repaso diario', 'Insights':'Análisis', 'Test-day toolkit':'Kit para el día del examen',
  'Groups and classes':'Grupos y clases', 'School and district':'Escuela y distrito', 'Study packs':'Paquetes de estudio', 'Help and how-to':'Ayuda y guía', 'Account and sync':'Cuenta y sincronización', 'Study coach':'Entrenador de estudio',
  'Skip to content':'Saltar al contenido', 'Learning Headquarters':'Centro de Aprendizaje', 'Learning center':'Centro de aprendizaje', 'Learn':'Aprender', 'My account':'Mi cuenta', 'Instructor workspace':'Espacio del instructor', 'For teachers, tutors and course authors':'Para docentes, tutores y autores de cursos', 'Study':'Estudiar',
  'Streaks and badges':'Rachas e insignias', 'Help and info':'Ayuda e información', 'Video studio':'Estudio de video',
  'Learn something. Build something. Move forward.':'Aprende algo. Construye algo. Sigue adelante.', 'Offline':'Sin conexión', 'Learner':'Estudiante',
  'Main navigation':'Navegación principal', 'Open navigation':'Abrir navegación', 'Switch light or dark appearance':'Cambiar entre modo claro y oscuro',
  'Quick navigation':'Navegación rápida', 'Learner: profile and settings':'Estudiante: perfil y configuración',
  'McLearn Media. Learning for knowledge, growth and opportunity.':'McLearn Media. Aprender para el conocimiento, el crecimiento y la oportunidad.',
  'Educational content is for learning and preparation. Exam programs are independent study materials, not affiliated with or endorsed by ETS, Pearson, ACT or College Board. Praxis is a registered trademark of ETS, ACT of ACT Education Corp. and SAT of College Board; all trademarks belong to their owners. Requirements and standards change; confirm them with the official organization. Course Completion Records are personal records, not accredited, and are not certifications, licenses or academic credit. No score or pass is guaranteed.':
    'El contenido educativo es para aprender y prepararse. Los programas de exámenes son materiales de estudio independientes, sin afiliación ni respaldo de ETS, Pearson, ACT o College Board. Praxis es marca registrada de ETS, ACT de ACT Education Corp. y SAT de College Board; todas las marcas pertenecen a sus dueños. Los requisitos y estándares cambian; confírmalos con la organización oficial. Los Registros de Finalización de Curso son registros personales, no acreditados, y no son certificaciones, licencias ni créditos académicos. No se garantiza ningún puntaje ni aprobación.',
  // Home and explore
  'Welcome to your learning headquarters.':'Te damos la bienvenida a tu centro de aprendizaje.', 'Your first name':'Tu nombre', 'Save':'Guardar', 'A good place to start':'Un buen lugar para empezar',
  'Start':'Empezar', 'See my pathway':'Ver mi ruta', 'Original':'Original', 'Academic':'Académico', 'Estimated study time':'Tiempo de estudio estimado', 'Start a streak today':'Empieza una racha hoy',
  'None answered yet':'Aún no hay respuestas', 'completed':'completados', 'Get started in three steps':'Empieza en tres pasos', 'Tell us your name':'Dinos tu nombre',
  'Use the box at the top of this page.':'Usa el cuadro en la parte superior de esta página.', 'Choose what you want to do':'Elige lo que quieres hacer',
  "We'll match courses and a pathway.":'Te sugerimos cursos y una ruta.', 'Choose interests':'Elegir intereses', 'Pick a pathway or a first course':'Elige una ruta o un primer curso',
  'You can change it any time.':'Puedes cambiarlo cuando quieras.', 'See pathways':'Ver rutas', 'Recommended for you':'Recomendado para ti',
  'Tell us your interests on the Explore page for better picks.':'Cuéntanos tus intereses en la página Explorar para mejores sugerencias.', 'Full catalog':'Catálogo completo',
  'Two learning divisions':'Dos divisiones de aprendizaje', 'One headquarters, two ways to grow.':'Un centro, dos maneras de crecer.', 'My goals':'Mis metas', 'All goals':'Todas las metas',
  'Open':'Abrir', 'Recent activity':'Actividad reciente', 'Your activity will appear here.':'Tu actividad aparecerá aquí.', 'What should we call you?':'¿Cómo te llamamos?',
  'Explore learning':'Explorar el aprendizaje', 'What do you want to do?':'¿Qué quieres hacer?', 'Advance my teaching career':'Avanzar en mi carrera docente',
  'Prepare for college entrance tests':'Prepararme para exámenes de admisión universitaria', 'Start or grow a business':'Iniciar o hacer crecer un negocio', 'Make films':'Hacer películas',
  'Make and release music':'Crear y publicar música', 'Write and publish a book':'Escribir y publicar un libro', 'Use AI and digital tools':'Usar IA y herramientas digitales',
  'Lead people and communicate':'Liderar personas y comunicar', 'Search courses':'Buscar cursos', 'Division':'División', 'All divisions':'Todas las divisiones', 'Category':'Categoría',
  'All categories':'Todas las categorías', 'Sort':'Ordenar', 'Default order':'Orden predeterminado', 'Best match for me':'Lo mejor para mí', 'My progress':'Mi progreso', 'A to Z':'De la A a la Z',
  'Your interests':'Tus intereses', 'Search courses, subjects or skills':'Busca cursos, materias o habilidades', 'View course':'Ver curso', 'Complete course':'Curso completo',
  'Next step:':'Siguiente paso:', 'McLearn original':'Original de McLearn', 'Educator preparation':'Preparación docente', 'Explore courses':'Explorar cursos', 'Exam preparation':'Preparación de exámenes',
  'Continue':'Continuar', 'Business':'Negocios', 'Film and media':'Cine y medios', 'Writing and publishing':'Escritura y publicación', 'Technology':'Tecnología', 'Personal development':'Desarrollo personal',
  'Music production':'Producción musical', 'Beginner':'Principiante', 'Intermediate':'Intermedio', 'Advanced':'Avanzado', 'Beginner to advanced':'De principiante a avanzado', 'Take the quick tour':'Hacer el recorrido rápido',
  // My learning, practice, pathway, portfolio
  'Study time':'Tiempo de estudio', 'Courses started':'Cursos iniciados', 'Lessons completed':'Lecciones completadas', 'credited at reading time':'según el tiempo de lectura', 'Practice accuracy':'Precisión en la práctica',
  'This week':'Esta semana', 'Learning actions per day':'Acciones de aprendizaje por día', 'Log study time':'Registrar tiempo de estudio', 'Add':'Agregar', 'Minutes':'Minutos', 'Course progress':'Progreso del curso',
  'You have not started a course yet.':'Aún no has empezado un curso.', 'Notes you write in lessons collect here.':'Las notas que escribes en las lecciones se reúnen aquí.', 'Practice history':'Historial de práctica',
  'No practice sets yet.':'Aún no hay prácticas.', 'Activity':'Actividad', 'No activity yet.':'Aún no hay actividad.', 'My notes':'Mis notas', 'Mixed review':'Repaso mixto', 'Course':'Curso', 'Questions':'Preguntas',
  'Best':'Mejor', 'To retry':'Para repetir', '10 questions':'10 preguntas', '20 questions':'20 preguntas', '40 questions':'40 preguntas', 'Choose a pathway':'Elige una ruta', 'Follow this pathway':'Seguir esta ruta',
  'Current pathway':'Ruta actual', 'Leave pathway':'Dejar la ruta', 'Switch pathway':'Cambiar de ruta', 'Next step':'Siguiente paso', 'Review':'Repasar', 'Learning goals':'Metas de aprendizaje',
  'No goals yet. A goal with a date is easier to keep.':'Aún no hay metas. Una meta con fecha es más fácil de cumplir.', 'New learning goal':'Nueva meta de aprendizaje', 'Target date':'Fecha objetivo', 'Add goal':'Agregar meta',
  'Add a learning goal, such as: finish ESOL lessons by March':'Agrega una meta, por ejemplo: terminar las lecciones de ESOL para marzo', 'Credential and admissions planner':'Planificador de credenciales y admisiones',
  'Planning for':'Planeando para', 'U.S. state or territory license':'Licencia de un estado o territorio de EE. UU.', 'Country or ministry requirement':'Requisito de un país o ministerio',
  'College or university admission':'Admisión a college o universidad', 'Career skill growth':'Desarrollo de habilidades profesionales', 'State, country or institution':'Estado, país o institución',
  'Target credential or goal':'Credencial o meta', 'Official target score (from the authority)':'Puntaje oficial requerido (según la autoridad)', 'Save plan':'Guardar plan', 'Courses in my plan':'Cursos en mi plan',
  'Official verification checklist':'Lista de verificación oficial', 'Optional':'Opcional', 'My learning portfolio':'Mi portafolio de aprendizaje', 'Copy summary':'Copiar resumen', 'Course records':'Registros de cursos',
  'Projects':'Proyectos', 'applied work':'trabajo aplicado', 'questions answered':'preguntas respondidas', 'Course completion records':'Registros de cursos completados',
  'Finish every lesson in a course to add a record here.':'Termina todas las lecciones de un curso para agregar un registro aquí.', 'Projects and applied work':'Proyectos y trabajo aplicado',
  'Add an independent project':'Agregar un proyecto independiente', 'Title':'Título', 'Related course':'Curso relacionado', 'None':'Ninguno', 'Description':'Descripción', 'Add project':'Agregar proyecto',
  'Goals achieved':'Metas logradas', 'Completed goals will appear here.':'Las metas cumplidas aparecerán aquí.', 'Practice summary':'Resumen de práctica', 'Complete a practice set to see results.':'Completa una práctica para ver resultados.',
  // Settings
  'Settings and backup':'Configuración y copia de seguridad', 'Profile and appearance':'Perfil y apariencia', 'Your name':'Tu nombre', 'Save name':'Guardar nombre', 'Appearance':'Apariencia', 'Light':'Claro', 'Dark':'Oscuro',
  'Match my device':'Igual que mi dispositivo', 'This device':'Este dispositivo', 'Text size':'Tamaño del texto', 'Larger':'Más grande', 'Largest':'El más grande',
  "Your device's text size and zoom always apply too.":'El tamaño de texto y el zoom de tu dispositivo también se aplican siempre.', 'Read-aloud voice':'Voz de lectura en voz alta', 'My device default':'La predeterminada de mi dispositivo',
  'Read-aloud speed':'Velocidad de lectura en voz alta', 'Slower':'Más lento', 'Normal':'Normal', 'Fast':'Rápido', 'Faster':'Más rápido', 'Fastest':'Lo más rápido', 'Test the voice':'Probar la voz',
  'Keep the screen on during timed exams and while listening':'Mantener la pantalla encendida durante exámenes cronometrados y al escuchar', 'Install as an app':'Instalar como aplicación', 'Install app':'Instalar la aplicación', 'Install':'Instalar',
  'Add to Home screen':'Agregar a la pantalla de inicio', 'Accessibility':'Accesibilidad', 'Extra time on timed exams':'Tiempo adicional en exámenes cronometrados', 'Standard time':'Tiempo estándar',
  'Time and a quarter (1.25×)':'Tiempo y cuarto (1.25×)', 'Time and a half (1.5×)':'Tiempo y medio (1.5×)', 'Double time (2×)':'Doble tiempo (2×)', 'Extra text spacing':'Espaciado de texto adicional',
  'Underline all links':'Subrayar todos los enlaces', 'Makes links easy to spot without relying on color.':'Hace que los enlaces se vean fácilmente sin depender del color.',
  'More space between lines, words and letters. Helpful for dyslexia and low vision.':'Más espacio entre líneas, palabras y letras. Útil para la dislexia y la baja visión.',
  'These settings stay on this device. The app also follows your device\'s own settings for text size, dark mode, reduced motion, high contrast and screen readers.':'Esta configuración se guarda en este dispositivo. La aplicación también sigue la configuración de tu dispositivo para el tamaño del texto, el modo oscuro, el movimiento reducido, el alto contraste y los lectores de pantalla.',
  'Use this if you have, or plan to request, testing accommodations. The real test gives extra time only when the testing company approves it, so practice at the time you will actually get.':'Úsalo si tienes, o piensas pedir, adaptaciones para el examen. El examen real da tiempo adicional solo si la empresa evaluadora lo aprueba, así que practica con el tiempo que de verdad tendrás.',
  'Language':'Idioma', 'Tell us':'Cuéntanos', 'or use Report a problem.':'o usa Informar un problema.', 'Account and cloud sync':'Cuenta y sincronización en la nube', 'Sign in or create an account':'Inicia sesión o crea una cuenta',
  'Back up your progress':'Haz una copia de tu progreso', 'Last backup: never':'Última copia: nunca', 'Download backup file':'Descargar archivo de copia', 'Copy backup text':'Copiar texto de la copia',
  'Restore from a backup':'Restaurar desde una copia', 'Choose a backup file':'Elegir un archivo de copia', 'Or paste backup text':'O pega el texto de la copia', 'Restore pasted backup':'Restaurar la copia pegada',
  'Course content file':'Archivo de contenido de cursos', 'Download course content':'Descargar contenido de cursos', 'Copy course content':'Copiar contenido de cursos', 'Start over':'Empezar de nuevo', 'Erase everything':'Borrar todo', 'About':'Acerca de',
  'Erase all progress, goals, notes and projects in this browser.':'Borra todo el progreso, las metas, las notas y los proyectos de este navegador.',
  // Course page
  'You will be able to':'Podrás', 'Quick 5':'5 rápidas', 'Progress':'Progreso', 'Lessons':'Lecciones', 'Reading time':'Tiempo de lectura', 'Practice questions':'Preguntas de práctica', 'Best practice score':'Mejor puntaje de práctica',
  'Not yet':'Todavía no', 'Level':'Nivel', 'Last checked':'Última revisión', 'Teach me':'Enséñame', 'Show me':'Muéstrame', 'Let me practice':'Déjame practicar', 'Apply it':'Aplícalo', 'Course outline':'Temario del curso',
  'Apply it: projects':'Aplícalo: proyectos', 'About this course':'Acerca de este curso', 'What completion means':'Qué significa completar', 'Content status':'Estado del contenido',
  'Last checked against official sources:':'Última revisión con fuentes oficiales:', 'Sources and official information':'Fuentes e información oficial', 'How this course maps to the test':'Cómo se relaciona este curso con el examen',
  'Official content category':'Categoría oficial del contenido', 'Share of the test':'Parte del examen', 'Units here':'Unidades aquí', 'Study tools for this course':'Herramientas de estudio para este curso',
  'Learn it deeper':'Apréndelo a fondo', 'Printable study guide':'Guía de estudio imprimible', 'Unit quizzes':'Cuestionarios por unidad', 'Glossary A to Z':'Glosario de la A a la Z', 'Practice on paper':'Practicar en papel',
  'Study prep · not an official exam product':'Preparación de estudio · no es un producto oficial del examen', 'Flashcards':'Tarjetas de memoria', 'Diagnostic':'Diagnóstico', 'Find where to start':'Descubre dónde empezar',
  'Practice one category':'Practicar una categoría', 'Test date plan':'Plan para la fecha del examen', 'Set your test date':'Fija la fecha de tu examen', 'Ask the professor':'Preguntar al profesor', 'Ask the tutor':'Preguntar al tutor',
  'Voice quiz':'Cuestionario por voz', 'Final practice test':'Examen final de práctica', 'Course overview':'Resumen del curso',
  'The real exam, and whether you\'re ready for it':'El examen real y si estás listo para él', 'Sections':'Secciones', 'Scoring':'Puntuación', 'Timed practice exam':'Examen de práctica cronometrado',
  'Readiness estimate':'Estimación de preparación', 'No estimate yet':'Aún no hay estimación', 'Category on the real test':'Categoría en el examen real', 'Real-test questions':'Preguntas en el examen real',
  "You've answered":'Has respondido', 'Your accuracy':'Tu precisión', 'Readiness checklist':'Lista de preparación', 'Eight-week study plan':'Plan de estudio de ocho semanas',
  'Your state\'s passing score':'Puntaje de aprobación de tu estado', 'State or agency':'Estado o agencia', 'Choose…':'Elegir…', 'Passing scaled score':'Puntaje escalado de aprobación', 'Other or not sure':'Otro o no estoy seguro',
  // Lesson
  'Learning objective:':'Objetivo de aprendizaje:', '2-minute audio summary':'Resumen en audio de 2 minutos', 'Go deeper':'Profundiza', 'Key terms':'Términos clave', 'Practice exercises':'Ejercicios de práctica', 'Quick check':'Comprobación rápida',
  'Show the model answer':'Ver la respuesta modelo', 'My work for this task':'Mi trabajo para esta tarea', 'Save to my portfolio':'Guardar en mi portafolio', 'Sources and further reading':'Fuentes y lecturas adicionales',
  'Mark lesson complete':'Marcar la lección como completada', 'Notes for this lesson':'Notas de esta lección', 'Next lesson':'Siguiente lección', 'Previous lesson':'Lección anterior', 'Lesson navigation':'Navegación de lecciones',
  'Practice this course':'Practicar este curso', 'Listen to this lesson':'Escuchar esta lección', 'Reading speed':'Velocidad de lectura', 'Normal speed':'Velocidad normal', 'Ask AI about this lesson':'Preguntar a la IA sobre esta lección',
  'Go to the quick check':'Ir a la comprobación rápida', 'Lesson in 60 seconds':'La lección en 60 segundos', 'Explain it back':'Explícalo con tus palabras', 'Check against the main ideas':'Comparar con las ideas principales',
  'Think deeper':'Piensa más a fondo', 'Watch or listen':'Ver o escuchar', 'Write your work here. It saves on this device.':'Escribe tu trabajo aquí. Se guarda en este dispositivo.',
  'Write what you want to remember. Notes save automatically on this device.':'Escribe lo que quieres recordar. Las notas se guardan automáticamente en este dispositivo.',
  'Write what you remember, without looking back.':'Escribe lo que recuerdas, sin volver a mirar.', 'What I remember from this lesson':'Lo que recuerdo de esta lección',
  'Ask the tutor about this lesson':'Preguntar al tutor sobre esta lección', 'Your question about this lesson':'Tu pregunta sobre esta lección', 'Ask':'Preguntar', 'Explain it simply':'Explícalo de forma sencilla',
  'Another example':'Otro ejemplo', 'Quiz me on it':'Hazme preguntas', 'What part is unclear?':'¿Qué parte no está clara?', 'Report a problem with this lesson':'Informar un problema con esta lección',
  'Report a problem with this question':'Informar un problema con esta pregunta', 'Show the step-by-step solution':'Ver la solución paso a paso', 'Why the other choices are wrong':'Por qué las otras opciones son incorrectas', 'Preview':'Versión preliminar', 'Reviewed':'Revisado', 'Verified Alignment':'Alineación verificada',
  'Answer to see the explanation. These count toward your practice total.':'Responde para ver la explicación. Estas cuentan para tu total de práctica.',
  // Practice and exams
  'Tip: on a keyboard, press A, B, C or D to answer.':'Consejo: con un teclado, presiona A, B, C o D para responder.', 'Read question aloud':'Leer la pregunta en voz alta', 'Stop reading':'Dejar de leer',
  'Answer choices':'Opciones de respuesta', 'Correct.':'Correcto.', 'Not quite.':'No exactamente.', 'Next question':'Siguiente pregunta', 'See results':'Ver resultados', 'Practice set complete':'Práctica terminada',
  'Start a new set':'Empezar otra práctica', 'Done':'Listo', 'Review what you missed':'Repasa lo que fallaste', 'Answer:':'Respuesta:', 'Before you answer:':'Antes de responder:', 'I know this':'Lo sé',
  "I'd be guessing":'Estaría adivinando', 'Before you answer, how sure are you?':'Antes de responder, ¿qué tan seguro estás?', 'Flag for review':'Marcar para revisar', '⚑ Flagged':'⚑ Marcada',
  'Time left in this section':'Tiempo restante en esta sección', 'Start the clock':'Iniciar el reloj', 'Cancel':'Cancelar', 'Are you sure?':'¿Estás seguro?', 'Yes, continue':'Sí, continuar',
  'Informal practice result. Not an official exam score or a measure of professional qualification.':'Resultado de práctica informal. No es un puntaje oficial ni una medida de calificación profesional.',
  'Five minutes left in this section.':'Quedan cinco minutos en esta sección.', 'One minute left in this section.':'Queda un minuto en esta sección.',
  // Report a problem
  'What is wrong?':'¿Qué está mal?', 'Details (optional)':'Detalles (opcional)', 'Save and email report':'Guardar y enviar el informe por correo', 'Save report':'Guardar el informe',
  'The marked answer is wrong':'La respuesta marcada es incorrecta', 'Two answers could be right':'Dos respuestas podrían ser correctas', 'The explanation does not match the answer':'La explicación no coincide con la respuesta',
  'Typo, unclear wording or a missing word':'Error de escritura, redacción confusa o falta una palabra', 'A link does not work':'Un enlace no funciona',
  'Hard to use with my device, screen reader or keyboard':'Difícil de usar con mi dispositivo, lector de pantalla o teclado', 'Something else':'Otra cosa', 'Report saved. Thank you.':'Informe guardado. Gracias.',
  'My problem reports':'Mis informes de problemas', 'Email':'Correo', 'Copy':'Copiar', 'Delete':'Eliminar', 'Share':'Compartir',
  // Study tools
  'Print or save PDF':'Imprimir o guardar en PDF', 'Study guide':'Guía de estudio', 'Find a term':'Buscar un término', 'Glossary letters':'Letras del glosario', 'Number of questions':'Número de preguntas',
  'Answer key':'Clave de respuestas', 'My study coach':'Mi entrenador de estudio', 'Focus timer':'Temporizador de concentración', '25 minutes':'25 minutos', '45 minutes':'45 minutos', '60 minutes':'60 minutos',
  'Memory':'Memoria', 'Open daily review':'Abrir el repaso diario', 'Test dates and plans':'Fechas de examen y planes', 'Nothing is due right now':'No hay nada pendiente ahora', 'Back to my study coach':'Volver a mi entrenador de estudio',
  'Study rhythm':'Ritmo de estudio', 'Day streak':'Racha de días', 'days in a row':'días seguidos', 'Memory bank':'Banco de memoria', 'Accuracy':'Precisión', 'Confidence check':'Control de confianza',
  'Why I miss questions':'Por qué fallo preguntas', 'How McLearn helps you remember':'Cómo McLearn te ayuda a recordar', 'Pacing calculator':'Calculadora de ritmo', 'My test':'Mi examen', 'Per question':'Por pregunta',
  'Checkpoints':'Puntos de control', 'Question strategies':'Estrategias para preguntas', 'Calm under pressure':'Calma bajo presión', 'Test-week checklist':'Lista para la semana del examen',
  'Cards from':'Tarjetas de', 'Every unit':'Todas las unidades', 'Flip cards':'Voltear tarjetas', 'Quiz me':'Hazme preguntas', 'Turn the card':'Voltear la tarjeta', 'Mode':'Modo',
  'Diagnostic: where should you start?':'Diagnóstico: ¿por dónde empezar?', 'Start the diagnostic':'Empezar el diagnóstico', 'Not now':'Ahora no',
  // Help and request
  'Search help':'Buscar en la ayuda', 'How to use the app':'Cómo usar la aplicación', 'Questions and answers':'Preguntas y respuestas', 'Ask AI':'Preguntar a la IA', 'Your question':'Tu pregunta',
  'Search McLearn help':'Buscar en la ayuda de McLearn', 'Copy question':'Copiar la pregunta', 'Help sections':'Secciones de ayuda', 'What class or exam do you want?':'¿Qué clase o examen quieres?', 'Type':'Tipo',
  'Certification or exam prep':'Certificación o preparación de exámenes', 'School or college subject':'Materia escolar o universitaria', 'Creative skill':'Habilidad creativa', 'Career or business skill':'Habilidad profesional o de negocios',
  'Other':'Otro', 'Any level':'Cualquier nivel', 'Anything we should know? (optional)':'¿Algo que debamos saber? (opcional)', 'Your name (optional)':'Tu nombre (opcional)',
  'Email or phone for a reply (optional)':'Correo o teléfono para responderte (opcional)', 'Save and email my request':'Guardar y enviar mi solicitud por correo', 'privacy notice':'aviso de privacidad', 'My requests':'Mis solicitudes',
  'What is your goal?':'¿Cuál es tu meta?', 'Choose a goal':'Elige una meta', 'Where will you use it?':'¿Dónde lo usarás?', 'Choose a state or territory':'Elige un estado o territorio', 'Outside the U.S.':'Fuera de EE. UU.',
  'Target test or finish date (optional)':'Fecha del examen o de terminación (opcional)', 'Hours a week I can study':'Horas por semana que puedo estudiar', 'Get my recommendation':'Ver mi recomendación',
  'Privacy notice':'Aviso de privacidad', 'Sign in':'Iniciar sesión', 'Create a free account':'Crear una cuenta gratis', 'Username':'Nombre de usuario', 'Password':'Contraseña',
  'Sign in or create a free account':'Inicia sesión o crea una cuenta gratis', 'Wed':'mié', 'Thu':'jue', 'Fri':'vie', 'Sat':'sáb', 'Sun':'dom', 'Mon':'lun', 'Tue':'mar',
  'Choose your first course. Most learners start with the course closest to their next test or goal.':'Elige tu primer curso. La mayoría empieza con el curso más cercano a su próximo examen o meta.',
  'Start with Lesson 1. Each lesson takes about 15 to 25 minutes.':'Empieza con la lección 1. Cada lección toma entre 15 y 25 minutos.',
  'Read this lesson, answer the quick check, then press Mark lesson complete at the bottom.':'Lee esta lección, responde la comprobación rápida y luego presiona Marcar la lección como completada al final.',
  'Answer, then read the explanation, even when you are right.':'Responde y luego lee la explicación, incluso cuando aciertes.',
  'Discover what to learn, follow a clear path, practice with explanations and keep a record of what you build.':'Descubre qué aprender, sigue una ruta clara, practica con explicaciones y guarda un registro de lo que construyes.',
  'Not sure where to start? Choose what you want to do, and we\'ll point you to courses and a pathway.':'¿No sabes por dónde empezar? Elige lo que quieres hacer y te indicaremos cursos y una ruta.',
  'Your progress, practice and study time, saved on this device.':'Tu progreso, práctica y tiempo de estudio, guardados en este dispositivo.',
  'Add time you spent studying away from the app, such as reading or practice tests.':'Agrega el tiempo que estudiaste fuera de la aplicación, como lecturas o exámenes de práctica.',
  'Your work saves on this device and appears in your portfolio.':'Tu trabajo se guarda en este dispositivo y aparece en tu portafolio.',
  'Academic Learning & Exam Readiness':'Aprendizaje académico y preparación para exámenes', 'Original McLearn Media Learning':'Aprendizaje original de McLearn Media',
  'Spanish interface (beta). Lessons and questions are in English for now; Spanish course content is on the way.':'Interfaz en español (beta). Por ahora las lecciones y preguntas están en inglés; el contenido de los cursos en español está en camino.',
  /* Audit screens (December 2026): goal picker, account, age, recovery codes, verification status */
  'Start by choosing what you want to accomplish. We will match courses from both divisions.':'Empieza eligiendo lo que quieres lograr. Te sugeriremos cursos de las dos divisiones.',
  'Choose my goal':'Elegir mi meta',
  'Your next step: choose your goal':'Tu siguiente paso: elige tu meta',
  'Tell us what you want to accomplish below, and we\'ll point you to your first lesson.':'Dinos abajo lo que quieres lograr y te llevaremos a tu primera lección.',
  'What would you like to accomplish?':'¿Qué te gustaría lograr?',
  'Choose a destination and we\'ll match courses from both divisions. You can change it any time.':'Elige un destino y te sugeriremos cursos de las dos divisiones. Puedes cambiarlo cuando quieras.',
  'Academic success':'Éxito académico',
  'Career preparation':'Preparación profesional',
  'Business ownership':'Tener un negocio',
  'Creative development':'Desarrollo creativo',
  'College entrance tests and teacher licensing exams':'Exámenes de admisión universitaria y de licencia docente',
  'Workplace skills, AI tools and leading people':'Habilidades laborales, herramientas de IA y liderazgo de personas',
  'Start, run and grow a business':'Empezar, dirigir y hacer crecer un negocio',
  'Film, music, writing and publishing':'Cine, música, escritura y publicación',
  'Your goal:':'Tu meta:',
  'Change goal':'Cambiar meta',
  'School subjects, standardized test preparation, educator development and professional knowledge. Exam programs are independent study materials, not official exam products.':'Materias escolares, preparación para exámenes estandarizados, formación docente y conocimiento profesional. Los programas de examen son materiales de estudio independientes, no productos oficiales de los exámenes.',
  'Courses created and owned by McLearn Media: entrepreneurship, filmmaking, music, publishing, AI and leadership, built around real projects.':'Cursos creados por McLearn Media y de su propiedad: emprendimiento, cine, música, publicación, IA y liderazgo, basados en proyectos reales.',
  'An account is optional. Create one only if you want to sync devices or join a group or class.':'La cuenta es opcional. Créala solo si quieres sincronizar dispositivos o unirte a un grupo o clase.',
  'An account is free and optional. Everything in the app works without one, offline. With an account your progress syncs across your phone, tablet and computer, and you can join study groups and classes, earn completion records you can share and publish a portfolio.':'La cuenta es gratuita y opcional. Todo en la aplicación funciona sin ella y sin conexión. Con una cuenta tu progreso se sincroniza entre tu teléfono, tableta y computadora, y puedes unirte a grupos de estudio y clases, obtener constancias de finalización para compartir y publicar un portafolio.',
  'Cloud accounts are not available on this copy of the app right now. Your progress keeps saving on this device.':'Las cuentas en la nube no están disponibles en esta copia de la aplicación por ahora. Tu progreso se sigue guardando en este dispositivo.',
  'You are offline. Connect to sign in. Your progress keeps saving on this device.':'No tienes conexión. Conéctate para iniciar sesión. Tu progreso se sigue guardando en este dispositivo.',
  'Forgot your password? Use a recovery code':'¿Olvidaste tu contraseña? Usa un código de recuperación',
  'What an account stores':'Qué guarda una cuenta',
  'Your username, display name, a scrambled (hashed) password and a copy of your learning data (progress, notes, projects and settings) so it can sync. No email, phone number, payment or advertising data. You can delete the account and everything in it at any time.':'Tu nombre de usuario, tu nombre visible, una contraseña cifrada (hash) y una copia de tus datos de aprendizaje (progreso, notas, proyectos y ajustes) para poder sincronizarlos. Ningún correo, teléfono, dato de pago ni de publicidad. Puedes borrar la cuenta y todo su contenido cuando quieras.',
  '3 to 24 letters, numbers, dots, dashes or underscores. Don\'t use your full name or email.':'De 3 a 24 letras, números, puntos, guiones o guiones bajos. No uses tu nombre completo ni tu correo.',
  'Age':'Edad',
  'I am 13 or older':'Tengo 13 años o más',
  'I am under 13, and a parent, guardian or teacher is setting this up with me with permission':'Tengo menos de 13 años, y una madre, padre, tutor o maestro la está creando conmigo con permiso',
  'Accounts for learners under 13 keep the cloud tutor and public portfolio switched off and cannot become teacher accounts.':'Las cuentas de menores de 13 años mantienen apagados el tutor en la nube y el portafolio público, y no pueden convertirse en cuentas de maestro.',
  'The age I chose is correct, and I agree to the':'La edad que elegí es correcta y acepto los',
  'Create my free account':'Crear mi cuenta gratuita',
  'Enter your username, one of the recovery codes you saved when you made the account, and a new password. Each code works once, and using one signs out your other devices.':'Escribe tu nombre de usuario, uno de los códigos de recuperación que guardaste al crear la cuenta y una contraseña nueva. Cada código sirve una sola vez, y usarlo cierra la sesión en tus otros dispositivos.',
  'Recovery code':'Código de recuperación',
  'Recovery codes':'Códigos de recuperación',
  'New password':'Contraseña nueva',
  'Current password':'Contraseña actual',
  'Reset my password':'Restablecer mi contraseña',
  'No recovery codes? Accounts have no email, so nobody can reset the password for you. Make a new account and restore a backup file from Settings; that is why regular backups matter.':'¿No tienes códigos de recuperación? Las cuentas no usan correo, así que nadie puede restablecer la contraseña por ti. Crea una cuenta nueva y restaura un archivo de respaldo desde Ajustes; por eso importan los respaldos frecuentes.',
  'Save your recovery codes now':'Guarda ahora tus códigos de recuperación',
  'If you ever forget your password, any one of these codes lets you set a new one. Each code works once.':'Si alguna vez olvidas tu contraseña, cualquiera de estos códigos te permite crear una nueva. Cada código sirve una sola vez.',
  'This is the only time they are shown.':'Esta es la única vez que se muestran.',
  'Print them, write them down, or save them in a password manager, and keep them private.':'Imprímelos, anótalos o guárdalos en un administrador de contraseñas, y mantenlos en privado.',
  'Copy codes':'Copiar códigos',
  'I saved them':'Ya los guardé',
  'Recovery codes let you reset a forgotten password without email.':'Los códigos de recuperación te permiten restablecer una contraseña olvidada sin correo.',
  'You have no recovery codes.':'No tienes códigos de recuperación.',
  'If you forget your password, you could lose this account. Make a new set now.':'Si olvidas tu contraseña, podrías perder esta cuenta. Crea un juego nuevo ahora.',
  'Make new recovery codes':'Crear códigos de recuperación nuevos',
  'Making a new set cancels the old codes.':'Crear un juego nuevo anula los códigos anteriores.',
  'New recovery codes made. Save them now.':'Códigos de recuperación nuevos creados. Guárdalos ahora.',
  'Recovery codes copied. Keep them somewhere safe.':'Códigos de recuperación copiados. Guárdalos en un lugar seguro.',
  'Verification status':'Estado de verificación',
  'Course status:':'Estado del curso:',
  'Aligned to:':'Alineado con:',
  'Expert review:':'Revisión de expertos:',
  'Next review:':'Próxima revisión:',
  'Not yet reviewed by an outside subject-matter expert.':'Aún no lo ha revisado un experto externo en la materia.',
  'Content is complete and checked by McLearn, but no documented outside review has been recorded yet.':'El contenido está completo y revisado por McLearn, pero aún no hay una revisión externa documentada.',
  'A dated, documented content review is on record.':'Hay una revisión de contenido documentada y fechada.',
  'Checked line by line against the official specification, reviewed by named, qualified subject-matter and assessment reviewers, with every official topic covered.':'Comparado línea por línea con la especificación oficial, revisado por revisores identificados y calificados en la materia y en evaluación, con todos los temas oficiales cubiertos.',
  'What this course still needs for the next level':'Lo que este curso aún necesita para el siguiente nivel',
  'What this course still needs for Verified Alignment':'Lo que este curso aún necesita para la alineación verificada',
  'A dated, documented content review that names the reviewer':'Una revisión de contenido documentada y fechada que nombre al revisor',
  'A subject-matter review by a named, qualified reviewer (name and credential)':'Una revisión de la materia por un revisor identificado y calificado (nombre y credencial)',
  'An assessment review of the question bank by a named, qualified reviewer':'Una revisión del banco de preguntas por un revisor de evaluación identificado y calificado',
  'The official specification compared line by line, with the date, document and who compared it':'La especificación oficial comparada línea por línea, con la fecha, el documento y quién la comparó',
  'Spot an error? Use Report a problem on any lesson or question. Corrections are made as reports come in.':'¿Ves un error? Usa Reportar un problema en cualquier lección o pregunta. Las correcciones se hacen a medida que llegan los reportes.',
  'Not sure yet':'Aún no lo sé', 'You have':'Tienes',
  'Did not pass':'No aprobé'
};
const ES_PATTERNS = [
  [/^Start the full-length exam \((\d+) questions, (.+)\)$/, (m, a, b) => `Empezar el examen completo (${a} preguntas, ${b})`],
  [/^Half-length practice \((\d+) questions, shorter than the real test\)$/, (m, a) => `Práctica de media duración (${a} preguntas, más corta que el examen real)`],
  [/^(.+) \(due now\), or within 30 days of any change to the official outline\.$/, (m, a) => `${a} (pendiente ahora), o dentro de los 30 días posteriores a cualquier cambio en el temario oficial.`],
  [/^, as of (.+)\.$/, (m, a) => `, a fecha de ${a}.`], [/^(.+), or within 30 days of any change to the official outline\.$/, (m, a) => `${a}, o dentro de los 30 días posteriores a cualquier cambio en el temario oficial.`],
  [/^(View course|Continue|Review course): (.+)$/, (m, a, b) => `${({'View course':'Ver curso', 'Continue':'Continuar', 'Review course':'Repasar curso'})[a]}: ${b}`],
  [/^Password reset\. (\d+) recovery codes? left\.$/, (m, a) => `Contraseña restablecida. Quedan ${a} códigos de recuperación.`],
  [/^unused recovery codes?\. Each one resets your password once\.$/, () => 'códigos de recuperación sin usar. Cada uno restablece tu contraseña una vez.'],
  [/^(\d+) lessons · (\d+) questions( · (\d+)% done)?$/, (m, a, b, c, d) => `${a} lecciones · ${b} preguntas${c ? ` · ${d}% hecho` : ''}`],
  [/^(\d+)% complete$/, (m, a) => `${a}% completado`], [/^Question (\d+) of (\d+)$/, (m, a, b) => `Pregunta ${a} de ${b}`], [/^(\d+) correct so far$/, (m, a) => `${a} correctas hasta ahora`],
  [/^Lesson (\d+) of (\d+)$/, (m, a, b) => `Lección ${a} de ${b}`], [/^Unit (\d+)$/, (m, a) => `Unidad ${a}`], [/^Unit (\d+): (.+)$/, (m, a, b) => `Unidad ${a}: ${b}`],
  [/^Practice all (\d+)$/, (m, a) => `Practicar las ${a}`], [/^(\d+) questions$/, (m, a) => `${a} preguntas`], [/^All (\d+) questions$/, (m, a) => `Las ${a} preguntas`], [/^about (\d+) min$/, (m, a) => `unos ${a} min`],
  [/^Browse (\d+) courses$/, (m, a) => `Ver ${a} cursos`], [/^(\d+) of (\d+) courses$/, (m, a, b) => `${a} de ${b} cursos`], [/^Week (\d+): (.+)$/, (m, a, b) => `Semana ${a}: ${b}`],
  [/^Start lesson 1$/, () => 'Empezar la lección 1'], [/^Continue with lesson (\d+)$/, (m, a) => `Continuar con la lección ${a}`], [/^Retry (\d+) missed$/, (m, a) => `Repetir ${a} falladas`],
  [/^Terms starting with (.+)$/, (m, a) => a === 'a number' ? 'Términos que empiezan con un número' : `Términos que empiezan con ${a}`], [/^(\d+) guided lessons$/, (m, a) => `${a} lecciones guiadas`],
  [/^(\d+) questions with explanations$/, (m, a) => `${a} preguntas con explicaciones`], [/^(\d+) applied tasks?$/, (m, a) => `${a} tareas aplicadas`], [/^(\d+) cards with spaced review$/, (m, a) => `${a} tarjetas con repaso espaciado`],
  [/^(\d+) answered$/, (m, a) => `${a} respondidas`], [/^(\d+) completed$/, (m, a) => `${a} completados`], [/^Exercise (\d+)$/, (m, a) => `Ejercicio ${a}`], [/^Card (\d+) of (\d+)$/, (m, a, b) => `Tarjeta ${a} de ${b}`],
  [/^(\d+) of (\d+)$/, (m, a, b) => `${a} de ${b}`], [/^\+(\d+) min$/, (m, a) => `+${a} min`], [/^Start the (\d+)-question practice test$/, (m, a) => `Empezar el examen de práctica de ${a} preguntas`],
  [/^Continue (.+): Lesson (\d+), (.+)\.$/, (m, a, b, c) => `Continúa ${a}: lección ${b}, ${c}.`], [/^Start (.+)$/, (m, a) => `Empezar ${a}`],
  [/^(.+): study guide$/, (m, a) => `${a}: guía de estudio`], [/^(.+): glossary$/, (m, a) => `${a}: glosario`], [/^(.+): practice on paper$/, (m, a) => `${a}: práctica en papel`]
];
const DICTS = {es:{words:ES, patterns:ES_PATTERNS}};
/* Courses with full Spanish content (draft translations, not yet reviewed by a bilingual educator).
   Add a course here once its overlay file is built. Catalog title and tagline show in Spanish. */
const ES_COURSES = {
  entrepreneurship:{title:'Emprendimiento y pequeños negocios', tagline:'De la idea a un pequeño negocio que funciona y deja ganancias.'},
  filmmaking:{title:'Cine y escritura de guion', tagline:'Desarrolla, escribe, filma, edita y comparte tu propio cortometraje.'},
  music:{title:'Producción musical y negocio creativo', tagline:'Escribe, graba, mezcla, lanza y sé dueño de tu música.'},
  publishing:{title:'Escritura, publicación y narración', tagline:'Desarrolla tu libro desde la primera idea hasta la obra publicada.'},
  ai:{title:'IA y productividad digital', tagline:'Usa la IA y las herramientas digitales bien, con seguridad y con responsabilidad.'},
  leadership:{title:'Liderazgo y comunicación', tagline:'Lidérate a ti mismo, comunícate con claridad y forma equipos sólidos.'},
};
const uiLang = () => (LANGS.some(l => l[0] === S.lang) ? S.lang : ((navigator.language || 'en').toLowerCase().startsWith('es') ? 'es' : 'en'));
/* Where course content lives: these stay in English (marked lang="en") until the courses are translated. */
const CONTENT_SEL = 'article.reading p, article.reading li, article.reading .objective, article.reading h1, article.reading h3, .qtext, .opts, .fb p, .card h3, .card p, .gloss, .pset, .pkey, .steps-sol ol, .lessons a, .lessons small, .chead h1, .chead p, .chead ul, .guide h3, .guide ul, details summary + p, .psgtext';
function withLang(c, d){
  if (uiLang() !== 'es' || !ES_COURSES[c.id]) return d;
  return fetch('courses/' + c.id + '.es.json').then(r => r.ok ? r.json() : null).then(o => o ? mergeEs(d, o) : d, () => d);
}
function mergeEs(d, o){
  const put = (t, s, keys) => keys.forEach(k => { if (s && s[k] != null && String(s[k]).trim() && t[k] != null) t[k] = s[k]; });
  if (!Array.isArray(o.units) || o.units.length !== d.units.length) return d;
  d.units.forEach((u, i) => { const ou = o.units[i]; if (!ou || ou.lessons.length !== u.lessons.length) return; put(u, ou, ['title', 'summary']); if (u.aids && ou.aids && ou.aids.table && ou.aids.table.rows.length === u.aids.table.rows.length) u.aids = ou.aids;
    u.lessons.forEach((l, k) => { const ol = ou.lessons[k]; put(l, ol, ['title', 'objective', 'content', 'example', 'apply', 'deeper', 'legal']);
      ['quiz', 'practice', 'terms'].forEach(key => (l[key] || []).forEach((x, j) => { const y = (ol[key] || [])[j]; if (!y) return;
        if (key === 'quiz') { if (y.choices && y.choices.length === x.choices.length) Object.assign(x, {q:y.q, choices:y.choices, explanation:y.explanation}); }
        else Object.assign(x, key === 'practice' ? {task:y.task, answer:y.answer} : {t:y.t, d:y.d}); }));
      l.lang = 'es'; }); });
  d.questions.forEach((q, i) => { const y = (o.bank || [])[i]; if (y && y.choices.length === q.choices.length) Object.assign(q, {q:y.q, choices:y.choices, explanation:y.explanation, lang:'es'}); });
  put(d, o, ['tagline', 'description', 'reviewStatus']); if (Array.isArray(o.objectives) && o.objectives.length) d.objectives = o.objectives;
  if (d.finalTest && o.finalNote) d.finalTest = {...d.finalTest, note:o.finalNote};
  if (o.cats) Object.keys(o.cats).forEach(k => { if (!ES[k] && o.cats[k]) ES[k] = o.cats[k]; });
  d.lang = 'es'; return d;
}
if (uiLang() === 'es') courses.forEach(c => { const e = ES_COURSES[c.id]; if (e) Object.assign(c, {title:e.title, tagline:e.tagline, lang:'es'}); });
const esCourse = c => !!(c && ES_COURSES[c.id] && uiLang() === 'es');
const routeCourse = () => { const r = courseRoute(decodeURIComponent(location.hash.slice(1))); return r ? bySlug(r) : null; };
function trText(s, d){
  const t = s.trim(); if (!t) return null;
  if (Object.prototype.hasOwnProperty.call(d.words, t)) return s.replace(t, d.words[t]);
  for (const [re, fn] of d.patterns) { const m = t.match(re); if (m) return s.replace(t, fn(...m)); }
  return null;
}
function translateTree(root){
  const lang = uiLang(), d = DICTS[lang];
  document.documentElement.lang = lang;
  if (!d || !root) return;
  const rc = routeCourse(), here = esCourse(rc) && rc.full ? 'es' : 'en';
  root.querySelectorAll(CONTENT_SEL).forEach(el => { const card = el.closest('.card'), a = card && card.querySelector('a[href^="#course-"]');
    const lg = card ? (a && esCourse(bySlug(a.getAttribute('href').slice(8))) ? 'es' : 'en') : here; el.setAttribute('lang', lg); el.setAttribute('data-ct', ''); });
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n; const todo = [];
  while ((n = w.nextNode())) { const p = n.parentElement; if (!p || p.closest('script,style,textarea,[lang="en"],[data-ct]')) continue; const r = trText(n.nodeValue, d); if (r !== null && r !== n.nodeValue) todo.push([n, r]); }
  todo.forEach(([node, r]) => node.nodeValue = r);
  root.querySelectorAll('[placeholder],[aria-label],[title]').forEach(el => ['placeholder', 'aria-label', 'title'].forEach(a => { const v = el.getAttribute(a); if (!v) return; const r = trText(v, d); if (r !== null) el.setAttribute(a, r); }));
}
let i18nBusy = false;
function i18nAfterRender(){
  i18nBusy = true;
  try {
    translateTree(document.body);
    if (uiLang() === 'es') {
      const main = $('#main');
      const rc = routeCourse();
      if (main && !document.getElementById('esnote') && esCourse(rc) && rc.full) main.insertAdjacentHTML('afterbegin', `<p class="note small" id="esnote" lang="es">Traducción al español (borrador): este curso está en español y aún no lo ha revisado un educador bilingüe. Si algo no se entiende, usa «Reportar un problema» y elige «Traducción (redacción en español)». <button class="link" data-act="toggleLang" lang="en">Read in English</button></p>`);
      else if (main && !document.getElementById('esnote') && !/^#(practice-|lesson-|glossary-|printset-|guide-)/.test(location.hash)) main.insertAdjacentHTML('afterbegin', `<p class="note small" id="esnote" lang="es">${Object.keys(ES_COURSES).length ? 'Interfaz en español (beta). Los cursos originales marcados en español tienen todo su contenido traducido; los demás cursos siguen en inglés por ahora.' : ES['Spanish interface (beta). Lessons and questions are in English for now; Spanish course content is on the way.']}</p>`);
      if (!document.getElementById('langlink')) document.querySelector('.foot').insertAdjacentHTML('beforeend', ' · <button class="link" id="langlink" data-act="toggleLang" lang="en">English</button>');
      document.title = document.title.replace(/· McLearn Media Learning Headquarters$/, '· McLearn Media Centro de Aprendizaje');
    }
    else if (!document.getElementById('langlink')) document.querySelector('.foot').insertAdjacentHTML('beforeend', ' · <button class="link" id="langlink" data-act="toggleLang" lang="es">Español</button>');
  } finally { i18nBusy = false; }
}
/* Toasts and dialogs appear after a screen is drawn: translate them as they arrive. */
if (window.MutationObserver) new MutationObserver(ms => { if (i18nBusy || uiLang() === 'en') return; i18nBusy = true;
  try { ms.forEach(m => m.addedNodes.forEach(nd => { if (nd.nodeType === 1 && (nd.classList.contains('toast') || nd.classList.contains('modal'))) translateTree(nd); })); } finally { i18nBusy = false; } })
  .observe(document.body, {childList:true});
A.toggleLang = () => { S.lang = uiLang() === 'es' ? 'en' : 'es'; save(); location.reload(); };
A.setLang = t => { S.lang = t.value; save(); location.reload(); };
const langSetting = () => `<div class="form" style="margin-bottom:10px"><div><label for="uilang">Language</label><select id="uilang" data-act="setLang" lang="">${LANGS.map(([v, t]) => `<option value="${v}" lang="${v}" ${uiLang() === v ? 'selected' : ''}>${t}</option>`).join('')}</select></div></div>`;

/* ===================== AI tutor =====================
   Answers questions on any lesson, explains wrong answers and quizzes by voice. Free in every mode:
   1. On-device AI: Chrome's built-in model (Gemini Nano) when the learner's computer supports it. Nothing leaves the device.
   2. Free cloud tutor: Gemma on Cloudflare Workers AI through /api/tutor, capped inside the free daily allowance.
      Used only after the learner allows it once.
   3. Offline tutor: always available. It answers from the course's own lessons, examples, key terms and explanations.
   Every answer is grounded in passages found by the virtual professor's search (professor.js). */
I.tutor = '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>';
I.voicequiz = '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>';
NAV.push(['tutor', 'AI tutor']);
const AFTER = [];   // functions run after every screen is drawn (see afterRender in device.js)
function extraAfterRender(){ AFTER.forEach(f => { try { f(); } catch (e) { console.error(e); } }); }
const API = '/api/';
const apiStatus = (() => { let p = null, t = 0; return (fresh) => { if (!navigator.onLine) return Promise.resolve({cloud:false, tutor:false});
  if (!p || fresh || Date.now() - t > 300000) { t = Date.now(); p = fetch(API + 'status', {cache:'no-store'}).then(r => r.ok ? r.json() : {}).then(j => ({cloud:!!j.cloud, tutor:!!j.tutor})).catch(() => ({cloud:false, tutor:false})); } return p; }; })();

const TUT = {cid:null, msgs:[], busy:false, device:null, cloud:false, ready:false, lesson:null, quiz:null, pending:null};
const SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;

/* ---------- Engines ---------- */
async function deviceAvail(){
  if (TUT.device !== null) return TUT.device;
  try { if ('LanguageModel' in self) { const a = await self.LanguageModel.availability({expectedInputs:[{type:'text', languages:['en']}], expectedOutputs:[{type:'text', languages:['en']}]}); TUT.device = a === 'unavailable' ? false : a; return TUT.device; } } catch (e) {}
  return TUT.device = false;
}
async function tutorEngines(){ const [d, s] = await Promise.all([deviceAvail(), apiStatus()]); TUT.cloud = s.tutor; TUT.ready = true; return {device:d, cloud:s.tutor}; }
const engineName = () => S.tutorMode === 'offline' ? 'offline' : TUT.device === 'available' ? 'device' : TUT.cloud && navigator.onLine && S.tutorCloud && !(typeof isU13 === 'function' && isU13()) ? 'cloud' : TUT.device ? 'device-dl' : 'offline';
const ENGINE_LABEL = {device:'On-device AI (built into this browser, private and free)', 'device-dl':'On-device AI (downloads once, then private and free)', cloud:'Free cloud tutor (Gemma on Cloudflare)', offline:'Offline tutor (answers from this course)'};

const TUTOR_RULES = 'You are the McLearn tutor, a patient expert teacher in a free study app. Use plain language, short paragraphs and a small example when it helps. Base your answer on the COURSE PASSAGES. If they do not cover the question, say so, give a careful general answer and suggest checking official sources. Never invent test rules, passing scores or laws. Keep it under 200 words.';
let LM = null;
async function askDevice(sys, prompt){
  if (!LM) LM = await self.LanguageModel.create({initialPrompts:[{role:'system', content:TUTOR_RULES}], expectedInputs:[{type:'text', languages:['en']}], expectedOutputs:[{type:'text', languages:['en']}],
    monitor(m){ m.addEventListener('downloadprogress', e => { const s = $('#tstat'); if (s) s.textContent = `Downloading the on-device AI: ${Math.round(e.loaded * 100)}%`; }); }});
  const s = await LM.clone(); try { return await s.prompt(sys + '\n\n' + prompt); } finally { s.destroy && s.destroy(); }
}
async function askCloud(c, ctx, msgs){
  const r = await fetch(API + 'tutor', {method:'POST', headers:{'content-type':'application/json', ...(typeof CL !== 'undefined' && CL.token ? {authorization:'Bearer ' + CL.token} : {})}, body:JSON.stringify({course:c ? c.title : '', context:ctx, messages:msgs})});
  const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.error || 'The cloud tutor is unavailable.'); return j.answer;
}
function passages(c, q, n){ return c ? profSearch(c, q, n || 5) : []; }
const ctxText = R => R.map(x => `[${x.d.kind}${x.d.li !== undefined ? ', Lesson ' + (x.d.li + 1) + ': ' + x.d.title : ''}] ${x.d.text}`).join('\n\n').slice(0, 5000);

/* The offline tutor: a teacher-style answer built from the course's own words. */
function offlineAnswer(c, q, R){
  if (!R.length) return {html:`<p>I couldn't find that in ${c ? esc(c.title) : 'this course'}. Try other words (a key term usually works best), or ask a free AI assistant below.</p>`, src:[]};
  const top = R[0], more = R.slice(1, 3).filter(x => x.s > top.s * 0.45);
  const terms = R.filter(x => x.d.kind === 'Key term').slice(0, 2);
  let h = `<p>Here's what your course teaches about that${top.d.li !== undefined ? ` in <a href="#lesson-${c.slug}-${top.d.li}">Lesson ${top.d.li + 1}: ${esc(top.d.title)}</a>` : ''}:</p>${paras(top.d.text)}`;
  more.forEach(x => { if (x.d.kind !== 'Key term') h += `<p><b>${x.d.kind === 'Worked example' ? 'For example' : 'It also helps to know'}:</b> ${esc(x.d.kind === 'Practice explanation' ? x.d.text.split(' Answer: ')[1] || x.d.text : x.d.text).slice(0, 700)}</p>`; });
  if (terms.length && top.d.kind !== 'Key term') h += `<p><b>Key term${terms.length > 1 ? 's' : ''}:</b> ${terms.map(x => esc(x.d.text)).join(' · ')}</p>`;
  h += `<p class="small muted">Check yourself: close this page and explain it in one sentence, then <button class="link ilink" data-act="tutorQuiz">let me quiz you on it</button>.</p>`;
  return {html:h, src:R};
}
const mdToHtml = t => esc(String(t || '').trim()).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').split(/\n\s*\n/).map(b => /^\s*([-*•]|\d+\.)\s/.test(b) ? `<ul>${b.split('\n').filter(x => x.trim()).map(x => `<li>${x.replace(/^\s*([-*•]|\d+\.)\s*/, '')}</li>`).join('')}</ul>` : `<p>${b.replace(/\n/g, '<br>')}</p>`).join('');

async function tutorAnswer(c, q, extra){
  const R = passages(c, q + ' ' + (extra || ''), 5), eng = engineName(), ctx = ctxText(R);
  const hist = TUT.msgs.filter(m => m.text).slice(-4).map(m => ({role:m.who === 'ai' ? 'assistant' : 'user', content:m.text}));
  try {
    if (eng === 'device' || eng === 'device-dl') { const t = await askDevice(`COURSE: ${c ? c.title : ''}\nCOURSE PASSAGES:\n${ctx}`, `${extra ? extra + '\n' : ''}Learner: ${q}`); return {html:mdToHtml(t), text:t, src:R, eng:'device'}; }
    if (eng === 'cloud') { const t = await askCloud(c, ctx + (extra ? '\n\n' + extra : ''), [...hist, {role:'user', content:q}]); return {html:mdToHtml(t), text:t, src:R, eng:'cloud'}; }
  } catch (e) { const o = offlineAnswer(c, q, R); o.note = (e && e.message ? e.message + ' ' : '') + 'Here is the offline answer instead.'; o.eng = 'offline'; return o; }
  const o = offlineAnswer(c, q, R); o.eng = 'offline'; return o;
}

/* ---------- Chat page: #tutor-<course> ---------- */
const srcLine = (c, R) => { const ls = [...new Set(R.filter(x => x.d.li !== undefined).map(x => x.d.li))].slice(0, 3); return ls.length ? `<p class="tiny muted">Read more: ${ls.map(li => `<a href="#lesson-${c.slug}-${li}">Lesson ${li + 1}: ${esc(c.lessons[li].title)}</a>`).join(' · ')}</p>` : ''; };
function chatHTML(c){
  return TUT.msgs.map((m, k) => m.who === 'me' ? `<div class="msg me"><p>${esc(m.text)}</p></div>`
    : `<div class="msg ai" ${k === TUT.msgs.length - 1 ? 'id="tlast"' : ''}>${m.html}${m.note ? `<p class="tiny note">${esc(m.note)}</p>` : ''}${m.src ? srcLine(c, m.src) : ''}${m.eng ? `<p class="tiny muted">${m.eng === 'offline' ? 'Offline tutor' : m.eng === 'device' ? 'On-device AI' : 'Free cloud tutor'}${m.eng === 'offline' ? '' : ' · AI can be wrong: check it against your lesson'}</p>` : ''}</div>`).join('')
    + (TUT.busy ? '<div class="msg ai"><p class="muted">Thinking…</p></div>' : '');
}
CV.tutor = c => {
  if (TUT.cid !== c.id) Object.assign(TUT, {cid:c.id, msgs:[], quiz:null, lesson:null});
  if (!TUT.ready) tutorEngines().then(() => { if (location.hash === '#tutor-' + c.slug) redraw(); });
  if (TUT.pending) { const p = TUT.pending; TUT.pending = null; setTimeout(() => p.quiz ? A.tutorQuiz() : tutorSend(p.q, p.extra), 0); }
  const n = nextLesson(c), l = TUT.lesson !== null ? c.lessons[TUT.lesson] : null, eng = engineName();
  const starters = [l ? `Explain "${l.title}" simply` : n !== null ? `Explain "${c.lessons[n].title}" simply` : `What are the most important ideas in this course?`,
    ...c.lessons.flatMap(x => (x.terms || []).slice(0, 1).map(t => `What is ${t.t}?`)).sort(() => Math.random() - 0.5).slice(0, 3)];
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a>${l ? ` · <a href="#lesson-${c.slug}-${TUT.lesson}">Lesson ${TUT.lesson + 1}</a>` : ''}</p><h1 tabindex="-1">AI tutor</h1>
  <p class="muted reading">Ask anything about ${l ? `<b>${esc(l.title)}</b> or ` : ''}this course. The tutor teaches from the course's own lessons and shows you where to read more. It can also quiz you and explain your mistakes.</p>
  <section class="band"><p class="small" style="margin:0" id="tstat">${TUT.ready ? `<b>Tutor:</b> ${esc(ENGINE_LABEL[eng])}` : 'Checking which free tutor this device can use…'}</p>
  ${TUT.ready && eng === 'offline' && TUT.cloud && S.tutorMode !== 'offline' && !S.tutorCloud && !(typeof isU13 === 'function' && isU13()) ? `<div class="note small" style="margin-top:10px"><b>Want fuller, conversational answers?</b> Turn on the free cloud tutor (ages 13 and up). Your question and the related lesson text go to McLearn's server and Cloudflare's AI to write the answer. Personal details are removed first, nothing is stored, and nothing is used for advertising. <div class="row" style="margin-top:8px"><button class="btn sm" data-act="tutorCloudOn">Turn on the cloud tutor</button></div></div>` : ''}
  <div class="row" style="margin-top:10px"><label class="small" for="tmode">Tutor mode</label><select id="tmode" data-act="tutorMode" style="width:auto">${opt('auto', S.tutorMode, 'Best free option')}${opt('offline', S.tutorMode, 'Offline only')}</select>
  ${S.tutorCloud ? '<button class="btn sm ghost" data-act="tutorCloudOff">Turn off the cloud tutor</button>' : ''}</div></section>
  <section class="band" id="tchatwrap"><div class="chat" id="tchat" aria-live="polite">${TUT.msgs.length ? chatHTML(c) : '<p class="muted">Start with a question, or tap one of these:</p>'}</div>
  ${TUT.quiz && !TUT.quiz.done ? quizCard(c) : ''}
  <div class="chips" style="margin:10px 0">${starters.map(s => `<button class="chip" data-act="tutorAsk" data-q="${esc(s)}">${esc(s)}</button>`).join('')}<button class="chip" data-act="tutorQuiz">Quiz me</button></div>
  <form data-form="tutor" class="row"><label class="sr" for="tq">Your question</label><input id="tq" name="q" maxlength="500" placeholder="Ask the tutor…" style="flex:3 1 240px" enterkeyhint="send" autocomplete="off">
  ${SR ? '<button type="button" class="btn quiet" data-act="tutorMic" aria-label="Ask by voice">🎤 Speak</button>' : ''}<button class="btn">Ask</button></form>
  <div class="row" style="margin-top:10px">${DEV.speech && TUT.msgs.some(m => m.who === 'ai') ? `<button class="btn sm quiet" data-act="tutorListen">${PLAY}Read the last answer aloud</button>` : ''}<a class="btn sm quiet" href="#voicequiz-${c.slug}">Voice quiz</a>${TUT.msgs.length ? '<button class="btn sm ghost" data-act="tutorClear">Clear chat</button>' : ''}</div>
  <details style="margin-top:12px"><summary>Ask a different AI assistant</summary>${aiPanel(`I am studying ${c.title}. ${(TUT.msgs.filter(m => m.who === 'me').pop() || {text:''}).text}`, 'tai')}</details></section>
  <p class="tiny muted">The tutor is a study aid. It can be wrong, and it is not an official source for any test, license or requirement.</p>`;
};
V.tutor = () => `<h1 tabindex="-1">AI tutor</h1><p class="muted reading">Pick a course. The tutor answers your questions from that course's lessons, explains the questions you miss, and quizzes you, by voice if you like. It is free and works offline.</p>
  <div class="grid">${courses.slice().sort((a, b) => !!prog(b.id).started - !!prog(a.id).started || !!FULL[b.id] - !!FULL[a.id]).map(c => `<article class="card"><div>${divTag(c)}</div><h3>${esc(c.title)}</h3><p>${nLessons(c)} lessons${prog(c.id).started ? ' · ' + cpct(c) + '% done' : ''}</p><div class="row"><a class="btn quiet" href="#tutor-${c.slug}">Ask the tutor</a><a class="btn ghost sm" href="#voicequiz-${c.slug}">Voice quiz</a></div></article>`).join('')}</div>`;

async function tutorSend(q, extra){
  const c = byId(TUT.cid); if (!c || TUT.busy) return; q = String(q || '').trim(); if (!q) return;
  TUT.msgs.push({who:'me', text:q}); TUT.busy = true; drawChat();
  if (!TUT.ready) await tutorEngines();
  const a = await tutorAnswer(c, q, extra); TUT.busy = false; TUT.msgs.push({who:'ai', ...a}); TUT.msgs = TUT.msgs.slice(-30);
  log(`Asked the tutor: ${q.slice(0, 80)}`); drawChat(); const el = $('#tlast'); if (el) el.scrollIntoView({block:'nearest'});
}
function drawChat(){ const el = $('#tchat'); if (!el) return redraw(); const c = byId(TUT.cid); el.innerHTML = chatHTML(c); const l = $('#tlast'); if (l) l.scrollIntoView({block:'nearest'}); }

/* ---------- Quiz me (in the chat) ---------- */
function pickQuizItem(c){
  const lastQ = TUT.msgs.filter(m => m.who === 'me').pop(), R = lastQ ? passages(c, lastQ.text, 12).filter(x => x.d.qi !== undefined) : [];
  const missed = missedIn(c), pool = R.length ? R.map(x => x.d.qi) : missed.length ? missed : c.questions.map((_, i) => i);
  return pool[Math.floor(Math.random() * pool.length)];
}
function quizCard(c){ const Z = TUT.quiz, q = c.questions[Z.qi];
  return `<div class="band qbox tquiz" style="box-shadow:none"><p class="small muted" style="margin:0">Quick quiz</p><p style="font-weight:600">${esc(q.q)}</p><div class="opts">${q.choices.map((ch, n) => { const cls = Z.picked === undefined ? '' : n === q.answer ? 'right' : n === Z.picked ? 'wrong' : '';
    return `<button class="opt ${cls}" data-act="tutorPick" data-n="${n}" ${Z.picked === undefined ? '' : 'disabled'}><span class="k">${'ABCDE'[n]}</span><span>${esc(ch)}</span></button>`; }).join('')}</div></div>`; }
function recordAnswer(cid, qi, ok){ S.questionAttempts++; if (ok) S.correctAnswers++; S.qLast[cid + ':' + qi] = ok ? 1 : 0;
  if (typeof srsGrade === 'function') { const k = `q|${cid}|${qi}`; if (!ok) srsGrade(k, 0); else if (S.srs[k]) srsGrade(k, 2); } save(); }

/* ---------- Explain my mistake (practice, review, diagnostics; never in timed exams) ---------- */
async function explainMistake(c, qi, picked, box){
  const q = c.questions[qi], right = q.choices[q.answer], mine = picked >= 0 ? q.choices[picked] : 'a typed answer that matches none of the choices';
  const R = passages(c, `${q.q} ${right}`, 4), eng = TUT.ready ? engineName() : (await tutorEngines(), engineName());
  box.innerHTML = '<p class="muted small">The tutor is looking at your answer…</p>';
  const ask = `The learner answered a practice question wrongly. Question: ${q.q}\nChoices: ${q.choices.map((x, n) => 'ABCDE'[n] + ') ' + x).join(' ')}\nLearner chose: ${mine}\nCorrect answer: ${right}\nOfficial explanation: ${q.explanation}\nExplain kindly why their choice is tempting but wrong, why the correct answer is right, and give one memory tip. End with one short self-check question.`;
  let html, used = 'offline';
  try {
    if (eng === 'device' || eng === 'device-dl') { html = mdToHtml(await askDevice('COURSE PASSAGES:\n' + ctxText(R), ask)); used = 'device'; }
    else if (eng === 'cloud') { html = mdToHtml(await askCloud(c, ctxText(R), [{role:'user', content:ask}])); used = 'cloud'; }
  } catch (e) { html = null; }
  if (!html) {
    const lesson = R.find(x => x.d.li !== undefined && x.d.kind !== 'Practice explanation');
    html = `<p><b>Why "${esc(mine)}" is tempting:</b> it ${/all|always|never|only/i.test(mine) ? 'uses an absolute word, and absolutes are rarely right in this field' : q.choices.indexOf(mine) >= 0 && mine.length > right.length + 20 ? 'sounds thorough, but extra detail does not make it answer this question' : 'is related to the topic, but it does not answer exactly what was asked'}. Reread the last line of the question and ask: which choice does that, first and best?</p>
    <p><b>Why "${esc(right)}" is right:</b> ${esc(q.explanation)}</p>
    ${lesson ? `<p><b>From your lesson</b> (<a href="#lesson-${c.slug}-${lesson.d.li}">Lesson ${lesson.d.li + 1}: ${esc(lesson.d.title)}</a>): ${esc(lesson.d.text.length > 500 ? lesson.d.text.slice(0, 500) + '…' : lesson.d.text)}</p>` : ''}
    <p class="small"><b>Memory tip:</b> say the rule in your own words, out loud, then write it on a flashcard. This question is now in your spaced review, so it will come back right before you would forget it.</p>`;
  }
  box.innerHTML = `<div class="tutorbox"><p class="small" style="margin:0 0 6px"><b>Tutor:</b> <span class="muted">${used === 'offline' ? 'from your course' : used === 'device' ? 'on-device AI' : 'free cloud tutor'}</span></p>${html}
    <div class="row" style="margin-top:8px"><a class="btn sm quiet" href="#tutor-${c.slug}" data-act="tutorFollow" data-c="${c.id}" data-q="${esc(q.q.slice(0, 200))}">Ask a follow-up</a>${DEV.speech ? `<button class="btn sm ghost" data-act="tutorReadBox">${PLAY}Read aloud</button>` : ''}</div></div>`;
}
AFTER.push(() => {
  const fb = document.querySelector('#main .qbox .fb.bad'), next = document.getElementById('nextq');
  if (fb && next && P && !P.exam && !P.done && /^#practice-/.test(location.hash) && !fb.querySelector('.tutorx')) {
    next.insertAdjacentHTML('beforebegin', `<div class="tutorx noprint"><button class="btn sm quiet" data-act="tutorExplain">Explain my mistake</button></div>`);
  }
  const art = document.querySelector('#main article.reading'), m = location.hash.match(/^#lesson-(.+)-(\d+)$/);
  if (art && m && !document.getElementById('lessontutor')) {
    const c = bySlug(m[1]), i = +m[2];
    art.insertAdjacentHTML('afterend', `<section class="band reading noprint" id="lessontutor"><h2>Ask the tutor about this lesson</h2><form data-form="lessonTutor" data-c="${c.slug}" data-i="${i}" class="row"><label class="sr" for="ltq">Your question about this lesson</label><input id="ltq" name="q" maxlength="500" placeholder="What part is unclear?" style="flex:3 1 240px"><button class="btn">Ask</button></form>
      <div class="chips" style="margin-top:8px"><button class="chip" data-act="lessonTutorAsk" data-c="${c.slug}" data-i="${i}" data-q="Explain this lesson simply, like I'm new to it.">Explain it simply</button><button class="chip" data-act="lessonTutorAsk" data-c="${c.slug}" data-i="${i}" data-q="Give me a new real-world example of this lesson's main idea.">Another example</button><button class="chip" data-act="lessonTutorQuiz" data-c="${c.slug}" data-i="${i}">Quiz me on it</button></div></section>`);
  }
});
document.addEventListener('submit', e => { const f = e.target, d = f.dataset.form;
  if (d === 'tutor') { e.preventDefault(); const q = String(new FormData(f).get('q') || '').trim(); if (!q) { toast('Type a question first.'); return; } f.reset(); tutorSend(q); }
  if (d === 'lessonTutor') { e.preventDefault(); const q = String(new FormData(f).get('q') || '').trim(); if (!q) { toast('Type a question first.'); return; } A.lessonTutorAsk({dataset:{c:f.dataset.c, i:f.dataset.i, q}}); }
});
function listenOnce(onText, onEnd){
  const r = new SR(); r.lang = /^en/i.test(DEV.lang) ? DEV.lang : 'en-US'; r.interimResults = false; r.maxAlternatives = 3;
  r.onresult = e => onText([...e.results[0]].map(x => x.transcript)); r.onerror = e => onEnd && onEnd(e.error); r.onend = () => onEnd && onEnd(); r.start(); return r;
}
Object.assign(A, {
  tutorAsk(b){ tutorSend(b.dataset.q); },
  tutorClear(){ TUT.msgs = []; TUT.quiz = null; redraw(); },
  tutorMode(t){ S.tutorMode = t.value === 'offline' ? 'offline' : 'auto'; save(); redraw(); },
  tutorCloudOn(){ if (typeof isU13 === 'function' && isU13()) { toast('The cloud tutor is for learners 13 and older. The offline tutor still works.'); return; }
    ask('The cloud tutor is for learners 13 and older. Your question and the related lesson text are sent to McLearn\'s server and Cloudflare Workers AI to write the answer. Personal details such as emails and phone numbers are removed first, and nothing is stored. Please don\'t type your full name, address or school.', () => { S.tutorCloud = true; save(); toast('The free cloud tutor is on. You can turn it off here at any time.'); redraw(); }, 'I am 13 or older. Turn it on'); },
  tutorCloudOff(){ S.tutorCloud = false; save(); redraw(); },
  tutorListen(){ if (SPK.on) { speakStop(); return; } speakStart(() => [...document.querySelectorAll('#tlast :is(p, li):not(.tiny)')]); },
  tutorReadBox(b){ if (SPK.on) { speakStop(); return; } const box = b.closest('.tutorbox'); speakStart(() => [...box.querySelectorAll(':scope > p:not(.small), :scope li')]); },
  tutorMic(b){ if (!SR) return; b.disabled = true; b.textContent = '🎤 Listening…';
    try { listenOnce(t => { const i = $('#tq'); if (i) i.value = t[0]; tutorSend(t[0]); }, () => { b.disabled = false; b.textContent = '🎤 Speak'; }); } catch (e) { b.disabled = false; toast('This browser could not use the microphone.'); } },
  tutorQuiz(){ const c = byId(TUT.cid); if (!c) return; TUT.quiz = {qi:pickQuizItem(c)}; redraw(); const z = document.querySelector('.tquiz'); if (z) z.scrollIntoView({block:'center'}); },
  tutorPick(b){ const c = byId(TUT.cid), Z = TUT.quiz; if (!Z || Z.picked !== undefined) return; Z.picked = +b.dataset.n; const q = c.questions[Z.qi], ok = Z.picked === q.answer; recordAnswer(c.id, Z.qi, ok);
    TUT.msgs.push({who:'me', text:`Quiz: ${q.q}  My answer: ${q.choices[Z.picked]}`});
    TUT.msgs.push({who:'ai', html:`<p><b>${ok ? 'Correct!' : 'Not quite.'}</b> ${ok ? '' : `The answer is <b>${esc(q.choices[q.answer])}</b>.`}</p><p>${esc(q.explanation)}</p><p class="small"><button class="link ilink" data-act="tutorQuiz">Another question</button>${ok ? '' : ` · <button class="link ilink" data-act="tutorWhy" data-qi="${Z.qi}" data-n="${Z.picked}">Explain my mistake in more depth</button>`}</p>`, text:(ok ? 'Correct. ' : 'Not quite. ') + q.explanation});
    TUT.quiz = null; redraw(); const l = $('#tlast'); if (l) l.scrollIntoView({block:'center'}); },
  tutorWhy(b){ const c = byId(TUT.cid); TUT.msgs.push({who:'ai', html:'<div class="tw"></div>', text:''}); redraw(); const el = [...document.querySelectorAll('#tchat .tw')].pop(); explainMistake(c, +b.dataset.qi, +b.dataset.n, el).then(() => { TUT.msgs[TUT.msgs.length - 1].html = el.innerHTML; }); },
  tutorExplain(b){ if (!P || P.picked === null) return; const it = P.list[P.i], c = byId(it.c); b.disabled = true; explainMistake(c, it.qi, P.picked, b.closest('.tutorx')); },
  tutorFollow(b, e){ const c = byId(b.dataset.c); TUT.cid = c.id; TUT.msgs = []; TUT.lesson = null; TUT.quiz = null; TUT.pending = {q:`I missed this question: "${b.dataset.q}". Can you explain the idea behind it another way?`}; location.hash = 'tutor-' + c.slug; },
  lessonTutorAsk(b){ const c = bySlug(b.dataset.c), i = +b.dataset.i; Object.assign(TUT, {cid:c.id, msgs:[], quiz:null, lesson:i, pending:{q:b.dataset.q, extra:`The learner is reading Lesson ${i + 1}: ${c.lessons[i].title}. Objective: ${c.lessons[i].objective}`}}); location.hash = 'tutor-' + c.slug; },
  lessonTutorQuiz(b){ const c = bySlug(b.dataset.c), i = +b.dataset.i; Object.assign(TUT, {cid:c.id, msgs:[{who:'me', text:`Quiz me on ${c.lessons[i].title}`}], lesson:i, quiz:null, pending:{quiz:true}}); location.hash = 'tutor-' + c.slug; }
});

/* ---------- Voice quiz: #voicequiz-<course>. Hands-free where the browser can listen; tap to answer anywhere. ---------- */
const VQ = {cid:null, list:[], i:0, score:0, picked:null, on:false, heard:'', rec:null, gen:0};
function say(text){ return new Promise(res => { if (!DEV.speech) return res(); const u = new SpeechSynthesisUtterance(text);
  const v = S.voice && speechSynthesis.getVoices().find(x => x.voiceURI === S.voice); if (v) { u.voice = v; u.lang = v.lang; } else u.lang = /^en/i.test(DEV.lang) ? DEV.lang : 'en-US';
  u.rate = S.speechRate; u.onend = u.onerror = () => res(); speechSynthesis.speak(u); }); }
function parseChoice(alts, q){
  for (const raw of alts) { const t = ' ' + lc(raw).replace(/[^a-z0-9 ]/g, ' ') + ' ';
    if (/\b(stop|quit|end|finish)\b/.test(t)) return 'stop'; if (/\b(repeat|again|say that)\b/.test(t)) return 'repeat'; if (/\b(skip|pass|next)\b/.test(t)) return 'skip';
    const m = t.match(/\b(?:option|answer|letter|choice|it s|its|is)?\s*(a|b|c|d|ay|eh|bee|be|see|sea|si|dee|de)\b/); const W = {a:0, ay:0, eh:0, b:1, bee:1, be:1, c:2, see:2, sea:2, si:2, d:3, dee:3, de:3};
    const o = t.match(/\b(first|one|second|two|third|three|fourth|four|last)\b/); const O = {first:0, one:0, second:1, two:1, third:2, three:2, fourth:3, four:3, last:q.choices.length - 1};
    if (m && W[m[1]] !== undefined && W[m[1]] < q.choices.length && t.trim().split(' ').length <= 4) return W[m[1]];
    if (o) return O[o[1]];
    const tw = new Set(toks(raw)); let best = -1, bs = 0; q.choices.forEach((ch, n) => { const ct = toks(ch), hit = ct.filter(w => tw.has(w)).length / Math.max(1, ct.length); if (hit > bs) { bs = hit; best = n; } }); if (bs >= 0.5) return best;
    if (m && W[m[1]] !== undefined && W[m[1]] < q.choices.length) return W[m[1]]; }
  return null;
}
const vqQ = () => { const it = VQ.list[VQ.i]; return it && byId(it.c).questions[it.qi]; };
CV.voicequiz = c => {
  if (VQ.cid !== c.id) Object.assign(VQ, {cid:c.id, list:[], i:0, score:0, picked:null, on:false});
  const q = vqQ(), done = VQ.list.length && VQ.i >= VQ.list.length;
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#tutor-${c.slug}">AI tutor</a></p><h1 tabindex="-1">Voice quiz</h1>
  <p class="muted reading">The tutor reads each question and its choices aloud. ${SR ? 'Say the letter (for example "B") or the answer itself. You can also say "repeat", "skip" or "stop".' : 'Tap your answer. (This browser can read aloud but cannot listen; Chrome, Edge and Safari can.)'} Great for practicing on a walk, in the car as a passenger, or with tired eyes.</p>
  ${!VQ.list.length ? `<section class="band"><h2>Start a voice quiz</h2><div class="row">${[5, 10, 20].map(n => `<button class="btn ${n === 10 ? '' : 'quiet'}" data-act="vqStart" data-n="${n}">${n} questions</button>`).join('')}${missedIn(c).length ? `<button class="btn ghost" data-act="vqStart" data-n="10" data-missed="1">My missed questions</button>` : ''}</div>
    ${DEV.speech ? '' : '<p class="note small">This device cannot read aloud, so the quiz will show the questions on screen.</p>'}</section>`
  : done ? `<section class="band qbox"><h2>Voice quiz complete</h2><div class="score">${VQ.score}/${VQ.list.length}</div><p>${pct(VQ.score, VQ.list.length)}% correct. Missed questions are now in your spaced review.</p><div class="row"><button class="btn" data-act="vqReset">Another voice quiz</button><a class="btn quiet" href="#tutor-${c.slug}">Talk it over with the tutor</a></div></section>`
  : `<section class="band qbox"><div class="row" style="justify-content:space-between"><span class="muted small">Question ${VQ.i + 1} of ${VQ.list.length}</span><span class="muted small">${VQ.score} correct</span></div>${meter(pct(VQ.i, VQ.list.length))}
    <h2 class="qtext">${esc(q.q)}</h2><div class="opts">${q.choices.map((ch, n) => { const cls = VQ.picked === null ? '' : n === q.answer ? 'right' : n === VQ.picked ? 'wrong' : ''; return `<button class="opt ${cls}" data-act="vqPick" data-n="${n}" ${VQ.picked === null ? '' : 'disabled'}><span class="k">${'ABCDE'[n]}</span><span>${esc(ch)}</span></button>`; }).join('')}</div>
    ${VQ.picked !== null ? `<div class="fb ${VQ.picked === q.answer ? 'good' : 'bad'}"><b>${VQ.picked === q.answer ? 'Correct.' : 'Not quite.'}</b> ${VQ.picked === q.answer ? '' : 'The answer is ' + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 0">${esc(q.explanation)}</p></div>` : ''}
    <p class="small" role="status" id="vqstat">${VQ.heard ? 'Heard: "' + esc(VQ.heard) + '"' : ''}</p>
    <div class="row">${VQ.on ? '<button class="btn quiet" data-act="vqStop">Pause voice</button>' : DEV.speech ? `<button class="btn" data-act="vqGo">${PLAY}${VQ.i || VQ.picked !== null ? 'Resume voice' : 'Start voice'}</button>` : ''}
    ${SR && !VQ.on ? '<button class="btn quiet" data-act="vqListen">🎤 Answer by voice</button>' : ''}${VQ.picked !== null ? '<button class="btn quiet" data-act="vqNext" id="vqnext">Next question</button>' : ''}<button class="btn ghost" data-act="vqReset">End quiz</button></div></section>`}`;
};
async function vqRun(){
  const g = ++VQ.gen;
  while (VQ.on && g === VQ.gen && VQ.i < VQ.list.length) {
    const q = vqQ(); if (!q) break;
    if (VQ.picked === null) {
      await say(`Question ${VQ.i + 1}. ${q.q}`); if (!VQ.on || g !== VQ.gen) return;
      for (let n = 0; n < q.choices.length; n++) { await say(`${'ABCDE'[n]}. ${q.choices[n]}`); if (!VQ.on || g !== VQ.gen) return; }
      if (!SR) { VQ.on = false; redraw(); return; }
      const r = await vqHear(q); if (!VQ.on || g !== VQ.gen) return;
      if (r === 'stop') { VQ.on = false; await say('Pausing the quiz. Tap resume when you are ready.'); redraw(); return; }
      if (r === 'repeat') continue;
      if (r === 'skip') { VQ.i++; VQ.picked = null; redraw(); continue; }
      if (r === null) { await say('I did not catch that. Say A, B, C or D. Or say repeat.'); const r2 = await vqHear(q); if (!VQ.on || g !== VQ.gen) return; if (typeof r2 !== 'number') { VQ.on = false; await say('Pausing. Tap your answer, or tap resume.'); redraw(); return; } vqAnswer(r2); }
      else vqAnswer(r);
    }
    const ok = VQ.picked === q.answer;
    await say(ok ? `Correct. ${q.explanation}` : `Not quite. The answer is ${'ABCDE'[q.answer]}, ${q.choices[q.answer]}. ${q.explanation}`); if (!VQ.on || g !== VQ.gen) return;
    VQ.i++; VQ.picked = null; VQ.heard = ''; redraw();
  }
  if (VQ.i >= VQ.list.length && VQ.on) { VQ.on = false; finishVQ(); await say(`Quiz complete. You got ${VQ.score} out of ${VQ.list.length}.`); }
}
function vqHear(q){ return new Promise(res => { let got = null; const st = $('#vqstat'); if (st) st.textContent = '🎤 Listening… say A, B, C or D';
  try { VQ.rec = listenOnce(t => { VQ.heard = t[0]; got = parseChoice(t, q); }, () => { VQ.rec = null; res(got); }); } catch (e) { res('stop'); } }); }
function vqAnswer(n){ const it = VQ.list[VQ.i], q = vqQ(); if (VQ.picked !== null || !q) return; VQ.picked = n; const ok = n === q.answer; if (ok) VQ.score++; recordAnswer(it.c, it.qi, ok); redraw(); }
function finishVQ(){ const c = byId(VQ.cid); S.practiceHistory.unshift({course:c.id, date:new Date().toISOString(), score:VQ.score, total:VQ.list.length}); log(`Voice quiz: ${c.title}, ${VQ.score}/${VQ.list.length}`); save(); redraw(); }
Object.assign(A, {
  vqStart(b){ const c = byId(VQ.cid), n = +b.dataset.n, pool = b.dataset.missed ? missedIn(c) : c.questions.map((_, i) => i); Object.assign(VQ, {list:shuffle(pool).slice(0, n).map(qi => ({c:c.id, qi})), i:0, score:0, picked:null, heard:''});
    startCourse(c); if (DEV.speech) { VQ.on = true; redraw(); vqRun(); } else redraw(); },
  vqGo(){ VQ.on = true; redraw(); vqRun(); },
  vqStop(){ VQ.on = false; VQ.gen = (VQ.gen || 0) + 1; if (DEV.speech) speechSynthesis.cancel(); if (VQ.rec) try { VQ.rec.abort(); } catch (e) {} redraw(); },
  vqPick(b){ if (VQ.on) { VQ.gen++; speechSynthesis.cancel(); if (VQ.rec) try { VQ.rec.abort(); } catch (e) {} } vqAnswer(+b.dataset.n); if (VQ.on) vqRun(); },
  vqNext(){ VQ.i++; VQ.picked = null; VQ.heard = ''; if (VQ.i >= VQ.list.length) finishVQ(); else redraw(); },
  vqListen(){ const q = vqQ(); if (!q) return; vqHear(q).then(r => { if (typeof r === 'number') vqAnswer(r); else { const st = $('#vqstat'); if (st) st.textContent = VQ.heard ? `Heard "${VQ.heard}", but couldn't match it to a choice. Try saying just the letter.` : 'Nothing heard. Check the microphone permission.'; } }); },
  vqReset(){ A.vqStop(); Object.assign(VQ, {list:[], i:0, score:0, picked:null}); redraw(); }
});
addEventListener('hashchange', () => { if (VQ.on && !location.hash.startsWith('#voicequiz-')) A.vqStop(); });

/* ===================== Video and audio for every lesson =====================
   Videos live free on YouTube (McLearn Media's channel). Each lesson shows its video when one is listed, and every lesson
   can always be heard with the device's own voice (full lesson or a 2-minute summary).

   HOW TO ADD A VIDEO (no rebuild needed):
   1. Record the lesson using the script from the Video studio page (#studio), and upload it to YouTube
      (Public or Unlisted).
   2. In the Video studio, paste the YouTube link next to the lesson, then press "Copy media file".
   3. On GitHub, open learn/media.json, replace its text with what you copied, and commit. It is live in about a minute.
   A lesson can also carry "video" (a YouTube link or ID) and "audio" (an .mp3 link) in its course source file.

   ACCESSIBILITY FIELDS (optional, per lesson in media.json):
     "captions": true          the YouTube video has edited (not only automatic) captions
     "mp4": "https://…mp4"     a self-hosted video instead of YouTube, played with the browser's own controls
     "vtt": "https://…vtt"     WebVTT captions for the mp4 (shown by default)
     "transcript": "text"      a full transcript, shown under the video or audio
   Nothing ever plays by itself: videos load only when the learner presses play. */
I.studio = '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3z"/>';
NAV.push(['studio', 'Video studio']);
const MEDIA = {data:{}, loaded:false, draft:null};
function loadMedia(){ return fetch('media.json', {cache:'no-cache'}).then(r => r.ok ? r.json() : {}).catch(() => ({})).then(j => { MEDIA.data = j && typeof j === 'object' ? j : {}; MEDIA.loaded = true; }); }
loadMedia().then(() => { if (/^#(lesson-|studio)/.test(location.hash)) redraw(); });
const ytId = v => { v = String(v || '').trim(); const m = v.match(/(?:youtu\.be\/|v=|embed\/|shorts\/|live\/)([A-Za-z0-9_-]{11})/); return m ? m[1] : /^[A-Za-z0-9_-]{11}$/.test(v) ? v : ''; };
function lessonMedia(c, i){ const l = c.lessons[i] || {}, m = (MEDIA.data[c.id] || {})[i] || {};
  const https = v => /^https:\/\//.test(v || '') ? v : '';
  return {yt:ytId(m.youtube || m.video || l.video), audio:https(m.audio || l.audio), mp4:https(m.mp4), vtt:https(m.vtt), captions:!!m.captions || !!https(m.vtt), transcript:String(m.transcript || l.transcript || ''), title:m.title || ''}; }

AFTER.push(() => {
  const m = location.hash.match(/^#lesson-(.+)-(\d+)$/), art = document.querySelector('#main article.reading'); if (!m || !art || document.getElementById('watch')) return;
  const c = bySlug(m[1]), i = +m[2], md = lessonMedia(c, i), anchor = art.querySelector('.objective'); if (!anchor) return;
  anchor.insertAdjacentHTML('afterend', `<section class="watch noprint" id="watch" aria-label="Watch or listen">
    ${md.mp4 ? `<video controls preload="none" playsinline style="width:100%;border-radius:14px" title="Video: ${esc(c.lessons[i].title)}"><source src="${esc(md.mp4)}" type="video/mp4">${md.vtt ? `<track kind="captions" srclang="en" label="English" src="${esc(md.vtt)}" default>` : ''}</video>`
      : md.yt ? `<div class="yt" data-yt="${md.yt}"><button class="ytplay" data-act="ytPlay" data-id="${md.yt}" aria-label="Play the video for this lesson: ${esc(c.lessons[i].title)}"><img src="https://i.ytimg.com/vi/${md.yt}/hqdefault.jpg" alt="" loading="lazy"><span aria-hidden="true">${PLAY}</span></button></div>` : ''}
    ${md.mp4 || md.yt ? `<p class="tiny muted">${md.yt && !md.mp4 ? `Video plays from YouTube${navigator.onLine ? '' : ' and needs a connection'}. ` : ''}${md.captions ? 'Captions are on by default.' : md.yt ? 'Captions coming soon; YouTube\'s automatic captions are on in the meantime.' : 'Captions coming soon.'}</p>` : ''}
    ${md.audio ? `<audio controls preload="none" src="${esc(md.audio)}" style="width:100%" title="Audio: ${esc(c.lessons[i].title)}"></audio>` : ''}
    ${md.yt || md.mp4 || md.audio ? `<details><summary>Transcript</summary>${md.transcript ? paras(md.transcript) : '<p class="small">A word-for-word transcript is coming soon. The full lesson text on this page covers everything in the recording.</p>'}</details>` : ''}
    <div class="row">${DEV.speech ? `<button class="btn sm quiet" data-act="listenSummary" data-c="${c.slug}" data-i="${i}">${PLAY}2-minute audio summary</button>` : ''}
    ${md.yt ? '' : '<span class="tiny muted">Video for this lesson is coming. Until then, listen with your device\'s voice.</span>'}</div></section>`);
});
function summaryText(c, i){ const l = c.lessons[i], ideas = keyIdeas(l, 7);
  return [`Lesson ${i + 1}: ${l.title}. In two minutes.`, `By the end, you should be able to ${String(l.objective || '').replace(/^[A-Z]/, x => x.toLowerCase())}`, ...ideas,
    (l.terms || []).length ? 'Key terms: ' + l.terms.slice(0, 5).map(t => t.t + ', ' + firstSentence(t.d)).join('. ') + '.' : '', 'Now try the quick check to lock it in.'].filter(Boolean); }

/* ---------- Video scripts, written from each lesson ---------- */
const wordsIn = t => String(t || '').split(/\s+/).filter(Boolean).length;
function videoScript(c, i){
  const l = c.lessons[i], ideas = keyIdeas(l, 8), ex = String(l.example || '').split(/\n\s*\n/).map(p => p.trim()).filter(Boolean), q = (l.quiz || [])[0], nx = c.lessons[i + 1];
  const S1 = [];
  S1.push(['TITLE CARD', `McLearn Media · ${c.title}\nLesson ${i + 1}: ${l.title}`]);
  S1.push(['HOOK (about 15 seconds)', `Welcome back to McLearn Media. In this lesson, "${l.title}," you'll learn to ${String(l.objective || '').replace(/^[A-Z]/, x => x.toLowerCase()).replace(/\.$/, '')}. ${c.division === 'academic' ? 'This shows up on the test, so stay with me.' : 'Let\'s get into it.'}`]);
  ideas.forEach((t, k) => { const term = (l.terms || []).find(x => lc(t).includes(lc(x.t)));
    S1.push([`TEACH ${k + 1}`, `${t}${term ? `\n[ON SCREEN: ${term.t}: ${term.d}]` : `\n[ON SCREEN: ${t.split(/[,:;]/)[0].slice(0, 70)}]`}`]); });
  if (ex.length) S1.push(['SHOW ME: WORKED EXAMPLE', ex.slice(0, 3).join('\n\n') + '\n[ON SCREEN: walk through each step as you say it]']);
  if ((l.terms || []).length) S1.push(['KEY TERMS RECAP', l.terms.map(t => `${t.t}: ${t.d}`).join('\n')]);
  if (q) S1.push(['CHECK YOURSELF', `Pause the video and answer this:\n${q.q}\n${q.choices.map((x, n) => 'ABCDE'[n] + ') ' + x).join('\n')}\n[PAUSE 3 SECONDS]\nThe answer is ${'ABCDE'[q.answer]}: ${q.choices[q.answer]}. ${q.explanation}`]);
  S1.push(['CLOSE (about 15 seconds)', `That's ${l.title}. Open the McLearn Media Learning Headquarters app to do the quick check, try the practice exercises and ask the AI tutor anything you're unsure about.${nx ? ` Next up: "${nx.title}."` : ' You have reached the end of this course. Take the final practice test next.'} See you there.`]);
  const words = S1.reduce((n, s) => n + wordsIn(s[1].replace(/\[[^\]]*\]/g, '')), 0);
  return {parts:S1, words, min:Math.max(1, Math.round(words / 140))};
}
const scriptText = (c, i) => { const s = videoScript(c, i); return `VIDEO SCRIPT · ${c.title} · Lesson ${i + 1}: ${c.lessons[i].title}\nAbout ${s.min} minute${s.min === 1 ? '' : 's'} at a relaxed pace (${s.words} words). Lines in [brackets] are on-screen or production notes, not spoken.\n\n` + s.parts.map(([h, t]) => `== ${h} ==\n${t}`).join('\n\n') + `\n\nSuggested YouTube title: ${c.lessons[i].title} | ${c.title} | McLearn Media\nSuggested description: ${c.lessons[i].objective} Free lesson, practice and AI tutor: https://mclearn-media.pages.dev/learn/#lesson-${c.slug}-${i}${c.division === 'academic' ? '\nIndependent study material. Not affiliated with or endorsed by ' + (c.publisher || 'the test publisher') + '.' : ''}`; };
function dl(name, text, type){ const blob = new Blob([text], {type:type || 'text/plain'}), url = URL.createObjectURL(blob), a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000); }

const ST = {cid:null, open:null};
V.studio = () => {
  const c = byId(ST.cid) || courses.find(x => FULL[x.id]) || courses[0]; ST.cid = c.id;
  if (FULL[c.id] && !c.full) { ensureFull(c).then(() => location.hash === '#studio' && redraw()); return `<h1 tabindex="-1">Video studio</h1><p class="muted">Opening ${esc(c.title)}…</p>`; }
  const D = MEDIA.draft || (MEDIA.draft = JSON.parse(JSON.stringify(MEDIA.data || {}))), cm = D[c.id] || {}, have = c.lessons.filter((_, i) => lessonMedia(c, i).yt).length;
  return `<h1 tabindex="-1">Video studio</h1><p class="muted reading">For McLearn Media staff. Every lesson has a ready-to-record video script written from the lesson itself. Record it, upload it free to YouTube, then paste the link here so the video appears at the top of the lesson for every learner.</p>
  <section class="band"><div class="row"><label for="stc">Course</label><select id="stc" data-act="studioCourse" style="width:auto">${courses.filter(x => FULL[x.id]).map(x => opt(x.id, c.id, x.title)).join('')}</select>
    <button class="btn sm quiet" data-act="studioAll">Download all ${c.lessons.length} scripts</button></div>
    <p class="small" style="margin-top:10px">${have} of ${nLessons(c)} lessons have a video. Learners can always listen to any lesson with their device's voice.</p></section>
  <section class="band"><h2>Lessons</h2><ol class="lessons">${c.lessons.map((l, i) => { const md = lessonMedia(c, i), s = videoScript(c, i), cur = (cm[i] || {}).youtube || '';
    return `<li class="${md.yt ? 'done' : ''}"><span class="n" aria-hidden="true">${md.yt ? '▶' : i + 1}</span><div><b>${esc(l.title)}</b><small>Script: about ${s.min} min · ${md.yt ? 'video live' : 'no video yet'}</small>
      <div class="row" style="margin-top:6px"><label class="sr" for="yt${i}">YouTube link for lesson ${i + 1}</label><input id="yt${i}" data-yt="${i}" value="${esc(cur)}" placeholder="Paste YouTube link" style="flex:2 1 200px">
      <button class="btn sm quiet" data-act="studioScript" data-i="${i}">${ST.open === i ? 'Hide script' : 'Script'}</button><button class="btn sm ghost" data-act="studioDl" data-i="${i}">Download</button></div>
      ${ST.open === i ? `<pre class="script">${esc(scriptText(c, i))}</pre><button class="btn sm quiet" data-act="studioCopy" data-i="${i}">Copy script</button>` : ''}</div></li>`; }).join('')}</ol></section>
  <section class="band"><h2>Publish the videos</h2><p>When you have pasted links, copy the media file and paste it into <code>learn/media.json</code> on GitHub (open the file, press the pencil, replace everything, then "Commit changes"). The site updates in about a minute. No rebuild is needed.</p>
    <div class="row"><button class="btn" data-act="studioCopyMedia">Copy media file</button><button class="btn quiet" data-act="studioDlMedia">Download media.json</button>
    <a class="btn ghost" href="https://github.com/mclearn2025-a11y/Mclearn-Media-/edit/main/learn/media.json" target="_blank" rel="noopener">Open media.json on GitHub</a></div>
    <h3>Recording tips</h3><ul class="small"><li>Keep each video 3 to 7 minutes. The script's timing assumes a relaxed 140 words a minute.</li><li>Turn on YouTube's automatic captions, then correct them; captions help every learner and are needed for accessibility.</li><li>Use the lesson title in the video title so learners can find it, and link back to the lesson (the script includes a description).</li><li>For exam courses, keep the line saying the course is independent and not affiliated with the test publisher.</li></ul></section>`;
};
document.addEventListener('input', e => { const k = e.target.dataset.yt; if (k === undefined || !MEDIA.draft || e.target.tagName !== 'INPUT') return; const cid = ST.cid, id = ytId(e.target.value);
  MEDIA.draft[cid] = MEDIA.draft[cid] || {}; if (id) MEDIA.draft[cid][k] = {...(MEDIA.draft[cid][k] || {}), youtube:'https://youtu.be/' + id}; else if (!e.target.value.trim() && MEDIA.draft[cid][k]) delete MEDIA.draft[cid][k].youtube;
  e.target.setAttribute('aria-invalid', String(!!e.target.value.trim() && !id)); });
const mediaJSON = () => { const D = MEDIA.draft || MEDIA.data, out = {}; Object.keys(D).sort().forEach(cid => { const x = {}; Object.keys(D[cid] || {}).sort((a, b) => (a === 'intro' ? -1 : b === 'intro' ? 1 : a - b)).forEach(i => { const v = D[cid][i]; if (v && (v.youtube || v.audio || v.audio_es || v.youtube_es)) x[i] = v; }); if (Object.keys(x).length) out[cid] = x; }); return JSON.stringify(out, null, 2) + '\n'; };
Object.assign(A, {
  ytPlay(b){ const w = b.closest('.yt'); w.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.id}?autoplay=1&rel=0&cc_load_policy=1&cc_lang_pref=en" title="Lesson video: ${esc(b.getAttribute('aria-label').replace(/^Play the video for this lesson: /, ''))}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe>`; },
  listenSummary(b){ if (SPK.on) { speakStop(); return; } const c = bySlug(b.dataset.c), lines = summaryText(c, +b.dataset.i); speakStart(() => lines.map(t => { const p = document.createElement('p'); p.textContent = t; return p; })); },
  studioCourse(t){ ST.cid = t.value; ST.open = null; redraw(); },
  studioScript(b){ ST.open = ST.open === +b.dataset.i ? null : +b.dataset.i; redraw(); },
  studioDl(b){ const c = byId(ST.cid), i = +b.dataset.i; dl(`${c.id}-lesson-${String(i + 1).padStart(2, '0')}-script.txt`, scriptText(c, i)); },
  studioCopy(b){ copy(scriptText(byId(ST.cid), +b.dataset.i), 'Script copied.'); },
  studioAll(){ const c = byId(ST.cid); dl(`${c.id}-all-video-scripts.txt`, c.lessons.map((_, i) => scriptText(c, i)).join('\n\n' + '='.repeat(60) + '\n\n')); },
  studioCopyMedia(){ copy(mediaJSON(), 'Media file copied. Paste it into learn/media.json on GitHub.'); },
  studioDlMedia(){ dl('media.json', mediaJSON(), 'application/json'); }
});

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

  praxis5205:{en:`Welcome to Praxis 5205, Teaching Reading: Elementary, from McLearn Media.
This course is for elementary teachers and teacher candidates who need the 5205 for their license, and for anyone who wants to teach reading the way the research says children learn. Many states require or accept it, so check yours.
Seven units follow the test: phonological and phonemic awareness and early literacy, phonics, decoding and spelling, fluency, vocabulary, comprehension of literary and informational text, written expression, and using assessment data to make instructional decisions.
The real test has 90 selected-response questions and three written responses in two and a half hours. The written tasks ask you to look at student data and decide what to teach next. This course gives you a large practice bank, practice written tasks with a McLearn scoring guide, and a timed, full-length practice exam.
How to use it: take the diagnostic, then follow the lessons in order. Each one has a classroom example, a quick check and a task you can use with real readers. Practice the written tasks before test day, review what you miss every day, and take the full practice exam when your scores are steady.
This is independent study material, not made by or connected to ETS, and it does not grant a license or an official score. Let's get reading.`},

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

/* ===================== Optional accounts and cloud sync =====================
   The app never needs an account: everything works offline on the device. Signing in (free) adds:
   progress synced across devices, study groups, classes, verifiable completion records and a public portfolio.
   Server: functions/api/[[path]].js on Cloudflare Pages Functions + D1 (free tier).
   The sign-in token is kept apart from the learning data (key CLOUD_KEY), so backups never contain it. */
I.account = '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/><path d="M18 3l3 3-3 3"/>';
NAV.push(['account', 'Account and sync']);
const CLOUD_KEY = 'mclearn_cloud_v1';
const CL = (() => { try { return {token:null, user:null, base:0, dirty:false, last:null, ...JSON.parse(localStorage.getItem(CLOUD_KEY) || '{}')}; } catch (e) { return {token:null, user:null, base:0, dirty:false, last:null}; } })();
CL.busy = false; CL.err = ''; CL.avail = null;
const clSave = () => { try { const {busy, err, avail, ...k} = CL; localStorage.setItem(CLOUD_KEY, JSON.stringify(k)); } catch (e) {} };
const signedIn = () => !!(CL.token && CL.user);
apiStatus().then(s => { CL.avail = s.cloud; if (location.hash === '#account') redraw(); });

async function api(path, o){
  o = o || {}; if (!navigator.onLine) { const e = new Error('You are offline. Your progress is safe on this device and will sync when you are back online.'); e.status = 0; throw e; }
  let r; try { r = await fetch(API + path, {method:o.method || 'GET', cache:'no-store', headers:{'content-type':'application/json', ...(CL.token ? {authorization:'Bearer ' + CL.token} : {})}, body:o.body ? JSON.stringify(o.body) : undefined}); }
  catch (e) { const x = new Error('The McLearn server could not be reached. Your progress is safe on this device.'); x.status = 0; throw x; }
  const j = await r.json().catch(() => ({}));
  if (r.status === 401 && CL.token && !/^(login|signup)$/.test(path)) { Object.assign(CL, {token:null, user:null}); clSave(); toast('Please sign in again to keep syncing.'); }
  if (!r.ok && r.status !== 409) { const e = new Error(j.error || (r.status === 404 || r.status === 405 ? 'Cloud accounts are not available on this copy of the app.' : 'The server could not finish that. Try again.')); e.status = r.status; throw e; }
  j._status = r.status; return j;
}

/* ---------- What the server needs to show groups, classes and completion records ---------- */
function cloudSummary(){
  const wk = Date.now() - 7 * 864e5, cs = {};
  courses.forEach(c => { const p = prog(c.id); if (!p.started && !p.completed.length) return;
    const ex = S.examHistory.filter(h => h.course === c.id && !h.half).map(h => pct(h.score, h.total));
    cs[c.id] = {title:c.title, done:p.completed.length, total:nLessons(c), list:p.completed.slice(0, 200), best:bestScore(c.id), exam:ex.length ? Math.max(...ex) : null,
      sets:S.practiceHistory.filter(h => h.course === c.id).length, hours:Math.round((c.full ? c.readMin : nLessons(c) * 20) / 6) / 10}; });
  const recentL = Object.values(S.lessonDates).filter(d => +new Date(d) > wk).length, recentQ = S.practiceHistory.filter(h => +new Date(h.date) > wk).reduce((n, h) => n + h.total, 0);
  return {courses:cs, lessons:S.completedLessons.length, questions:S.questionAttempts, accuracy:S.questionAttempts ? accuracy() : null, minutes:Math.round(totalMin()), streak:streak(),
    week:{lessons:recentL, questions:recentQ, days:new Set(S.activity.filter(a => +new Date(a.date) > wk).map(a => localDay(a.date))).size},
    badges:typeof earnedBadges === 'function' ? earnedBadges().map(b => b.id) : [], lastActive:S.activity[0] ? S.activity[0].date : null};
}

/* ---------- Merge two saved states without losing work ---------- */
function mergeState(a, b){
  a = normalize(a); b = normalize(b); const o = {...b, ...a};
  const uni = (x, y, key) => { const m = new Map(); [...(y || []), ...(x || [])].forEach(v => m.set(key ? key(v) : JSON.stringify(v), v)); return [...m.values()]; };
  o.completedLessons = uni(a.completedLessons, b.completedLessons, v => v);
  o.progress = {...b.progress}; Object.entries(a.progress).forEach(([k, p]) => { const q = o.progress[k]; o.progress[k] = q ? {...q, ...p, started:p.started || q.started, completed:[...new Set([...(q.completed || []), ...(p.completed || [])])].sort((x, y) => x - y), startedAt:[p.startedAt, q.startedAt].filter(Boolean).sort()[0] || null} : p; });
  o.lessonDates = {...b.lessonDates}; Object.entries(a.lessonDates).forEach(([k, d]) => { if (!o.lessonDates[k] || d < o.lessonDates[k]) o.lessonDates[k] = d; });
  ['questionAttempts', 'correctAnswers', 'estimatedMinutes'].forEach(k => o[k] = Math.max(a[k], b[k]));
  o.activity = uni(a.activity, b.activity, v => v.date + v.message).sort((x, y) => y.date < x.date ? -1 : 1).slice(0, 300);
  o.practiceHistory = uni(a.practiceHistory, b.practiceHistory, v => v.date + v.course).sort((x, y) => y.date < x.date ? -1 : 1).slice(0, 200);
  o.examHistory = uni(a.examHistory, b.examHistory, v => (v.date || '') + v.course + v.score).sort((x, y) => (y.date || '') < (x.date || '') ? -1 : 1);
  ['goals', 'projects', 'notes', 'requests'].forEach(k => o[k] = uni(a[k], b[k], v => v.id || JSON.stringify(v)));
  o.lessonNotes = {...b.lessonNotes}; Object.entries(a.lessonNotes).forEach(([k, v]) => { if (!o.lessonNotes[k] || String(v).length >= String(o.lessonNotes[k]).length) o.lessonNotes[k] = v; });
  ['qLast', 'srs', 'errs', 'recall', 'diag', 'examDate', 'passScore', 'plan', 'tdChecked', 'courseVersion'].forEach(k => o[k] = {...b[k], ...a[k]});
  if (Array.isArray(a.badgesSeen) || Array.isArray(b.badgesSeen)) o.badgesSeen = [...new Set([...(a.badgesSeen || []), ...(b.badgesSeen || [])])];
  o.since = [a.since, b.since].filter(Boolean).sort()[0]; o.name = a.name || b.name;
  return normalize(o);
}
const realSave = save;
const applyState = d => { S = normalize(d); realSave(); applyTheme(); applyTextSize(); };

/* ---------- Sync ---------- */
let syncTimer = null;
save = function(){ realSave(); if (signedIn()) { CL.dirty = true; clSave(); clearTimeout(syncTimer); syncTimer = setTimeout(() => syncNow(false), 4000); } };
async function syncNow(manual){
  if (!signedIn() || CL.busy) return; if (!navigator.onLine) { if (manual) toast('You are offline. Sync will run when you reconnect.'); return; }
  CL.busy = true; CL.err = '';
  try {
    if (CL.dirty) {
      let r = await api('sync', {method:'PUT', body:{data:S, base:CL.base, summary:cloudSummary()}});
      if (r._status === 409) { const srv = await api('sync'); if (srv.data) applyState(mergeState(S, srv.data)); r = await api('sync', {method:'PUT', body:{data:S, base:srv.at, summary:cloudSummary()}}); if (r._status === 409) throw new Error('Another device is syncing at the same moment. Try again in a minute.'); if (srv.data) redraw(); }
      CL.base = r.at; CL.dirty = false;
      if (S.pfOn && typeof portfolioPayload === 'function') api('portfolio', {method:'PUT', body:{on:true, portfolio:portfolioPayload()}}).catch(() => {});
    } else {
      const srv = await api('sync');
      if (srv.at > CL.base && srv.data) { applyState(srv.data); CL.base = srv.at; redraw(); if (manual) toast('Updated with your latest progress from the cloud.'); }
      else if (!srv.at) { const r = await api('sync', {method:'PUT', body:{data:S, base:0, summary:cloudSummary()}}); if (r.at) CL.base = r.at; }
    }
    CL.last = new Date().toISOString(); if (manual) toast('Synced. Your progress is saved in your account.');
  } catch (e) { CL.err = e.message; if (manual) toast(e.message); }
  CL.busy = false; clSave(); if (location.hash === '#account') redraw();
}
async function afterSignIn(j, isNew){
  Object.assign(CL, {token:j.token, user:j.user, base:0, dirty:false}); clSave();
  try { const srv = await api('sync');
    if (srv.data) { const merged = S.activity.length ? mergeState(S, srv.data) : normalize(srv.data); applyState(merged); CL.base = srv.at; CL.dirty = !!S.activity.length; }
    else CL.dirty = true;
  } catch (e) { CL.dirty = true; }
  clSave(); await syncNow(false); if (!S.name && CL.user.name) { S.name = CL.user.name; realSave(); }
  log(isNew ? 'Created a McLearn account' : 'Signed in to McLearn'); redraw(); toast(isNew ? 'Account created. Your progress now syncs.' : 'Signed in. Your progress is synced.');
}
addEventListener('online', () => signedIn() && syncNow(false));
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && signedIn()) syncNow(false); else if (document.visibilityState === 'hidden' && signedIn() && CL.dirty) syncNow(false); });
if (signedIn()) setTimeout(() => syncNow(false), 800);

/* ---------- Account page ---------- */
const AC = {tab:'in', codes:null};
const isU13 = () => !!(signedIn() && CL.user.under13);
const codesBox = () => AC.codes ? `<section class="band rec-codes" role="region" aria-labelledby="rch"><h2 id="rch">Save your recovery codes now</h2>
  <p>If you ever forget your password, any one of these codes lets you set a new one. Each code works once. <b>This is the only time they are shown.</b> Print them, write them down, or save them in a password manager, and keep them private.</p>
  <ul class="codes">${AC.codes.map(c => `<li><code>${esc(c)}</code></li>`).join('')}</ul>
  <div class="row"><button class="btn" data-act="acCodesCopy">Copy codes</button><button class="btn quiet" data-act="acCodesPrint">Print</button><button class="btn quiet" data-act="acCodesDone">I saved them</button></div></section>` : '';
V.account = () => {
  const off = CL.avail === false;
  if (!signedIn()) return `<h1 tabindex="-1">Account and sync</h1>
  <p class="muted reading">An account is free and optional. Everything in the app works without one, offline. With an account your progress syncs across your phone, tablet and computer, and you can join study groups and classes, earn completion records you can share and publish a portfolio.</p>
  ${off ? `<p class="note">${navigator.onLine ? 'Cloud accounts are not available on this copy of the app right now. Your progress keeps saving on this device.' : 'You are offline. Connect to sign in. Your progress keeps saving on this device.'}</p>` : ''}
  <section class="band" style="max-width:560px"><div class="row" role="tablist"><button class="btn ${AC.tab === 'in' ? '' : 'quiet'}" role="tab" aria-selected="${AC.tab === 'in'}" data-act="acTab" data-t="in">Sign in</button><button class="btn ${AC.tab === 'up' ? '' : 'quiet'}" role="tab" aria-selected="${AC.tab === 'up'}" data-act="acTab" data-t="up">Create a free account</button></div>
  ${AC.tab === 'in' ? `<form data-form="signin" class="form" style="margin-top:14px"><div><label for="ah">Username</label><input id="ah" name="handle" autocomplete="username" autocapitalize="none" spellcheck="false" required></div>
    <div><label for="ap1">Password</label><input id="ap1" name="password" type="password" autocomplete="current-password" required></div><div style="grid-column:1/-1"><button class="btn" ${CL.busy ? 'disabled' : ''}>Sign in</button></div></form>
    <p class="small" style="margin-top:10px"><button class="link ilink" data-act="acTab" data-t="rec">Forgot your password? Use a recovery code</button></p>`
  : AC.tab === 'rec' ? `<form data-form="recover" class="form" style="margin-top:14px"><p class="small" style="grid-column:1/-1">Enter your username, one of the recovery codes you saved when you made the account, and a new password. Each code works once, and using one signs out your other devices.</p>
    <div><label for="rh">Username</label><input id="rh" name="handle" autocomplete="username" autocapitalize="none" spellcheck="false" required></div>
    <div><label for="rc">Recovery code</label><input id="rc" name="code" autocomplete="one-time-code" autocapitalize="characters" spellcheck="false" placeholder="ABCDE-FGHJK" required></div>
    <div><label for="rp">New password</label><input id="rp" name="newPassword" type="password" minlength="8" autocomplete="new-password" required></div>
    <div style="grid-column:1/-1"><button class="btn" ${CL.busy ? 'disabled' : ''}>Reset my password</button></div>
    <p class="tiny muted" style="grid-column:1/-1">No recovery codes? Accounts have no email, so nobody can reset the password for you. Make a new account and restore a backup file from Settings; that is why regular backups matter.</p></form>`
  : `<form data-form="signup" class="form" style="margin-top:14px"><div><label for="nh">Username</label><input id="nh" name="handle" autocomplete="username" autocapitalize="none" spellcheck="false" pattern="[A-Za-z0-9_.\\-]{3,24}" maxlength="24" required><p class="tiny muted">3 to 24 letters, numbers, dots, dashes or underscores. Don't use your full name or email.</p></div>
    <div><label for="nn">Display name</label><input id="nn" name="name" maxlength="40" value="${esc(S.name)}" placeholder="First name or nickname"></div>
    <div><label for="np1">Password</label><input id="np1" name="password" type="password" minlength="8" autocomplete="new-password" required><p class="tiny muted">At least 8 characters.</p></div>
    <div><label for="nr">I am a</label><select id="nr" name="role">${opt('learner', 'learner', 'Learner')}${opt('teacher', 'learner', 'Teacher or group leader (can create classes)')}</select></div>
    <fieldset style="grid-column:1/-1"><legend>Age</legend><label class="check"><input type="radio" name="age" value="13plus" required><span class="small">I am 13 or older</span></label>
    <label class="check"><input type="radio" name="age" value="under13" required><span class="small">I am under 13, and a parent, guardian or teacher is setting this up with me with permission</span></label>
    <p class="tiny muted">Accounts for learners under 13 keep the cloud tutor and public portfolio switched off and cannot become teacher accounts.</p></fieldset>
    <label class="check" style="grid-column:1/-1"><input type="checkbox" name="agree" required><span class="small">The age I chose is correct, and I agree to the <a href="#terms">Terms of Use</a> and <a href="#privacy">Privacy notice</a>.</span></label>
    <div style="grid-column:1/-1"><button class="btn" ${CL.busy ? 'disabled' : ''}>Create my free account</button></div></form>`}
  ${CL.err ? `<p class="note small" role="alert">${esc(CL.err)}</p>` : ''}</section>
  <section class="band"><h2>What an account stores</h2><p class="small">Your username, display name, a scrambled (hashed) password and a copy of your learning data (progress, notes, projects and settings) so it can sync. No email, phone number, payment or advertising data. You can delete the account and everything in it at any time.</p></section>`;
  const u = CL.user;
  if (AC.left === undefined) { AC.left = null; api('me').then(j => { AC.left = j.codesLeft; CL.user = {...CL.user, ...j.user}; clSave(); if (location.hash === '#account') redraw(); }).catch(() => {}); }
  return `<h1 tabindex="-1">Account and sync</h1>${codesBox()}
  <section class="band"><div class="sech"><div><h2>${esc(u.name)}</h2><p>@${esc(u.handle)} · ${u.role === 'teacher' ? 'Teacher account' : 'Learner account'}</p></div><button class="btn quiet" data-act="signOut">Sign out</button></div>
  <p class="small" role="status">${CL.busy ? 'Syncing…' : CL.err ? '<span class="note">' + esc(CL.err) + '</span>' : CL.last ? `Last synced ${esc(new Date(CL.last).toLocaleString())}.${CL.dirty ? ' Changes waiting to sync.' : ''}` : 'Not synced yet.'}</p>
  <div class="row"><button class="btn" data-act="syncNow" ${CL.busy ? 'disabled' : ''}>Sync now</button><a class="btn quiet" href="#groups">Study groups and classes</a><a class="btn quiet" href="#achievements">My badges and completion records</a></div></section>
  <section class="band"><h2>Profile</h2><form data-form="acName" class="row"><label class="sr" for="an">Display name</label><input id="an" name="name" maxlength="40" value="${esc(u.name)}" style="flex:2 1 200px"><button class="btn quiet">Save name</button></form>
  <p class="small" style="margin-top:12px">${u.role === 'teacher' ? 'Teacher accounts can create classes, assign lessons and see class progress.' : 'Are you a teacher or tutor? Switch to a teacher account to create classes.'} <button class="link ilink" data-act="acRole" data-r="${u.role === 'teacher' ? 'learner' : 'teacher'}">${u.role === 'teacher' ? 'Switch to a learner account' : 'Switch to a teacher account'}</button></p></section>
  <section class="band"><h2>Change password</h2><form data-form="acPw" class="form"><div><label for="op">Current password</label><input id="op" name="password" type="password" autocomplete="current-password" required></div><div><label for="npw">New password</label><input id="npw" name="newPassword" type="password" minlength="8" autocomplete="new-password" required></div><div style="align-self:end"><button class="btn quiet">Change password</button></div></form></section>
  <section class="band"><h2>Recovery codes</h2><p class="small">${AC.left === null || AC.left === undefined ? 'Recovery codes let you reset a forgotten password without email.' : AC.left ? `You have <b>${AC.left}</b> unused recovery code${AC.left === 1 ? '' : 's'}. Each one resets your password once.` : '<b>You have no recovery codes.</b> If you forget your password, you could lose this account. Make a new set now.'}</p>
  <form data-form="acCodes" class="row"><label class="sr" for="rcp">Current password</label><input id="rcp" name="password" type="password" autocomplete="current-password" placeholder="Current password" required style="flex:1 1 200px"><button class="btn quiet">Make new recovery codes</button></form>
  <p class="tiny muted">Making a new set cancels the old codes.</p></section>
  <section class="band"><h2>Delete my account</h2><p class="muted small">Deletes your account, the cloud copy of your learning data, your completion records, your published portfolio and any groups or classes you lead. The progress saved on this device stays until you erase it in Settings.</p><button class="btn ghost" data-act="acDelete">Delete my account</button></section>`;
};
const formObj = f => Object.fromEntries(new FormData(f).entries());
document.addEventListener('submit', async e => { const f = e.target, d = f.dataset.form; if (!['signin', 'signup', 'acName', 'acPw', 'recover', 'acCodes'].includes(d)) return; e.preventDefault();
  const o = formObj(f); CL.err = '';
  try {
    if (d === 'signin' || d === 'signup') { CL.busy = true; redraw();
      const j = await api(d === 'signin' ? 'login' : 'signup', {method:'POST', body:d === 'signin' ? {handle:o.handle, password:o.password} : {handle:o.handle, name:o.name, password:o.password, role:o.role, age:o.age, agree:!!o.agree}});
      CL.busy = false; if (j.recoveryCodes) { AC.codes = j.recoveryCodes; AC.left = j.recoveryCodes.length; } if (j.user && j.user.under13) S.tutorCloud = false; await afterSignIn(j, d === 'signup'); return; }
    if (d === 'recover') { CL.busy = true; redraw(); const j = await api('recover', {method:'POST', body:{handle:o.handle, code:o.code, newPassword:o.newPassword}});
      CL.busy = false; AC.left = j.codesLeft; AC.tab = 'in'; await afterSignIn(j, false); toast(`Password reset. ${j.codesLeft} recovery code${j.codesLeft === 1 ? '' : 's'} left.`); return; }
    if (d === 'acCodes') { const j = await api('recovery', {method:'POST', body:{password:o.password}}); AC.codes = j.recoveryCodes; AC.left = j.recoveryCodes.length; f.reset(); toast('New recovery codes made. Save them now.'); }
    if (d === 'acName') { const j = await api('me', {method:'PATCH', body:{name:o.name}}); CL.user = j.user; clSave(); toast('Name saved.'); }
    if (d === 'acPw') { await api('me', {method:'PATCH', body:{password:o.password, newPassword:o.newPassword}}); toast('Password changed.'); f.reset(); }
  } catch (x) { CL.err = x.message; toast(x.message); }
  CL.busy = false; redraw(); });
Object.assign(A, {
  acTab(b){ AC.tab = b.dataset.t; CL.err = ''; redraw(); },
  acCodesCopy(){ copy(`McLearn Media account @${CL.user ? CL.user.handle : ''} recovery codes (each works once):\n` + (AC.codes || []).join('\n'), 'Recovery codes copied. Keep them somewhere safe.'); },
  acCodesPrint(){ window.print(); },
  acCodesDone(){ AC.codes = null; redraw(); },
  syncNow(){ CL.dirty = CL.dirty || !CL.base; syncNow(true); redraw(); },
  async signOut(){ if (CL.dirty) await syncNow(false); try { await api('logout', {method:'POST'}); } catch (e) {} Object.assign(CL, {token:null, user:null, base:0, dirty:false, last:null}); AC.left = undefined; AC.codes = null; clSave(); toast('Signed out. Your progress stays on this device.'); redraw(); },
  async acRole(b){ try { const j = await api('me', {method:'PATCH', body:{role:b.dataset.r}}); CL.user = j.user; clSave(); redraw(); } catch (e) { toast(e.message); } },
  acDelete(){ ask('This permanently deletes your McLearn account, its cloud data, completion records, portfolio and the groups you lead. It cannot be undone.', async () => {
    try { await api('me', {method:'DELETE'}); Object.assign(CL, {token:null, user:null, base:0, dirty:false, last:null}); clSave(); toast('Your account was deleted.'); redraw(); } catch (e) { toast(e.message); } }, 'Delete my account'); }
});
/* Settings page: point to the account */
const _prefs = V.preferences;
V.preferences = () => _prefs().replace('<section class="band"><h2>Back up your progress</h2>', `<section class="band"><h2>Account and cloud sync</h2><p>${signedIn() ? `Signed in as <b>@${esc(CL.user.handle)}</b>. Your progress syncs across your devices.` : 'Optional and free: sign in to sync your progress across devices and join study groups and classes.'}</p><a class="btn quiet" href="#account">${signedIn() ? 'Manage account' : 'Sign in or create an account'}</a></section><section class="band"><h2>Back up your progress</h2>`)
  .replace('Everything runs in your browser; nothing is sent to a server.', 'Everything runs in your browser. Nothing is sent to a server unless you sign in to an account or turn on the cloud tutor.');

/* ===================== Streaks, badges, study groups and classes =====================
   Badges and streaks are computed from the learner's own saved data, so they work offline.
   Study groups and classes need a free account (cloud.js). A study group shares only weekly effort
   (lessons, questions, days active, streak, badges). In a class, the teacher also sees course progress. */
I.achievements = '<circle cx="12" cy="9" r="6"/><path d="M9 14l-2 8 5-3 5 3-2-8"/>';
I.groups = '<circle cx="8" cy="9" r="3"/><circle cx="16" cy="9" r="3"/><path d="M2 20c.8-3 3.2-5 6-5s5.2 2 6 5M14 15.3c.6-.2 1.3-.3 2-.3 2.8 0 5.2 2 6 5"/>';
NAV.push(['achievements', 'Streaks and badges'], ['groups', 'Groups and classes']);

/* ---------- Streaks ---------- */
const activeDays = () => new Set([...S.activity.map(a => localDay(a.date)), ...(S.reviewDays || []), ...(S.shieldDays || [])]);
function bestStreak(){ const ds = [...activeDays()].sort(); let best = 0, run = 0, prev = null;
  ds.forEach(d => { const t = +new Date(d + 'T12:00'); run = prev !== null && Math.round((t - prev) / 864e5) === 1 ? run + 1 : 1; prev = t; best = Math.max(best, run); }); return best; }
const todayCount = () => S.activity.filter(a => localDay(a.date) === localDay()).length;
const dailyGoal = () => [3, 5, 10].includes(+S.dailyGoal) ? +S.dailyGoal : 3;

/* ---------- Badges: [id, name, how to earn, test] ---------- */
const nRecall = () => Object.values(S.recall || {}).filter(r => r && r.checked).length;
const fullExams = () => S.examHistory.filter(h => !h.half);
const BADGES = [
  ['first-step', 'First step', 'Complete your first lesson.', () => S.completedLessons.length >= 1],
  ['lessons-10', 'Ten down', 'Complete 10 lessons.', () => S.completedLessons.length >= 10],
  ['lessons-50', 'Deep diver', 'Complete 50 lessons.', () => S.completedLessons.length >= 50],
  ['lessons-100', 'Century', 'Complete 100 lessons.', () => S.completedLessons.length >= 100],
  ['course-1', 'Course finisher', 'Finish every lesson in a course.', () => courses.some(isDone)],
  ['course-3', 'Triple threat', 'Finish three courses.', () => courses.filter(isDone).length >= 3],
  ['q-100', 'Practice habit', 'Answer 100 practice questions.', () => S.questionAttempts >= 100],
  ['q-500', 'Question crusher', 'Answer 500 practice questions.', () => S.questionAttempts >= 500],
  ['q-1000', 'Thousand club', 'Answer 1,000 practice questions.', () => S.questionAttempts >= 1000],
  ['sharp-80', 'Sharpshooter', 'Keep 80% accuracy over at least 100 answers.', () => S.questionAttempts >= 100 && accuracy() >= 80],
  ['streak-3', 'Warming up', 'Study 3 days in a row.', () => bestStreak() >= 3],
  ['streak-7', 'One-week streak', 'Study 7 days in a row.', () => bestStreak() >= 7],
  ['streak-30', 'Unstoppable', 'Study 30 days in a row.', () => bestStreak() >= 30],
  ['exam-1', 'Test drive', 'Finish a full-length timed practice exam.', () => fullExams().length >= 1],
  ['exam-80', 'Exam ready', 'Score 80% or higher on a full-length practice exam.', () => fullExams().some(h => pct(h.score, h.total) >= 80)],
  ['review-7', 'Memory builder', 'Do spaced review on 7 different days.', () => (S.reviewDays || []).length >= 7],
  ['recall-10', 'Explainer', 'Use "Explain it back" in 10 lessons.', () => nRecall() >= 10],
  ['tutor', 'Curious mind', 'Ask the AI tutor a question.', () => S.activity.some(a => /^Asked the (tutor|professor)/.test(a.message))],
  ['voice', 'Hands-free', 'Finish a voice quiz.', () => S.activity.some(a => /^Voice quiz/.test(a.message))],
  ['builder', 'Builder', 'Save a project to your portfolio.', () => S.projects.length >= 1],
  ['goal', 'Goal getter', 'Complete a learning goal.', () => S.goals.some(g => g.done)],
  ['team', 'Team player', 'Join or start a study group or class.', () => !!S.joinedGroup]
];
const earnedBadges = () => BADGES.filter(b => { try { return b[3](); } catch (e) { return false; } }).map(b => ({id:b[0], name:b[1]}));
const BADGE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="9" r="6"/><path d="M9 14l-2 8 5-3 5 3-2-8"/></svg>';
AFTER.push(() => {
  const got = earnedBadges().map(b => b.id);
  if (!Array.isArray(S.badgesSeen)) { S.badgesSeen = got; realSave(); return; }
  const fresh = got.filter(id => !S.badgesSeen.includes(id)); if (!fresh.length) return;
  S.badgesSeen = [...S.badgesSeen, ...fresh]; fresh.forEach(id => { const b = BADGES.find(x => x[0] === id); log(`Earned the badge: ${b[1]}`); }); save();
  const b = BADGES.find(x => x[0] === fresh[0]); toast(`New badge: ${b[1]}! ${fresh.length > 1 ? `(+${fresh.length - 1} more) ` : ''}See it in Streaks and badges.`);
  if (S.vibrate && DEV.vibrate && navigator.userActivation && navigator.userActivation.hasBeenActive) try { navigator.vibrate([30, 40, 30]); } catch (e) {}
});

V.achievements = () => {
  const st = streak(), best = bestStreak(), days = activeDays(), got = new Set(earnedBadges().map(b => b.id)), tc = todayCount(), goal = dailyGoal();
  const cal = [...Array(35)].map((_, k) => { const d = new Date(); d.setDate(d.getDate() - (34 - k)); const ld = localDay(d); return `<i class="${days.has(ld) ? 'on' : ''}" title="${esc(d.toLocaleDateString())}${days.has(ld) ? ': studied' : ''}"></i>`; }).join('');
  return `<h1 tabindex="-1">Streaks and badges</h1><p class="muted reading">Small, steady study beats cramming. Study a little every day to grow your streak, and earn badges for the habits that help most.</p>
  <div class="stats"><div class="stat"><span>Current streak</span><b>${st} day${st === 1 ? '' : 's'}</b><small>${tc ? 'You studied today' : st ? 'Study today to keep it' : 'Start one today'}</small></div>
  <div class="stat"><span>Best streak</span><b>${best} day${best === 1 ? '' : 's'}</b><small>${days.size} study day${days.size === 1 ? '' : 's'} in all</small></div>
  <div class="stat"><span>Today</span><b>${Math.min(tc, goal)}/${goal}</b><small>learning actions toward your daily goal</small></div>
  <div class="stat"><span>Badges</span><b>${got.size}/${BADGES.length}</b><small>earned</small></div></div>
  <section class="sec two"><div class="band"><h2>Last 5 weeks</h2><div class="cal" role="img" aria-label="${days.size} study days. Filled squares are days you studied.">${cal}</div><p class="tiny muted">Each square is a day; filled squares are days you studied. Spaced review counts too.</p></div>
  <div class="band"><h2>Daily goal</h2><p class="small">A learning action is finishing a lesson, a practice set, a review session, asking the tutor and similar steps.</p>${meter(pct(Math.min(tc, goal), goal))}
    <div class="row" style="margin-top:10px">${[3, 5, 10].map(n => `<button class="chip" data-act="setDaily" data-n="${n}" aria-pressed="${goal === n}">${n} a day</button>`).join('')}</div>
    <p class="small" style="margin-top:10px">${tc >= goal ? 'Goal met today. Nice work.' : `Next step: <a href="#coach">open today's study plan</a>.`}</p></div></section>
  <section class="sec"><h2>Badges</h2><div class="badges">${BADGES.map(([id, name, how]) => `<div class="badge ${got.has(id) ? 'on' : ''}">${BADGE_ICON}<b>${esc(name)}</b><span>${esc(how)}</span><small>${got.has(id) ? 'Earned' : 'Not yet'}</small></div>`).join('')}</div></section>
  ${typeof certSection === 'function' ? certSection() : ''}`;
};
A.setDaily = b => { S.dailyGoal = +b.dataset.n; save(); redraw(); };

/* ---------- Groups and classes ---------- */
const G = {list:null, cur:null, err:'', busy:false};
async function loadGroups(){ try { G.list = (await api('groups')).groups; G.err = ''; if (G.list.length && !S.joinedGroup) { S.joinedGroup = true; save(); } } catch (e) { G.err = e.message; } }
async function loadGroup(id){ try { G.cur = await api('groups/' + id); G.err = ''; } catch (e) { G.cur = null; G.err = e.message; } }
const needSignIn = what => `<section class="band"><p>${what} need a free account, so everyone's progress can be shared safely.</p><div class="row"><a class="btn" href="#account">Sign in or create a free account</a></div><p class="tiny muted">Everything else in the app works without an account.</p></section>`;
V.groups = () => {
  if (!signedIn()) return `<h1 tabindex="-1">Groups and classes</h1><p class="muted reading">Study with friends in a study group, or join your teacher's class with a code.</p>${needSignIn('Study groups and classes')}`;
  if (G.list === null) { loadGroups().then(() => location.hash === '#groups' && redraw()); return `<h1 tabindex="-1">Groups and classes</h1><p class="muted" role="status">Loading your groups…</p>`; }
  const teacher = CL.user.role === 'teacher', cls = G.list.filter(g => g.kind === 'class'), grp = G.list.filter(g => g.kind === 'study');
  const item = g => `<li><a href="#group/${g.id}"><b>${esc(g.name)}</b></a> <span class="tag">${g.kind === 'class' ? (g.mine ? 'My class' : 'Class') : 'Study group'}</span><br><span class="muted small">${g.n} member${g.n === 1 ? '' : 's'}${g.mine ? ` · join code <b>${esc(g.code)}</b>` : ''}</span></li>`;
  return `<h1 tabindex="-1">Groups and classes</h1><p class="muted reading">Study groups keep friends on track together: see each other's weekly effort and cheer each other on. Classes let a teacher assign lessons and see progress.</p>
  ${G.err ? `<p class="note">${esc(G.err)}</p>` : ''}
  <section class="sec two"><div class="band"><h2>Join with a code</h2><form data-form="gJoin" class="row"><label class="sr" for="gc">Join code</label><input id="gc" name="code" maxlength="8" placeholder="For example K7M2QX" autocapitalize="characters" style="flex:1 1 140px;text-transform:uppercase"><button class="btn">Join</button></form>
    <p class="tiny muted">Get the code from your group leader or teacher.</p></div>
  <div class="band"><h2>Start a ${teacher ? 'class or study group' : 'study group'}</h2><form data-form="gNew" class="row"><label class="sr" for="gn">Name</label><input id="gn" name="name" maxlength="60" placeholder="${teacher ? 'For example: Period 3 ACT prep' : 'For example: Praxis study buddies'}" style="flex:2 1 180px">
    ${teacher ? `<label class="sr" for="gk">Type</label><select id="gk" name="kind" style="width:auto">${opt('class', 'class', 'Class')}${opt('study', '', 'Study group')}</select>` : ''}<button class="btn quiet">Create</button></form>
    ${teacher ? '' : '<p class="tiny muted">Teachers: switch to a teacher account on the <a href="#account">Account</a> page to create classes.</p>'}</div></section>
  ${cls.length ? `<section class="sec band"><h2>Classes</h2><ul class="list">${cls.map(item).join('')}</ul></section>` : ''}
  <section class="sec band"><h2>Study groups</h2>${grp.length ? `<ul class="list">${grp.map(item).join('')}</ul>` : '<p class="muted">You are not in a study group yet. Start one and share the code with a friend.</p>'}</section>`;
};
const ago = t => { if (!t) return 'not yet'; const d = Math.floor((Date.now() - +new Date(t)) / 864e5); return d <= 0 ? 'today' : d === 1 ? 'yesterday' : d + ' days ago'; };
function assignStatus(a, m){ const c = (m.courses || {})[a.course]; if (!c) return [false, 'Not started'];
  if (a.kind === 'lesson') return (c.list || []).includes(+a.target) ? [true, 'Done'] : [false, `${c.done}/${c.total} lessons`];
  if (a.kind === 'course') return c.done >= c.total ? [true, 'Done'] : [false, `${c.done}/${c.total} lessons`];
  if (a.kind === 'exam') return c.exam !== null && c.exam !== undefined ? [true, `Best ${c.exam}%`] : [false, 'No exam yet'];
  return c.sets ? [true, `${c.sets} set${c.sets === 1 ? '' : 's'}, best ${c.best ?? '–'}%`] : [false, 'No practice yet']; }
function assignLink(a){ const c = byId(a.course); if (!c) return ''; return a.kind === 'lesson' ? `#lesson-${c.slug}-${a.target}` : a.kind === 'practice' ? `#practice-${c.slug}` : `#course-${c.slug}`; }
PV.group = id => {
  if (!signedIn()) return `<h1 tabindex="-1">Group</h1>${needSignIn('Groups')}`;
  if (!G.cur || G.cur.group.id !== id) { loadGroup(id).then(() => location.hash === '#group/' + id && redraw()); return `<p class="small"><a href="#groups">Groups and classes</a></p><h1 tabindex="-1">Loading…</h1>${G.err ? `<p class="note">${esc(G.err)}</p>` : ''}`; }
  const {group:g, members, assignments:as, posts} = G.cur, cls = g.kind === 'class', me = members.find(m => m.me) || {};
  const link = `https://mclearn-media.pages.dev/learn/#join/${g.code}`;
  const board = members.slice().sort((a, b) => (b.week.lessons || 0) + (b.week.questions || 0) / 10 - (a.week.lessons || 0) - (a.week.questions || 0) / 10);
  return `<p class="small"><a href="#groups">Groups and classes</a></p><div class="sech"><div><h1 tabindex="-1">${esc(g.name)}</h1><p>${cls ? 'Class' : 'Study group'} · ${g.n} member${g.n === 1 ? '' : 's'}</p></div>
    <div class="row"><button class="btn sm quiet" data-act="gRefresh" data-id="${g.id}">Refresh</button>${g.owner ? `<button class="btn sm ghost" data-act="gDelete" data-id="${g.id}">Delete</button>` : `<button class="btn sm ghost" data-act="gLeave" data-id="${g.id}">Leave</button>`}</div></div>
  ${g.owner ? `<section class="band"><h2>Invite ${cls ? 'students' : 'friends'}</h2><p>Join code: <b class="code">${esc(g.code)}</b></p><div class="row"><button class="btn sm" data-act="gCopy" data-t="${esc(link)}">Copy invite link</button>${navigator.share ? `<button class="btn sm quiet" data-act="gShare" data-t="${esc(link)}" data-n="${esc(g.name)}">Share</button>` : ''}</div>
    <p class="tiny muted">Anyone with the code can join after creating a free account. ${cls ? 'Students should use a username, not their full name. Check your school\'s rules on student accounts before inviting students under 13.' : ''}</p></section>` : ''}
  ${cls ? classBody(g, members, as) : `<section class="band"><h2>This week</h2><table class="stack"><thead><tr><th>Member</th><th class="num">Lessons</th><th class="num">Questions</th><th class="num">Days active</th><th class="num">Streak</th><th class="num">Badges</th></tr></thead><tbody>
    ${board.map((m, k) => `<tr${m.me ? ' class="me"' : ''}><td>${k < 3 && (m.week.lessons || m.week.questions) ? ['🥇', '🥈', '🥉'][k] + ' ' : ''}${esc(m.name)}${m.me ? ' (you)' : ''}${m.role === 'owner' ? ' <span class="tag">Leader</span>' : ''}<br><span class="tiny muted">Last active ${ago(m.lastActive)}</span></td><td class="num" data-l="Lessons">${m.week.lessons || 0}</td><td class="num" data-l="Questions">${m.week.questions || 0}</td><td class="num" data-l="Days active">${m.week.days || 0}/7</td><td class="num" data-l="Streak">${m.streak}</td><td class="num" data-l="Badges">${m.badges}</td></tr>`).join('')}</tbody></table>
    <p class="tiny muted">Members see only weekly effort, streaks and badge counts. Numbers update when each member's app syncs.</p></section>`}
  <section class="band"><h2>${cls ? 'Announcements' : 'Message board'}</h2>${!cls || g.owner ? `<form data-form="gPost" data-id="${g.id}" class="row"><label class="sr" for="gp">Message</label><input id="gp" name="text" maxlength="500" placeholder="${cls ? 'Post an announcement for the class' : 'Cheer someone on, or plan a study session'}" style="flex:3 1 220px"><button class="btn quiet">Post</button></form>` : ''}
    ${posts.length ? `<ul class="list" style="margin-top:12px">${posts.map(p => `<li><b>${esc(p.name)}</b> <span class="tiny muted">${esc(new Date(p.created).toLocaleString())}</span>${p.mine || g.owner ? ` <button class="link tiny" data-act="gDelPost" data-id="${g.id}" data-p="${p.id}">Delete</button>` : ''}<br>${esc(p.text)}</li>`).join('')}</ul>` : '<p class="muted small">No messages yet.</p>'}
    <p class="tiny muted">Be kind. Don't share personal information such as phone numbers, addresses or full names.</p></section>`;
};
function classBody(g, members, as){
  const studs = members.filter(m => m.role !== 'owner');
  if (!g.owner) { const me = members.find(m => m.me) || {};
    return `<section class="band"><h2>My assignments</h2>${as.length ? `<ul class="list">${as.map(a => { const [ok, t] = assignStatus(a, me); return `<li><span aria-hidden="true">${ok ? '✓' : '○'}</span> <a href="${assignLink(a)}"><b>${esc(a.title)}</b></a>${a.due ? ` <span class="tag ${!ok && a.due < localDay() ? 'warn' : ''}">Due ${esc(fmtDate(a.due + 'T12:00'))}</span>` : ''}<br><span class="small muted">${esc((byId(a.course) || {title:a.course}).title)} · ${ok ? 'Done' : esc(t)}</span></li>`; }).join('')}</ul>` : '<p class="muted">No assignments yet.</p>'}
    <p class="tiny muted">Your teacher sees your progress in assigned courses after your app syncs. <button class="link ilink" data-act="syncNow">Sync now</button></p></section>${typeof writtenWork === 'function' ? writtenWork(g) : ''}`; }
  const full = courses.filter(c => FULL[c.id]);
  { const sc = byId(G.ac || full[0].id); if (FULL[sc.id] && !sc.full) ensureFull(sc).then(() => /^#group\//.test(location.hash) && redraw()).catch(() => {}); }
  return `<section class="band"><h2>Assign work</h2><form data-form="gAssign" data-id="${g.id}" class="form"><div><label for="ac">Course</label><select id="ac" name="course" data-act="gAssignCourse">${full.map(c => opt(c.id, G.ac || full[0].id, c.title)).join('')}</select></div>
    <div><label for="ak">What to do</label><select id="ak" name="kind" data-act="gAssignKind">${opt('lesson', G.ak || 'lesson', 'Read a lesson')}${opt('practice', G.ak, 'Do a practice set')}${opt('course', G.ak, 'Finish the whole course')}${EXAMS[G.ac || full[0].id] ? opt('exam', G.ak, 'Take a full practice exam') : ''}</select></div>
    ${(G.ak || 'lesson') === 'lesson' ? (() => { const c = byId(G.ac || full[0].id); return `<div style="grid-column:span 2"><label for="al">Lesson</label><select id="al" name="target">${c.full ? c.lessons.map((l, i) => opt(String(i), '', `${i + 1}. ${l.title}`)).join('') : [...Array(nLessons(c))].map((_, i) => opt(String(i), '', 'Lesson ' + (i + 1))).join('')}</select></div>`; })() : ''}
    <div><label for="ad">Due date (optional)</label><input id="ad" name="due" type="date"></div><div style="align-self:end"><button class="btn">Assign</button></div></form></section>
  <section class="band"><h2>Class progress</h2>${!studs.length ? '<p class="muted">No students yet. Share the join code above.</p>' : `<div class="tablewrap"><table class="matrix"><thead><tr><th>Student</th>${as.map(a => `<th title="${esc(a.title)}">${esc(a.title.length > 28 ? a.title.slice(0, 26) + '…' : a.title)}${a.due ? `<br><span class="tiny muted">due ${esc(a.due.slice(5))}</span>` : ''}<br><button class="link tiny" data-act="gUnassign" data-id="${g.id}" data-a="${a.id}">remove</button></th>`).join('')}<th class="num">Lessons</th><th class="num">Accuracy</th><th>Last active</th><th></th></tr></thead>
    <tbody>${studs.map(m => `<tr><td><b>${esc(m.name)}</b><br><span class="tiny muted">@${esc(m.handle)}</span></td>${as.map(a => { const [ok, t] = assignStatus(a, m); return `<td class="${ok ? 'done' : a.due && a.due < localDay() ? 'late' : ''}">${ok ? '✓ ' : ''}<span class="tiny">${esc(t)}</span></td>`; }).join('')}
      <td class="num">${m.lessons || 0}</td><td class="num">${m.accuracy === null || m.accuracy === undefined ? '–' : m.accuracy + '%'}</td><td class="small">${ago(m.lastActive)}</td><td><button class="link tiny" data-act="gRemove" data-id="${g.id}" data-u="${m.id}">Remove</button></td></tr>`).join('')}</tbody></table></div>
    <div class="row" style="margin-top:10px"><button class="btn sm quiet" data-act="gCsv">Download as a spreadsheet (CSV)</button></div>
    <p class="tiny muted">Progress comes from each student's synced app and is self-recorded (students mark lessons complete). Practice and exam scores are informal and not official.</p>`}</section>${typeof writtenWork === 'function' ? writtenWork(g) : ''}`;
}
document.addEventListener('submit', async e => { const f = e.target, d = f.dataset.form; if (!['gJoin', 'gNew', 'gPost', 'gAssign'].includes(d)) return; e.preventDefault(); const o = formObj(f);
  try {
    if (d === 'gJoin') { const j = await api('groups/join', {method:'POST', body:{code:o.code}}); S.joinedGroup = true; save(); G.list = null; toast(`You joined ${j.name}.`); location.hash = 'group/' + j.id; return; }
    if (d === 'gNew') { if (!String(o.name || '').trim()) { toast('Give it a name first.'); return; } const j = await api('groups', {method:'POST', body:{name:o.name, kind:o.kind || 'study'}}); S.joinedGroup = true; save(); G.list = null; location.hash = 'group/' + j.id; return; }
    if (d === 'gPost') { await api(`groups/${f.dataset.id}/posts`, {method:'POST', body:{text:o.text}}); }
    if (d === 'gAssign') { const c = byId(o.course), k = o.kind, i = +o.target || 0;
      const title = k === 'lesson' ? `${c.full ? c.lessons[i].title : 'Lesson ' + (i + 1)}` : k === 'practice' ? `Practice set: ${c.title}` : k === 'course' ? `Finish ${c.title}` : `Full practice exam: ${c.title}`;
      await api(`groups/${f.dataset.id}/assign`, {method:'POST', body:{course:c.id, kind:k, target:i, title, due:o.due}}); toast('Assigned.'); }
    await loadGroup(f.dataset.id); redraw();
  } catch (x) { toast(x.message); } });
Object.assign(A, {
  async gRefresh(b){ if (typeof SD !== 'undefined') delete SD.subs[b.dataset.id]; await loadGroup(b.dataset.id); redraw(); },
  gCopy(b){ copy(b.dataset.t, 'Invite link copied.'); },
  gShare(b){ navigator.share({title:'Join ' + b.dataset.n + ' on McLearn', text:'Join my group on McLearn Media Learning Headquarters:', url:b.dataset.t}).catch(() => {}); },
  gLeave(b){ ask('Leave this group? You can rejoin later with the code.', async () => { try { await api(`groups/${b.dataset.id}/leave`, {method:'POST'}); G.list = null; G.cur = null; location.hash = 'groups'; } catch (e) { toast(e.message); } }, 'Leave group'); },
  gDelete(b){ ask('Delete this group for everyone? Its members, assignments and messages are removed.', async () => { try { await api(`groups/${b.dataset.id}`, {method:'DELETE'}); G.list = null; G.cur = null; location.hash = 'groups'; } catch (e) { toast(e.message); } }, 'Delete'); },
  async gDelPost(b){ try { await api(`groups/${b.dataset.id}/posts/${b.dataset.p}`, {method:'DELETE'}); await loadGroup(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  async gUnassign(b){ try { await api(`groups/${b.dataset.id}/assign/${b.dataset.a}`, {method:'DELETE'}); await loadGroup(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  gRemove(b){ ask('Remove this student from the class?', async () => { try { await api(`groups/${b.dataset.id}/members/${b.dataset.u}`, {method:'DELETE'}); await loadGroup(b.dataset.id); redraw(); } catch (e) { toast(e.message); } }, 'Remove'); },
  gAssignCourse(t){ G.ac = t.value; const c = byId(t.value); if (FULL[c.id] && !c.full) ensureFull(c).then(redraw); else redraw(); },
  gAssignKind(t){ G.ak = t.value; redraw(); },
  gCsv(){ const {group:g, members, assignments:as} = G.cur, q = v => `"${String(v ?? '').replace(/"/g, '""')}"`;
    const rows = [['Student', 'Username', ...as.map(a => a.title), 'Lessons completed', 'Questions answered', 'Accuracy %', 'Last active'].map(q).join(',')];
    members.filter(m => m.role !== 'owner').forEach(m => rows.push([m.name, m.handle, ...as.map(a => assignStatus(a, m)[1]), m.lessons, m.questions, m.accuracy ?? '', m.lastActive ? localDay(m.lastActive) : ''].map(q).join(',')));
    dl(`${g.name.replace(/[^a-z0-9]+/gi, '-')}-progress-${localDay()}.csv`, rows.join('\n'), 'text/csv'); }
});
/* Invite links: #join/CODE */
PV.join = code => { if (!signedIn()) { sessionStorage.setItem('mclearn_join', code); return `<h1 tabindex="-1">Join a group</h1><p>You've been invited to join a McLearn study group or class with the code <b>${esc(code)}</b>.</p>${needSignIn('Groups')}`; }
  api('groups/join', {method:'POST', body:{code}}).then(j => { S.joinedGroup = true; save(); G.list = null; location.replace('#group/' + j.id); }).catch(e => { $('#main').innerHTML = `<div class="band"><h1 tabindex="-1">Join a group</h1><p class="note">${esc(e.message)}</p><a class="btn" href="#groups">Groups and classes</a></div>`; });
  return `<h1 tabindex="-1">Joining…</h1>`; };
AFTER.push(() => { const code = sessionStorage.getItem('mclearn_join'); if (code && signedIn()) { sessionStorage.removeItem('mclearn_join'); location.hash = 'join/' + code; } });

/* Home: assignments due from classes, and the streak */
const HOMECLS = {t:0, items:[]};
async function loadHomeAssignments(){ if (!signedIn() || Date.now() - HOMECLS.t < 120000) return; HOMECLS.t = Date.now();
  try { const gs = (await api('groups')).groups.filter(g => g.kind === 'class' && !g.mine); const items = [];
    for (const g of gs.slice(0, 5)) { const d = await api('groups/' + g.id), me = d.members.find(m => m.me) || {}; d.assignments.forEach(a => { if (!assignStatus(a, me)[0]) items.push({...a, cls:g.name}); }); }
    HOMECLS.items = items.sort((a, b) => (a.due || '9') < (b.due || '9') ? -1 : 1); if (location.hash === '#home' || !location.hash) redraw(); } catch (e) {} }
const _home2 = V.home;
V.home = () => { loadHomeAssignments(); const html = _home2(), st = streak(), tc = todayCount(), goal = dailyGoal();
  const asg = signedIn() && HOMECLS.items.length ? `<section class="band"><div class="sech"><div><h2>Class assignments</h2><p>${HOMECLS.items.length} to do</p></div><a class="link" href="#groups">My classes</a></div><ul class="list">${HOMECLS.items.slice(0, 4).map(a => `<li><a href="${assignLink(a)}"><b>${esc(a.title)}</b></a> <span class="muted small">· ${esc(a.cls)}${a.due ? ' · due ' + esc(fmtDate(a.due + 'T12:00')) : ''}</span></li>`).join('')}</ul></section>` : '';
  const strk = S.activity.length ? `<a class="streak" href="#achievements" aria-label="${st}-day streak. Today ${Math.min(tc, goal)} of ${goal} learning actions."><span aria-hidden="true">🔥</span> <b>${st}</b> day streak <span class="muted small">· today ${Math.min(tc, goal)}/${goal}</span></a>` : '';
  return html.replace('<div class="stats">', strk + asg + '<div class="stats">'); };

/* ===================== Schools and districts, and written work for teachers =====================
   School or district: a teacher sets it up and shares a staff code. Teachers join with the code and link
   their own classes. Everyone on the staff sees totals across all linked classes; an admin also sees every
   class's row; a teacher sees only their own rows. The school view never shows student names: those stay
   inside each class, where only that class's teacher sees them.
   Written work: in a course's "Written-response practice", a student can send a response to a class
   teacher, who scores it with the course's scoring guide and writes feedback the student then sees.
   Server routes: /api/orgs/* and /api/groups/<id>/submissions in functions/api/[[path]].js. */
I.school = '<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-5h6v5M12 5V2l4 1.5L12 5"/>';
NAV.push(['school', 'School and district']);
const SD = {list:null, cur:null, at:0, err:'', subs:{}, subAt:{}, subErr:{}, loading:{}};
const isStaff = () => signedIn() && ['teacher', 'owner', 'instructor'].includes(CL.user.role);
async function loadOrgs(){ try { SD.list = (await api('orgs')).orgs; SD.err = ''; } catch (e) { SD.list = []; SD.err = e.message; } }
async function loadOrg(id){ try { SD.cur = await api('orgs/' + id); SD.at = Date.now(); SD.err = ''; } catch (e) { SD.cur = null; SD.err = e.message; } }
/* Shown data older than a few seconds is refreshed in the background, so coming back to a page shows current numbers. */
const stale = t => Date.now() - (t || 0) > 5000;
const pctCell = v => v === null || v === undefined ? '–' : v + '%';

V.school = () => {
  const head = `<h1 tabindex="-1">School and district</h1><p class="muted reading">Bring several classes together. A school or district shares one staff code: teachers join, link their classes, and see totals across every class. Admins also see each class's numbers. Student names never leave a class.</p>`;
  if (!signedIn()) return head + needSignIn('Schools and districts');
  if (!isStaff()) return head + `<section class="band"><p>Schools and districts are for teacher accounts. If you teach, switch your account type on the <a href="#account">Account</a> page.</p><p class="small muted">Students: join your teacher's class on <a href="#groups">Groups and classes</a>. Your school's view counts your class progress without showing your name.</p></section>`;
  if (SD.list === null) { loadOrgs().then(() => location.hash === '#school' && redraw()); return head + '<p class="muted" role="status">Loading…</p>'; }
  return head + `${SD.err ? `<p class="note">${esc(SD.err)}</p>` : ''}
  <section class="sec two"><div class="band"><h2>Join with a staff code</h2><form data-form="orgJoin" class="row"><label class="sr" for="oc">Staff code</label><input id="oc" name="code" maxlength="8" placeholder="For example Q4WN7R" autocapitalize="characters" style="flex:1 1 140px;text-transform:uppercase"><button class="btn">Join</button></form>
    <p class="tiny muted">Your school or district administrator shares this code. It is different from a class join code.</p></div>
  <div class="band"><h2>Set one up</h2><form data-form="orgNew" class="row"><label class="sr" for="on">Name</label><input id="on" name="name" maxlength="80" placeholder="For example: Lincoln Elementary" style="flex:2 1 180px">
    <label class="sr" for="ok">Type</label><select id="ok" name="kind" style="width:auto">${opt('school', 'school', 'School')}${opt('district', '', 'District')}</select><button class="btn quiet">Create</button></form>
    <p class="tiny muted">You become its admin. Share the staff code with other teachers. Free plan: up to 60 linked classes and 300 staff.</p></div></section>
  <section class="sec band"><h2>Your schools and districts</h2>${SD.list.length ? `<ul class="list">${SD.list.map(o => `<li><a href="#org/${o.id}"><b>${esc(o.name)}</b></a> <span class="tag">${o.kind === 'district' ? 'District' : 'School'}</span> <span class="tag">${o.role === 'admin' ? 'Admin' : 'Teacher'}</span><br><span class="muted small">${o.staff} staff · ${o.classes} linked class${o.classes === 1 ? '' : 'es'}</span></li>`).join('')}</ul>` : '<p class="muted">None yet. Join with a staff code, or set one up.</p>'}</section>
  <section class="sec band"><h2>How it works</h2><ol class="reading"><li>An admin sets up the school or district and shares the staff code.</li><li>Teachers join with the code, then link the classes they run on <a href="#groups">Groups and classes</a>.</li><li>The dashboard adds up progress, accuracy, assignment completion and written work across those classes, and shows which courses students use most.</li><li>Teachers score written work inside each class, where they can see their own students' names.</li></ol></section>`;
};

PV.org = id => {
  const back = '<p class="small"><a href="#school">School and district</a></p>';
  if (!signedIn()) return back + '<h1 tabindex="-1">School or district</h1>' + needSignIn('Schools and districts');
  if (!SD.cur || SD.cur.org.id !== id) { loadOrg(id).then(() => location.hash === '#org/' + id && redraw()); return back + `<h1 tabindex="-1">Loading…</h1>${SD.err ? `<p class="note">${esc(SD.err)}</p>` : ''}`; }
  if (stale(SD.at) && !SD.loading.org) { SD.loading.org = 1; loadOrg(id).then(() => { SD.loading.org = 0; if (location.hash === '#org/' + id) redraw(); }); }
  const {org:o, staff, classes, hidden, totals:t, courses:cs, myClasses, maxClasses} = SD.cur, link = `https://mclearn-media.pages.dev/learn/#orgjoin/${o.code || ''}`;
  const stat = (k, v, s) => `<div class="stat"><span>${k}</span><b>${v}</b><small>${s}</small></div>`;
  return back + `<div class="sech"><div><h1 tabindex="-1">${esc(o.name)}</h1><p>${o.kind === 'district' ? 'District' : 'School'} · you are ${o.admin ? 'an admin' : 'a teacher'}</p></div>
    <div class="row"><button class="btn sm quiet" data-act="orgRefresh" data-id="${o.id}">Refresh</button><button class="btn sm quiet" data-act="orgCsv">Download (CSV)</button>${o.admin ? `<button class="btn sm ghost" data-act="orgDelete" data-id="${o.id}">Delete</button>` : `<button class="btn sm ghost" data-act="orgLeave" data-id="${o.id}">Leave</button>`}</div></div>
  ${o.admin ? `<section class="band"><h2>Invite teachers</h2><p>Staff code: <b class="code">${esc(o.code)}</b></p><div class="row"><button class="btn sm" data-act="gCopy" data-t="${esc(link)}">Copy staff invite link</button><button class="btn sm quiet" data-act="gCopy" data-t="${esc(o.code)}">Copy code</button></div><p class="tiny muted">Only teacher accounts can join. Share it with staff only, not students.</p></section>` : ''}
  <div class="stats">${stat('Classes', t.classes, `${t.teachers} teacher${t.teachers === 1 ? '' : 's'} · up to ${maxClasses}`)}${stat('Students', t.students, `${t.active} active in the last 7 days`)}
    ${stat('Accuracy', pctCell(t.accuracy), `over ${t.questions.toLocaleString()} practice answers`)}${stat('Assignments done', pctCell(t.completion), 'of assigned work, across classes')}
    ${stat('Written work', t.written.graded + t.written.pending, `${t.written.graded} scored · ${t.written.pending} waiting`)}</div>
  <section class="sec band"><h2>Classes</h2>${classes.length ? `<div class="tablewrap"><table class="stack"><thead><tr><th>Class</th><th>Teacher</th><th class="num">Students</th><th class="num">Active this week</th><th class="num">Lessons per student</th><th class="num">Accuracy</th><th class="num">Assignments done</th><th class="num">Written work</th><th></th></tr></thead><tbody>
    ${classes.map(c => `<tr><td>${c.mine ? `<a href="#group/${c.id}"><b>${esc(c.name)}</b></a>` : `<b>${esc(c.name)}</b>`}</td><td data-l="Teacher">${esc(c.teacher)}</td><td class="num" data-l="Students">${c.students}</td><td class="num" data-l="Active this week">${c.active}</td>
      <td class="num" data-l="Lessons per student">${c.students ? Math.round(c.lessons / c.students * 10) / 10 : '–'}</td><td class="num" data-l="Accuracy">${pctCell(c.accuracy)}</td><td class="num" data-l="Assignments done">${c.assignments ? pctCell(c.completion) : '<span class="muted">none set</span>'}</td>
      <td class="num" data-l="Written work">${c.written.graded} scored${c.written.pending ? `, <b>${c.written.pending} waiting</b>` : ''}${c.written.avg !== null ? `<br><span class="tiny muted">average ${c.written.avg}%</span>` : ''}</td>
      <td>${o.admin || c.mine ? `<button class="link tiny" data-act="orgUnlink" data-id="${o.id}" data-g="${c.id}">Unlink</button>` : ''}</td></tr>`).join('')}</tbody></table></div>` : '<p class="muted">No classes of yours are linked yet.</p>'}
    ${hidden ? `<p class="small muted">${hidden} other class${hidden === 1 ? ' is' : 'es are'} counted in the totals above. Only admins see each class's row.</p>` : ''}</section>
  <section class="sec band"><h2>Link my classes</h2>${myClasses.length ? `<ul class="list">${myClasses.map(c => `<li><b>${esc(c.name)}</b> ${c.linked ? '<span class="tag">Linked</span>' : ''} <button class="btn sm ${c.linked ? 'ghost' : 'quiet'}" data-act="${c.linked ? 'orgUnlink' : 'orgLink'}" data-id="${o.id}" data-g="${c.id}">${c.linked ? 'Unlink' : 'Link to ' + (o.kind === 'district' ? 'district' : 'school')}</button></li>`).join('')}</ul>` : '<p class="muted">You have no classes yet. <a href="#groups">Create a class</a>, then link it here.</p>'}
    <p class="tiny muted">Linking shares your class's totals (counts and averages) with this ${o.kind}. Student names stay in your class.</p></section>
  <section class="sec band"><h2>Courses in use</h2>${cs.length ? `<div class="tablewrap"><table class="stack"><thead><tr><th>Course</th><th class="num">Students</th><th class="num">Finished</th><th class="num">Average progress</th><th class="num">Took a practice exam</th><th class="num">Average best exam</th></tr></thead><tbody>
    ${cs.map(c => `<tr><td>${byId(c.id) ? `<a href="#course-${byId(c.id).slug}">${esc(c.title)}</a>` : esc(c.title)}</td><td class="num" data-l="Students">${c.learners}</td><td class="num" data-l="Finished">${c.finished}</td><td class="num" data-l="Average progress">${meter(c.avgProgress)}<span class="tiny">${c.avgProgress}%</span></td><td class="num" data-l="Took a practice exam">${c.exams}</td><td class="num" data-l="Average best exam">${pctCell(c.avgExam)}</td></tr>`).join('')}</tbody></table></div>` : '<p class="muted">Course numbers appear once students in linked classes start courses and their apps sync.</p>'}</section>
  <section class="sec band"><h2>Staff</h2><table class="stack"><thead><tr><th>Name</th><th>Role</th><th class="num">Linked classes</th>${o.admin ? '<th></th>' : ''}</tr></thead><tbody>
    ${staff.map(s => `<tr><td><b>${esc(s.name)}</b>${s.me ? ' (you)' : ''}<br><span class="tiny muted">@${esc(s.handle)}</span></td><td data-l="Role">${s.role === 'admin' ? 'Admin' : 'Teacher'}</td><td class="num" data-l="Linked classes">${s.classes}</td>
      ${o.admin ? `<td>${s.me ? '' : `<button class="link tiny" data-act="orgRole" data-id="${o.id}" data-u="${s.id}" data-r="${s.role === 'admin' ? 'teacher' : 'admin'}">${s.role === 'admin' ? 'Make teacher' : 'Make admin'}</button> · <button class="link tiny" data-act="orgRemove" data-id="${o.id}" data-u="${s.id}">Remove</button>`}</td>` : ''}</tr>`).join('')}</tbody></table></section>
  <p class="tiny muted reading">Numbers come from each student's synced app and are self-recorded (students mark lessons complete). Practice and exam scores are informal, not official. This view shows counts and averages only; check your school's rules on student accounts and data before linking classes.</p>`;
};
PV.orgjoin = code => { if (!signedIn()) return `<h1 tabindex="-1">Join a school or district</h1><p>You've been invited to join a school or district on McLearn with the staff code <b>${esc(code)}</b>.</p>${needSignIn('Schools and districts')}`;
  api('orgs/join', {method:'POST', body:{code}}).then(j => { SD.list = null; location.replace('#org/' + j.id); }).catch(e => { $('#main').innerHTML = `<div class="band"><h1 tabindex="-1">Join a school or district</h1><p class="note">${esc(e.message)}</p><a class="btn" href="#school">School and district</a></div>`; });
  return '<h1 tabindex="-1">Joining…</h1>'; };

document.addEventListener('submit', async e => { const f = e.target, d = f.dataset.form; if (!['orgJoin', 'orgNew', 'wrGrade'].includes(d)) return; e.preventDefault(); const o = formObj(f);
  try {
    if (d === 'orgJoin') { const j = await api('orgs/join', {method:'POST', body:{code:o.code}}); SD.list = null; toast(`You joined ${j.name}.`); location.hash = 'org/' + j.id; return; }
    if (d === 'orgNew') { if (!String(o.name || '').trim()) { toast('Give it a name first.'); return; } const j = await api('orgs', {method:'POST', body:{name:o.name, kind:o.kind}}); SD.list = null; location.hash = 'org/' + j.id; return; }
    if (d === 'wrGrade') { await api(`groups/${f.dataset.g}/submissions/${f.dataset.s}/grade`, {method:'POST', body:{score:o.score, feedback:o.feedback}}); toast(o.score === '' ? 'Score cleared.' : 'Score and feedback saved. Your student sees them on the class page.'); await loadSubs(f.dataset.g); redraw(); }
  } catch (x) { toast(x.message); } });
Object.assign(A, {
  async orgRefresh(b){ await loadOrg(b.dataset.id); redraw(); },
  async orgLink(b){ try { await api(`orgs/${b.dataset.id}/classes`, {method:'POST', body:{group:b.dataset.g}}); await loadOrg(b.dataset.id); toast('Class linked.'); redraw(); } catch (e) { toast(e.message); } },
  async orgUnlink(b){ try { await api(`orgs/${b.dataset.id}/classes/${b.dataset.g}`, {method:'DELETE'}); await loadOrg(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  async orgRole(b){ try { await api(`orgs/${b.dataset.id}/members/${b.dataset.u}`, {method:'PATCH', body:{role:b.dataset.r}}); await loadOrg(b.dataset.id); redraw(); } catch (e) { toast(e.message); } },
  orgRemove(b){ ask('Remove this teacher from the staff? Their classes are unlinked too.', async () => { try { await api(`orgs/${b.dataset.id}/members/${b.dataset.u}`, {method:'DELETE'}); await loadOrg(b.dataset.id); redraw(); } catch (e) { toast(e.message); } }, 'Remove'); },
  orgLeave(b){ ask('Leave this school or district? Your linked classes are unlinked.', async () => { try { await api(`orgs/${b.dataset.id}/leave`, {method:'POST'}); SD.list = null; SD.cur = null; location.hash = 'school'; } catch (e) { toast(e.message); } }, 'Leave'); },
  orgDelete(b){ ask('Delete this school or district for all staff? Classes themselves are not deleted; they are only unlinked.', async () => { try { await api(`orgs/${b.dataset.id}`, {method:'DELETE'}); SD.list = null; SD.cur = null; location.hash = 'school'; } catch (e) { toast(e.message); } }, 'Delete'); },
  orgCsv(){ const {org:o, classes, totals:t, courses:cs} = SD.cur, q = v => `"${String(v ?? '').replace(/"/g, '""')}"`;
    const rows = [[o.name + ' (' + o.kind + ')', 'Exported ' + localDay()].map(q).join(','), '', ['Class', 'Teacher', 'Students', 'Active this week', 'Lessons per student', 'Accuracy %', 'Assignments done %', 'Written scored', 'Written waiting', 'Written average %'].map(q).join(',')];
    classes.forEach(c => rows.push([c.name, c.teacher, c.students, c.active, c.students ? Math.round(c.lessons / c.students * 10) / 10 : '', c.accuracy ?? '', c.completion ?? '', c.written.graded, c.written.pending, c.written.avg ?? ''].map(q).join(',')));
    rows.push(['All linked classes', '', t.students, t.active, t.students ? Math.round(t.lessons / t.students * 10) / 10 : '', t.accuracy ?? '', t.completion ?? '', t.written.graded, t.written.pending, ''].map(q).join(','), '', ['Course', 'Students', 'Finished', 'Average progress %', 'Took a practice exam', 'Average best exam %'].map(q).join(','));
    cs.forEach(c => rows.push([c.title, c.learners, c.finished, c.avgProgress, c.exams, c.avgExam ?? ''].map(q).join(',')));
    dl(`${o.name.replace(/[^a-z0-9]+/gi, '-')}-summary-${localDay()}.csv`, rows.join('\n'), 'text/csv'); }
});

/* ---------- Written work inside a class ---------- */
async function loadSubs(gid){ try { SD.subs[gid] = (await api(`groups/${gid}/submissions`)).submissions; SD.subAt[gid] = Date.now(); SD.subErr[gid] = ''; } catch (e) { SD.subs[gid] = []; SD.subErr[gid] = e.message; } }
function writtenWork(g){
  const list = SD.subs[g.id];
  if (list !== undefined && stale(SD.subAt[g.id]) && !SD.loading[g.id]) { SD.loading[g.id] = 1; loadSubs(g.id).then(() => { SD.loading[g.id] = 0; if (location.hash === '#group/' + g.id) redraw(); }); }
  if (list === undefined) { if (!SD.loading[g.id]) { SD.loading[g.id] = 1; loadSubs(g.id).then(() => { SD.loading[g.id] = 0; if (location.hash === '#group/' + g.id) redraw(); }); } return '<section class="band"><h2>Written work</h2><p class="muted" role="status">Loading…</p></section>'; }
  const err = SD.subErr[g.id] ? `<p class="note">${esc(SD.subErr[g.id])}</p>` : '';
  const writing = courses.filter(c => EXAMS[c.id] && EXAMS[c.id].written);
  if (!g.owner) return `<section class="band"><h2>My written work</h2>${err}${list.length ? `<ul class="list">${list.map(s => { const c = byId(s.course);
      return `<li><b>${esc(s.title)}</b> <span class="tag ${s.score === null ? '' : 'ok'}">${s.score === null ? 'Waiting for your teacher' : `Scored ${s.score} of ${s.points}`}</span><br><span class="small muted">${esc(c ? c.title : s.course)} · sent ${esc(fmtDate(s.created))}${s.score === null ? ` · <button class="link tiny" data-act="wrUnsend" data-g="${g.id}" data-s="${s.id}">Take back</button>` : ''}</span>
      ${s.feedback ? `<div class="note" style="margin-top:6px"><b>Feedback:</b> ${esc(s.feedback)}</div>` : ''}</li>`; }).join('')}</ul>` : '<p class="muted">Nothing sent yet.</p>'}
    <p class="tiny muted">To send written work, open a course's <b>Written-response practice</b>${writing.length ? ` (for example <a href="#course-${writing[0].slug}">${esc(writing[0].title)}</a>)` : ''}, write your response and choose <b>Send to my teacher</b>. Sending it again before it is scored replaces the earlier copy.</p></section>`;
  const pend = list.filter(s => s.score === null);
  list.forEach(s => { const c = byId(s.course); if (c && FULL[c.id] && !c.full && !SD.loading['c' + c.id]) { SD.loading['c' + c.id] = 1; ensureFull(c).then(() => /^#group\//.test(location.hash) && redraw()).catch(() => {}); } });
  return `<section class="band"><h2>Written work${pend.length ? ` <span class="tag warn">${pend.length} to score</span>` : ''}</h2>${err}
    ${list.length ? list.map(s => { const c = byId(s.course), T = c && c.full && (c.written || [])[s.task]; const T2 = T && T.title === s.title ? T : null;
      return `<details class="band" style="box-shadow:none;margin:10px 0"${list.length === 1 ? ' open' : ''}><summary><b>${esc(s.name)}</b> <span class="tiny muted">@${esc(s.handle)}</span> · ${esc(s.title)} <span class="tag ${s.score === null ? 'warn' : 'ok'}">${s.score === null ? 'Needs a score' : `${s.score} of ${s.points}`}</span><br><span class="small muted">${esc(c ? c.title : s.course)} · sent ${esc(new Date(s.created).toLocaleString())} · ${wordCount(s.text)} words</span></summary>
        ${T2 ? `<details style="margin:8px 0"><summary>Show the prompt</summary>${paras(T2.prompt)}</details>` : ''}
        <h3>Response</h3><div class="reading">${paras(s.text)}</div>
        ${T2 ? `<h4>Scoring guide</h4>${guideTable(T2)}<details style="margin:8px 0"><summary>Show the model response</summary>${paras(T2.model)}${T2.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T2.notes)}</p>` : ''}</details>` : ''}
        <form data-form="wrGrade" data-g="${g.id}" data-s="${s.id}" class="form"><div><label for="ws-${s.id}">Score</label><select id="ws-${s.id}" name="score"><option value="">Not scored</option>${[...Array(s.points + 1)].map((_, p) => `<option value="${p}" ${s.score === p ? 'selected' : ''}>${p} of ${s.points}</option>`).join('')}</select></div>
          <div style="grid-column:1/-1"><label for="wf-${s.id}">Feedback for the student</label><textarea id="wf-${s.id}" name="feedback" rows="4" maxlength="2000" placeholder="One strength, one next step">${esc(s.feedback || '')}</textarea></div>
          <div class="row"><button class="btn">Save score and feedback</button><button type="button" class="btn ghost sm" data-act="wrUnsend" data-g="${g.id}" data-s="${s.id}">Delete</button></div></form></details>`; }).join('') : `<p class="muted">No written work yet. Students send it from a course's Written-response practice${writing.length ? `, in courses such as ${writing.slice(0, 3).map(c => esc(c.title)).join(', ')}` : ''}.</p>`}
    <p class="tiny muted">The scoring guides are McLearn practice guides, not official scores. Your score and feedback appear on the student's class page.</p></section>`;
}
A.wrUnsend = b => ask('Delete this written work from the class?', async () => { try { await api(`groups/${b.dataset.g}/submissions/${b.dataset.s}`, {method:'DELETE'}); await loadSubs(b.dataset.g); redraw(); } catch (e) { toast(e.message); } }, 'Delete');

/* "Send to my teacher" under each written task on a course page */
function sendToTeacher(c, i){
  if (!signedIn()) return '';
  if (G.list === null) { if (!SD.loading.gl) { SD.loading.gl = 1; loadGroups().then(() => { SD.loading.gl = 0; if (location.hash === '#course-' + c.slug) redraw(); }); } return ''; }
  const cls = G.list.filter(g => g.kind === 'class' && !g.mine); if (!cls.length) return '';
  return cls.length === 1 ? `<button class="btn quiet" data-act="wrSend" data-c="${c.id}" data-i="${i}" data-g="${cls[0].id}">Send to my teacher (${esc(cls[0].name)})</button>`
    : `<label class="sr" for="wrc-${i}">Class</label><select id="wrc-${i}" style="width:auto">${cls.map(g => opt(g.id, '', g.name)).join('')}</select><button class="btn quiet" data-act="wrSend" data-c="${c.id}" data-i="${i}">Send to my teacher</button>`;
}
A.wrSend = async b => { const c = byId(b.dataset.c), i = +b.dataset.i, T = c.written[i], text = ((S.wrDraft || {})[c.id + ':' + i] || '').trim(), gid = b.dataset.g || ($('#wrc-' + i) || {}).value;
  if (wordCount(text) < 5) { toast('Write your response first.'); return; }
  try { const j = await api(`groups/${gid}/submissions`, {method:'POST', body:{course:c.id, task:i, title:T.title, text, points:T.points}});
    delete SD.subs[gid]; log('Sent written work to my teacher: ' + T.title); save(); toast(j.updated ? 'Updated the copy your teacher has.' : 'Sent. Your score and feedback will appear on your class page.'); } catch (e) { toast(e.message); } };

/* ===================== Downloadable study packs =====================
   #packs lists every full course; #pack-<slug> builds downloads on the device, with no server and no account:
   - a complete study pack: one self-contained HTML file (opens in any browser offline; print or save as PDF)
     with the course overview, every lesson (text, example, key terms, practice with suggested answers, sources),
     the glossary, written-response tasks with scoring guides and models, and a practice set with an answer key;
   - flashcards as a CSV file (term, definition) that imports into Anki, Quizlet and spreadsheets;
   - the practice questions as a CSV spreadsheet with answers and explanations. */
I.packs = '<path d="M12 3v12M7 10l5 5 5-5"/><path d="M4 17v3h16v-3"/>';
NAV.push(['packs', 'Study packs']);
const PK = {n:50, parts:{lessons:true, glossary:true, written:true, questions:true}};
const packCourses = () => courses.filter(c => FULL[c.id]);
V.packs = () => `<h1 tabindex="-1">Study packs</h1><p class="muted reading">Take a course with you. Each pack is one file you can open in any browser without the internet, print, or save as a PDF. You can also download flashcards for Anki or Quizlet and the practice questions as a spreadsheet. Everything is free and is built on your device.</p>
  ${['academic', 'original'].map(dv => { const cs = packCourses().filter(c => c.division === dv); return cs.length ? `<section class="sec band"><h2>${esc(DIV[dv].short)}</h2><ul class="list">${cs.map(c => `<li><a href="#pack-${c.slug}"><b>${esc(c.title)}</b></a><br><span class="muted small">${nLessons(c)} lessons · ${nQuestions(c).toLocaleString()} practice questions</span></li>`).join('')}</ul></section>` : ''; }).join('')}`;

CV.pack = c => {
  const terms = glossaryTerms(c), total = c.questions.filter(q => !q.p).length, P = PK.parts;
  const box = (k, label, note) => `<label class="check"><input type="checkbox" data-act="packPart" data-k="${k}" ${P[k] ? 'checked' : ''}><span>${label}<br><span class="muted small">${note}</span></span></label>`;
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#packs">All study packs</a></p><h1 tabindex="-1">${esc(c.title)}: study pack</h1>
  <p class="muted reading">Download the course to study offline or on paper. Files are made on your device; nothing is sent anywhere.</p>
  <section class="sec band"><h2>Complete study pack</h2><p>One file with everything you choose below. Open it in any browser, even offline. To print or make a PDF, open it and use your browser's Print command.</p>
    <fieldset style="border:0;padding:0;margin:0"><legend class="small"><b>Include</b></legend>
    ${box('lessons', 'All lessons', `${nLessons(c)} lessons with examples, key terms, practice and sources`)}
    ${box('glossary', 'Glossary A to Z', `${terms.length} terms`)}
    ${(c.written || []).length ? box('written', 'Written-response practice', `${c.written.length} tasks with scoring guides and model answers`) : ''}
    ${box('questions', 'Practice questions with an answer key', 'mixed across every topic')}</fieldset>
    ${P.questions ? `<p><label for="pkn">How many questions</label> <select id="pkn" data-act="packN" style="width:auto">${[25, 50, 100].filter(v => v < total).map(v => opt(v, PK.n, v + ' questions')).join('')}${opt('all', PK.n, 'All ' + total.toLocaleString() + ' questions')}</select></p>` : ''}
    <div class="row"><button class="btn" data-act="packDl" data-c="${c.id}">Download study pack (HTML)</button></div>
    ${c.questions.some(q => q.p) ? '<p class="tiny muted">Reading-passage question sets stay in the app, where the passage sits beside each question.</p>' : ''}</section>
  <section class="sec two"><div class="band"><h2>Flashcards</h2><p class="small">${terms.length} key terms as a CSV file: term, definition and lesson. Import it into Anki, Quizlet or a spreadsheet.</p><button class="btn quiet" data-act="packCards" data-c="${c.id}" ${terms.length ? '' : 'disabled'}>Download flashcards (CSV)</button></div>
  <div class="band"><h2>Question spreadsheet</h2><p class="small">All ${total.toLocaleString()} practice questions with choices, answers, explanations and topics, for study groups or your own quizzes.</p><button class="btn quiet" data-act="packQs" data-c="${c.id}">Download questions (CSV)</button></div></section>
  <p class="tiny muted">For personal study. McLearn Media study material${c.publisher ? `, independent and not affiliated with or endorsed by ${esc(c.publisher)}` : ''}. Practice results are not official scores.</p>`;
};

const PACK_CSS = `body{font:16px/1.6 Georgia,'Times New Roman',serif;color:#1d1a17;max-width:760px;margin:0 auto;padding:28px 20px 60px;background:#fff}
h1{font-size:2em;line-height:1.2;margin:.2em 0}h2{font-size:1.5em;margin:2em 0 .4em;border-bottom:2px solid #8a3b1f;padding-bottom:4px}h3{font-size:1.2em;margin:1.6em 0 .3em}h4{margin:1.2em 0 .3em}
a{color:#8a3b1f}.muted{color:#5f574f}.small{font-size:.9em}.box{border:1px solid #d9d0c5;border-radius:10px;padding:12px 16px;margin:12px 0;background:#faf7f2}
table{border-collapse:collapse;width:100%;font-size:.92em}td,th{border:1px solid #d9d0c5;padding:6px 8px;text-align:left;vertical-align:top}
dt{font-weight:bold;margin-top:8px}dd{margin:0 0 6px 0}ol.q>li{margin:0 0 14px}ol.q ol{margin:4px 0}.toc li{margin:2px 0}
.lesson{break-before:page}.key li{margin-bottom:8px}@media print{body{padding:0;font-size:12pt}a{color:inherit;text-decoration:none}.noprint{display:none}h2{break-after:avoid}}`;
function packHTML(c){
  const P = PK.parts, terms = glossaryTerms(c), qs = P.questions ? printSet(c, PK.n === 'all' ? Infinity : PK.n).map(x => x.q) : [], W = P.written ? c.written || [] : [];
  const L = 'ABCDEFGH', date = new Date().toLocaleDateString(undefined, {year:'numeric', month:'long', day:'numeric'});
  const toc = [P.lessons && ['lessons', `Lessons (${nLessons(c)})`], P.glossary && terms.length && ['glossary', 'Glossary'], W.length && ['written', 'Written-response practice'], qs.length && ['practice', `Practice questions (${qs.length})`], qs.length && ['key', 'Answer key']].filter(Boolean);
  let last = null;
  const lessons = c.lessons.map((l, i) => { const u = l.unit && l.unit !== last ? `<h2 id="u${i}">${esc(l.unit)}</h2>` : ''; last = l.unit;
    return `${u}<section class="lesson" id="l${i}"><h3>Lesson ${i + 1}. ${esc(l.title)}</h3>${l.objective ? `<p class="muted"><b>Goal:</b> ${esc(l.objective)}</p>` : ''}${paras(l.content)}
      ${l.example ? `<div class="box"><b>Example</b>${paras(l.example)}</div>` : ''}${l.deeper ? `<h4>Go deeper</h4>${paras(l.deeper)}` : ''}
      ${(l.terms || []).length ? `<h4>Key terms</h4><dl>${l.terms.map(t => `<dt>${esc(t.t)}</dt><dd>${esc(t.d)}</dd>`).join('')}</dl>` : ''}
      ${l.apply ? `<h4>Apply it</h4>${paras(l.apply)}` : ''}
      ${(l.quiz || []).length ? `<h4>Quick check</h4><ol class="q">${l.quiz.map(q => `<li>${esc(q.q)}<ol type="A">${q.choices.map(ch => `<li>${esc(ch)}</li>`).join('')}</ol></li>`).join('')}</ol><p class="small muted">Answers: ${l.quiz.map((q, k) => `${k + 1}. ${L[q.answer]}`).join(' · ')}</p>` : ''}
      ${(l.practice || []).length ? `<h4>Practice exercises</h4><ol>${l.practice.map(p => `<li>${esc(p.task)}</li>`).join('')}</ol><h4>Suggested answers</h4><ol class="key">${l.practice.map(p => `<li>${esc(p.answer)}</li>`).join('')}</ol>` : ''}
      ${(l.sources || []).length ? `<h4>Sources and further reading</h4><ul class="small">${l.sources.map(s => `<li>${esc(s[0])}: <a href="${esc(s[1])}">${esc(s[1])}</a></li>`).join('')}</ul>` : ''}</section>`; }).join('');
  const lettersOf = {}; terms.forEach(t => (lettersOf[glossLetter(t)] = lettersOf[glossLetter(t)] || []).push(t));
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(c.title)}: McLearn study pack</title><style>${PACK_CSS}</style></head><body>
<p class="muted small">McLearn Media Learning Headquarters · study pack made ${esc(date)}</p><h1>${esc(c.title)}</h1>${c.tagline ? `<p><i>${esc(c.tagline)}</i></p>` : ''}${paras(c.description)}
${(c.objectives || []).length ? `<h3>What you will be able to do</h3><ul>${c.objectives.map(o => `<li>${esc(o)}</li>`).join('')}</ul>` : ''}
<div class="box small"><b>How to use this pack.</b> Read one lesson at a time, cover the key terms and say each definition from memory, then try the practice before you read the suggested answers. Space your study over several days and come back to the questions you miss. Online, the app adds timed exams, spaced review and progress tracking: <a href="https://mclearn-media.pages.dev/learn/#course-${c.slug}">mclearn-media.pages.dev/learn</a>.</div>
<h3>Contents</h3><ol class="toc">${toc.map(([id, t]) => `<li><a href="#${id}">${esc(t)}</a></li>`).join('')}</ol>
${P.lessons ? `<div id="lessons">${lessons}</div>` : ''}
${P.glossary && terms.length ? `<section class="lesson" id="glossary"><h2>Glossary</h2>${Object.keys(lettersOf).sort().map(k => `<h3>${k}</h3><dl>${lettersOf[k].map(t => `<dt>${esc(t.t)}</dt><dd>${esc(t.d)} <span class="muted small">(Lesson ${t.i + 1})</span></dd>`).join('')}</dl>`).join('')}</section>` : ''}
${W.length ? `<section class="lesson" id="written"><h2>Written-response practice</h2><p>Write each response before you read the scoring guide and the model. Give yourself about the time shown.</p>${W.map((T, k) => `<h3>${k + 1}. ${esc(T.title)} <span class="muted small">(about ${T.minutes} minutes, ${T.points} points)</span></h3>${paras(T.prompt)}<h4>Scoring guide</h4>${guideTable(T)}<h4>Model response</h4>${paras(T.model)}${T.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T.notes)}</p>` : ''}`).join('')}</section>` : ''}
${qs.length ? `<section class="lesson" id="practice"><h2>Practice questions</h2><p class="small">Name: ____________________ Date: ____________ Score: ______ / ${qs.length}</p><ol class="q">${qs.map(q => `<li>${esc(q.q)}<ol type="A">${q.choices.map(ch => `<li>${esc(ch)}</li>`).join('')}</ol></li>`).join('')}</ol></section>
<section class="lesson" id="key"><h2>Answer key</h2><ol class="key">${qs.map(q => `<li><b>${L[q.answer]}. ${esc(q.choices[q.answer])}</b> ${esc(q.explanation || '')}${q.category ? ` <span class="muted small">(${esc(q.category)})</span>` : ''}${q.steps ? `<ol class="small">${q.steps.map(s => `<li>${esc(s)}</li>`).join('')}</ol>` : ''}</li>`).join('')}</ol></section>` : ''}
<hr><p class="small muted">© ${new Date().getFullYear()} McLearn Media. For personal study. ${c.publisher ? `Independent study material, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}Requirements and standards change; confirm them with the official organization. Practice results are not official scores, and no score or pass is guaranteed.</p>
</body></html>`;
}
const csvRow = a => a.map(v => `"${String(v ?? '').replace(/"/g, '""')}"`).join(',');
Object.assign(A, {
  packPart(t){ PK.parts[t.dataset.k] = t.checked; redraw(); },
  packN(t){ PK.n = t.value === 'all' ? 'all' : +t.value; },
  packDl(b){ const c = byId(b.dataset.c), P = PK.parts; if (!P.lessons && !P.glossary && !P.written && !P.questions) { toast('Choose at least one part to include.'); return; }
    dl(`mclearn-${c.slug}-study-pack.html`, packHTML(c), 'text/html'); log('Downloaded the study pack: ' + c.title); save(); toast('Study pack downloaded. Open the file in any browser.'); },
  packCards(b){ const c = byId(b.dataset.c), rows = [csvRow(['Front', 'Back', 'Lesson'])].concat(glossaryTerms(c).map(t => csvRow([t.t, t.d, `Lesson ${t.i + 1}: ${t.lesson}`])));
    dl(`mclearn-${c.slug}-flashcards.csv`, '﻿' + rows.join('\r\n'), 'text/csv'); toast('Flashcards downloaded.'); },
  packQs(b){ const c = byId(b.dataset.c), L = 'ABCDEFGH', qs = c.questions.filter(q => !q.p), w = Math.max(...qs.map(q => q.choices.length));
    const rows = [csvRow(['Number', 'Topic', 'Question', ...[...Array(w)].map((_, k) => 'Choice ' + L[k]), 'Answer', 'Explanation'])].concat(qs.map((q, k) => csvRow([k + 1, q.category || '', q.q, ...[...Array(w)].map((_, j) => q.choices[j] ?? ''), L[q.answer], q.explanation || ''])));
    dl(`mclearn-${c.slug}-questions.csv`, '﻿' + rows.join('\r\n'), 'text/csv'); toast('Question spreadsheet downloaded.'); }
});

/* ===================== Class kit: printable materials for a whole class =====================
   #classkit lists every full course plus the printables any class needs. #kit-<slug> builds, on the device,
   every printable a teacher needs to run that course as a class: syllabus, pacing calendar, lesson plans,
   student handouts (guided notes), worksheets, word wall cards, unit organizers, unit quizzes, a final
   practice exam, exit tickets, rubrics, attendance and sign-in sheets, a gradebook, a progress checklist,
   a family letter with a return slip, a tri-fold brochure, an enrollment flyer, completion records and awards.
   Each one opens the browser's Print dialog (print or save as PDF) or downloads as one HTML file.
   Nothing is sent to a server. Teacher details are kept in S.kit on this device. */
I.classkit = '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>';
NAV.push(['classkit', 'Class kit (printables)']);
const CONTACT = {org:'McLearn Media', unit:'Learning Headquarters', city:'Brandon, Mississippi', email:'mclearn2025@gmail.com', phone:'601-732-5049', web:'mclearn-media.pages.dev/learn'};
const KIT_DEF = {teacher:'', className:'', place:'', start:'', days:2, minutes:60, rows:25};
const kitSet = () => { S.kit = {...KIT_DEF, ...(S.kit && typeof S.kit === 'object' ? S.kit : {})}; return S.kit; };
const KIT = {unit:0};

/* ---------- Sessions and dates ---------- */
function kitSessions(c){
  const out = [{kind:'orient', title:'Orientation and pre-assessment'}];
  (c.units || [{title:'Lessons', lessons:c.lessons}]).forEach((u, ui) => {
    const base = c.lessons.findIndex(l => l.title === u.lessons[0].title);
    u.lessons.forEach((l, k) => out.push({kind:'lesson', title:l.title, unit:ui, i:base + k}));
    out.push({kind:'review', title:`Unit ${ui + 1} review and quiz`, unit:ui});
  });
  out.push({kind:'final', title:'Final practice exam and celebration'});
  return out;
}
const KIT_OFFS = {1:[0], 2:[0, 2], 3:[0, 2, 4], 4:[0, 1, 2, 3], 5:[0, 1, 2, 3, 4]};
function kitDates(n){
  const k = kitSet(); if (!k.start) return [];
  const s = new Date(k.start + 'T12:00'); if (isNaN(s)) return [];
  const offs = KIT_OFFS[k.days] || KIT_OFFS[2], out = [];
  for (let w = 0; out.length < n; w++) offs.forEach(o => { if (out.length < n) { const d = new Date(s); d.setDate(s.getDate() + w * 7 + o); out.push(d); } });
  return out;
}
const kDate = d => d ? d.toLocaleDateString(undefined, {weekday:'short', month:'short', day:'numeric'}) : '';

/* ---------- Small builders ---------- */
const kLines = n => `<div class="lines" style="height:${n * 2}em"></div>`;
const kBlank = (label, w) => `<span class="fill">${esc(label)}: <span class="u" style="min-width:${w || 14}em"></span></span>`;
function kSeed(str){ let h = 7; for (const ch of String(str)) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return () => (h = (h * 1103515245 + 12345) >>> 0) / 4294967296; }
const kShuffle = (a, seed) => { const r = kSeed(seed), b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
const LET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
const kMin = (m, f) => Math.max(5, Math.round(m * f / 5) * 5);
const kHead = (c, title, student) => { const k = kitSet();
  return `<div class="dochead"><div><b>${esc(CONTACT.org)}</b> · ${esc(CONTACT.unit)}<br><span class="muted">${esc(k.className || (c ? c.title : 'McLearn class'))}${k.teacher ? ' · ' + esc(k.teacher) : ''}</span></div>
  ${student ? `<div class="right">${kBlank('Name', 13)}<br>${kBlank('Date', 8)}</div>` : ''}</div><h1>${esc(title)}</h1>`; };
const kFoot = c => `<p class="docfoot">${esc(CONTACT.org)} · ${esc(CONTACT.unit)} · ${esc(CONTACT.city)} · ${esc(CONTACT.email)} · ${esc(CONTACT.phone)}<br>${c && c.publisher ? `Independent study material, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}Free to print and copy for teaching. McLearn course records are not licenses, certifications or academic credit.</p>`;
const kTermsOf = (c, lessons) => { const seen = new Set(), out = []; lessons.forEach(l => (l.terms || []).forEach(t => { const k = String(t.t).toLowerCase(); if (!seen.has(k)) { seen.add(k); out.push(t); } })); return out; };
const unitLessons = (c, u) => c.units ? c.lessons.filter(l => l.unit === c.units[u].title) : c.lessons;
const unitTitle = (c, u) => c.units ? `Unit ${u + 1}: ${c.units[u].title}` : 'All lessons';

/* Vocabulary match: numbered terms on the left, lettered definitions (shuffled) on the right. */
function kMatch(terms, seed){
  const T = terms.slice(0, 12), D = kShuffle(T.map((t, i) => ({d:t.d, i})), seed);
  const key = T.map((t, i) => LET[D.findIndex(x => x.i === i)]);
  return {html:`<table class="match"><tbody>${T.map((t, i) => `<tr><td class="ans">____</td><td><b>${i + 1}. ${esc(t.t)}</b></td><td>${D[i] ? `<b>${LET[i]}.</b> ${esc(D[i].d)}` : ''}</td></tr>`).join('')}</tbody></table>`, key};
}
const kMC = (qs, start) => `<ol class="q" start="${start || 1}">${qs.map(q => `<li>${esc(q.q)}<ol type="A">${q.choices.map(ch => `<li>${esc(ch)}</li>`).join('')}</ol></li>`).join('')}</ol>`;
const kKeyMC = (qs, start) => `<ol class="key" start="${start || 1}">${qs.map(q => `<li><b>${LET[q.answer]}. ${esc(q.choices[q.answer])}</b>${q.explanation ? ' ' + esc(q.explanation) : ''}</li>`).join('')}</ol>`;

/* Guided notes: key ideas with the lesson's own terms blanked out, and a word bank. */
function kCloze(l){
  const terms = (l.terms || []).map(t => String(t.t)).filter(t => t.length > 2).sort((a, b) => b.length - a.length), used = [];
  const ideas = keyIdeas(l, 6).map(s => { const hit = terms.find(t => !used.includes(t) && s.toLowerCase().includes(t.toLowerCase()));
    if (!hit) return {s:esc(s), a:null}; used.push(hit); const at = s.toLowerCase().indexOf(hit.toLowerCase());
    return {s:esc(s.slice(0, at)) + '<span class="u" style="min-width:' + Math.max(6, hit.length * 0.6) + 'em"></span>' + esc(s.slice(at + hit.length)), a:hit}; });
  return {ideas, bank:kShuffle(used, l.title)};
}

/* ---------- The documents ---------- */
const KDOCS = [
  // [id, label, what it is, group, needsUnit]
  ['syllabus', 'Syllabus', 'Course description, outcomes, schedule, grading, policies and contacts.', 'Plan the class'],
  ['pacing', 'Pacing calendar', 'Every class session in order, with dates once you set a start date.', 'Plan the class'],
  ['plans', 'Lesson plans', 'A timed plan for every lesson: warm-up, mini-lesson, guided and independent practice, check, exit ticket, support and extension.', 'Plan the class', true],
  ['handouts', 'Student handouts (guided notes)', 'Fill-in-the-blank notes for each lesson with a word bank, vocabulary and the worked example.', 'Teach', true],
  ['worksheets', 'Worksheets with answer key', 'Vocabulary match, quick-check questions, practice tasks with writing space and an apply-it task.', 'Teach', true],
  ['organizer', 'Unit organizer (K-W-L)', 'What I know, want to know and learned, plus the unit\'s lessons and big ideas.', 'Teach', true],
  ['wordwall', 'Word wall cards', 'Large vocabulary cards to cut out and post.', 'Teach', true],
  ['exits', 'Exit tickets', 'Two half-page tickets per sheet, one per lesson.', 'Check learning', true],
  ['quiz', 'Unit quiz with answer key', 'Every quick-check question in the unit plus a vocabulary match.', 'Check learning', true],
  ['final', 'Final practice exam with answer key', '50 questions across every topic, with explanations.', 'Check learning'],
  ['rubrics', 'Rubrics and scoring guides', 'Project, presentation and participation rubrics, plus written-response scoring guides where the course has them.', 'Check learning'],
  ['attendance', 'Attendance sheet', 'Student rows and one column per session date.', 'Run the class'],
  ['signin', 'Sign-in sheet', 'For open houses, workshops and visitors: name, contact, time in and out.', 'Run the class'],
  ['gradebook', 'Gradebook and progress tracker', 'Students by unit quizzes, projects, participation and final.', 'Run the class'],
  ['checklist', 'Student progress checklist', 'Every lesson with a check box and date, for learners to keep in a folder.', 'Run the class'],
  ['studylog', 'Study log', 'A weekly log of study time, what was studied and what comes next.', 'Run the class'],
  ['letter', 'Family letter with return slip', 'Welcome letter for families or employers, with a signed return slip.', 'Reach families and the community'],
  ['brochure', 'Tri-fold brochure', 'A two-sided, three-panel course pamphlet. Print landscape, double-sided, flip on short edge.', 'Reach families and the community'],
  ['flyer', 'Enrollment flyer', 'A one-page flyer with tear-off contact strips.', 'Reach families and the community'],
  ['certificate', 'Course Completion Record', 'A blank completion record to fill in for each learner who finishes.', 'Celebrate'],
  ['awards', 'Classroom awards', 'Six classroom awards: perfect attendance, most improved, star learner, streak champion, top project and helping hand.', 'Celebrate']
];

const KB = {};
KB.syllabus = c => { const k = kitSet(), ss = kitSessions(c), wk = Math.ceil(ss.length / (k.days || 2));
  return kHead(c, `${c.title}: course syllabus`) + `<table class="info"><tbody>
  <tr><th>Instructor</th><td>${esc(k.teacher) || '<span class="u" style="min-width:16em"></span>'}</td><th>Contact</th><td><span class="u" style="min-width:12em"></span></td></tr>
  <tr><th>Meets</th><td>${k.days} time${k.days == 1 ? '' : 's'} a week, ${k.minutes} minutes${k.place ? ' · ' + esc(k.place) : ''}</td><th>Length</th><td>${ss.length} sessions, about ${wk} weeks${k.start ? ', starting ' + esc(kDate(kitDates(1)[0])) : ''}</td></tr>
  <tr><th>Program</th><td colspan="3">${esc(CONTACT.org)} ${esc(CONTACT.unit)}, ${esc(CONTACT.city)} · ${esc(CONTACT.email)} · ${esc(CONTACT.phone)}</td></tr></tbody></table>
  <h2>About this course</h2>${paras(c.description)}
  ${(c.objectives || []).length ? `<h2>What you will be able to do</h2><ul>${c.objectives.map(o => `<li>${esc(o)}</li>`).join('')}</ul>` : ''}
  <h2>Course outline</h2>${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => `<h3>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h3>${u.summary ? `<p class="muted">${esc(u.summary)}</p>` : ''}<ol>${u.lessons.map(l => `<li>${esc(l.title)}</li>`).join('')}</ol>`).join('')}
  <h2>How the class works</h2><ul><li><b>Each session:</b> a warm-up, a short lesson, guided practice, independent practice and an exit ticket.</li><li><b>Between sessions:</b> finish the lesson in the free McLearn app (${esc(CONTACT.web)}) and do 10 minutes of spaced review.</li><li><b>Each unit</b> ends with a review day and a unit quiz.</li><li><b>The course</b> ends with a full practice exam and a project or written response.</li></ul>
  <h2>Grading</h2><table class="grid"><thead><tr><th>Part</th><th class="num">Weight</th></tr></thead><tbody>${[['Participation and exit tickets', 10], ['Worksheets and guided notes', 20], ['Unit quizzes', 25], ['Projects and written responses', 25], ['Final practice exam', 20]].map(([a, b]) => `<tr><td>${a}</td><td class="num">${b}%</td></tr>`).join('')}</tbody></table>
  <p class="small muted">Adjust the weights to your program's rules. Practice exam scores are class grades, not official test scores.</p>
  <h2>Materials</h2><ul><li>A folder or binder for handouts, worksheets and this syllabus</li><li>Pencil, highlighter and notebook paper</li><li>Optional: a phone, tablet, Chromebook or computer for the free McLearn app (works offline once opened)</li></ul>
  <h2>Class expectations</h2><ul><li>Come ready to learn and on time. Tell the instructor ahead of time about any absence.</li><li>Respect every voice. Disagree with ideas, never with people.</li><li>Do your own work. Ask for help early.</li><li>Accommodations: talk privately with the instructor about anything that would help you learn.</li></ul>
  <h2>Additional policies</h2>${kLines(4)}
  <div class="slip"><p><b>Syllabus acknowledgment.</b> I have read this syllabus and understand how the class works.</p><p>${kBlank('Learner signature', 14)} ${kBlank('Date', 8)}</p></div>` + kFoot(c); };

KB.pacing = c => { const ss = kitSessions(c), ds = kitDates(ss.length), k = kitSet();
  return kHead(c, `${c.title}: pacing calendar`) + `<p class="small">${ss.length} sessions of about ${k.minutes} minutes, ${k.days} a week.${k.start ? '' : ' Set a start date in the class kit to fill in the dates.'} Each lesson session uses the lesson plan, handout, worksheet and exit ticket for that lesson.</p>
  <table class="grid"><thead><tr><th class="num">#</th><th>Date</th><th>Session</th><th>Materials</th><th class="chk">Done</th></tr></thead><tbody>
  ${ss.map((s, n) => `<tr><td class="num">${n + 1}</td><td>${esc(kDate(ds[n])) || '<span class="u" style="min-width:6em"></span>'}</td><td>${s.kind === 'lesson' ? `Lesson ${s.i + 1}: ${esc(s.title)}` : `<b>${esc(s.title)}</b>`}</td><td class="small">${s.kind === 'lesson' ? 'Plan, handout, worksheet, exit ticket' : s.kind === 'review' ? 'Organizer, word wall, unit quiz' : s.kind === 'final' ? 'Final practice exam, completion records, awards' : 'Syllabus, family letter, K-W-L'}</td><td class="chk">☐</td></tr>`).join('')}</tbody></table>` + kFoot(c); };

KB.plans = (c, u) => { const k = kitSet(), M = +k.minutes || 60, ls = unitLessons(c, u);
  const t = {warm:kMin(M, .1), mini:kMin(M, .3), guided:kMin(M, .2), indep:kMin(M, .25), close:kMin(M, .15)};
  return ls.map(l => { const i = c.lessons.indexOf(l), prev = c.lessons[i - 1], pq = prev && (prev.quiz || [])[0], ideas = keyIdeas(l, 6), pr = l.practice || [];
    return `<section class="page">${kHead(c, `Lesson plan ${i + 1}: ${l.title}`)}
    <table class="info"><tbody><tr><th>Unit</th><td>${esc(l.unit || '')}</td><th>Time</th><td>${M} minutes</td></tr><tr><th>Objective</th><td colspan="3">${esc(l.objective || '')}</td></tr>
    <tr><th>Materials</th><td colspan="3">Student handout ${i + 1}, worksheet ${i + 1}, exit ticket ${i + 1}; optional device with the lesson open (${esc(CONTACT.web)}, lesson ${i + 1})</td></tr>
    ${(l.terms || []).length ? `<tr><th>Vocabulary</th><td colspan="3">${l.terms.map(x => esc(x.t)).join(' · ')}</td></tr>` : ''}</tbody></table>
    <h2>1. Warm-up <span class="mins">${t.warm} min</span></h2><p>${pq ? `<b>Retrieval from last lesson:</b> ${esc(pq.q)} <span class="muted">(Answer: ${LET[pq.answer]}. ${esc(pq.choices[pq.answer])})</span>` : `<b>Activate what learners know:</b> "What do you already know about ${esc(l.title.toLowerCase())}? Write two things, then share with a partner."`}</p>
    <h2>2. Mini-lesson <span class="mins">${t.mini} min</span></h2><p class="small muted">Teach these key ideas while learners fill in the guided notes (handout ${i + 1}).</p>${ideas.length ? `<ol>${ideas.map(s => `<li>${esc(s)}</li>`).join('')}</ol>` : paras(l.content)}
    ${l.example ? `<p><b>Model it:</b></p><div class="box">${paras(l.example)}</div>` : ''}
    <h2>3. Guided practice <span class="mins">${t.guided} min</span></h2>${pr[0] ? `<p>Work through this together. Think aloud, then let pairs finish it.</p><div class="box"><p><b>Task:</b> ${esc(pr[0].task)}</p><p class="small"><b>Look for:</b> ${esc(pr[0].answer)}</p></div>` : '<p>Pairs complete the vocabulary match on the worksheet and explain each choice to each other.</p>'}
    <h2>4. Independent practice <span class="mins">${t.indep} min</span></h2><p>Learners complete worksheet ${i + 1}${pr.length > 1 ? ` (practice tasks ${pr.length > 2 ? '2 and 3' : '2'})` : ''}${l.apply ? ' and begin the apply-it task' : ''}. Circulate, ask "How do you know?", and note who needs a reteach.</p>
    <h2>5. Check and close <span class="mins">${t.close} min</span></h2>${(l.quiz || []).length ? `<p>Ask the quick-check questions (whiteboards or show of fingers), then hand out exit ticket ${i + 1}.</p><ol class="small">${l.quiz.map(q => `<li>${esc(q.q)} <b>(${LET[q.answer]}. ${esc(q.choices[q.answer])})</b></li>`).join('')}</ol>` : `<p>Hand out exit ticket ${i + 1}.</p>`}
    <h2>Support and extension</h2><ul><li><b>Extra support:</b> give the word bank first, pair with a peer, read the example aloud, shorten the practice to the first task.</li><li><b>Language learners:</b> pre-teach the vocabulary with pictures or gestures; offer sentence frames such as "${esc((l.terms || [{t:'This idea'}])[0].t)} means ___ because ___."</li><li><b>Extension:</b> ${l.deeper ? esc(firstSentence(String(l.deeper).split(/\n\s*\n/)[0])) + ' Have fast finishers explain how this changes the lesson\'s main idea.' : 'Write a new example of the main idea from your own life or work.'}</li></ul>
    <h2>Homework</h2><p>Finish lesson ${i + 1} in the McLearn app${l.apply ? ' and complete the apply-it task' : ''}. Do 10 minutes of spaced review.</p>
    <h2>Teacher notes and reflection</h2>${kLines(3)}</section>`; }).join('') + kFoot(c); };

KB.handouts = (c, u) => unitLessons(c, u).map(l => { const i = c.lessons.indexOf(l), z = kCloze(l);
  return `<section class="page">${kHead(c, `Guided notes ${i + 1}: ${l.title}`, true)}<p><b>Goal:</b> ${esc(l.objective || '')}</p>
  <h2>Key ideas</h2>${z.bank.length ? `<p class="bank"><b>Word bank:</b> ${z.bank.map(esc).join(' · ')}</p>` : ''}<ol class="notes">${z.ideas.map(x => `<li>${x.s}</li>`).join('')}</ol>
  ${(l.terms || []).length ? `<h2>Vocabulary</h2><table class="grid"><thead><tr><th style="width:28%">Term</th><th>What it means</th><th style="width:28%">My example or picture</th></tr></thead><tbody>${l.terms.map(t => `<tr><td><b>${esc(t.t)}</b></td><td>${esc(t.d)}</td><td></td></tr>`).join('')}</tbody></table>` : ''}
  ${l.example ? `<h2>Worked example</h2><div class="box">${paras(l.example)}</div>` : ''}
  <h2>In my own words</h2><p class="small">Summarize the lesson in two or three sentences.</p>${kLines(4)}<h2>One question I still have</h2>${kLines(2)}
  ${z.ideas.some(x => x.a) ? `<p class="tkey">Teacher key: ${z.ideas.map((x, n) => x.a ? `${n + 1}. ${esc(x.a)}` : '').filter(Boolean).join(' · ')}</p>` : ''}</section>`; }).join('') + kFoot(c);

KB.worksheets = (c, u) => { const keys = [];
  const body = unitLessons(c, u).map(l => { const i = c.lessons.indexOf(l), m = kMatch(l.terms || [], l.title), qs = l.quiz || [], pr = l.practice || [];
    keys.push(`<h3>Worksheet ${i + 1}: ${esc(l.title)}</h3>${m.key.length ? `<p><b>A.</b> ${m.key.map((x, n) => `${n + 1}-${x}`).join(', ')}</p>` : ''}${qs.length ? `<p><b>B.</b></p>${kKeyMC(qs)}` : ''}${pr.length ? `<p><b>C. Suggested answers</b></p><ol>${pr.map(p => `<li>${esc(p.answer)}</li>`).join('')}</ol>` : ''}`);
    return `<section class="page">${kHead(c, `Worksheet ${i + 1}: ${l.title}`, true)}
    ${m.key.length ? `<h2>A. Vocabulary match</h2><p class="small">Write the letter of the meaning next to each term.</p>${m.html}` : ''}
    ${qs.length ? `<h2>B. Quick check</h2><p class="small">Circle the best answer.</p>${kMC(qs)}` : ''}
    ${pr.length ? `<h2>C. Practice</h2>${pr.map((p, n) => `<p><b>${n + 1}.</b> ${esc(p.task)}</p>${kLines(4)}`).join('')}` : ''}
    ${l.apply ? `<h2>D. Apply it</h2>${paras(l.apply)}${kLines(5)}` : ''}
    <p class="score">Score: ______ / ______</p></section>`; }).join('');
  return body + `<section class="page">${kHead(c, `Answer key: worksheets, ${unitTitle(c, u)}`)}${keys.join('')}</section>` + kFoot(c); };

KB.organizer = (c, u) => { const ls = unitLessons(c, u);
  return kHead(c, `Unit organizer: ${unitTitle(c, u)}`, true) + `${c.units && c.units[u] && c.units[u].summary ? `<p>${esc(c.units[u].summary)}</p>` : ''}
  <table class="grid kwl"><thead><tr><th>K: What I already know</th><th>W: What I want to know</th><th>L: What I learned</th></tr></thead><tbody><tr><td></td><td></td><td></td></tr></tbody></table>
  <h2>Lessons in this unit</h2><table class="grid"><thead><tr><th>Lesson</th><th>Big idea in my words</th><th class="chk">Done</th></tr></thead><tbody>${ls.map(l => `<tr><td><b>${c.lessons.indexOf(l) + 1}. ${esc(l.title)}</b></td><td style="height:3.2em"></td><td class="chk">☐</td></tr>`).join('')}</tbody></table>
  <h2>Connect the ideas</h2><p class="small">How do two of these lessons connect? Give an example.</p>${kLines(4)}` + kFoot(c); };

KB.wordwall = (c, u) => { const ts = kTermsOf(c, unitLessons(c, u));
  return `<h1 class="noprint-h">Word wall: ${esc(unitTitle(c, u))}</h1><p class="small">Cut along the lines. ${ts.length} terms.</p><div class="cards">${ts.map(t => `<div class="wcard"><b>${esc(t.t)}</b><span>${esc(t.d)}</span></div>`).join('')}</div>` + kFoot(c); };

KB.exits = (c, u) => unitLessons(c, u).map(l => { const i = c.lessons.indexOf(l), q = (l.quiz || [])[0];
  const one = `<div class="ticket">${kBlank('Name', 12)} ${kBlank('Date', 7)}<h3>Exit ticket ${i + 1}: ${esc(l.title)}</h3>
    ${q ? `<p><b>1.</b> ${esc(q.q)}</p><p class="small">${q.choices.map((ch, n) => `${LET[n]}. ${esc(ch)}`).join(' &nbsp; ')}</p>` : ''}
    <p><b>${q ? 2 : 1}.</b> In one sentence, what is the most important idea from today?</p>${kLines(2)}<p><b>${q ? 3 : 2}.</b> How sure do I feel? &nbsp; ☐ I could teach it &nbsp; ☐ Mostly &nbsp; ☐ I need help</p></div>`;
  return `<section class="page">${one}<div class="cut">✂ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -</div>${one}</section>`; }).join('') + kFoot(c);

KB.quiz = (c, u) => { const ls = unitLessons(c, u), qs = ls.flatMap(l => l.quiz || []), m = kMatch(kTermsOf(c, ls), 'u' + u);
  return kHead(c, `Unit quiz: ${unitTitle(c, u)}`, true) + `${m.key.length ? `<h2>Part 1. Vocabulary</h2><p class="small">Write the letter of the meaning next to each term.</p>${m.html}` : ''}
  ${qs.length ? `<h2>Part 2. Multiple choice</h2><p class="small">Circle the best answer.</p>${kMC(qs)}` : ''}<p class="score">Score: ______ / ${m.key.length + qs.length}</p>
  <section class="page">${kHead(c, `Answer key: unit quiz, ${unitTitle(c, u)}`)}${m.key.length ? `<p><b>Part 1.</b> ${m.key.map((x, n) => `${n + 1}-${x}`).join(', ')}</p>` : ''}${qs.length ? `<p><b>Part 2.</b></p>${kKeyMC(qs)}` : ''}</section>` + kFoot(c); };

KB.final = c => { const qs = printSet(c, 50).map(x => x.q);
  return kHead(c, `${c.title}: final practice exam`, true) + `<p class="small">${qs.length} questions. Circle the best answer. ${EXAMS[c.id] ? 'This is class practice built from McLearn questions. It is not an official test, and its score is not an official score.' : ''}</p>${kMC(qs)}<p class="score">Score: ______ / ${qs.length}</p>
  <section class="page">${kHead(c, 'Answer key: final practice exam')}${kKeyMC(qs)}</section>` + kFoot(c); };

const RUB = {
  project:[['Understanding of the ideas', 'Accurate and thorough; uses course vocabulary correctly and explains why.', 'Accurate with small gaps; uses most vocabulary correctly.', 'Partly accurate; some ideas confused or missing.', 'Mostly inaccurate or missing.'],
    ['Application', 'Applies the ideas to a real, specific situation with sound reasoning.', 'Applies the ideas with mostly sound reasoning.', 'Application is general or loosely connected.', 'Little or no application.'],
    ['Organization', 'Clear, logical order; easy to follow from start to finish.', 'Mostly clear order.', 'Order is hard to follow in places.', 'No clear order.'],
    ['Communication', 'Clear, correct language suited to the audience; sources cited where used.', 'Mostly clear and correct.', 'Errors sometimes get in the way.', 'Errors make it hard to understand.'],
    ['Effort and completeness', 'All parts complete; goes beyond what was asked.', 'All parts complete.', 'Some parts missing.', 'Most parts missing.']],
  presentation:[['Content', 'Accurate, well chosen and well explained.', 'Accurate and mostly explained.', 'Some errors or thin explanation.', 'Many errors or little content.'],
    ['Delivery', 'Confident voice, eye contact, steady pace.', 'Mostly clear and steady.', 'Hard to hear or rushed at times.', 'Hard to follow.'],
    ['Visuals or examples', 'Help the audience understand.', 'Mostly helpful.', 'Distracting or unclear at times.', 'Missing or unrelated.'],
    ['Time and questions', 'On time; answers questions well.', 'Close to time; answers most questions.', 'Too long or short; some questions unanswered.', 'Far off time; cannot answer questions.']],
  participation:[['Preparation', 'Always ready with materials and homework done.', 'Usually ready.', 'Sometimes ready.', 'Rarely ready.'],
    ['Engagement', 'Contributes often and builds on others\' ideas.', 'Contributes regularly.', 'Contributes when asked.', 'Rarely contributes.'],
    ['Respect and teamwork', 'Listens, encourages and includes others.', 'Works well with others.', 'Sometimes off task in groups.', 'Often off task or disruptive.']]
};
const rubTable = (name, rows) => `<h2>${esc(name)}</h2><table class="grid rub"><thead><tr><th>Criteria</th><th>4 Excellent</th><th>3 Proficient</th><th>2 Developing</th><th>1 Beginning</th><th class="num">Score</th></tr></thead><tbody>${rows.map(r => `<tr><td><b>${esc(r[0])}</b></td>${r.slice(1).map(x => `<td>${esc(x)}</td>`).join('')}<td></td></tr>`).join('')}<tr><td colspan="5" style="text-align:right"><b>Total</b></td><td class="num">/ ${rows.length * 4}</td></tr></tbody></table>`;
KB.rubrics = c => kHead(c, `${c.title}: rubrics and scoring guides`) + `<p>${kBlank('Learner', 14)} ${kBlank('Assignment', 14)}</p>${rubTable('Project or apply-it rubric', RUB.project)}<p><b>Comments:</b></p>${kLines(3)}
  <section class="page">${kHead(c, 'Presentation and participation rubrics')}<p>${kBlank('Learner', 14)}</p>${rubTable('Presentation rubric', RUB.presentation)}${rubTable('Participation rubric', RUB.participation)}</section>
  ${(c.written || []).length ? `<section class="page">${kHead(c, 'Written-response scoring guides')}${c.written.map(T => `<h2>${esc(T.title)} <span class="mins">${T.points} points</span></h2>${guideTable(T)}${T.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T.notes)}</p>` : ''}`).join('')}</section>` : ''}` + kFoot(c);

KB.attendance = c => { const k = kitSet(), ss = c ? kitSessions(c) : [...Array(12)], ds = kitDates(ss.length), per = 12, pages = [];
  for (let p = 0; p < ss.length; p += per) pages.push(ss.slice(p, p + per).map((s, j) => ({s, d:ds[p + j], n:p + j + 1})));
  return pages.map((cols, pi) => `<section class="page land">${kHead(c, `Attendance${pages.length > 1 ? ` (sheet ${pi + 1} of ${pages.length})` : ''}`)}<p class="small">P = present · A = absent · T = tardy · E = excused</p>
    <table class="grid att"><thead><tr><th class="num">#</th><th style="width:22%">Learner</th>${cols.map(x => `<th class="day">${x.d ? esc(kDate(x.d)) : 'Session ' + x.n}</th>`).join('')}</tr></thead>
    <tbody>${[...Array(+k.rows || 25)].map((_, r) => `<tr><td class="num">${r + 1}</td><td></td>${cols.map(() => '<td></td>').join('')}</tr>`).join('')}</tbody></table></section>`).join('') + kFoot(c); };

KB.signin = c => kHead(c, 'Sign-in sheet') + `<p>${kBlank('Event', 18)} ${kBlank('Date', 9)} ${kBlank('Location', 12)}</p>
  <table class="grid tall"><thead><tr><th class="num">#</th><th style="width:26%">Name</th><th style="width:26%">Email or phone (optional)</th><th>Time in</th><th>Time out</th><th style="width:18%">Signature</th></tr></thead><tbody>${[...Array(20)].map((_, r) => `<tr><td class="num">${r + 1}</td><td></td><td></td><td></td><td></td><td></td></tr>`).join('')}</tbody></table>
  <p class="tiny muted">Contact details are used only to follow up about this class. Leave them blank if you prefer.</p>` + kFoot(c);

KB.gradebook = c => { const k = kitSet(), n = c && c.units ? c.units.length : 4;
  return `<section class="page land">${kHead(c, 'Gradebook and progress tracker')}<table class="grid att"><thead><tr><th class="num">#</th><th style="width:20%">Learner</th>${[...Array(n)].map((_, u) => `<th class="day">Unit ${u + 1} quiz</th>`).join('')}<th class="day">Worksheets</th><th class="day">Project</th><th class="day">Particip.</th><th class="day">Final exam</th><th class="day">Overall</th></tr></thead>
  <tbody>${[...Array(+k.rows || 25)].map((_, r) => `<tr><td class="num">${r + 1}</td><td></td>${'<td></td>'.repeat(n + 5)}</tr>`).join('')}</tbody></table></section>` + kFoot(c); };

KB.checklist = c => kHead(c, `${c.title}: my progress checklist`, true) + `<p class="small">Check each lesson when you finish it and write the date. Take a unit quiz a few days after you finish each unit.</p>
  ${(c.units || [{title:'Lessons', lessons:c.lessons}]).map((u, ui) => `<h2>${c.units ? 'Unit ' + (ui + 1) + ': ' : ''}${esc(u.title)}</h2><table class="grid"><tbody>${u.lessons.map(l => `<tr><td class="chk">☐</td><td>${c.lessons.indexOf(l) + 1}. ${esc(l.title)}</td><td style="width:22%">Date: </td></tr>`).join('')}<tr><td class="chk">☐</td><td><b>Unit ${ui + 1} quiz</b></td><td>Score: </td></tr></tbody></table>`).join('')}
  <h2>Finish line</h2><table class="grid"><tbody><tr><td class="chk">☐</td><td>Final practice exam</td><td style="width:22%">Score: </td></tr><tr><td class="chk">☐</td><td>Project or written response</td><td>Date: </td></tr></tbody></table>` + kFoot(c);

KB.studylog = c => kHead(c, 'My weekly study log', true) + `<p>${kBlank('Goal for this week', 30)}</p><table class="grid tall"><thead><tr><th>Day</th><th>Minutes</th><th style="width:40%">What I studied</th><th>What was hard</th><th class="chk">Review</th></tr></thead><tbody>${['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'].map(d => `<tr><td>${d}</td><td></td><td></td><td></td><td class="chk">☐</td></tr>`).join('')}<tr><td><b>Total</b></td><td></td><td colspan="3"></td></tr></tbody></table>
  <h2>Looking back</h2><p>One thing I can do now that I couldn't do last week:</p>${kLines(2)}<p>My plan for next week:</p>${kLines(2)}<p class="small">${kBlank('Instructor or family initials', 6)}</p>` + kFoot(c);

KB.letter = c => { const k = kitSet(), ss = c ? kitSessions(c) : [], ds = kitDates(1);
  return kHead(c, 'Welcome letter') + `<p>${esc(new Date().toLocaleDateString(undefined, {year:'numeric', month:'long', day:'numeric'}))}</p><p>Dear families, supporters and employers,</p>
  <p>Welcome to <b>${esc(k.className || (c ? c.title : 'our class'))}</b> with ${esc(CONTACT.org)} ${esc(CONTACT.unit)}. ${c ? esc(firstSentence(String(c.description || ''))) : ''} ${ss.length ? `The class meets ${k.days} time${k.days == 1 ? '' : 's'} a week for ${ss.length} sessions${ds[0] ? `, starting ${esc(kDate(ds[0]))}` : ''}.` : ''}</p>
  ${c && (c.objectives || []).length ? `<p>By the end of the course, learners will be able to:</p><ul>${c.objectives.slice(0, 5).map(o => `<li>${esc(o)}</li>`).join('')}</ul>` : ''}
  <p><b>How you can help.</b> Ask your learner to teach you one idea from each class. Help set aside 15 to 20 minutes a day for study. Celebrate effort and steady progress, not only scores.</p>
  <p><b>Free online practice.</b> Every lesson, practice question and study tool is free in the McLearn app at ${esc(CONTACT.web)}. It works on phones, tablets, Chromebooks and computers, even offline once opened.</p>
  <p>${c && c.publisher ? `Please note: this is independent preparation, not an official ${esc(c.publisher)} program, and practice scores are not official scores. ` : ''}Course completion records are not licenses, certifications or academic credit.</p>
  <p>Please reach out with any questions. Thank you for your support.</p><p>Sincerely,</p><p style="margin-top:2.2em">${esc(k.teacher) || '<span class="u" style="min-width:16em"></span>'}<br>${esc(CONTACT.org)} · ${esc(CONTACT.email)} · ${esc(CONTACT.phone)}</p>
  <div class="cut">✂ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -</div>
  <div class="slip"><p><b>Return slip.</b> Please sign and return to the instructor.</p><p>${kBlank('Learner name', 16)}</p><p>☐ I have read the welcome letter and syllabus. &nbsp; ☐ I would like a call or meeting.</p><p>${kBlank('Family member or supporter', 14)} ${kBlank('Best way to reach me', 12)}</p><p>${kBlank('Signature', 18)} ${kBlank('Date', 8)}</p></div>` + kFoot(c); };

KB.brochure = c => { const k = kitSet(), ss = kitSessions(c), ds = kitDates(1), ls = c.lessons;
  const panel = h => `<div class="panel">${h}</div>`;
  return `<div class="tri">${panel(`<h3>Why learn with McLearn?</h3><ul><li>Full-length course: ${ls.length} lessons${c.units ? ` in ${c.units.length} units` : ''}</li><li>${nQuestions(c).toLocaleString()} practice questions with explanations</li><li>Free app with spaced review, flashcards and progress tracking</li><li>Works on phones, tablets, Chromebooks and computers, even offline</li><li>Printable notes, worksheets and study packs</li></ul><p class="small">${c.publisher ? `Independent preparation, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}No score or pass is guaranteed.</p>`)}
    ${panel(`<h3>Contact us</h3><p><b>${esc(CONTACT.org)}</b><br>${esc(CONTACT.unit)}<br>${esc(CONTACT.city)}</p><p>${esc(CONTACT.email)}<br>${esc(CONTACT.phone)}</p><p>${esc(CONTACT.web)}</p>${k.teacher ? `<p>Instructor: ${esc(k.teacher)}</p>` : ''}`)}
    ${panel(`<div class="cover"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1>${esc(c.title)}</h1>${c.tagline ? `<p><i>${esc(c.tagline)}</i></p>` : ''}<div class="mark">M</div><p><b>${ss.length} sessions${ds[0] ? ` · starts ${esc(kDate(ds[0]))}` : ''}</b>${k.place ? `<br>${esc(k.place)}` : ''}</p><p class="small">Learn something. Build something. Move forward.</p></div>`)}</div>
  <div class="tri">${panel(`<h3>About the course</h3>${paras(String(c.description || '').split(/\n\s*\n/)[0])}`)}
    ${panel(`<h3>What you will learn</h3><ul>${(c.units || []).slice(0, 8).map(u => `<li>${esc(u.title)}</li>`).join('') || (c.objectives || []).slice(0, 6).map(o => `<li>${esc(o)}</li>`).join('')}</ul>`)}
    ${panel(`<h3>How it works</h3><ol><li>Come to class ${k.days} time${k.days == 1 ? '' : 's'} a week.</li><li>Practice in the free app between classes.</li><li>Take a quiz at the end of each unit.</li><li>Finish with a full practice exam and a project.</li><li>Earn a course completion record and class awards.</li></ol><p><b>Free to start.</b> Ask how to enroll.</p>`)}</div>`; };

KB.flyer = c => { const k = kitSet(), ds = kitDates(1);
  return `<div class="flyer"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)} · ${esc(CONTACT.city)}</p><h1 class="big">${esc(c.title)}</h1>${c.tagline ? `<p class="lead"><i>${esc(c.tagline)}</i></p>` : ''}
  <p class="lead">${ds[0] ? `Starts ${esc(kDate(ds[0]))} · ` : ''}${k.days} class${k.days == 1 ? '' : 'es'} a week${k.place ? ' · ' + esc(k.place) : ''}</p>
  <ul class="lead">${(c.objectives || []).slice(0, 4).map(o => `<li>${esc(o)}</li>`).join('')}</ul>
  <p class="lead"><b>${nLessons(c)} lessons · ${nQuestions(c).toLocaleString()} practice questions · free study app</b></p>
  <p>Questions or to enroll: <b>${esc(CONTACT.email)}</b> · <b>${esc(CONTACT.phone)}</b></p>${c.publisher ? `<p class="tiny">Independent preparation, not affiliated with or endorsed by ${esc(c.publisher)}.</p>` : ''}</div>
  <div class="tabs">${[...Array(8)].map(() => `<div>${esc(c.title)}<br>${esc(CONTACT.phone)}<br>${esc(CONTACT.email)}</div>`).join('')}</div>`; };

const certBox = (title, line, c) => { const k = kitSet();
  return `<section class="page land"><div class="certp"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1>${esc(title)}</h1><p>This is presented to</p><p class="cline"></p><p>${line}</p>${c ? `<p class="ctitle">${esc(c.title)}</p>` : ''}
  <div class="sigs"><div><span class="u"></span><br>${esc(k.teacher) || 'Instructor'}</div><div><span class="u"></span><br>Date</div></div>
  <p class="tiny">${title === 'Course Completion Record' ? 'A course completion record from McLearn Media. It is not a professional certification, license or academic credit.' : 'A classroom recognition from McLearn Media.'}</p></div></section>`; };
KB.certificate = c => certBox('Course Completion Record', 'for completing every lesson of the McLearn Media course', c);
const AWARDS = [['Perfect Attendance', 'for showing up, every session, ready to learn'], ['Most Improved', 'for steady effort that turned into real growth'], ['Star Learner', 'for curiosity, hard work and excellent results'],
  ['Study Streak Champion', 'for studying day after day without giving up'], ['Top Project', 'for outstanding work that put learning into action'], ['Helping Hand', 'for lifting up classmates and making our class better']];
KB.awards = c => AWARDS.map(([t, l]) => certBox(t, l, c)).join('');

/* ---------- Page wrapper and printing ---------- */
const KIT_CSS = `*{box-sizing:border-box}body{font:12.5pt/1.5 system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;color:#1d1a17;max-width:780px;margin:0 auto;padding:24px 20px 50px;background:#fff}
h1{font:700 1.7em/1.2 Georgia,'Times New Roman',serif;margin:.3em 0 .5em;color:#5c2410}h2{font-size:1.12em;margin:1.2em 0 .35em;border-bottom:2px solid #8a3b1f;padding-bottom:3px}h3{font-size:1.02em;margin:1em 0 .3em}
.muted{color:#5f574f}.small{font-size:.88em}.tiny{font-size:.75em;color:#5f574f}.box{border:1px solid #d9d0c5;border-radius:8px;padding:8px 14px;margin:8px 0;background:#faf7f2}
table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #9e948a;padding:5px 7px;text-align:left;vertical-align:top}th{background:#f3ece3}.num{text-align:center;width:2.6em}.chk{text-align:center;width:3.2em}
.info th{width:15%}.grid.tall td{height:2.1em}.att td{height:1.75em}.att th.day{font-size:.72em;text-align:center}.kwl td{height:16em}.rub td{font-size:.82em}
.dochead{display:flex;justify-content:space-between;gap:12px;font-size:.85em;border-bottom:1px solid #d9d0c5;padding-bottom:6px}.dochead .right{text-align:right;line-height:2}
.u{display:inline-block;border-bottom:1px solid #1d1a17;min-width:10em;height:1.1em;vertical-align:bottom}.fill{white-space:nowrap;margin-right:12px}
.lines{background:repeating-linear-gradient(#fff 0,#fff 1.85em,#9e948a 1.85em,#9e948a calc(1.85em + 1px));margin:4px 0 10px}
ol.q>li{margin:0 0 10px;break-inside:avoid}ol.q ol{margin:3px 0}ol.notes>li{margin-bottom:10px;line-height:2}.bank{border:1px dashed #8a3b1f;padding:6px 10px;border-radius:6px}
.match td{border:0;border-bottom:1px solid #e3dbd0}.match .ans{width:3.5em}.score{text-align:right;font-weight:700;margin-top:14px}.mins{float:right;font-size:.85em;color:#5f574f;font-weight:400}
.tkey{font-size:.72em;color:#5f574f;border-top:1px dotted #9e948a;margin-top:18px;padding-top:4px;transform:rotate(180deg);text-align:right}
.ticket{border:2px solid #1d1a17;border-radius:10px;padding:10px 16px;min-height:44vh}.cut{text-align:center;color:#5f574f;margin:10px 0;letter-spacing:2px;font-size:.8em}
.slip{border:2px dashed #8a3b1f;border-radius:10px;padding:8px 16px;margin-top:14px}.docfoot{font-size:.72em;color:#5f574f;border-top:1px solid #d9d0c5;margin-top:24px;padding-top:6px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:0}.wcard{border:1px dashed #5f574f;padding:16px;min-height:150px;display:flex;flex-direction:column;justify-content:center;text-align:center;break-inside:avoid}.wcard b{font:700 1.6em Georgia,serif;color:#5c2410}.wcard span{font-size:.85em;margin-top:6px}
.tri{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0;min-height:7in;break-after:page}.panel{padding:16px 20px;border-right:1px dotted #c9bfb3;font-size:.92em}.panel:last-child{border-right:0}.panel h3{color:#5c2410;border-bottom:2px solid #8a3b1f;padding-bottom:3px}
.cover{text-align:center;padding-top:20px}.cover h1{font-size:1.9em}.mark{width:84px;height:84px;margin:20px auto;border-radius:22px;background:#8a3a1a;color:#fff;display:grid;place-items:center;font:700 44px Georgia,serif}
.flyer{border:4px solid #8a3a1a;border-radius:14px;padding:22px 28px;text-align:center}.flyer .big{font-size:2.6em}.lead{font-size:1.15em}.flyer ul{text-align:left;display:inline-block}
.tabs{display:grid;grid-template-columns:repeat(8,1fr);margin-top:10px}.tabs div{writing-mode:vertical-rl;transform:rotate(180deg);border:1px dashed #5f574f;padding:8px 4px;font-size:.72em;height:2.4in;text-align:left}
.certp{border:10px double #8a3a1a;padding:34px 40px;text-align:center;min-height:6.6in;display:flex;flex-direction:column;justify-content:center}.certp h1{font-size:2.5em}.cline{border-bottom:1.5px solid #1d1a17;width:70%;margin:18px auto 12px;height:1.6em}.ctitle{font:700 1.3em Georgia,serif}
.sigs{display:flex;justify-content:space-around;margin-top:36px}.sigs .u{min-width:14em}
.stick{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.stick div{border:3px solid #8a3a1a;border-radius:50%;aspect-ratio:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:10px;font-weight:700;color:#5c2410}.stick b{font-size:2em;color:#c98a1b}
.page{break-before:page}.page:first-child,.tri+.page{break-before:auto}.bar{background:#fbeee6;border:1px solid #e3c6b6;border-radius:8px;padding:8px 12px;margin-bottom:16px;font-size:.9em}
@media print{body{padding:0;max-width:none}.bar{display:none}a{color:inherit;text-decoration:none}h2{break-after:avoid}tr{break-inside:avoid}}`;
function kitHTML(title, body, land){
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(title)}</title><style>${KIT_CSS}${land ? '@page{size:landscape;margin:.4in}' : '@page{margin:.55in}'}</style></head><body>
<p class="bar">To print or save as a PDF, use your browser's Print command (Ctrl+P, or Share then Print on a phone or tablet).</p>${body}</body></html>`;
}
const LAND = ['brochure', 'attendance', 'gradebook', 'certificate', 'awards'];
function kitBuild(c, d, u){
  const def = KDOCS.find(x => x[0] === d); if (!def || !KB[d]) return null;
  const title = `${def[1]}${def[4] && c ? ' · ' + unitTitle(c, u) : ''}${c ? ' · ' + c.title : ''}`;
  return {title, name:`mclearn-${c ? c.slug + '-' : ''}${d}${def[4] && c && c.units ? '-unit' + (u + 1) : ''}.html`, html:kitHTML(title, KB[d](c, u), LAND.includes(d))};
}
function kitBinder(c){
  const parts = [], once = KDOCS.filter(x => !x[4]).map(x => x[0]), per = KDOCS.filter(x => x[4]).map(x => x[0]), nU = c.units ? c.units.length : 1;
  ['syllabus', 'pacing', 'letter', 'rubrics'].forEach(d => parts.push(KB[d](c)));
  for (let u = 0; u < nU; u++) per.forEach(d => parts.push(KB[d](c, u)));
  once.filter(d => !['syllabus', 'pacing', 'letter', 'rubrics', 'brochure', 'attendance', 'gradebook', 'certificate', 'awards'].includes(d)).forEach(d => parts.push(KB[d](c)));
  return kitHTML(`${c.title}: complete teacher binder`, `<h1>${esc(c.title)}</h1><p class="lead">Complete teacher binder · ${esc(CONTACT.org)} ${esc(CONTACT.unit)}</p><p>Contents: syllabus, pacing calendar, family letter, rubrics, then for each unit the lesson plans, guided notes, worksheets with keys, unit organizer, word wall, exit tickets and unit quiz, then the final exam, sign-in sheet, progress checklist and study log. Print the brochure, attendance sheet, gradebook, completion records and awards separately (they print landscape).</p>` + parts.map(p => `<section class="page">${p}</section>`).join(''));
}
function printHTML(html){
  const f = document.createElement('iframe'); f.setAttribute('aria-hidden', 'true'); f.tabIndex = -1; f.title = 'Print preview';
  f.style.cssText = 'position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0'; document.body.appendChild(f);
  f.onload = () => { try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { toast('Printing is not available here. Use Download, then print the file.'); } setTimeout(() => f.remove(), 60000); };
  f.srcdoc = html;
}

/* ---------- Screens ---------- */
const kitCourses = () => courses.filter(c => FULL[c.id]);
const kitForm = () => { const k = kitSet();
  return `<section class="sec band"><h2>Your class details</h2><p class="small muted">These appear on syllabi, letters, flyers, completion records and calendars. They stay on this device.</p>
  <form data-form="kit" class="form"><div><label for="kt">Instructor name</label><input id="kt" name="teacher" maxlength="60" value="${esc(k.teacher)}" placeholder="For example: Ms. Rivera"></div>
  <div><label for="kc">Class name (optional)</label><input id="kc" name="className" maxlength="80" value="${esc(k.className)}" placeholder="For example: Saturday Praxis Prep"></div>
  <div><label for="kp">Where it meets (optional)</label><input id="kp" name="place" maxlength="80" value="${esc(k.place)}" placeholder="For example: Room 12 or online"></div>
  <div><label for="ks">Start date</label><input id="ks" name="start" type="date" value="${esc(k.start)}"></div>
  <div><label for="kd">Sessions a week</label><select id="kd" name="days">${[1, 2, 3, 4, 5].map(n => opt(String(n), String(k.days), n + (n === 1 ? ' session' : ' sessions'))).join('')}</select></div>
  <div><label for="km">Minutes a session</label><select id="km" name="minutes">${[30, 45, 50, 60, 75, 90, 120].map(n => opt(String(n), String(k.minutes), n + ' minutes')).join('')}</select></div>
  <div><label for="kr">Rows on class sheets</label><select id="kr" name="rows">${[10, 15, 20, 25, 30, 35].map(n => opt(String(n), String(k.rows), n + ' learners')).join('')}</select></div>
  <div style="grid-column:1/-1"><button class="btn quiet">Save class details</button></div></form></section>`; };
V.classkit = () => `<h1 tabindex="-1">Class kit: printables for a whole class</h1><p class="muted reading">Everything a teacher, tutor or group leader needs to run a McLearn course as a class, ready to print or save as a PDF: syllabus, pacing calendar, lesson plans, handouts, worksheets with answer keys, quizzes, exit tickets, rubrics, attendance and sign-in sheets, a family letter, a brochure, a flyer, completion records and awards. Free, and made on your device.</p>
  ${kitForm()}
  ${['academic', 'original'].map(dv => { const cs = kitCourses().filter(c => c.division === dv); return cs.length ? `<section class="sec band"><h2>${esc(DIV[dv].short)}</h2><ul class="list">${cs.map(c => `<li><a href="#kit-${c.slug}"><b>${esc(c.title)}</b></a><br><span class="muted small">${nLessons(c)} lessons · ${KDOCS.length} kinds of printables</span></li>`).join('')}</ul></section>` : ''; }).join('')}
  <section class="sec band"><h2>For any class or event</h2><div class="row">${['signin', 'studylog', 'awards'].map(d => `<button class="btn sm quiet" data-act="kitPrint" data-d="${d}">Print ${esc(KDOCS.find(x => x[0] === d)[1].toLowerCase())}</button>`).join('')}</div>
  <p class="small" style="margin-top:10px">Learners can also print their own <a href="#record">study activity record</a>, and earn printable rewards on the <a href="#rewards">Rewards</a> page.</p></section>`;
CV.kit = c => { const nU = c.units ? c.units.length : 1, u = Math.min(KIT.unit, nU - 1), groups = [...new Set(KDOCS.map(x => x[3]))];
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#classkit">All class kits</a></p><h1 tabindex="-1">${esc(c.title)}: class kit</h1>
  <p class="muted reading">Print any piece, or save it as a PDF from the Print window. Download keeps a copy you can open, print or edit later, even offline.</p>
  <section class="sec band"><h2>Complete teacher binder</h2><p class="small">Everything for every unit in one file (${nLessons(c)} lesson plans, handouts, worksheets, quizzes and more). Large: allow a moment.</p><div class="row"><button class="btn" data-act="kitBinder" data-c="${c.id}">Download the teacher binder</button></div></section>
  ${kitForm()}
  ${nU > 1 ? `<section class="sec band"><label for="kun"><b>Unit for lesson materials</b></label> <select id="kun" data-act="kitUnit" style="width:auto;max-width:100%">${c.units.map((x, k) => opt(String(k), String(u), `Unit ${k + 1}: ${x.title}`)).join('')}</select><p class="tiny muted">Items marked "by unit" use this unit.</p></section>` : ''}
  ${groups.map(g => `<section class="sec band"><h2>${esc(g)}</h2><ul class="list">${KDOCS.filter(x => x[3] === g).map(([d, label, what, , byU]) => `<li><b>${esc(label)}</b>${byU && nU > 1 ? ' <span class="tag">by unit</span>' : ''}<br><span class="small muted">${esc(what)}</span>
    <div class="row" style="margin-top:6px"><button class="btn sm" data-act="kitPrint" data-c="${c.id}" data-d="${d}">Print</button><button class="btn sm quiet" data-act="kitDl" data-c="${c.id}" data-d="${d}">Download</button></div></li>`).join('')}</ul></section>`).join('')}
  <p class="tiny muted">Free to print and copy for teaching. ${c.publisher ? `Independent study material, not affiliated with or endorsed by ${esc(c.publisher)}. ` : ''}Completion records and awards are classroom recognitions, not professional certifications, licenses or academic credit.</p>`; };

/* Course page: add the class kit next to the other printables */
const _courseKit = V.course;
V.course = c => { const html = _courseKit(c); if (!FULL[c.id]) return html; const a = `<a class="btn sm quiet" href="#guide-${c.slug}">Printable study guide</a>`;
  return html.includes(a) ? html.replace(a, a + `<a class="btn sm quiet" href="#kit-${c.slug}">Class kit for teachers</a>`) : html; };

document.addEventListener('submit', e => { const f = e.target; if (f.dataset.form !== 'kit') return; e.preventDefault(); const d = Object.fromEntries(new FormData(f)), k = kitSet();
  k.teacher = String(d.teacher || '').trim().slice(0, 60); k.className = String(d.className || '').trim().slice(0, 80); k.place = String(d.place || '').trim().slice(0, 80);
  k.start = /^\d{4}-\d{2}-\d{2}$/.test(d.start || '') ? d.start : ''; k.days = Math.min(5, Math.max(1, +d.days || 2)); k.minutes = Math.min(180, Math.max(20, +d.minutes || 60)); k.rows = Math.min(40, Math.max(5, +d.rows || 25));
  save(); toast('Class details saved.'); redraw(); });
Object.assign(A, {
  kitUnit(t){ KIT.unit = +t.value || 0; },
  kitPrint(b){ const c = b.dataset.c ? byId(b.dataset.c) : null, x = kitBuild(c, b.dataset.d, KIT.unit); if (!x) return; printHTML(x.html); log('Printed class material: ' + x.title); },
  kitDl(b){ const c = b.dataset.c ? byId(b.dataset.c) : null, x = kitBuild(c, b.dataset.d, KIT.unit); if (!x) return; dl(x.name, x.html, 'text/html'); toast('Downloaded. Open the file to print it.'); },
  kitBinder(b){ const c = byId(b.dataset.c); dl(`mclearn-${c.slug}-teacher-binder.html`, kitBinder(c), 'text/html'); log('Downloaded the teacher binder: ' + c.title); toast('Teacher binder downloaded. Open the file to print it.'); }
});

/* ===================== Mississippi pathways and the printable study activity record =====================
   #mississippi: study plans for Mississippi learners and future teachers, with official links (MDE educator
   licensure, ETS Praxis Mississippi requirements, Mississippi Foundations of Reading, ACT, SAT) and an
   eligibility notice. McLearn Media is based in Brandon, Mississippi. No cut scores are stored here.
   #record: a printable record of the learner's own study activity, kept on the device. */
I.mississippi = '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>';
I.record = '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>';
NAV.push(['mississippi', 'Mississippi pathways'], ['record', 'My study record']);
const MS_LINKS = [
  ['Mississippi Department of Education: Office of Educator Licensure', 'https://www.mdek12.org/OEL', 'Licenses, endorsements, alternate routes, applications and current rules.'],
  ['ETS: Mississippi Praxis testing requirements', 'https://praxis.ets.org/state-requirements/mississippi-overview.html', 'Which Praxis tests Mississippi requires for each license area, and how scores reach MDE.'],
  ['ETS Praxis: test information and registration', 'https://www.ets.org/praxis.html', 'Register, find test dates and centers, and get official study companions.'],
  ['Mississippi Foundations of Reading (Pearson)', 'https://ms.nesinc.com/', 'Registration and information for the Foundations of Reading test used in Mississippi.'],
  ['ACT: official test information', 'https://www.act.org/', 'Registration, test dates and official ACT preparation.'],
  ['College Board: SAT Suite', 'https://satsuite.collegeboard.org/sat', 'Registration, the Bluebook app and free official SAT practice.']
];
const MS_PLANS = [
  ['Future elementary teacher', 'Basic skills, reading instruction and pedagogy for a first license.', ['praxis5752', 'for890', 'praxis5205', 'praxis_plt']],
  ['Special education', 'Inclusive practice, individualized supports and collaboration.', ['praxis5355']],
  ['Gifted education endorsement', 'Identifying and serving advanced learners.', ['praxis5358']],
  ['ESOL endorsement', 'Language acquisition, instruction and assessment for English learners.', ['praxis5362']],
  ['School leadership', 'Educational leadership for aspiring principals and administrators.', ['praxis5412', 'leadership']],
  ['College bound', 'ACT and Digital SAT preparation for Mississippi students.', ['act', 'sat']]
];
V.mississippi = () => { const rp = S.regionalPlan, msPlan = /mississippi/i.test(rp.jurisdictionName || '');
  return `<h1 tabindex="-1">Mississippi pathways</h1><p class="muted reading">McLearn Media is based in Brandon, Mississippi. These study plans help Mississippi learners and future teachers prepare, with direct links to the official sources for every requirement.</p>
  <div class="note"><b>Eligibility notice.</b> A study pathway is a planning aid. It does not decide eligibility for a Mississippi license, alternate route, examination, admission or employment. Requirements, test codes and passing scores change: confirm them with the Mississippi Department of Education and the testing organization before you register or apply. McLearn Media is not affiliated with MDE, ETS, Pearson, ACT or College Board.</div>
  <section class="sec band"><h2>Official information</h2><ul class="list">${MS_LINKS.map(([t, u, d]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener"><b>${esc(t)}</b></a><br><span class="small muted">${esc(d)}</span></li>`).join('')}</ul></section>
  <section class="sec band"><h2>Good to know</h2><ul><li>According to ETS, initial teacher licensure in Mississippi calls for a bachelor's degree, an approved teacher education program or alternate route program, and passing scores on the Praxis tests for your license area.</li>
    <li>ETS says that if you test in Mississippi and your Praxis profile has a Mississippi address, your scores go to MDE automatically. Otherwise, add MDE as a score recipient when you register.</li>
    <li>Elementary education candidates in Mississippi also take a Foundations of Reading test. Check the current test and passing score on the official pages above.</li>
    <li>Save the passing score MDE lists for your test in each Praxis course's exam page, so your practice results are measured against it.</li></ul></section>
  <section class="sec"><h2>Study plans</h2><div class="grid">${MS_PLANS.map(([t, d, ids]) => { const cs = ids.map(byId).filter(Boolean);
    return `<article class="card"><h3>${esc(t)}</h3><p>${esc(d)}</p><ul class="small">${cs.map(c => `<li><a href="#course-${c.slug}">${esc(c.title)}</a> <span class="muted">· ${cpct(c)}%</span></li>`).join('')}</ul><button class="btn sm quiet" data-act="msPlan" data-ids="${ids.join(',')}" data-t="${esc(t)}">Add to my Mississippi plan</button></article>`; }).join('')}</div></section>
  ${msPlan ? `<p class="ok">Your plan is set for Mississippi${rp.targetCredential ? ': ' + esc(rp.targetCredential) : ''}. <a href="#pathway">Open My pathway</a> to see your courses and the verification checklist.</p>` : ''}
  <section class="sec band"><h2>Contact McLearn Media</h2><p>${esc(CONTACT.org)} · ${esc(CONTACT.unit)}<br>${esc(CONTACT.city)}<br><a href="mailto:${esc(CONTACT.email)}">${esc(CONTACT.email)}</a> · <a href="tel:+1${CONTACT.phone.replace(/\D/g, '')}">${esc(CONTACT.phone)}</a></p></section>`; };
A.msPlan = b => { const rp = S.regionalPlan, ids = b.dataset.ids.split(',').filter(byId);
  Object.assign(rp, {regionType:'us_state', jurisdictionName:'Mississippi', targetCredential:rp.targetCredential || b.dataset.t}); rp.bundledCourses = [...new Set([...rp.bundledCourses, ...ids])];
  log('Added to my Mississippi plan: ' + b.dataset.t); save(); redraw(); toast('Added to your Mississippi plan.'); };

/* ---------- Printable study activity record ---------- */
V.record = () => { const started = courses.filter(c => prog(c.id).started), days = typeof activeDays === 'function' ? activeDays().size : 0;
  const ex = S.examHistory.filter(h => !h.half), byC = {}; S.completedLessons.forEach(k => { const [cid, i] = k.split(':'); (byC[cid] = byC[cid] || []).push(+i); });
  return `<div class="row noprint" style="justify-content:space-between;margin-bottom:12px"><span class="small muted">Everything here comes from this device.</span><button class="btn" data-act="print">Print or save PDF</button></div>
  <div class="band"><p class="small muted">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1 tabindex="-1">Study activity record</h1>
  <p><b>${esc(S.name || 'Learner')}</b> · learning since ${esc(fmtDate(S.since))} · printed ${esc(fmtDate(new Date()))}</p>
  <div class="stats"><div class="stat"><span>Lessons completed</span><b>${S.completedLessons.length}</b></div><div class="stat"><span>Practice questions</span><b>${S.questionAttempts.toLocaleString()}</b><small>${S.questionAttempts ? accuracy() + '% correct' : ''}</small></div>
  <div class="stat"><span>Study time</span><b>${fmtMin(totalMin())}</b><small>${fmtMin(S.estimatedMinutes)} logged by hand</small></div><div class="stat"><span>Study days</span><b>${days}</b><small>best streak ${typeof bestStreak === 'function' ? bestStreak() : streak()} days</small></div></div></div>
  <section class="sec band"><h2>Courses</h2>${started.length ? `<table class="stack"><thead><tr><th>Course</th><th class="num">Lessons</th><th class="num">Best practice set</th><th class="num">Best full exam</th><th>Started</th></tr></thead><tbody>${started.map(c => { const be = ex.filter(h => h.course === c.id).map(h => pct(h.score, h.total));
    return `<tr><td>${esc(c.title)}${isDone(c) ? ' ✓' : ''}</td><td class="num" data-l="Lessons">${prog(c.id).completed.length}/${nLessons(c)}</td><td class="num" data-l="Best practice set">${bestScore(c.id) === null ? '–' : bestScore(c.id) + '%'}</td><td class="num" data-l="Best full exam">${be.length ? Math.max(...be) + '%' : '–'}</td><td data-l="Started">${prog(c.id).startedAt ? esc(fmtDate(prog(c.id).startedAt)) : ''}</td></tr>`; }).join('')}</tbody></table>` : '<p class="muted">No courses started yet.</p>'}</section>
  ${Object.keys(byC).length ? `<section class="sec band"><h2>Lessons completed</h2>${Object.entries(byC).map(([cid, is]) => { const c = byId(cid); if (!c) return ''; return `<h3>${esc(c.title)}</h3><ul class="small">${is.sort((a, b) => a - b).map(i => `<li>${c.lessons[i] ? esc(c.lessons[i].title) : 'Lesson ' + (i + 1)}${S.lessonDates[cid + ':' + i] ? ` <span class="muted">· ${esc(fmtDate(S.lessonDates[cid + ':' + i]))}</span>` : ''}</li>`).join('')}</ul>`; }).join('')}</section>` : ''}
  ${ex.length ? `<section class="sec band"><h2>Full-length practice exams</h2><ul class="small">${ex.slice(0, 20).map(h => `<li>${esc((byId(h.course) || {title:'Course'}).title)}: ${h.score}/${h.total} (${pct(h.score, h.total)}%) · ${esc(fmtDate(h.date))}</li>`).join('')}</ul></section>` : ''}
  <section class="sec band"><h2>Recent activity</h2>${S.activity.length ? `<ul class="small">${S.activity.slice(0, 40).map(a => `<li>${esc(a.message)} <span class="muted">· ${esc(new Date(a.date).toLocaleString())}</span></li>`).join('')}</ul>` : '<p class="muted">No activity recorded yet.</p>'}</section>
  <p class="tiny muted">This record summarizes study activity saved on the learner's own device. It is not an official exam score, transcript, certification, license or academic credit, and practice results do not predict official scores.</p>`; };

/* ===================== Rewards: reasons to come back =====================
   Points and levels from the learner's own saved work; a daily gift (bonus points that grow with a gift streak,
   plus a study tip or a bonus challenge question); a welcome-back gift after 3 or more days away; streak shields
   (one earned per 7-day streak, up to 2 held) that save a streak after one missed day; bonus lessons, some of
   them surprises that unlock as lessons are finished; reward badges; printable rewards; and app colors to unlock.
   Everything is computed and kept on the device (S.bonusPts, S.gifts, S.giftToday, S.bonusRead, S.shieldDays,
   S.shieldsUsed, S.accent, S.lastSeen), so it works offline and costs nothing. */
I.rewards = '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M3 12h18M12 8v13M12 8c-2-4-6-4-6-1s4 1 6 1c2 0 6 2 6-1s-4-3-6 1"/>';
NAV.push(['rewards', 'Rewards and bonuses']);
['gifts', 'bonusRead', 'shieldDays'].forEach(k => { if (!Array.isArray(S[k])) S[k] = []; });
S.bonusPts = Number.isFinite(+S.bonusPts) ? +S.bonusPts : 0; S.shieldsUsed = Number.isFinite(+S.shieldsUsed) ? +S.shieldsUsed : 0;

/* ---------- Points and levels ---------- */
const LEVELS = [[0, 'Starter'], [100, 'Explorer'], [300, 'Achiever'], [700, 'Scholar'], [1500, 'Expert'], [3000, 'Master'], [6000, 'Legend']];
let RW_IN = false;
function points(){
  if (RW_IN) return 0; RW_IN = true;
  try {
    const wrong = Math.max(0, S.questionAttempts - S.correctAnswers), days = typeof activeDays === 'function' ? activeDays().size : 0;
    const badges = typeof earnedBadges === 'function' ? earnedBadges().filter(b => !/^level-/.test(b.id)).length : 0;
    return S.completedLessons.length * 10 + S.correctAnswers * 2 + wrong + S.practiceHistory.length * 5 + S.examHistory.filter(h => !h.half).length * 40
      + days * 10 + badges * 25 + S.bonusRead.length * 15 + S.bonusPts;
  } finally { RW_IN = false; }
}
const levelOf = p => { let k = 0; LEVELS.forEach((l, i) => { if (p >= l[0]) k = i; }); return k; };
const ptsBreakdown = () => [['Lessons finished', S.completedLessons.length, 10], ['Correct answers', S.correctAnswers, 2], ['Other answers', Math.max(0, S.questionAttempts - S.correctAnswers), 1], ['Practice sets', S.practiceHistory.length, 5],
  ['Full practice exams', S.examHistory.filter(h => !h.half).length, 40], ['Study days', typeof activeDays === 'function' ? activeDays().size : 0, 10], ['Badges', typeof earnedBadges === 'function' ? earnedBadges().filter(b => !/^level-/.test(b.id)).length : 0, 25], ['Bonus lessons read', S.bonusRead.length, 15]];

/* ---------- Streak shields ---------- */
const shieldsEarned = () => Math.floor((typeof bestStreak === 'function' ? bestStreak() : 0) / 7);
const shieldsHeld = () => Math.max(0, Math.min(2, shieldsEarned() - S.shieldsUsed));
(function useShield(){
  const days = new Set([...S.activity.map(a => localDay(a.date)), ...(S.reviewDays || []), ...S.shieldDays]);
  const d1 = new Date(); d1.setDate(d1.getDate() - 1); const d2 = new Date(); d2.setDate(d2.getDate() - 2);
  if (days.has(localDay()) || days.has(localDay(d1)) || !days.has(localDay(d2)) || !shieldsHeld()) return;
  S.shieldDays.push(localDay(d1)); S.shieldsUsed++; S.shieldSaved = (S.shieldSaved || 0) + 1; save();
  setTimeout(() => toast('A streak shield saved your streak while you were away. Study today to keep it going.'), 900);
})();

/* ---------- Welcome back and daily gift ---------- */
const RW_AWAY = S.lastSeen ? Math.round((+new Date(localDay() + 'T12:00') - +new Date(S.lastSeen + 'T12:00')) / 864e5) : 0;
if (RW_AWAY >= 3) S.welcomeBack = true;
S.lastSeen = localDay(); save();
const giftStreak = () => { const g = new Set(S.gifts); let n = 0; const d = new Date(); if (!g.has(localDay(d))) d.setDate(d.getDate() - 1); while (g.has(localDay(d))) { n++; d.setDate(d.getDate() - 1); } return n; };
const giftReady = () => !S.gifts.includes(localDay());
const TIPS = [
  'Close the book and write down everything you remember. Then check. Pulling ideas out of memory makes them stick far better than rereading.',
  'Study a topic again tomorrow and again in a few days. Short sessions spread out beat one long session.',
  'Mix problem types in one practice set. It feels harder, and that is why it works: you learn to choose the right method.',
  'Before you read, turn the heading into a question. Then read to answer it.',
  'Explain today\'s lesson out loud to an imaginary student. The spots where you stumble are what to study next.',
  'Put your phone in another room while you study. Even a silent phone nearby pulls at your attention.',
  'Make an if-then plan: "If it is 7 p.m., then I open one lesson." Plans tied to a time and place get done.',
  'Sleep is when the brain files away what you learned. A good night before a test beats a late cram.',
  'After every missed question, write one sentence on why the right answer is right. Patterns in your mistakes show what to fix.',
  'On a multiple-choice question, cross out the answers you know are wrong first. Your odds go up with each one.',
  'Start with the easiest five minutes. Getting started is the hardest part, and momentum carries you.',
  'Draw it. A quick sketch, chart or timeline gives your memory a second path to the idea.',
  'Set a 25-minute timer, study until it rings, then take a 5-minute break. Repeat. Small sprints keep focus fresh.',
  'Write the three ideas from today you most want to remember on a sticky note, and read it tomorrow morning.'
];
function newGift(){
  const started = courses.filter(c => c.full && prog(c.id).started && c.questions.some(q => !q.p)), r = Math.random();
  if (started.length && r < 0.5) { const c = started[Math.floor(Math.random() * started.length)], pool = c.questions.map((q, i) => i).filter(i => !c.questions[i].p);
    return {kind:'q', c:c.id, qi:pool[Math.floor(Math.random() * pool.length)], picked:null}; }
  return {kind:'tip', t:Math.floor(Math.random() * TIPS.length)};
}
function giftCard(){
  const g = S.giftToday && S.giftToday.day === localDay() ? S.giftToday : null, gs = giftStreak();
  if (giftReady()) return `<section class="sec band gift"><h2>🎁 Your daily gift is ready</h2><p>Open it for ${10 + Math.min(20, gs * 2)} bonus points${gs ? ` (your gift streak is ${gs} day${gs === 1 ? '' : 's'}: the bonus grows by 2 each day in a row, up to +20)` : ''}${S.welcomeBack ? ', plus a 25-point welcome-back bonus' : ''}. Inside: a study tip or a bonus challenge question.</p><button class="btn" data-act="giftOpen">Open today's gift</button></section>`;
  if (!g) return '';
  if (g.kind === 'tip') return `<section class="sec band gift"><h2>Today's gift: a study tip</h2><p>${esc(TIPS[g.t] || TIPS[0])}</p><p class="tiny muted">Come back tomorrow for another gift. Gift streak: ${gs} day${gs === 1 ? '' : 's'}.</p></section>`;
  const c = byId(g.c), q = c && c.questions[g.qi];
  if (!q) return '';
  return `<section class="sec band gift"><h2>Today's gift: a bonus challenge</h2><p class="small muted">From ${esc(c.title)}. Get it right for 5 more points.</p><p><b>${esc(q.q)}</b></p>
    <div class="opts">${q.choices.map((ch, k) => `<button class="opt ${g.picked !== null ? (k === q.answer ? 'right' : k === g.picked ? 'wrong' : '') : ''}" data-act="giftAnswer" data-k="${k}" ${g.picked !== null ? 'disabled' : ''}><span class="k">${'ABCDEFGH'[k]}</span><span>${esc(ch)}</span></button>`).join('')}</div>
    ${g.picked !== null ? `<p class="${g.picked === q.answer ? 'ok' : ''}">${g.picked === q.answer ? 'Correct! +5 points.' : 'Not this time.'} ${esc(q.explanation || '')}</p>` : ''}<p class="tiny muted">Come back tomorrow for another gift.</p></section>`;
}

/* ---------- Bonus lessons ---------- */
const BONUS = [
  {id:'retrieval', title:'The test that teaches: retrieval practice', unlock:'Welcome gift', test:() => true,
    text:`Most people study by rereading and highlighting. It feels productive because the page looks familiar. But familiar is not the same as remembered.\n\nRetrieval practice means pulling information out of your memory on purpose: answering questions, writing what you remember with the book closed, or explaining an idea without notes. Each time you retrieve something, you strengthen the path back to it. In a well-known experiment, students who read a passage once and then practiced recalling it remembered much more a week later than students who reread it several times, even though the rereaders felt more confident.\n\nA major review of ten common study techniques rated practice testing as one of only two with high usefulness across many ages, subjects and tests.\n\nHow to use it:\n- After each lesson, close it and write the three most important ideas from memory.\n- Use the quick checks, flashcards and practice sets before you feel ready. Struggling to remember is part of how it works.\n- Check your answers right away, and fix what you missed.`,
    task:'Close this lesson. On paper, write everything you remember from your last McLearn lesson. Then open it and circle what you missed.',
    src:[['Roediger and Karpicke (2006), Test-enhanced learning, Psychological Science', 'https://doi.org/10.1111/j.1467-9280.2006.01693.x'], ['Dunlosky and others (2013), Improving students\' learning with effective learning techniques', 'https://doi.org/10.1177/1529100612453266']]},
  {id:'spacing', title:'Study less, remember more: spacing', unlock:'Reach the Explorer level (100 points)', test:p => p >= 100,
    text:`Cramming can get you through tomorrow's quiz, but most of it fades within days. Spacing means studying the same material in several shorter sessions spread over time instead of one long session.\n\nA large review of hundreds of experiments found that spreading practice out improves long-term memory, and that the best gap grows with how long you need to remember: for a test a week away, review after a day or two; for a test months away, gaps of a week or more work well.\n\nSpacing works partly because a little forgetting between sessions makes the next retrieval harder, and harder retrieval builds stronger memory.\n\nHow to use it:\n- Plan to touch each topic at least three times: the day you learn it, a few days later and a week or two after that.\n- Use the app's spaced review. It schedules the gaps for you.\n- Keep sessions short. Twenty focused minutes on several days beats two hours once.`,
    task:'Open your calendar and block three short review sessions for your current unit: tomorrow, in three days and in ten days.',
    src:[['Cepeda and others (2006), Distributed practice in verbal recall tasks, Psychological Bulletin', 'https://doi.org/10.1037/0033-2909.132.3.354'], ['Dunlosky and others (2013), effective learning techniques', 'https://doi.org/10.1177/1529100612453266']]},
  {id:'cornell', title:'Notes that study for you: the Cornell method', unlock:'Surprise: finish 5 lessons', surprise:5, test:() => S.completedLessons.length >= 5,
    text:`The Cornell note-taking system, developed at Cornell University, turns a page of notes into a self-quiz.\n\nDivide the page into three parts: a narrow cue column on the left, a wide notes column on the right and a summary strip across the bottom.\n\n1. During the lesson, write notes in the right column. Use short phrases, not full sentences.\n2. Soon after, write questions or key words in the left column that the notes answer.\n3. At the bottom, summarize the page in two or three sentences.\n4. To study, cover the right column and answer the questions in the left column out loud. That is retrieval practice built into your notes.\n\nThe McLearn guided notes handouts follow the same idea: fill in the key ideas, then write a summary in your own words.`,
    task:'Make a Cornell page for your next lesson. Afterward, cover the notes column and answer your own cue questions.',
    src:[['Cornell University Learning Strategies Center, The Cornell note-taking system', 'https://lsc.cornell.edu/how-to-study/taking-notes/cornell-note-taking-system/']]},
  {id:'nerves', title:'Calm test nerves', unlock:'Study 3 days in a row', test:() => typeof bestStreak === 'function' && bestStreak() >= 3,
    text:`Some nervousness before a test is normal, and a little can even sharpen focus. Trouble starts when worry crowds out the working memory you need for the questions.\n\nTwo simple, research-tested moves help:\n\n1. Write it out. In one study, students who spent 10 minutes before an exam writing freely about their worries scored higher than students who sat quietly. Putting the worry on paper seems to free up mental space.\n2. Rename the feeling. A racing heart is your body getting ready to perform. In another study, students told that this arousal can help them performed better on a practice math test.\n\nAlso: take a slow breath in through your nose and a longer breath out before you start; read every question fully; skip a hard one and come back; and remember that one test does not define you.\n\nIf worry is affecting your daily life, talk with a counselor or doctor. Support helps.`,
    task:'Before your next practice exam, write for five minutes about anything worrying you, then tear up the page and begin.',
    src:[['Ramirez and Beilock (2011), Writing about testing worries boosts exam performance, Science', 'https://doi.org/10.1126/science.1199427'], ['Jamieson and others (2010), Turning the knots in your stomach into bows, Journal of Experimental Social Psychology', 'https://doi.org/10.1016/j.jesp.2009.08.016']]},
  {id:'interleave', title:'Mix it up: interleaving', unlock:'Surprise: finish 10 lessons', surprise:10, test:() => S.completedLessons.length >= 10,
    text:`Most textbooks practice one kind of problem at a time: ten of type A, then ten of type B. That is called blocked practice. Interleaving mixes types together: A, C, B, A, B, C.\n\nBlocked practice feels smooth, because you already know which method to use. But a real test is mixed, so the hard part is choosing the method. Interleaving trains exactly that.\n\nIn a math study, students who practiced mixed problem types scored far higher on a test a week later than students who practiced in blocks, even though they made more mistakes during practice.\n\nHow to use it:\n- Once you have learned two or more topics, practice them mixed. Use the interleaved set or a full practice exam.\n- Before you solve, say which kind of problem it is and why.\n- Expect it to feel harder. That effort is the learning.`,
    task:'Take a mixed practice set. For each question, write the topic before you answer.',
    src:[['Rohrer and Taylor (2007), The shuffling of mathematics problems improves learning, Instructional Science', 'https://doi.org/10.1007/s11251-007-9015-8']]},
  {id:'ifthen', title:'If-then plans that get done', unlock:'Study 7 days in a row', test:() => typeof bestStreak === 'function' && bestStreak() >= 7,
    text:`"I will study more" rarely happens. "If it is 7 p.m. on a weekday, then I open one McLearn lesson at the kitchen table" usually does.\n\nThis kind of plan is called an implementation intention. It links a specific situation (the if) to a specific action (the then). A review of nearly 100 studies found that people who made if-then plans reached their goals more often than people who only set the goal.\n\nIf-then plans also handle obstacles: "If I feel too tired to study, then I do just one quick check." Small and specific beats big and vague.\n\nHow to use it:\n- Pick a time and place you already pass through every day.\n- Make the action small enough to start in under a minute.\n- Write the plan down and put it where you will see it.`,
    task:'Write two if-then plans: one for when you will study, and one for your most common excuse.',
    src:[['Gollwitzer (1999), Implementation intentions, American Psychologist', 'https://doi.org/10.1037/0003-066X.54.7.493'], ['Gollwitzer and Sheeran (2006), Implementation intentions and goal achievement: a meta-analysis', 'https://doi.org/10.1016/S0065-2601(06)38002-1']]},
  {id:'elaborate', title:'Ask why and how', unlock:'Surprise: finish 20 lessons', surprise:20, test:() => S.completedLessons.length >= 20,
    text:`Facts stick better when they connect to things you already know. Elaboration means asking "Why is this true?" and "How does this connect to something I know?" as you study.\n\nFor example, instead of memorizing that spaced study works, ask why. (Because a little forgetting makes the next recall harder, and harder recall builds memory.) Now the fact has a reason attached, and reasons are easier to remember than bare facts.\n\nA review of study techniques rated this kind of why-questioning as moderately useful, especially when you already know something about the topic.\n\nHow to use it:\n- For each key term, write one example from your own life or work.\n- Compare two ideas: how are they alike, and how are they different?\n- When you get a question right, ask yourself why each wrong choice is wrong.`,
    task:'Pick three key terms from your current unit. For each, write why it matters and one real example.',
    src:[['Dunlosky and others (2013), effective learning techniques', 'https://doi.org/10.1177/1529100612453266']]},
  {id:'guess', title:'Smart moves on multiple-choice tests', unlock:'Reach the Achiever level (300 points)', test:p => p >= 300,
    text:`Knowing the content comes first. These habits help you show what you know.\n\n1. Read the question before the choices, and predict the answer. Then look for the choice that matches.\n2. Watch the key words: not, except, best, first, most likely.\n3. Cross out choices you know are wrong. Each one you remove raises your odds.\n4. Two choices that say opposite things often mean one of them is right.\n5. Do not change an answer just from nerves. Change it when you find a clear reason.\n6. Keep moving. Mark a hard question, answer it with your best guess, and come back if time allows.\n7. Never leave a question blank unless your test's rules say wrong answers cost points. Check the official rules for your test; many common tests, such as the ACT, the SAT and Praxis tests, score only correct answers.`,
    task:'On your next practice set, cross out at least one wrong choice on every question before you answer.',
    src:[['ACT, Test-taking tips', 'https://www.act.org/content/act/en/products-and-services/the-act/test-preparation.html'], ['College Board, SAT Suite', 'https://satsuite.collegeboard.org/sat'], ['ETS, Praxis', 'https://www.ets.org/praxis.html']]},
  {id:'sleep', title:'Sleep: the study session you don\'t see', unlock:'Surprise: finish 30 lessons', surprise:30, test:() => S.completedLessons.length >= 30,
    text:`Sleep is not time off from learning. While you sleep, the brain replays and organizes what you practiced during the day, which helps move it into long-term memory.\n\nAdults need 7 or more hours a night, and teens need more. Pulling an all-nighter before a test trades memory and focus for a few extra hours of tired reading, which is a bad deal.\n\nHow to use it:\n- Study the hardest material earlier in the day or evening, then sleep on it.\n- Keep a steady bedtime the week before a big test, not just the night before.\n- Put screens away 30 minutes before bed.\n- A short nap of 20 minutes or so can help you recharge without grogginess.`,
    task:'For the next three nights, write your bedtime and wake time. Is your sleep giving your learning a chance?',
    src:[['CDC, About sleep', 'https://www.cdc.gov/sleep/about/index.html'], ['NIH NINDS, Brain basics: understanding sleep', 'https://www.ninds.nih.gov/health-information/public-education/brain-basics/brain-basics-understanding-sleep']]},
  {id:'teach', title:'Teach it to learn it', unlock:'Reach the Scholar level (700 points)', test:p => p >= 700,
    text:`Teachers often say they learned their subject best when they had to teach it. Research agrees: explaining material to someone else, or even preparing to, helps the explainer understand and remember it.\n\nIn one set of studies, students who studied a lesson and then explained it on video to an imagined audience understood it better than students who only restudied it.\n\nTeaching forces you to organize ideas, find gaps and put things in your own words.\n\nHow to use it:\n- After each unit, teach it in five minutes to a friend, a family member or your phone's camera.\n- Use the app's "Explain it back" box after each lesson.\n- Join or start a study group and take turns teaching a lesson.\n- When you get stuck while explaining, mark that spot. That is exactly what to study next.`,
    task:'Record a two-minute explanation of your last lesson as if teaching a new student. Watch it, and note one gap.',
    src:[['Fiorella and Mayer (2013), The relative benefits of learning by teaching, Contemporary Educational Psychology', 'https://doi.org/10.1016/j.cedpsych.2013.06.001']]}
];
const bonusOpen = b => { try { return b.test(points()); } catch (e) { return false; } };
/* Surprise: tell the learner the moment a surprise bonus lesson opens. */
AFTER.push(() => {
  const open = BONUS.filter(bonusOpen).map(b => b.id);
  if (!Array.isArray(S.bonusSeen)) { S.bonusSeen = open; save(); return; }
  const fresh = open.filter(id => !S.bonusSeen.includes(id)); if (!fresh.length) return;
  S.bonusSeen = [...S.bonusSeen, ...fresh]; save();
  const b = BONUS.find(x => x.id === fresh[0]); log('Unlocked a bonus lesson: ' + b.title);
  setTimeout(() => toast(`${b.surprise ? 'Surprise! ' : ''}You unlocked a bonus lesson: ${b.title}. Find it in Rewards.`), 400);
});
PV.bonus = id => { const b = BONUS.find(x => x.id === id);
  if (!b) return `<div class="band"><h1 tabindex="-1">Bonus lesson not found</h1><a class="btn quiet" href="#rewards">Back to rewards</a></div>`;
  if (!bonusOpen(b)) return `<p class="small"><a href="#rewards">Rewards and bonuses</a></p><div class="band"><h1 tabindex="-1">${b.surprise ? 'A surprise is waiting' : esc(b.title)}</h1><p>This bonus lesson is still locked. To unlock it: ${esc(b.unlock.replace(/^Surprise: /, ''))}.</p><a class="btn" href="#rewards">See all rewards</a></div>`;
  const read = S.bonusRead.includes(b.id);
  return `<p class="small"><a href="#rewards">Rewards and bonuses</a></p><span class="tag">Bonus lesson</span><h1 tabindex="-1">${esc(b.title)}</h1><div class="reading">${paras(b.text)}</div>
  <section class="band"><h2>Try it</h2><p>${esc(b.task)}</p></section>
  <section class="band"><h2>Sources</h2><ul class="small">${b.src.map(s => `<li>${esc(s[0])}: <a href="${esc(s[1])}" target="_blank" rel="noopener">${esc(s[1])}</a></li>`).join('')}</ul></section>
  <div class="row">${read ? '<span class="ok">✓ Read. +15 points earned.</span>' : `<button class="btn" data-act="bonusDone" data-id="${b.id}">I read it: collect 15 points</button>`}<a class="btn quiet" href="#rewards">Back to rewards</a></div>`; };

/* ---------- Printable rewards ---------- */
const PRINTS = [
  ['planner', 'Weekly study planner', 'Welcome gift', () => true],
  ['bookmarks', 'Study-tip bookmarks', 'Reach the Explorer level', p => p >= 100],
  ['stickers', 'My badge sticker sheet', 'Earn your first badge', () => typeof earnedBadges === 'function' && earnedBadges().length > 0],
  ['streakaward', 'Study streak award', 'Study 7 days in a row', () => typeof bestStreak === 'function' && bestStreak() >= 7],
  ['levelaward', 'Level-up award', 'Reach the Achiever level', p => p >= 300],
  ['halloffame', 'Hall of fame award', 'Reach the Master level', p => p >= 3000]
];
function rewardDoc(id){
  const nm = esc(S.name || 'Learner'), p = points(), lv = LEVELS[levelOf(p)][1], date = esc(new Date().toLocaleDateString(undefined, {year:'numeric', month:'long', day:'numeric'}));
  const award = (t, line) => `<div class="certp"><p class="small">${esc(CONTACT.org)} · ${esc(CONTACT.unit)}</p><h1>${t}</h1><p>This is proudly presented to</p><p class="ctitle" style="font-size:2em">${nm}</p><p>${line}</p><p class="small">${date}</p><p class="tiny">A personal reward from the McLearn app. Not a certification, license or academic credit.</p></div>`;
  if (id === 'planner') return [`My weekly study planner`, `<h1>My weekly study planner</h1><p><span class="fill">Week of: <span class="u"></span></span> <span class="fill">My goal: <span class="u" style="min-width:20em"></span></span></p><table class="grid tall"><thead><tr><th>Day</th><th>When and where (if-then plan)</th><th>What I will study</th><th class="chk">Done</th></tr></thead><tbody>${['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'].map(d => `<tr><td>${d}</td><td style="height:3em"></td><td></td><td class="chk">☐</td></tr>`).join('')}</tbody></table><h2>Review schedule</h2><p class="small">Review each new topic tomorrow, in 3 days and in 10 days.</p><table class="grid tall"><thead><tr><th>Topic</th><th>+1 day</th><th>+3 days</th><th>+10 days</th></tr></thead><tbody>${'<tr><td></td><td>☐</td><td>☐</td><td>☐</td></tr>'.repeat(6)}</tbody></table><h2>My reward when I finish this week</h2><div class="lines" style="height:4em"></div>`, false];
  if (id === 'bookmarks') return ['Study-tip bookmarks', `<div class="cards" style="grid-template-columns:repeat(4,1fr)">${TIPS.slice(0, 8).map((t, k) => `<div class="wcard" style="min-height:4.6in;justify-content:space-between"><b style="font-size:1.1em">McLearn</b><span>${esc(t)}</span><span class="tiny">Tip ${k + 1} · ${esc(CONTACT.web)}</span></div>`).join('')}</div>`, true];
  if (id === 'stickers') { const bs = earnedBadges(); return ['My badge sticker sheet', `<h1>${nm}'s badges</h1><p class="small">Cut out each badge, or print on sticker paper.</p><div class="stick">${bs.map(b => `<div><b>★</b><span>${esc(b.name)}</span></div>`).join('')}</div>`, false]; }
  if (id === 'streakaward') return ['Study streak award', award('Study Streak Award', `for studying ${bestStreak()} days in a row. Small steps, every day.`), true];
  if (id === 'levelaward') return ['Level-up award', award(`${lv} Level`, `for earning ${p.toLocaleString()} learning points with McLearn Media`), true];
  if (id === 'halloffame') return ['Hall of fame award', award('McLearn Hall of Fame', `for reaching the ${lv} level with ${p.toLocaleString()} learning points, ${S.completedLessons.length} lessons and ${S.questionAttempts.toLocaleString()} practice questions`), true];
  return null;
}

/* ---------- App colors ---------- */
const ACCENTS = [['', 'Classic clay', 0], ['ocean', 'Ocean blue', 100], ['forest', 'Forest green', 300], ['plum', 'Plum', 700]];
const applyAccent = () => { const a = ACCENTS.find(x => x[0] === S.accent && points() >= x[2]); if (a && a[0]) document.documentElement.dataset.accent = a[0]; else delete document.documentElement.dataset.accent; };
applyAccent();

/* ---------- Reward badges ---------- */
if (typeof BADGES !== 'undefined') BADGES.push(
  ['gift-7', 'Gift collector', 'Open 7 daily gifts.', () => S.gifts.length >= 7],
  ['bonus-3', 'Bonus scholar', 'Read 3 bonus lessons.', () => S.bonusRead.length >= 3],
  ['shield', 'Saved by the shield', 'Have a streak shield save your streak.', () => (S.shieldSaved || 0) >= 1],
  ['level-3', 'Scholar level', 'Earn 700 learning points.', () => points() >= 700]
);

/* ---------- The Rewards screen ---------- */
V.rewards = () => {
  const p = points(), lv = levelOf(p), next = LEVELS[lv + 1], held = shieldsHeld(), into = next ? pct(p - LEVELS[lv][0], next[0] - LEVELS[lv][0]) : 100;
  return `<h1 tabindex="-1">Rewards and bonuses</h1><p class="muted reading">Every lesson, question and study day earns points. Points raise your level and unlock bonus lessons, printable rewards and new app colors. Come back each day for a gift.</p>
  <div class="stats"><div class="stat"><span>Learning points</span><b>${p.toLocaleString()}</b><small>${next ? `${(next[0] - p).toLocaleString()} to ${next[1]}` : 'Top level reached'}</small></div>
  <div class="stat"><span>Level</span><b>${LEVELS[lv][1]}</b><small>Level ${lv + 1} of ${LEVELS.length}</small></div>
  <div class="stat"><span>Streak shields</span><b>${held}/2</b><small>One earned for each 7-day streak</small></div>
  <div class="stat"><span>Gift streak</span><b>${giftStreak()} day${giftStreak() === 1 ? '' : 's'}</b><small>${S.gifts.length} gift${S.gifts.length === 1 ? '' : 's'} opened</small></div></div>
  ${next ? `<div style="margin-top:12px">${meter(into)}<p class="tiny muted">${into}% of the way to ${next[1]}</p></div>` : ''}
  ${giftCard()}
  <section class="sec band"><h2>Bonus lessons</h2><p class="small muted">Short, research-backed lessons on how to learn. Some unlock as surprises while you study.</p><ul class="list">${BONUS.map(b => { const o = bonusOpen(b), r = S.bonusRead.includes(b.id);
    return `<li>${o ? `<a href="#bonus/${b.id}"><b>${esc(b.title)}</b></a> ${r ? '<span class="tag">Read</span>' : '<span class="tag warn">New</span>'}` : `<b>${b.surprise ? '🎁 Surprise bonus lesson' : '🔒 ' + esc(b.title)}</b>`}<br><span class="small muted">${o ? (r ? '+15 points earned' : 'Read it for +15 points') : 'Unlock: ' + esc(b.unlock.replace(/^Surprise: /, ''))}</span></li>`; }).join('')}</ul></section>
  <section class="sec band"><h2>Printable rewards</h2><ul class="list">${PRINTS.map(([id, label, how, test]) => { const o = test(p);
    return `<li><b>${o ? '' : '🔒 '}${esc(label)}</b><br><span class="small muted">${o ? 'Unlocked' : 'Unlock: ' + esc(how)}</span>${o ? `<div class="row" style="margin-top:6px"><button class="btn sm" data-act="rwPrint" data-id="${id}">Print</button><button class="btn sm quiet" data-act="rwDl" data-id="${id}">Download</button></div>` : ''}</li>`; }).join('')}</ul></section>
  <section class="sec band"><h2>App colors</h2><p class="small muted">Unlock new colors for the whole app as you level up.</p><div class="row">${ACCENTS.map(([id, label, need]) => { const o = p >= need;
    return `<button class="chip" data-act="rwAccent" data-id="${id}" aria-pressed="${(S.accent || '') === id}" ${o ? '' : 'disabled'}>${o ? '' : '🔒 '}${esc(label)}${o ? '' : ` (${need} pts)`}</button>`; }).join('')}</div></section>
  <section class="sec band"><h2>How points work</h2><table class="stack"><thead><tr><th>For each</th><th class="num">You have</th><th class="num">Points</th></tr></thead><tbody>${ptsBreakdown().map(([a, n, w]) => `<tr><td>${a}</td><td class="num" data-l="You have">${n.toLocaleString()}</td><td class="num" data-l="Points">${(n * w).toLocaleString()} <span class="tiny muted">(${w} each)</span></td></tr>`).join('')}<tr><td>Daily gifts and challenges</td><td class="num">${S.gifts.length}</td><td class="num">${S.bonusPts.toLocaleString()}</td></tr></tbody></table>
    <p class="tiny muted">Points, levels and rewards are for motivation inside the app. They are kept on this device and are not grades, scores or credentials.</p></section>
  <p class="small"><a href="#achievements">See your streaks and badges</a> · <a href="#record">Print your study activity record</a></p>`;
};
/* Home: a small nudge when today's gift is waiting */
const _homeRw = V.home;
V.home = () => { const h = _homeRw(); if (!giftReady() || !S.activity.length) return h;
  return `<a class="giftbar noprint" href="#rewards">🎁 ${S.welcomeBack ? 'Welcome back! A bonus gift is' : 'Your daily gift is'} waiting. Open it in Rewards.</a>` + h; };

Object.assign(A, {
  giftOpen(){ if (!giftReady()) return; const gs = giftStreak(), bonus = 10 + Math.min(20, gs * 2) + (S.welcomeBack ? 25 : 0);
    S.gifts.push(localDay()); S.gifts = S.gifts.slice(-400); S.bonusPts += bonus; S.giftToday = {day:localDay(), ...newGift()}; S.welcomeBack = false;
    log(`Opened the daily gift: +${bonus} points`); save(); redraw(); toast(`+${bonus} bonus points!`); },
  giftAnswer(b){ const g = S.giftToday; if (!g || g.picked !== null || g.day !== localDay()) return; const c = byId(g.c), q = c && c.questions[g.qi]; if (!q) return;
    g.picked = +b.dataset.k; S.questionAttempts++; if (g.picked === q.answer) { S.correctAnswers++; S.bonusPts += 5; } S.qLast[c.id + ':' + g.qi] = g.picked === q.answer ? 1 : 0; save(); redraw(); },
  bonusDone(b){ const id = b.dataset.id; if (!S.bonusRead.includes(id)) { S.bonusRead.push(id); log('Read a bonus lesson: ' + BONUS.find(x => x.id === id).title); save(); toast('+15 points!'); } redraw(); },
  rwPrint(b){ const d = rewardDoc(b.dataset.id); if (d) printHTML(kitHTML(d[0], d[1], d[2])); },
  rwDl(b){ const d = rewardDoc(b.dataset.id); if (d) { dl(`mclearn-${b.dataset.id}.html`, kitHTML(d[0], d[1], d[2]), 'text/html'); toast('Downloaded. Open the file to print it.'); } },
  rwAccent(b){ S.accent = b.dataset.id; save(); applyAccent(); redraw(); toast('App color changed.'); }
});

/* ===================== Shareable completion records and the public portfolio =====================
   Signed-in learners who finish every lesson of a course can claim a completion record of completion with its own
   web address (#cert/<id>) that anyone can open to check it, and share on LinkedIn as a post (not as a credential). Learners can also publish
   a portfolio page (#p/<username>) with only the items they choose. Both are optional and can be removed. */
const CERT = {mine:null, view:{}, err:''};
const certUrl = id => `https://mclearn-media.pages.dev/learn/#cert/${id}`;
const pfUrl = h => `https://mclearn-media.pages.dev/learn/#p/${h}`;
async function loadCerts(){ try { CERT.mine = (await api('certs')).certs; } catch (e) { CERT.mine = []; CERT.err = e.message; } }
const linkedInShare = url => 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(url);

function certSection(){
  const fin = courses.filter(isDone);
  if (!signedIn()) return `<section class="sec band"><h2>Shareable completion records</h2><p>${fin.length ? `You have finished ${fin.length} course${fin.length === 1 ? '' : 's'}. ` : ''}Sign in to a free account to turn each finished course into a completion record with its own web link that anyone can check, and add it to your LinkedIn profile.</p><a class="btn quiet" href="#account">Sign in or create a free account</a>
    ${fin.length ? `<p class="small" style="margin-top:10px">Or print your personal completion record: ${fin.map(c => `<a href="#certificate-${c.slug}">${esc(c.title)}</a>`).join(' · ')}</p>` : ''}</section>`;
  if (CERT.mine === null) { loadCerts().then(() => /^#(achievements|portfolio)$/.test(location.hash) && redraw()); return '<section class="sec band"><h2>Shareable completion records</h2><p class="muted">Loading…</p></section>'; }
  const has = new Set(CERT.mine.map(c => c.course)), claim = fin.filter(c => !has.has(c.id));
  return `<section class="sec band"><h2>Shareable completion records</h2>
    ${CERT.mine.length ? `<ul class="list">${CERT.mine.map(c => `<li><a href="#cert/${c.id}"><b>${esc(c.title)}</b></a> <span class="muted small">· issued ${esc(fmtDate(c.issued + 'T12:00'))}</span><br><div class="row" style="margin-top:6px"><a class="btn sm quiet" href="${esc(linkedInShare(certUrl(c.id)))}" target="_blank" rel="noopener">Share on LinkedIn</a><button class="btn sm quiet" data-act="certCopy" data-id="${c.id}">Copy link</button></div></li>`).join('')}</ul>` : ''}
    ${claim.length ? `<h3>Ready to claim</h3><ul class="list">${claim.map(c => `<li><b>${esc(c.title)}</b><br><button class="btn sm" data-act="certClaim" data-c="${c.id}" style="margin-top:6px">Get my completion record</button></li>`).join('')}</ul>` : ''}
    ${!CERT.mine.length && !claim.length ? '<p class="muted">Finish every lesson in a course to claim a completion record for it.</p>' : ''}
    <p class="tiny muted">McLearn completion records record that you completed every lesson of a McLearn Media course, as recorded in your account. They are not professional certifications, licenses or academic credit.</p></section>`;
}
PV.cert = id => {
  const v = CERT.view[id];
  if (!v) { api('certs/' + id).then(j => { CERT.view[id] = j.cert; }).catch(e => { CERT.view[id] = {error:e.message}; }).then(() => location.hash === '#cert/' + id && redraw()); return '<h1 tabindex="-1">Checking completion record…</h1>'; }
  if (v.error) return `<div class="band"><h1 tabindex="-1">Completion record not found</h1><p>${esc(v.error)}</p><p class="small">Check that the link was copied in full.</p><a class="btn quiet" href="#home">Go to McLearn Media Learning Headquarters</a></div>`;
  const c = byId(v.course), mine = CERT.mine && CERT.mine.some(x => x.id === v.id);
  return `<div class="row noprint" style="justify-content:space-between;margin-bottom:12px"><span class="ok small">✓ Verified: this completion record is on file at McLearn Media.</span><div class="row">${mine ? `<a class="btn sm quiet" href="${esc(linkedInShare(certUrl(v.id)))}" target="_blank" rel="noopener">Share on LinkedIn</a>` : ''}<button class="btn sm quiet" data-act="certCopy" data-id="${v.id}">Copy link</button><button class="btn sm quiet" data-act="print">Print or save PDF</button></div></div>
  <div class="cert"><p class="small">McLearn Media Learning Headquarters</p><h1 tabindex="-1">Course Completion Record</h1><p>This records that</p><p class="cname">${esc(v.name)}</p>
  <p>completed all ${v.lessons} lessons of the McLearn Media course</p><p class="ctitle">${esc(v.title)}</p>
  <p class="small">Issued ${esc(fmtDate(v.issued + 'T12:00'))}${v.hours ? ` · about ${v.hours} hours of lessons` : ''}</p>
  <p class="small">Issued by McLearn Media (independent, not accredited) · Record number <b>${esc(v.id)}</b> · check it at ${esc(certUrl(v.id))}</p>
  <p class="small cert-status"><b>Not accredited. Not a license, certification or academic credit.</b></p>
  <p class="tiny muted">Anyone with this link can view this record. Completion is recorded by the learner in their McLearn account. This is a record of course completion, not a professional certification, license, endorsement or academic credit.${c && c.division === 'academic' ? ` The course is independent study material, not affiliated with or endorsed by ${esc(c.publisher || 'the test publisher')}.` : ''}</p></div>
  <p class="noprint small" style="margin-top:14px"><a href="#explore">Explore free McLearn courses</a></p>`;
};
Object.assign(A, {
  async certClaim(b){ b.disabled = true; try { CL.dirty = true; await syncNow(false); const j = await api('certs', {method:'POST', body:{course:b.dataset.c, name:S.name || CL.user.name}}); CERT.mine = null; log(`Earned a completion record: ${j.cert.title}`); toast('Completion record issued.'); location.hash = 'cert/' + j.cert.id; } catch (e) { toast(e.message); b.disabled = false; } },
  certCopy(b){ copy(certUrl(b.dataset.id), 'Certificate link copied.'); }
});
/* Completion record page: offer the shareable version */
const _certRec = CV.certificate;
CV.certificate = c => { const html = _certRec(c); if (!isDone(c)) return html;
  return html.replace('<div class="cert">', `<p class="note noprint" style="margin-bottom:12px">${signedIn() ? `Want a completion record with a link anyone can check, for LinkedIn or a resume? <button class="link ilink" data-act="certClaim" data-c="${c.id}">Get my shareable completion record</button>` : 'Want a completion record with a link anyone can check, for LinkedIn or a resume? <a href="#account">Sign in to a free account</a>, then return here.'}</p><div class="cert">`); };

/* ---------- Public portfolio ---------- */
const PF = {view:{}};
function portfolioPayload(){
  const pick = new Set(S.pfProjects || []);
  return {headline:String(S.pfHeadline || '').slice(0, 120), bio:String(S.pfBio || '').slice(0, 800),
    courses:courses.filter(isDone).map(c => ({id:c.id, title:c.title, division:c.division})),
    progress:courses.filter(c => prog(c.id).started && !isDone(c)).map(c => ({title:c.title, pct:cpct(c)})),
    projects:S.projects.filter(p => pick.has(p.id)).map(p => ({title:p.title, text:String(p.text).slice(0, 3000), course:(byId(p.course) || {title:''}).title, date:p.date})),
    stats:{lessons:S.completedLessons.length, questions:S.questionAttempts, hours:Math.round(totalMin() / 6) / 10, streak:bestStreak(), badges:earnedBadges().map(b => b.name)}};
}
function publishSection(){
  if (!signedIn()) return `<section class="sec band noprint"><h2>Share your portfolio online</h2><p>Sign in to a free account to publish a portfolio page with a link you can put on a resume or LinkedIn. You choose exactly what it shows.</p><a class="btn quiet" href="#account">Sign in or create a free account</a></section>`;
  const on = !!S.pfOn, pick = new Set(S.pfProjects || []);
  if (isU13()) return `<section class="sec band noprint"><h2>Share your portfolio</h2><p>Public portfolio pages are turned off for learners under 13. You can still print your portfolio or save it as a PDF to share with family or a teacher.</p></section>`;
  return `<section class="sec band noprint"><h2>Share your portfolio online</h2><p>Publish a page that shows your finished courses, completion records, badges and the projects you pick. Your notes, scores by question and anything you don't tick stay private.</p>
    <form data-form="pf" class="form"><div style="grid-column:1/-1"><label for="pfh">Headline</label><input id="pfh" name="headline" maxlength="120" value="${esc(S.pfHeadline || '')}" placeholder="For example: Future special education teacher | Filmmaker"></div>
    <div style="grid-column:1/-1"><label for="pfb">About me (optional)</label><textarea id="pfb" name="bio" maxlength="800">${esc(S.pfBio || '')}</textarea></div>
    ${S.projects.length ? `<fieldset style="grid-column:1/-1"><legend class="small">Projects to show</legend>${S.projects.map(p => `<label class="check"><input type="checkbox" name="p" value="${esc(p.id)}" ${pick.has(p.id) ? 'checked' : ''}><span>${esc(p.title)}</span></label>`).join('')}</fieldset>` : ''}
    <div style="grid-column:1/-1" class="row"><button class="btn">${on ? 'Update my public page' : 'Publish my portfolio'}</button>${on ? '<button type="button" class="btn ghost" data-act="pfOff">Make it private</button>' : ''}</div></form>
    ${on ? `<p class="ok small" style="margin-top:12px">Live at <a href="#p/${esc(CL.user.handle)}">${esc(pfUrl(CL.user.handle))}</a> <button class="link ilink" data-act="pfCopy">Copy link</button> · <a href="${esc(linkedInShare(pfUrl(CL.user.handle)))}" target="_blank" rel="noopener">Share on LinkedIn</a></p>` : ''}</section>`;
}
const _pf = V.portfolio;
V.portfolio = () => _pf() + (typeof certSection === 'function' ? certSection() : '') + publishSection();
document.addEventListener('submit', async e => { const f = e.target; if (f.dataset.form !== 'pf') return; e.preventDefault(); const fd = new FormData(f);
  S.pfHeadline = String(fd.get('headline') || ''); S.pfBio = String(fd.get('bio') || ''); S.pfProjects = fd.getAll('p'); S.pfOn = true; save();
  try { await api('portfolio', {method:'PUT', body:{on:true, portfolio:portfolioPayload()}}); toast('Your portfolio page is live.'); log('Published my portfolio'); } catch (x) { S.pfOn = false; save(); toast(x.message); } redraw(); });
Object.assign(A, {
  async pfOff(){ try { await api('portfolio', {method:'PUT', body:{on:false, portfolio:{}}}); S.pfOn = false; save(); toast('Your portfolio is private again.'); } catch (e) { toast(e.message); } redraw(); },
  pfCopy(){ copy(pfUrl(CL.user.handle), 'Portfolio link copied.'); }
});
PV.p = h => {
  const v = PF.view[h];
  if (!v) { api('portfolio/' + encodeURIComponent(h)).then(j => { PF.view[h] = j; }).catch(e => { PF.view[h] = {error:e.message}; }).then(() => location.hash === '#p/' + h && redraw()); return '<h1 tabindex="-1">Opening portfolio…</h1>'; }
  if (v.error) return `<div class="band"><h1 tabindex="-1">Portfolio not available</h1><p>${esc(v.error)}</p><a class="btn quiet" href="#home">Go to McLearn Media Learning Headquarters</a></div>`;
  const p = v.portfolio || {}, s = p.stats || {};
  return `<div class="band"><p class="small muted">McLearn Media learning portfolio</p><h1 tabindex="-1">${esc(v.name)}</h1>${p.headline ? `<p><b>${esc(p.headline)}</b></p>` : ''}${p.bio ? paras(p.bio) : ''}
    <div class="stats" style="margin-top:14px"><div class="stat"><span>Courses completed</span><b>${(p.courses || []).length}</b></div><div class="stat"><span>Lessons</span><b>${s.lessons || 0}</b></div><div class="stat"><span>Practice questions</span><b>${s.questions || 0}</b></div><div class="stat"><span>Study time</span><b>${s.hours || 0} h</b></div></div></div>
  ${v.certs && v.certs.length ? `<section class="sec band"><h2>Completion records</h2><ul class="list">${v.certs.map(c => `<li><a href="#cert/${c.id}"><b>${esc(c.title)}</b></a> <span class="muted small">· ${esc(fmtDate(c.issued + 'T12:00'))} · verified</span></li>`).join('')}</ul></section>` : ''}
  ${(p.courses || []).length ? `<section class="sec band"><h2>Completed courses</h2><ul class="list">${p.courses.map(c => `<li>${esc(c.title)}</li>`).join('')}</ul></section>` : ''}
  ${(p.projects || []).length ? `<section class="sec band"><h2>Projects</h2>${p.projects.map(x => `<article style="margin-bottom:16px"><h3>${esc(x.title)}</h3><p class="small muted">${esc(x.course || 'Independent project')}${x.date ? ' · ' + esc(fmtDate(x.date)) : ''}</p>${paras(x.text)}</article>`).join('')}</section>` : ''}
  ${(s.badges || []).length ? `<section class="sec band"><h2>Badges</h2><div class="chips">${s.badges.map(b => `<span class="chip">${esc(b)}</span>`).join('')}</div>${s.streak ? `<p class="small">Best study streak: ${s.streak} days</p>` : ''}</section>` : ''}
  <p class="tiny muted">A personal learning portfolio published by the learner. Course records are not transcripts, certifications, licenses or academic credit. <a href="#explore">Explore free McLearn courses</a></p>`;
};

/* ===================== Instructor Studio =====================
   Write, edit, review and publish McLearn courses in the browser, without touching code.
   - Drafts live on this device (localStorage key STUDIO_KEY, apart from learner progress and backups).
   - Start a course from scratch, copy any course in the catalog, or import a course file.
   - "Preview as a learner" opens the draft with the real course screens.
   - The review checklist follows COURSE-STANDARD.md; problems that would break the course block publishing.
   - Publishing (signed-in instructors only) stores the course on the McLearn server (functions/api, table "studio").
     Every visitor's app then lists it, or uses it in place of the built-in course it updates. No rebuild needed.
   - "Download course file" gives the same JSON as learn/courses/<id>.json for a permanent home in the repository. */
I.instructor = '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/><path d="M4 4h7M4 8h4"/>';
NAV.push(['instructor', 'Instructor Studio']);
const STUDIO_KEY = 'mclearn_studio_v1', STUDIO_PUB_KEY = 'mclearn_studio_pub_v1', STUDIO_CACHE = 'mclearn-studio-courses';
const IS = {drafts:{}, page:0, q:'', open:null, me:null, people:null, busy:false, bulk:'', importMsg:''};
try { IS.drafts = (JSON.parse(localStorage.getItem(STUDIO_KEY) || '{}') || {}).drafts || {}; } catch (e) {}
let stTimer = null, stQTimer = null;
function stSave(now){
  clearTimeout(stTimer);
  const w = () => { try { localStorage.setItem(STUDIO_KEY, JSON.stringify({drafts:IS.drafts})); } catch (e) { toast('This device is out of space for course drafts. Download a draft file, then delete drafts you no longer need.'); } };
  if (now) w(); else stTimer = setTimeout(w, 500);
}
const stDraft = id => IS.drafts[id] || null;
const stWords = t => String(t || '').trim() ? String(t).trim().split(/\s+/).length : 0;

/* ---------- Text formats authors type ---------- */
const FMT = {
  lines:{out:v => (v || []).join('\n'), in:t => t.split('\n').map(x => x.trim()).filter(Boolean)},
  csv:{out:v => (v || []).join(', '), in:t => t.split(',').map(x => x.trim()).filter(Boolean)},
  refs:{out:v => (v || []).map(r => r[1] ? r[0] + ' | ' + r[1] : r[0]).join('\n'), in:t => t.split('\n').map(x => x.trim()).filter(Boolean).map(x => { const k = x.lastIndexOf('|'); return k < 0 ? (/^https?:\/\//.test(x) ? [x, x] : [x, '']) : [x.slice(0, k).trim(), x.slice(k + 1).trim()]; })},
  terms:{out:v => (v || []).map(x => x.t + ': ' + x.d).join('\n'), in:t => t.split('\n').map(x => x.trim()).filter(Boolean).map(x => { const k = x.indexOf(':'); return k < 0 ? {t:x, d:''} : {t:x.slice(0, k).trim(), d:x.slice(k + 1).trim()}; })},
  practice:{out:v => (v || []).map(x => 'Task: ' + x.task + '\nAnswer: ' + (x.answer || '')).join('\n\n'),
    in:t => t.split(/\n\s*\n/).map(b => b.trim()).filter(Boolean).map(b => { const m = b.match(/^Task:\s*([\s\S]*?)(?:\nAnswer:\s*([\s\S]*))?$/i); return m ? {task:m[1].trim(), answer:(m[2] || '').trim()} : {task:b, answer:''}; })},
  quiz:{out:v => qText(v || []), in:t => parseQs(t).qs},
  num:{out:v => v == null ? '' : String(v), in:t => Math.max(0, Math.round(+t) || 0)},
  text:{out:v => v == null ? '' : String(v), in:t => t}
};
/* Question block format:
   Q: question text
   A) choice
   *B) correct choice (a star marks the right answer)
   Why: explanation
   Category: optional category */
function qText(qs){
  return qs.map(q => `Q: ${q.q}\n${q.choices.map((c, k) => (k === q.answer ? '*' : '') + 'ABCDEF'[k] + ') ' + c).join('\n')}\nWhy: ${q.explanation || ''}${q.category ? '\nCategory: ' + q.category : ''}`).join('\n\n');
}
function parseQs(t){
  const qs = [], bad = [];
  String(t || '').split(/\n\s*\n(?=\s*(?:\d+[.)]\s*)?Q:)/i).map(b => b.trim()).filter(Boolean).forEach((b, n) => {
    const q = {q:'', choices:[], answer:-1, explanation:'', category:''}; let cur = null;
    b.split('\n').forEach(line => { const x = line.trim(); let m;
      if ((m = x.match(/^(?:\d+[.)]\s*)?Q:\s*(.*)$/i))) { q.q = m[1]; cur = 'q'; }
      else if ((m = x.match(/^(\*)?\s*([A-F])[).:]\s*(.*)$/))) { if (m[1]) q.answer = q.choices.length; q.choices.push(m[3].replace(/\s*\*$/, '')); if (/\s\*$/.test(m[3])) q.answer = q.choices.length - 1; cur = 'c'; }
      else if ((m = x.match(/^(?:Why|Explanation):\s*(.*)$/i))) { q.explanation = m[1]; cur = 'w'; }
      else if ((m = x.match(/^Category:\s*(.*)$/i))) { q.category = m[1]; cur = null; }
      else if ((m = x.match(/^Answer:\s*([A-F])\b/i))) { q.answer = 'ABCDEF'.indexOf(m[1].toUpperCase()); }
      else if (x && cur === 'q') q.q += ' ' + x;
      else if (x && cur === 'w') q.explanation += ' ' + x;
      else if (x && cur === 'c' && q.choices.length) q.choices[q.choices.length - 1] += ' ' + x; });
    if (!q.category) delete q.category;
    if (q.q && q.choices.length >= 2 && q.answer >= 0 && q.answer < q.choices.length) qs.push(q); else bad.push(n + 1);
  });
  return {qs, bad};
}

/* ---------- Draft model ---------- */
const STD_STATUS = 'McLearn Media course written in Instructor Studio. Not yet reviewed by a subject expert.';
const blankLesson = () => ({title:'New lesson', objective:'', content:'', example:'', terms:[], apply:'', quiz:[], deeper:'', practice:[], sources:[]});
function newDraft(o){
  const id = 'd' + uid();
  return {id, base:null, pubId:null, title:'Untitled course', division:'original', category:'McLearn original', level:'Beginner', tagline:'', description:'', objectives:[], tags:[], refs:[],
    finalTest:{count:30, note:'A mixed review of the whole course. Aim for 80 percent before you call the course done.'}, reviewStatus:STD_STATUS, reviewed:localDay(), reviewer:'',
    units:[{title:'Unit 1', summary:'', lessons:[blankLesson()]}], questions:[], passages:null, keep:{}, raw:{}, created:new Date().toISOString(), updated:new Date().toISOString(), ...(o || {})};
}
const KEEP = ['outline', 'blueprint', 'written', 'legalNotice', 'bankSegments', 'schema'];
function draftFromCourse(c, asUpdate){
  const strip = l => { const {min, unit, ...x} = l; return JSON.parse(JSON.stringify(x)); };
  const units = c.units ? c.units.map(u => ({title:u.title, summary:u.summary || '', lessons:u.lessons.map(strip)})) : [{title:'Lessons', summary:'', lessons:c.lessons.map(strip)}];
  const keep = {}; KEEP.forEach(k => { if (c[k] != null) keep[k] = JSON.parse(JSON.stringify(c[k])); });
  return newDraft({base:asUpdate ? c.id : null, pubId:asUpdate ? null : null, title:asUpdate ? c.title : c.title + ' (copy)', division:c.division || 'original', category:c.category || '', level:c.level || '',
    tagline:c.tagline || '', description:c.description || '', objectives:[...(c.objectives || [])], tags:[...(c.tags || [])], refs:(c.refs || []).map(r => [...r]),
    finalTest:c.finalTest ? {...c.finalTest} : null, reviewStatus:c.reviewStatus || STD_STATUS, reviewed:c.reviewed || localDay(), units,
    questions:JSON.parse(JSON.stringify(c.questions || [])), passages:c.passages ? JSON.parse(JSON.stringify(c.passages)) : null, keep,
    baseQ:asUpdate ? (c.questions || []).map(q => q.q) : null, baseL:asUpdate ? c.lessons.length : null});
}
/* The published course file: same shape as learn/courses/<id>.json, plus the catalog card fields. */
function compile(d){
  const units = d.units.map(u => ({title:u.title, summary:u.summary || '', lessons:u.lessons.map(l => { const o = {}; Object.entries(l).forEach(([k, v]) => { if (v === '' || v == null || (Array.isArray(v) && !v.length)) return; o[k] = v; }); return o; })}));
  return {...d.keep, id:d.base || d.pubId || d.id, schema:1, title:d.title, tagline:d.tagline, description:d.description, division:d.division, category:d.category, level:d.level, tags:d.tags,
    objectives:d.objectives, refs:d.refs, reviewed:d.reviewed, reviewStatus:d.reviewStatus + (d.reviewer ? ' Reviewed by ' + d.reviewer + '.' : ''), finalTest:d.finalTest && d.finalTest.count ? d.finalTest : null,
    units, questions:d.questions, ...(d.passages ? {passages:d.passages} : {})};
}
function setPath(o, path, v){ const ks = path.split('.'); let x = o; for (let i = 0; i < ks.length - 1; i++) { if (x[ks[i]] == null) x[ks[i]] = /^\d+$/.test(ks[i + 1]) ? [] : {}; x = x[ks[i]]; } x[ks[ks.length - 1]] = v; }
function getPath(o, path){ return path.split('.').reduce((x, k) => x == null ? x : x[k], o); }

/* ---------- Review checklist (COURSE-STANDARD.md) ---------- */
function review(d){
  const errs = [], warns = [], oks = [], L = d.units.flatMap((u, ui) => u.lessons.map((l, li) => ({l, ui, li}))), acad = d.division === 'academic', nq = d.questions.length;
  const where = x => `Unit ${x.ui + 1}, lesson ${x.li + 1}`;
  if (!d.title.trim() || d.title === 'Untitled course') errs.push('Give the course a title.');
  if (!L.length) errs.push('Add at least one lesson.');
  L.forEach(x => { if (!String(x.l.title || '').trim()) errs.push(where(x) + ' needs a title.'); if (!String(x.l.content || '').trim()) errs.push(`${where(x)} ("${x.l.title}") has no lesson text.`); });
  d.questions.forEach((q, i) => { if (!String(q.q || '').trim() || (q.choices || []).length < 2 || q.choices.some(c => !String(c).trim()) || !(q.answer >= 0 && q.answer < q.choices.length)) errs.push(`Bank question ${i + 1} needs a question, at least two filled-in choices and a marked answer.`); });
  if (d.base && d.baseQ) {
    if (nq < d.baseQ.length) errs.push(`This updates a live course whose bank has ${d.baseQ.length} questions. Learners' history is kept by question position, so never delete questions: fix them in place and add new ones at the end.`);
    const changed = d.baseQ.filter((s, i) => d.questions[i] && d.questions[i].q !== s).length;
    if (changed) warns.push(`${changed} existing question${changed === 1 ? '' : 's'} changed wording. That is fine for fixes, but don't swap in a different question at the same position.`);
    if (d.baseL != null && L.length !== d.baseL) warns.push(`The live course has ${d.baseL} lessons and this draft has ${L.length}. Learners' finished lessons are kept by position, so tick "Lesson order changed" when you publish.`);
  }
  const chk = (ok, good, bad) => (ok ? oks : warns).push(ok ? good : bad);
  chk(d.description.trim().length >= 80, 'Course description written.', 'Write a course description of at least a few sentences.');
  chk(d.tagline.trim(), 'Tagline written.', 'Add a one-line tagline for the course card.');
  chk(d.objectives.length >= 3, `${d.objectives.length} learning objectives.`, 'List at least three learning objectives.');
  chk(d.units.length >= 6 && d.units.length <= 8, `${d.units.length} units.`, `The standard is 6 to 8 units (this course has ${d.units.length}).`);
  chk(L.length >= 30, `${L.length} lessons.`, `A complete McLearn course has about 30 to 40 lessons (this one has ${L.length}).`);
  const short = L.filter(x => stWords(x.l.content) + stWords(x.l.deeper) < 600);
  chk(!short.length, 'Every lesson has 600 or more words.', `${short.length} lesson${short.length === 1 ? ' is' : 's are'} under 600 words (Teach me should be 600 to 1,000): ${short.slice(0, 4).map(where).join('; ')}${short.length > 4 ? '…' : ''}.`);
  const noEx = L.filter(x => !String(x.l.example || '').trim()); chk(!noEx.length, 'Every lesson has a Show me example.', `${noEx.length} lesson${noEx.length === 1 ? ' has' : 's have'} no worked example.`);
  const noQ = L.filter(x => (x.l.quiz || []).length < 3); chk(!noQ.length, 'Every lesson has a 3-question quick check.', `${noQ.length} lesson${noQ.length === 1 ? ' has' : 's have'} fewer than 3 quick-check questions.`);
  const noAp = L.filter(x => !String(x.l.apply || '').trim()); chk(!noAp.length, 'Every lesson has an Apply it task.', `${noAp.length} lesson${noAp.length === 1 ? ' has' : 's have'} no Apply it task.`);
  const need = acad ? 150 : 60; chk(nq >= need, `${nq} bank questions.`, `The bank has ${nq} questions; the standard is ${need} or more for ${acad ? 'exam-prep and academic' : 'McLearn original'} courses.`);
  const noWhy = d.questions.filter(q => !String(q.explanation || '').trim()).length; chk(!noWhy, 'Every bank question has an explanation.', `${noWhy} bank question${noWhy === 1 ? ' has' : 's have'} no explanation.`);
  const seen = new Set(), dup = d.questions.filter(q => { const k = String(q.q).trim().toLowerCase(); if (seen.has(k)) return true; seen.add(k); return false; }).length;
  chk(!dup, 'No repeated questions.', `${dup} bank question${dup === 1 ? ' repeats' : 's repeat'} another word for word.`);
  const badRef = d.refs.filter(r => !/^https:\/\//.test(r[1] || '')).length;
  chk(d.refs.length && !badRef, `${d.refs.length} sources with links.`, d.refs.length ? `${badRef} source${badRef === 1 ? ' is' : 's are'} missing a secure https link.` : 'Add sources and official links.');
  chk(d.reviewed && d.reviewStatus.trim(), 'Last-reviewed date and review status set.', 'Set the last-reviewed date and a plain review status.');
  chk(!!d.finalTest && d.finalTest.count > 0, 'Final practice test set.', 'Set the size of the final practice test.');
  return {errs, warns, oks};
}

/* ---------- Published courses: every visitor's app loads the list ---------- */
const STP = {list:[], map:{}, loaded:false, builtinVer:{}};
function stApplyList(list){
  STP.list = list; STP.map = {}; const stale = [];
  const unload = c => { c.full = false; loading[c.id] = null; stale.push(c.id); };
  list.forEach(e => {
    if (e.replaces) {
      const c = byId(e.replaces), F = FULL[e.replaces]; if (!c || !F) return;
      if (!(e.replaces in STP.builtinVer)) STP.builtinVer[e.replaces] = F.version;
      STP.map[e.replaces] = e;
      if (c.full) { if (c.stSrc === e.updated) return; unload(c); }
      F.version = e.version > 1 ? STP.builtinVer[e.replaces] + 's' + e.version : STP.builtinVer[e.replaces]; F.lessons = e.lessons; F.questions = e.questions;
      return;
    }
    STP.map[e.id] = e;
    let c = byId(e.id);
    if (!c) { c = {id:e.id, studio:true, examples:[], projects:[], refs:[], publisher:null, reviewed:'', reviewStatus:'', readMin:0}; courses.push(c); }
    if (c.full) { if (c.stSrc === e.updated) return; unload(c); }
    Object.assign(c, {division:e.division === 'academic' ? 'academic' : 'original', category:e.category || 'McLearn original', title:e.title, description:e.description || '', tagline:e.tagline || '', level:e.level || '',
      tags:e.tags || [], slug:e.id.replace(/_/g, '-'), lessons:(e.lessonTitles || []).map(t => ({title:t, content:'', objective:''})), questions:[], objectives:[]});
    FULL[e.id] = {file:null, version:e.version, lessons:e.lessons, questions:e.questions, studio:true};
  });
  // An update that was unpublished: go back to the built-in course.
  courses.filter(c => c.full && c.stSrc && c.stSrc !== 'b' && !STP.map[c.id] && FULL[c.id] && FULL[c.id].file).forEach(c => { FULL[c.id].version = STP.builtinVer[c.id] || FULL[c.id].version; unload(c); });
  const gone = courses.filter(c => c.studio && !c.preview && !STP.map[c.id]); gone.forEach(c => { courses.splice(courses.indexOf(c), 1); delete FULL[c.id]; });
  return stale;
}
async function stFetchCourse(e){
  const url = API + 'studio/courses/' + e.id + '?u=' + e.updated;
  const cache = 'caches' in window ? await caches.open(STUDIO_CACHE).catch(() => null) : null;
  const hit = cache && await cache.match(url).catch(() => null); if (hit) return hit.json();
  const r = await fetch(url); if (!r.ok) throw new Error(r.status);
  if (cache) { cache.put(url, r.clone()).catch(() => {}); cache.keys().then(ks => ks.filter(k => k.url.includes('/studio/courses/' + e.id + '?') && !k.url.endsWith('u=' + e.updated)).forEach(k => cache.delete(k))).catch(() => {}); }
  return r.json();
}
const _ensureFullBuiltin = ensureFull;
ensureFull = c => {
  if (c.full) return null;
  if (loading[c.id]) return loading[c.id];
  const e = STP.map[c.id];
  if (!e) {
    const p = _ensureFullBuiltin(c); if (!p) return p;
    // If a published update arrived while the built-in file was loading, switch to it.
    return loading[c.id] = p.then(() => { c.stSrc = 'b'; if (STP.map[c.id]) { c.full = false; loading[c.id] = null; return ensureFull(c); } });
  }
  return loading[c.id] = stFetchCourse(e).then(d => {
    const cur = STP.map[c.id]; if (!cur || cur.updated !== e.updated) { loading[c.id] = null; return ensureFull(c); }   // the list changed while loading
    applyFull(c, d); c.stSrc = e.updated;
  }).catch(err => {
    loading[c.id] = null;
    if (e.replaces && FULL[c.id] && FULL[c.id].file) { delete STP.map[c.id]; FULL[c.id].version = STP.builtinVer[c.id] || FULL[c.id].version; return ensureFull(c); }
    throw err;
  });
};
function stLoadPublished(){
  try { const k = JSON.parse(localStorage.getItem(STUDIO_PUB_KEY) || 'null'); if (k && Array.isArray(k.courses)) stApplyList(k.courses); } catch (e) {}
  if (!navigator.onLine || !/^https?:$/.test(location.protocol)) return;
  fetch(API + 'studio/courses', {cache:'no-store'}).then(r => r.ok ? r.json() : null).then(j => {
    if (!j || !Array.isArray(j.courses)) return;
    const before = JSON.stringify(STP.list.map(e => [e.id, e.updated]));
    const stale = stApplyList(j.courses); STP.loaded = true;
    try { localStorage.setItem(STUDIO_PUB_KEY, JSON.stringify({courses:j.courses, at:Date.now()})); } catch (e) {}
    const r = courseRoute(decodeURIComponent(location.hash.slice(1))), onStale = r && stale.some(id => (byId(id) || {}).slug === r);
    if (onStale || (before !== JSON.stringify(j.courses.map(e => [e.id, e.updated])) && /^#?(home|explore|academic|original|instructor.*)?$/.test(location.hash.slice(1)))) render();
  }).catch(() => {});
}
stLoadPublished();

/* ---------- Server calls (need a signed-in account) ---------- */
async function stMe(force){
  if (!signedIn()) { IS.me = null; return null; }
  if (IS.me && !force) return IS.me;
  try { IS.me = await api('studio/me'); } catch (e) { IS.me = {publisher:false, error:e.message}; }
  return IS.me;
}

/* ---------- Screens ---------- */
const fld = (label, path, d, o) => {
  o = o || {}; const id = 'sf-' + path.replace(/[^a-z0-9]/gi, '-'), kind = o.kind || 'text', raw = d.raw && d.raw[path];
  const v = raw != null ? raw : FMT[kind].out(getPath(d, path));
  const attrs = `id="${id}" data-sf="${esc(path)}" data-sk="${kind}"${o.max ? ` maxlength="${o.max}"` : ''}${o.ph ? ` placeholder="${esc(o.ph)}"` : ''}${o.describe ? ` aria-describedby="${id}-h"` : ''}`;
  const ctl = o.rows ? `<textarea ${attrs} rows="${o.rows}" spellcheck="true">${esc(v)}</textarea>` : o.choices ? `<select ${attrs}>${o.choices.map(([k, t]) => `<option value="${esc(k)}"${String(getPath(d, path)) === k ? ' selected' : ''}>${esc(t)}</option>`).join('')}</select>` : `<input ${attrs} type="${o.type || 'text'}" value="${esc(v)}">`;
  return `<div${o.wide ? ' style="grid-column:1/-1"' : ''}><label for="${id}">${esc(label)}</label>${ctl}${o.hint ? `<p class="tiny muted" id="${id}-h">${esc(o.hint)}</p>` : ''}${o.count ? `<p class="tiny muted" data-wc="${esc(path)}">${stWords(getPath(d, path))} words</p>` : ''}</div>`;
};
const stTabs = (d, cur) => `<nav class="row" aria-label="Course editor sections" style="margin:6px 0 16px">${[['', 'Course details'], ['lessons', 'Units and lessons'], ['bank', 'Question bank'], ['review', 'Review and publish']].map(([k, t]) => `<a class="btn sm ${k === cur ? '' : 'quiet'}" href="#instructor/${d.id}${k ? '/' + k : ''}"${k === cur ? ' aria-current="page"' : ''}>${t}</a>`).join('')}</nav>`;
const stHead = d => `<p class="small"><a href="#instructor">Instructor Studio</a> · ${d.base ? 'Update to a live course' : d.pubId ? 'Published course' : 'Draft'}</p><h1 tabindex="-1">${esc(d.title)}</h1>
  <p class="tiny muted">Saved on this device as you type · last change ${esc(fmtDate(d.updated))}${d.publishedAt ? ' · last published ' + esc(fmtDate(d.publishedAt)) : ''}</p>`;

V.instructor = () => {
  const ds = Object.values(IS.drafts).sort((a, b) => (b.updated || '') < (a.updated || '') ? -1 : 1);
  const pubN = STP.list.length, me = IS.me;
  if (signedIn() && !me) stMe().then(() => location.hash === '#instructor' && redraw());
  return `<h1 tabindex="-1">Instructor Studio</h1>
  <p class="muted reading">Write, edit, review and publish McLearn courses right here, without touching code. Drafts are saved on this device as you type. When a course passes the review checklist, publish it and it appears for every learner within a minute.</p>
  <section class="sec band"><h2>Start a course</h2>
    <div class="row"><button class="btn" data-act="stNew">New course from scratch</button></div>
    <div class="form" style="margin-top:14px"><div><label for="stcopy">Or start from a course in the catalog</label><select id="stcopy">${courses.filter(c => !c.preview).map(c => `<option value="${esc(c.id)}">${esc(c.title)}</option>`).join('')}</select></div>
      <div style="align-self:end" class="row"><button class="btn quiet" data-act="stCopy" data-mode="update">Edit this course</button><button class="btn quiet" data-act="stCopy" data-mode="copy">Copy as a new course</button></div></div>
    <p class="tiny muted">"Edit this course" makes a draft that, once published, replaces the live course for everyone (to fix a typo, add questions or rewrite a lesson). "Copy" makes a separate new course.</p>
    <div style="margin-top:12px"><label for="stimp">Or import a course file (.json)</label><input id="stimp" type="file" accept="application/json,.json" data-act="stImport">${IS.importMsg ? `<p class="small" role="status">${esc(IS.importMsg)}</p>` : ''}</div>
  </section>
  <section class="sec band"><h2>My drafts</h2>${ds.length ? `<ul class="list">${ds.map(d => { const r = review(d), n = d.units.reduce((k, u) => k + u.lessons.length, 0);
    return `<li><a href="#instructor/${d.id}"><b>${esc(d.title)}</b></a> <span class="muted small">· ${n} lesson${n === 1 ? '' : 's'} · ${d.questions.length} questions · ${d.base ? 'updates a live course' : d.pubId ? 'published' : 'not published'} · ${r.errs.length ? `<span class="bad">${r.errs.length} to fix</span>` : `${r.warns.length} suggestion${r.warns.length === 1 ? '' : 's'}`}</span>
      <div class="row" style="margin-top:6px"><a class="btn sm" href="#instructor/${d.id}">Edit</a><button class="btn sm quiet" data-act="stPreview" data-id="${d.id}">Preview as a learner</button><button class="btn sm quiet" data-act="stExport" data-id="${d.id}">Download course file</button><button class="btn sm ghost" data-act="stDelete" data-id="${d.id}">Delete draft</button></div></li>`; }).join('')}</ul>` : '<p class="muted">No drafts yet. Start one above.</p>'}</section>
  <section class="sec band"><h2>Published from the studio</h2>${pubN ? `<ul class="list">${STP.list.map(e => `<li><b>${esc(e.title)}</b> <span class="muted small">· ${e.replaces ? 'updates the built-in course' : 'new course'} · ${e.lessons} lessons · ${e.questions} questions · ${esc(fmtDate(new Date(e.updated).toISOString()))}</span>
      <div class="row" style="margin-top:6px"><a class="btn sm quiet" href="#course-${esc((e.replaces || e.id).replace(/_/g, '-'))}">Open</a>${me && me.publisher ? `<button class="btn sm quiet" data-act="stPull" data-id="${esc(e.replaces || e.id)}">Edit a copy</button><button class="btn sm ghost" data-act="stUnpublish" data-id="${esc(e.id)}" data-t="${esc(e.title)}">Unpublish</button>` : ''}</div></li>`).join('')}</ul>` : `<p class="muted">${STP.loaded || !navigator.onLine ? 'Nothing published from the studio yet.' : 'Checking the McLearn server…'}</p>`}</section>
  ${stAccessSection()}
  <section class="sec band"><h2>How it works</h2><ol class="small reading">
    <li><b>Write.</b> Fill in the course details, add units and lessons (Teach me, Show me, quick check, Apply it, Go deeper, practice and sources), then build the question bank. You can paste many questions at once in a simple text format.</li>
    <li><b>Review.</b> The checklist follows the McLearn course standard. Red items must be fixed before publishing; the rest are suggestions.</li>
    <li><b>Preview.</b> Open the draft with the real learner screens to read it as a learner will.</li>
    <li><b>Publish.</b> Instructors who are signed in publish to the McLearn server. Learners see the course within a minute, offline too once opened.</li>
    <li><b>Keep a copy.</b> Download the course file now and then. It is the same format the app's built-in courses use, so it can also be added to the GitHub repository for a permanent home.</li></ol></section>`;
};
function stAccessSection(){
  if (!signedIn()) return `<section class="sec band"><h2>Publishing</h2><p>Writing and previewing work without an account. To publish, <a href="#account">sign in</a> with an instructor account.</p></section>`;
  const me = IS.me; if (!me) return '';
  if (me.error) return `<section class="sec band"><h2>Publishing</h2><p class="note">${esc(me.error)}</p></section>`;
  if (!me.publisher) return `<section class="sec band"><h2>Publishing</h2><p>Your account (<b>${esc(CL.user.handle)}</b>) can write and preview, but not publish yet. Ask the site owner to add your username as an instructor.</p>
    ${me.claimable ? `<form data-form="stClaim" class="row" style="margin-top:10px"><label class="sr" for="stc">Owner setup code</label><input id="stc" name="code" maxlength="40" autocomplete="off" placeholder="Site owner? Enter your setup code"><button class="btn quiet">Become the owner</button></form>` : ''}</section>`;
  const ppl = IS.people;
  if (me.owner && !ppl) api('studio/publishers').then(j => { IS.people = j.people; if (location.hash === '#instructor') redraw(); }).catch(() => {});
  return `<section class="sec band"><h2>Publishing</h2><p class="ok small">✓ ${esc(CL.user.handle)} can publish courses${me.owner ? ' and is the site owner' : ''}.</p>
    ${me.owner ? `<h3>Instructors</h3>${ppl ? `<ul class="list">${ppl.map(p => `<li>${esc(p.name)} <span class="muted small">(${esc(p.handle)}, ${esc(p.role)})</span>${p.role === 'instructor' ? ` <button class="link" data-act="stPeople" data-h="${esc(p.handle)}" data-m="DELETE">Remove</button>` : ''}</li>`).join('')}</ul>` : ''}
      <form data-form="stPeople" class="row" style="margin-top:8px"><label class="sr" for="sth">Username to add</label><input id="sth" name="handle" maxlength="24" placeholder="Their McLearn username" autocomplete="off"><button class="btn quiet">Add instructor</button></form>
      <p class="tiny muted">Instructors can publish and unpublish courses. They need a free McLearn account first.</p>` : ''}</section>`;
}

PV.instructor = arg => {
  const [id, sub, a, b] = arg.split('/'), d = stDraft(id);
  if (!d) return `<div class="band"><h1 tabindex="-1">Draft not found</h1><p>This draft is not on this device. Drafts are saved in the browser where they were written.</p><a class="btn" href="#instructor">Instructor Studio</a></div>`;
  if (sub === 'lesson') return stLesson(d, +a, +b);
  if (sub === 'lessons') return stLessons(d);
  if (sub === 'bank') return stBank(d);
  if (sub === 'review') return stReview(d);
  return stDetails(d);
};
function stDetails(d){
  return stHead(d) + stTabs(d, '') + `<section class="band"><h2>Course details</h2><div class="form">
    ${fld('Course title', 'title', d, {max:140, wide:true})}
    ${fld('Division', 'division', d, {choices:[['original', 'McLearn originals'], ['academic', 'Academic & exam prep']]})}
    ${fld('Category', 'category', d, {max:60, ph:'For example: Business, Educator preparation'})}
    ${fld('Level', 'level', d, {max:40, ph:'Beginner, Intermediate, High school…'})}
    ${fld('Tagline (one line on the course card)', 'tagline', d, {max:200, wide:true})}
    ${fld('Description', 'description', d, {rows:4, max:1200, wide:true})}
    ${fld('Learning objectives (one per line)', 'objectives', d, {rows:5, kind:'lines', wide:true})}
    ${fld('Search tags (separated by commas)', 'tags', d, {kind:'csv', wide:true})}
    ${fld('Sources and official links (one per line: title | https://link)', 'refs', d, {rows:4, kind:'refs', wide:true})}
    ${fld('Final practice test: number of questions', 'finalTest.count', d, {kind:'num', type:'number'})}
    ${fld('Final test note', 'finalTest.note', d, {max:300})}
  </div></section>
  <div class="row" style="margin-top:16px"><a class="btn" href="#instructor/${d.id}/lessons">Next: units and lessons</a><button class="btn quiet" data-act="stPreview" data-id="${d.id}">Preview as a learner</button></div>`;
}
function stLessons(d){
  const total = d.units.reduce((n, u) => n + u.lessons.length, 0);
  return stHead(d) + stTabs(d, 'lessons') + `<p class="muted small">${d.units.length} unit${d.units.length === 1 ? '' : 's'} · ${total} lesson${total === 1 ? '' : 's'}. The standard is 6 to 8 units and about 30 to 40 lessons.</p>
  ${d.units.map((u, ui) => `<section class="sec band"><div class="form">${fld(`Unit ${ui + 1} title`, `units.${ui}.title`, d, {max:140})}${fld('Unit summary (optional)', `units.${ui}.summary`, d, {max:400})}</div>
    <ol class="list" style="margin-top:10px">${u.lessons.map((l, li) => { const w = stWords(l.content) + stWords(l.deeper), q = (l.quiz || []).length;
      return `<li><a href="#instructor/${d.id}/lesson/${ui}/${li}"><b>${esc(l.title || 'Untitled lesson')}</b></a> <span class="tiny muted">· ${w} words · ${q} quick-check · ${l.example ? 'example' : 'no example'} · ${l.apply ? 'apply task' : 'no apply task'}</span>
      <div class="row" style="margin-top:4px"><a class="btn sm quiet" href="#instructor/${d.id}/lesson/${ui}/${li}">Edit</a><button class="btn sm ghost" data-act="stMoveL" data-u="${ui}" data-l="${li}" data-d="-1" aria-label="Move ${esc(l.title)} up"${!ui && !li ? ' disabled' : ''}>↑</button><button class="btn sm ghost" data-act="stMoveL" data-u="${ui}" data-l="${li}" data-d="1" aria-label="Move ${esc(l.title)} down"${ui === d.units.length - 1 && li === u.lessons.length - 1 ? ' disabled' : ''}>↓</button><button class="btn sm ghost" data-act="stDelL" data-u="${ui}" data-l="${li}">Delete</button></div></li>`; }).join('')}</ol>
    <div class="row" style="margin-top:10px"><button class="btn sm" data-act="stAddL" data-u="${ui}">Add a lesson to unit ${ui + 1}</button><button class="btn sm ghost" data-act="stMoveU" data-u="${ui}" data-d="-1"${ui ? '' : ' disabled'}>Move unit up</button><button class="btn sm ghost" data-act="stMoveU" data-u="${ui}" data-d="1"${ui < d.units.length - 1 ? '' : ' disabled'}>Move unit down</button><button class="btn sm ghost" data-act="stDelU" data-u="${ui}">Delete unit</button></div></section>`).join('')}
  <div class="row" style="margin-top:16px"><button class="btn quiet" data-act="stAddU">Add a unit</button><a class="btn" href="#instructor/${d.id}/bank">Next: question bank</a></div>`;
}
function stLesson(d, ui, li){
  const u = d.units[ui], l = u && u.lessons[li]; if (!l) return stLessons(d);
  const p = `units.${ui}.lessons.${li}`, flat = d.units.flatMap((x, a) => x.lessons.map((_, b) => [a, b])), k = flat.findIndex(([a, b]) => a === ui && b === li);
  const qn = (l.quiz || []).length;
  return `<p class="small"><a href="#instructor">Instructor Studio</a> · <a href="#instructor/${d.id}/lessons">${esc(d.title)}</a> · Unit ${ui + 1}, lesson ${li + 1}</p><h1 tabindex="-1">${esc(l.title || 'Untitled lesson')}</h1>
  <p class="tiny muted">Saved on this device as you type. Leave a blank line between paragraphs. Start a line with "- " for a bulleted list.</p>
  <section class="band"><div class="form">
    ${fld('Lesson title', p + '.title', d, {max:160, wide:true})}
    ${fld('Objective (what the learner will be able to do)', p + '.objective', d, {max:300, wide:true})}
    ${fld('Teach me: the lesson (600 to 1,000 words)', p + '.content', d, {rows:16, wide:true, count:true})}
    ${fld('Show me: a worked example', p + '.example', d, {rows:6, wide:true})}
    ${fld('Key terms (one per line: Term: definition)', p + '.terms', d, {rows:5, kind:'terms', wide:true})}
    ${fld('Apply it: a task or reflection', p + '.apply', d, {rows:3, wide:true})}
    ${fld(`Quick check (3 questions) · ${qn} understood`, p + '.quiz', d, {rows:12, kind:'quiz', wide:true, describe:true, hint:'Format: "Q: question", then one choice per line as "A) …", "B) …" with a * before the right one, then "Why: explanation". Leave a blank line between questions.'})}
    ${fld('Go deeper (optional advanced reading)', p + '.deeper', d, {rows:8, wide:true, count:true})}
    ${fld('Practice exercises (Task: … then Answer: …, blank line between)', p + '.practice', d, {rows:6, kind:'practice', wide:true})}
    ${fld('Sources for this lesson (one per line: title | https://link)', p + '.sources', d, {rows:3, kind:'refs', wide:true})}
  </div></section>
  <nav class="lessonnav" aria-label="Lesson editor navigation">${k > 0 ? `<a class="btn quiet" href="#instructor/${d.id}/lesson/${flat[k - 1].join('/')}">Previous lesson</a>` : `<a class="btn quiet" href="#instructor/${d.id}/lessons">All lessons</a>`}
  <button class="btn quiet" data-act="stPreview" data-id="${d.id}" data-l="${k}">Preview this lesson</button>
  ${k < flat.length - 1 ? `<a class="btn" href="#instructor/${d.id}/lesson/${flat[k + 1].join('/')}">Next lesson</a>` : `<a class="btn" href="#instructor/${d.id}/lessons">All lessons</a>`}</nav>`;
}
function stBank(d){
  const cats = [...new Set(d.questions.map(q => q.category).filter(Boolean))], q = IS.q.trim().toLowerCase();
  const idx = d.questions.map((x, i) => i).filter(i => !q || (d.questions[i].q + ' ' + (d.questions[i].category || '')).toLowerCase().includes(q));
  const per = 20, pages = Math.max(1, Math.ceil(idx.length / per)); IS.page = Math.min(IS.page, pages - 1);
  const shown = idx.slice(IS.page * per, IS.page * per + per);
  const live = d.base && d.baseQ ? d.baseQ.length : 0;
  return stHead(d) + stTabs(d, 'bank') + `<p class="muted small">${d.questions.length} questions${cats.length ? ' in ' + cats.length + ' categories' : ''}. The standard is 60 or more for McLearn originals and 150 or more for exam prep.${live ? ` <b>This bank is live:</b> the first ${live} questions keep their place, so fix them in place and add new questions at the end.` : ''}</p>
  <section class="sec band"><h2>Add many questions at once</h2>
    <label for="stbulk">Paste questions in this format (blank line between questions)</label>
    <textarea id="stbulk" rows="9" data-stbulk placeholder="Q: What does a business model canvas map?&#10;A) Only costs&#10;*B) How a business creates, delivers and captures value&#10;C) A marketing calendar&#10;D) Tax rules&#10;Why: The canvas maps nine building blocks of value creation, delivery and capture.&#10;Category: Planning">${esc(IS.bulk)}</textarea>
    <div class="row" style="margin-top:8px"><button class="btn" data-act="stBulk">Add these questions</button><button class="btn quiet" data-act="stAddQ">Add one blank question</button></div></section>
  <section class="sec band"><h2>Questions</h2>
    <div class="row"><label class="sr" for="stq">Search questions</label><input id="stq" data-stq value="${esc(IS.q)}" placeholder="Search questions or categories" style="flex:1 1 240px"></div>
    <datalist id="stcats">${cats.map(c => `<option value="${esc(c)}">`).join('')}</datalist>
    ${shown.length ? shown.map(i => stQ(d, i)).join('') : '<p class="muted">No questions yet.</p>'}
    ${pages > 1 ? `<div class="row" style="margin-top:12px;align-items:center"><button class="btn sm quiet" data-act="stPage" data-d="-1"${IS.page ? '' : ' disabled'}>Previous 20</button><span class="small">Page ${IS.page + 1} of ${pages}</span><button class="btn sm quiet" data-act="stPage" data-d="1"${IS.page < pages - 1 ? '' : ' disabled'}>Next 20</button></div>` : ''}</section>
  <div class="row" style="margin-top:16px"><a class="btn" href="#instructor/${d.id}/review">Next: review and publish</a></div>`;
}
function stQ(d, i){
  const q = d.questions[i], open = IS.open === i, p = `questions.${i}`, locked = d.baseQ && i < d.baseQ.length;
  if (!open) return `<div class="qrow" style="padding:10px 0;border-top:1px solid var(--line)"><p><b>${i + 1}.</b> ${esc(q.q || '(empty question)')}</p><p class="tiny muted">${q.category ? esc(q.category) + ' · ' : ''}Answer: ${esc('ABCDEF'[q.answer] || '?')}${q.p ? ' · uses a reading passage' : ''}</p>
    <div class="row"><button class="btn sm quiet" data-act="stOpenQ" data-i="${i}">Edit</button>${locked ? '' : `<button class="btn sm ghost" data-act="stDelQ" data-i="${i}">Delete</button>`}</div></div>`;
  return `<div class="band" style="margin:10px 0"><h3>Question ${i + 1}</h3><div class="form">
    ${fld('Question', p + '.q', d, {rows:3, wide:true})}
    ${q.choices.map((c, k) => `<div style="grid-column:1/-1" class="row"><label class="check" style="flex:0 0 auto"><input type="radio" name="ans${i}" data-sf="${p}.answer" data-sk="num" value="${k}"${q.answer === k ? ' checked' : ''}> Correct</label>
      <span style="flex:1 1 260px"><label for="sf-${p.replace(/\./g, '-')}-c${k}" class="sr">Choice ${'ABCDEF'[k]}</label><input id="sf-${p.replace(/\./g, '-')}-c${k}" data-sf="${p}.choices.${k}" data-sk="text" value="${esc(c)}" placeholder="Choice ${'ABCDEF'[k]}"></span></div>`).join('')}
    <div style="grid-column:1/-1" class="row">${q.choices.length < 6 ? `<button class="btn sm quiet" data-act="stChoice" data-i="${i}" data-d="1">Add a choice</button>` : ''}${q.choices.length > 2 ? `<button class="btn sm ghost" data-act="stChoice" data-i="${i}" data-d="-1">Remove the last choice</button>` : ''}</div>
    ${fld('Why the answer is right (explanation)', p + '.explanation', d, {rows:3, wide:true})}
    <div><label for="sf-${p.replace(/\./g, '-')}-cat">Category</label><input id="sf-${p.replace(/\./g, '-')}-cat" data-sf="${p}.category" data-sk="text" list="stcats" value="${esc(q.category || '')}"></div>
  </div><div class="row" style="margin-top:8px"><button class="btn sm" data-act="stOpenQ" data-i="-1">Done</button></div></div>`;
}
function stReview(d){
  const r = review(d), me = IS.me;
  if (signedIn() && !me) stMe().then(() => /\/review$/.test(location.hash) && redraw());
  return stHead(d) + stTabs(d, 'review') + `<section class="band"><h2>Review checklist</h2>
    ${r.errs.length ? `<h3 class="bad">Fix before publishing (${r.errs.length})</h3><ul>${r.errs.slice(0, 30).map(x => `<li>${esc(x)}</li>`).join('')}${r.errs.length > 30 ? `<li>…and ${r.errs.length - 30} more</li>` : ''}</ul>` : '<p class="ok">✓ Nothing blocks publishing.</p>'}
    ${r.warns.length ? `<h3>Suggestions from the McLearn course standard (${r.warns.length})</h3><ul>${r.warns.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
    ${r.oks.length ? `<details><summary>Already meets the standard (${r.oks.length})</summary><ul class="checks">${r.oks.map(x => `<li class="ok"><span aria-hidden="true">✓</span> ${esc(x)}</li>`).join('')}</ul></details>` : ''}</section>
  <section class="sec band"><h2>Review record</h2><p class="small muted">Say plainly who checked the course and how. Never list a reviewer who did not review it.</p><div class="form">
    ${fld('Review status shown to learners', 'reviewStatus', d, {rows:3, wide:true})}
    ${fld('Reviewed by (optional)', 'reviewer', d, {max:120, ph:'Name and qualification of the person who reviewed it'})}
    ${fld('Last reviewed', 'reviewed', d, {type:'date'})}</div></section>
  <section class="sec band"><h2>Preview and keep a copy</h2><div class="row"><button class="btn quiet" data-act="stPreview" data-id="${d.id}">Preview as a learner</button><button class="btn quiet" data-act="stExport" data-id="${d.id}">Download course file</button></div>
    <p class="tiny muted">The course file uses the same format as the built-in courses (learn/courses/&lt;id&gt;.json), so it can also be added to the GitHub repository.</p></section>
  <section class="sec band"><h2>Publish</h2>
    ${!signedIn() ? '<p>Sign in with an instructor account to publish. <a href="#account">Sign in</a></p>' : !me ? '<p class="muted">Checking your account…</p>' : !me.publisher ? '<p>Your account can\'t publish yet. Ask the site owner to add you as an instructor on the <a href="#instructor">Instructor Studio</a> page.</p>' : `
      <p>${d.base ? `Publishing replaces the live <b>${esc((byId(d.base) || {}).title || d.base)}</b> course for every learner.` : d.pubId ? 'Publishing updates this course for every learner.' : 'Publishing adds this course to the catalog for every learner.'} Learners' progress is kept.</p>
      ${d.base || d.pubId ? `<label class="check"><input type="checkbox" id="streset"> Lesson order changed: start learners' lesson progress for this course over</label>` : ''}
      <div class="row" style="margin-top:10px"><button class="btn" data-act="stPublish" data-id="${d.id}"${r.errs.length || IS.busy ? ' disabled' : ''}>${IS.busy ? 'Publishing…' : d.base || d.pubId ? 'Publish update' : 'Publish course'}</button></div>
      ${r.errs.length ? '<p class="small bad">Fix the red items above first.</p>' : ''}`}</section>`;
}

/* ---------- Preview a draft with the learner screens ---------- */
function stPreview(d, lesson){
  const data = compile(d), id = 'pv' + d.id.replace(/[^a-z0-9]/gi, '').toLowerCase();
  let c = byId(id); if (c) courses.splice(courses.indexOf(c), 1);
  c = {id, preview:true, studio:true, division:d.division, category:'Draft preview', title:d.title + ' (preview)', description:d.description, tagline:d.tagline, level:d.level, tags:d.tags, slug:id,
    lessons:[], questions:[], examples:[], projects:[], refs:d.refs, objectives:d.objectives, publisher:null, reviewed:d.reviewed, reviewStatus:d.reviewStatus, readMin:0};
  courses.push(c); FULL[id] = {file:null, version:1, lessons:0, questions:d.questions.length, studio:true};
  applyFull(c, data);
  location.hash = lesson != null ? `lesson-${id}-${lesson}` : 'course-' + id;
  setTimeout(() => toast('This is a preview of your draft. Changes in the studio show after you preview again.'), 400);
}

function stDownload(name, text){
  const blob = new Blob([text], {type:'application/json'}), url = URL.createObjectURL(blob), a = document.createElement('a');
  a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function stImportText(text){
  let o; try { o = JSON.parse(text); } catch (e) { IS.importMsg = 'That file is not a course file (it is not valid JSON).'; redraw(); return; }
  if (o && o.kind === 'mclearn-studio-draft' && o.draft && Array.isArray(o.draft.units)) { const d = {...newDraft(), ...o.draft, id:'d' + uid(), updated:new Date().toISOString()}; IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; return; }
  const c = o && (o.units ? o : o.course);
  if (!c || !Array.isArray(c.units)) { IS.importMsg = 'That file does not look like a McLearn course file (it has no units).'; redraw(); return; }
  const d = draftFromCourse({...c, lessons:c.units.flatMap(u => u.lessons), division:c.division || 'original', category:c.category || ''}, false);
  d.title = c.title || 'Imported course'; IS.drafts[d.id] = d; stSave(true); IS.importMsg = ''; location.hash = 'instructor/' + d.id;
}

/* ---------- Actions ---------- */
const stCur = () => { const m = decodeURIComponent(location.hash).match(/^#instructor\/([^/]+)/); return m ? stDraft(m[1]) : null; };
const touch = d => { d.updated = new Date().toISOString(); stSave(); };
Object.assign(A, {
  stNew(){ const d = newDraft(); IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; },
  stCopy(b){ const c = byId($('#stcopy').value); if (!c) return; const go = () => { const d = draftFromCourse(c, b.dataset.mode === 'update'); IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; };
    if (b.dataset.mode === 'update' && (c.preview || (c.studio && !STP.map[c.id]))) { toast('Choose a published course.'); return; }
    if (b.dataset.mode === 'update' && c.studio && STP.map[c.id]) { const p = ensureFull(c); (p || Promise.resolve()).then(() => { const d = draftFromCourse(c, false); d.pubId = c.id; d.title = c.title; IS.drafts[d.id] = d; stSave(true); location.hash = 'instructor/' + d.id; }, () => toast('That course could not be loaded. Check your connection.')); return; }
    const p = ensureFull(c); if (p) { toast('Loading the full course…'); p.then(go, () => toast('That course could not be loaded. Check your connection.')); } else go(); },
  stPull(b){ const c = byId(b.dataset.id); if (!c) return; $('#stcopy') && ($('#stcopy').value = c.id); A.stCopy({dataset:{mode:'update'}}); },
  stDelete(b){ const d = stDraft(b.dataset.id); ask(`Delete the draft "${d.title}" from this device? Published courses stay published.`, () => { delete IS.drafts[d.id]; stSave(true); redraw(); }, 'Delete draft'); },
  stExport(b){ const d = stDraft(b.dataset.id); const slug = (d.base || d.pubId || d.title).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'course';
    stDownload(`${slug}.json`, JSON.stringify(compile(d), null, 1)); toast('Course file downloaded.'); },
  stPreview(b){ const d = stDraft(b.dataset.id); if (d) stPreview(d, b.dataset.l != null ? +b.dataset.l : null); },
  stAddU(){ const d = stCur(); d.units.push({title:'Unit ' + (d.units.length + 1), summary:'', lessons:[blankLesson()]}); touch(d); redraw(); },
  stDelU(b){ const d = stCur(), u = +b.dataset.u; if (d.units.length < 2) { toast('A course needs at least one unit.'); return; }
    ask(`Delete unit ${u + 1} and its ${d.units[u].lessons.length} lessons?`, () => { d.units.splice(u, 1); d.raw = {}; touch(d); redraw(); }, 'Delete unit'); },
  stMoveU(b){ const d = stCur(), u = +b.dataset.u, t = u + +b.dataset.d; if (t < 0 || t >= d.units.length) return; [d.units[u], d.units[t]] = [d.units[t], d.units[u]]; d.raw = {}; touch(d); redraw(); },
  stAddL(b){ const d = stCur(), u = +b.dataset.u; d.units[u].lessons.push(blankLesson()); touch(d); location.hash = `instructor/${d.id}/lesson/${u}/${d.units[u].lessons.length - 1}`; },
  stDelL(b){ const d = stCur(), u = +b.dataset.u, l = +b.dataset.l, x = d.units[u].lessons[l];
    ask(`Delete the lesson "${x.title}"?`, () => { d.units[u].lessons.splice(l, 1); d.raw = {}; touch(d); redraw(); }, 'Delete lesson'); },
  stMoveL(b){ const d = stCur(), flat = d.units.flatMap((x, a) => x.lessons.map((_, k) => [a, k])), k = flat.findIndex(([a, c]) => a === +b.dataset.u && c === +b.dataset.l), t = k + +b.dataset.d;
    if (t < 0 || t >= flat.length) return; const [fu, fl] = flat[k], [tu, tl] = flat[t], les = d.units[fu].lessons.splice(fl, 1)[0];
    if (fu === tu) d.units[tu].lessons.splice(tl, 0, les); else if (+b.dataset.d > 0) d.units[tu].lessons.unshift(les); else d.units[tu].lessons.push(les);
    d.raw = {}; touch(d); redraw(); },
  stAddQ(){ const d = stCur(); d.questions.push({q:'', choices:['', '', '', ''], answer:0, explanation:''}); IS.open = d.questions.length - 1; IS.q = ''; IS.page = Math.floor(IS.open / 20); touch(d); redraw(); },
  stDelQ(b){ const d = stCur(), i = +b.dataset.i; ask(`Delete question ${i + 1}?`, () => { d.questions.splice(i, 1); IS.open = null; d.raw = {}; touch(d); redraw(); }, 'Delete question'); },
  stOpenQ(b){ IS.open = +b.dataset.i < 0 ? null : +b.dataset.i; redraw(); },
  stChoice(b){ const d = stCur(), q = d.questions[+b.dataset.i]; if (+b.dataset.d > 0) q.choices.push(''); else { q.choices.pop(); if (q.answer >= q.choices.length) q.answer = 0; } touch(d); redraw(); },
  stPage(b){ IS.page += +b.dataset.d; IS.open = null; redraw(); },
  stBulk(){ const d = stCur(), r = parseQs(IS.bulk); if (!r.qs.length) { toast(r.bad.length ? 'No questions could be read. Check the format: Q:, choices with a * on the right one, and Why:.' : 'Paste some questions first.'); return; }
    d.questions.push(...r.qs); IS.bulk = r.bad.length ? IS.bulk : ''; touch(d); redraw();
    toast(`Added ${r.qs.length} question${r.qs.length === 1 ? '' : 's'}.${r.bad.length ? ` ${r.bad.length} could not be read (number${r.bad.length === 1 ? '' : 's'} ${r.bad.slice(0, 6).join(', ')} in what you pasted) and stayed in the box.` : ''}`); },
  async stPublish(b){ const d = stDraft(b.dataset.id); if (!d || IS.busy) return; const r = review(d); if (r.errs.length) { toast('Fix the red items first.'); return; }
    const reset = !!($('#streset') && $('#streset').checked);
    ask(d.base ? `Replace the live "${(byId(d.base) || {}).title}" course for every learner with this version?` : 'Publish this course for every learner?', async () => {
      IS.busy = true; redraw();
      try { const j = await api('studio/courses', {method:'POST', body:{course:compile(d), id:d.pubId, replaces:d.base, resetProgress:reset}});
        if (!d.base) d.pubId = j.id; d.publishedAt = new Date().toISOString(); if (d.base) d.baseQ = d.questions.map(q => q.q), d.baseL = d.units.reduce((n, u) => n + u.lessons.length, 0);
        stSave(true); toast('Published. Learners will see it within a minute.');
        const c = byId(d.base || j.id); if (c && c.full) { c.full = false; loading[c.id] = null; }
        stLoadPublished();
      } catch (e) { toast(e.message); }
      IS.busy = false; redraw(); }, d.base ? 'Publish update' : 'Publish'); },
  stUnpublish(b){ ask(`Unpublish "${b.dataset.t}"? Learners will no longer see this version${STP.list.find(e => e.id === b.dataset.id && e.replaces) ? ' (the built-in course comes back)' : ''}.`, async () => {
      try { await api('studio/courses/' + b.dataset.id, {method:'DELETE'}); toast('Unpublished.'); stLoadPublished(); } catch (e) { toast(e.message); } }, 'Unpublish'); },
  async stPeople(b){ try { await api('studio/publishers', {method:b.dataset.m, body:{handle:b.dataset.h}}); IS.people = null; redraw(); toast('Removed.'); } catch (e) { toast(e.message); } }
});
document.addEventListener('input', e => {
  const t = e.target;
  if (t.dataset.stbulk !== undefined && t.id === 'stbulk') { IS.bulk = t.value; return; }
  if (t.dataset.stq !== undefined && t.id === 'stq') { IS.q = t.value; IS.page = 0; clearTimeout(stQTimer); stQTimer = setTimeout(() => { redraw(); const s = $('#stq'); if (s) { s.focus(); s.setSelectionRange(s.value.length, s.value.length); } }, 350); return; }
  if (!t.dataset.sf) return;
  const d = stCur(); if (!d) return;
  const kind = t.dataset.sk || 'text', path = t.dataset.sf;
  setPath(d, path, FMT[kind].in(t.value));
  if (!['text', 'num'].includes(kind)) { d.raw = d.raw || {}; d.raw[path] = t.value; } else if (d.raw) delete d.raw[path];
  const wc = document.querySelector(`[data-wc="${CSS.escape(path)}"]`); if (wc) wc.textContent = stWords(t.value) + ' words';
  if (kind === 'quiz') { const lab = document.querySelector(`label[for="${t.id}"]`); if (lab) lab.textContent = `Quick check (3 questions) · ${parseQs(t.value).qs.length} understood`; }
  touch(d);
});
document.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.act === 'stImport') { const f = t.files[0]; t.value = ''; if (!f) return; if (f.size > 8e6) { IS.importMsg = 'That file is too large.'; redraw(); return; } f.text().then(stImportText); return; }
  if (t.dataset.sf && (t.type === 'radio' || t.tagName === 'SELECT')) { const d = stCur(); if (!d) return; setPath(d, t.dataset.sf, FMT[t.dataset.sk || 'text'].in(t.value)); touch(d); }
});
document.addEventListener('submit', async e => {
  const f = e.target, k = f.dataset.form; if (k !== 'stClaim' && k !== 'stPeople') return; e.preventDefault(); const v = Object.fromEntries(new FormData(f));
  try {
    if (k === 'stClaim') { await api('studio/claim', {method:'POST', body:{code:v.code}}); toast('You are now the site owner and can publish courses.'); }
    else { await api('studio/publishers', {method:'POST', body:{handle:v.handle}}); IS.people = null; toast(`${v.handle} can now publish courses.`); }
    await stMe(true); redraw();
  } catch (err) { toast(err.message); }
});

/* ===================== First-time walkthrough and "what to do next" =====================
   A short tour opens once for new learners (and any time from Help or Settings). Every main screen shows one
   clear next step at the top, so a learner always knows what to do. Edit the TOUR text freely. */
const TOUR = [
  ['Welcome to McLearn Media Learning Headquarters', 'Free courses for exam prep and real-world skills. Everything works on this device, even offline. No account is needed.', 'home'],
  ['1. Choose your goal', 'On Home, pick what you want to accomplish, and we match courses from both divisions. Or open Learn to browse every course. Each course is a clear path of short lessons.', 'home'],
  ['2. Learn one lesson at a time', 'Read or listen to the lesson, look at the worked example, then answer the quick check. Stuck? Ask the AI tutor right under the lesson. When you finish, press Mark lesson complete.', null],
  ['3. Practice and review', 'The Study coach (under Home) plans your study each day: new lessons, practice questions and quick reviews of what you are about to forget. Wrong answers come with an explanation, and the tutor can explain your mistake.', 'coach'],
  ['4. Watch your progress grow', 'Keep a daily streak, earn badges, and collect completion records and projects in your portfolio. Sign in (free, optional) to sync across devices or join a class.', 'achievements'],
  ['You are ready', 'Look for the "Next step" bar at the top of each screen. It always tells you the best thing to do next.', null]
];
const TR = {i:0};
function tourOpen(i){
  TR.i = i || 0; document.querySelectorAll('.modal.tour').forEach(m => m.remove());
  const [h, t, go] = TOUR[TR.i], last = TR.i === TOUR.length - 1, m = document.createElement('div'); m.className = 'modal tour';
  m.innerHTML = `<div role="dialog" aria-modal="true" aria-labelledby="tourh"><p class="tiny muted" style="margin:0">Quick tour · ${TR.i + 1} of ${TOUR.length}</p><h2 id="tourh">${esc(h)}</h2><p>${esc(t)}</p>
    <div class="tourdots" aria-hidden="true">${TOUR.map((_, k) => `<i class="${k === TR.i ? 'on' : ''}"></i>`).join('')}</div>
    <div class="row"><button class="btn" data-t="next">${last ? 'Start learning' : 'Next'}</button>${TR.i ? '<button class="btn quiet" data-t="back">Back</button>' : ''}${last ? '' : '<button class="btn ghost" data-t="skip">Skip the tour</button>'}${go && !last ? `<a class="link small" href="#${go}" data-t="skip">Show me this screen</a>` : ''}</div></div>`;
  const close = () => { m.remove(); document.removeEventListener('keydown', key); S.tourDone = true; save(); };
  const key = e => { if (e.key === 'Escape') close(); };
  m.addEventListener('click', e => { const b = e.target.closest('[data-t]'); if (!b) return; const t = b.dataset.t;
    if (t === 'next') { if (last) { close(); if (!prog(courses[0].id).started && !S.activity.length) location.hash = 'explore'; } else { document.removeEventListener('keydown', key); tourOpen(TR.i + 1); } }
    if (t === 'back') { document.removeEventListener('keydown', key); tourOpen(TR.i - 1); } if (t === 'skip') close(); });
  document.addEventListener('keydown', key); document.body.appendChild(m); m.querySelector('[data-t=next]').focus();
}
A.tour = () => tourOpen(0);
setTimeout(() => { if (!S.tourDone && !S.activity.length && /^(#home|#explore)?$/.test(location.hash) && !document.querySelector('.modal')) tourOpen(0); }, 700);

/* ---------- Next step: one clear action for the current screen ---------- */
function nextStep(){
  const h = decodeURIComponent(location.hash.slice(1)) || 'home'; let m;
  const r = recommend(), due = typeof dueCount === 'function' ? dueCount() : 0, last = byId(S.lastCourse);
  const general = () => {
    if (!S.aim && !S.interests.length && !courses.some(c => prog(c.id).started)) return ['Start by choosing what you want to accomplish. We will match courses from both divisions.', h === 'home' ? '#aimh' : '#home', 'Choose my goal'];
    if (!S.activity.length && !courses.some(c => prog(c.id).started)) return ['Choose your first course. Most learners start with the course closest to their next test or goal.', '#explore', 'Explore courses'];
    if (due >= 10) return [`You have ${due} review items due. A quick review keeps what you learned.`, '#review', 'Start review'];
    if (r && !r.practice) return [`${prog(r.c.id).started ? 'Continue' : 'Start'} ${r.c.title}: Lesson ${r.i + 1}, ${r.c.lessons[r.i] ? r.c.lessons[r.i].title : ''}.`, `#lesson-${r.c.slug}-${r.i}`, prog(r.c.id).started ? 'Continue' : 'Start'];
    if (r && r.practice) return [`Practice ${r.c.title} to lock in what you learned.`, `#practice-${r.c.slug}`, 'Practice'];
    if (due) return [`You have ${due} review item${due === 1 ? '' : 's'} due.`, '#review', 'Review now'];
    return ['Pick a new course or take a practice exam to stay sharp.', '#explore', 'Explore courses'];
  };
  if ((m = h.match(/^lesson-(.+)-(\d+)$/)) && bySlug(m[1])) { const c = bySlug(m[1]), i = +m[2], l = c.lessons[i];
    if (!l) return null;
    if (!done(c, i)) return [`Read this lesson${l.quiz && l.quiz.length ? ', answer the quick check' : ''}, then press Mark lesson complete at the bottom.`, '#qc', l.quiz && l.quiz.length ? 'Go to the quick check' : null];
    return i + 1 < c.lessons.length ? [`Lesson complete. Next: Lesson ${i + 2}, ${c.lessons[i + 1].title}.`, `#lesson-${c.slug}-${i + 1}`, 'Next lesson'] : ['You finished the last lesson. Now test yourself with practice.', `#practice-${c.slug}`, 'Practice this course']; }
  if ((m = h.match(/^course-(.+)$/)) && bySlug(m[1])) { const c = bySlug(m[1]), n = nextLesson(c);
    if (n === null) return isDone(c) ? [`You finished every lesson. ${EXAMS[c.id] ? 'Take a full timed practice exam' : 'Take the final practice test'}, then claim your completion record.`, `#certificate-${c.slug}`, 'My completion record'] : null;
    return [prog(c.id).started ? `Pick up where you left off: Lesson ${n + 1}, ${c.lessons[n].title}.` : 'Start with Lesson 1. Each lesson takes about 15 to 25 minutes.', `#lesson-${c.slug}-${n}`, prog(c.id).started ? 'Continue' : 'Start lesson 1']; }
  if ((m = h.match(/^practice-(.+)$/))) { if (P && P.exam && !P.done) return null; if (P && P.done && P.missed.length) return ['Review the questions you missed below, then retry them. Missed questions also come back in your daily review.', null, null]; if (P && P.done) return general(); return ['Answer, then read the explanation, even when you are right.', null, null]; }
  if (/^(tutor|voicequiz|professor|cards|diagnostic|guide|completion record)-/.test(h)) return null;
  if (h === 'coach') return due ? [`Start with your ${due} review item${due === 1 ? '' : 's'}, then do today's lesson.`, '#review', 'Start review'] : general();
  if (h === 'portfolio') return S.projects.length ? general() : ['Save your work from any lesson\'s "Apply it" task to build your portfolio.', last ? `#course-${last.slug}` : '#explore', last ? 'Open my course' : 'Explore courses'];
  if (h === 'account' && !signedIn()) return ['An account is optional. Create one only if you want to sync devices or join a group or class.', null, null];
  if (/^(cert|p|join|group)\//.test(h) || ['terms', 'privacy', 'studio', 'preferences', 'help', 'request'].includes(h)) return null;
  return general();
}
AFTER.push(() => {
  const main = $('#main'); if (!main || main.querySelector('.nextstep')) return; const n = nextStep(); if (!n) return;
  const [t, href, label] = n;
  main.insertAdjacentHTML('afterbegin', `<div class="nextstep noprint" role="note"><span><b>Next step:</b> ${esc(t)}</span>${href && label ? (href.startsWith('#') && href.length > 1 && !href.startsWith('#qc') && href !== '#aimh' ? `<a class="btn sm" href="${esc(href)}">${esc(label)}</a>` : `<a class="btn sm quiet" href="${esc(href)}" data-act="jump" data-id="${esc(href.slice(1))}">${esc(label)}</a>`) : ''}</div>`);
});
/* Help and Settings: replay the tour */
AFTER.push(() => { if (!/^#(help|preferences)$/.test(location.hash) || document.getElementById('tourbtn')) return; const h1 = $('#main h1');
  if (h1) h1.insertAdjacentHTML('afterend', '<p id="tourbtn" class="noprint"><button class="btn sm quiet" data-act="tour">Take the quick tour</button></p>'); });

/* ===================== Price comparison line (prices.js) =====================
   ONE place to edit every price shown on course pages. Each course page shows one short line:
     "Typical paid prep for this exam: <typical>. McLearn: <our price>."
   To update a figure, edit the text below and rebuild. To hide a course's line, delete its entry.
   Rules: only use figures from a real source (keep the source in the comment beside it), never name
   other companies on the page, never say McLearn is accredited or equal to paid programs.

   McLEARN_PRICE: what McLearn charges. Today everything is free. When paid tiers start, change
   'default' (for example 'Included in Plus') and/or set one course in 'course' (for example
   praxis5358:'$9 a month, or included in Pro'). Nothing else needs to change. */
const PRICES_AS_OF = 'Dec 2026';
const MCLEARN_PRICE = { default: 'Free', course: {} };

const PREP_PRICES = {
  /* Praxis: ETS's own store lists its partner's 4-month course at $180 to $240 (praxis.ets.org/5900001100.html);
     a leading Praxis subscription is $49.99 a month (240tutoring.com/how-much-is-240-tutoring/). Checked Dec 2026. */
  praxis5358: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5412: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5362: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5355: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis_plt: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5752: 'about $50 a month, or $180 to $240 for a 4-month online course',
  praxis5205: 'about $50 a month, or $180 to $240 for a 4-month online course',
  /* Foundations of Reading 890: $49.99 a month (mometrix.com 890 courses), $49 a month (prepsaret.com),
     $35 for 30 days or $70 for 90 days (listed on uwm.edu/education/students/foundations-of-reading-test/). */
  for890: 'about $35 to $50 a month',
  /* ACT: self-paced $129 to $299 and live online $599 to $949 (prepmaven.com Kaplan ACT review, Sept 2026;
     brighterly.com/blog/best-act-prep-courses/, June 2026; topconsumerreviews.com ACT comparison). */
  act: 'about $130 to $300 for a self-paced online course, and about $600 to $950 for live online classes',
  /* Digital SAT: self-paced $199 to $299, live online $799 to $949 (kaptest.com/sat/best-sat-prep-courses, Oct 2026;
     thetestadvantage.com/blog/kaplan-vs-princeton-review-sat). */
  sat: 'about $200 to $300 for a self-paced online course, and about $800 to $950 for live online classes',
  /* WorkKeys / NCRC: community college prep classes, e.g. $375 (allegany.edu 2024 catalog) and $70 (waynecc.edu);
     some colleges offer it free (abtech.edu/NCRC). Test fees ($36 to $45) are separate. */
  workkeys: 'about $70 to $375 for a community college prep class (the test fee is separate)'
  /* The six McLearn Originals have no line: paid courses on these topics vary too widely for one honest figure. */
};

function priceLine(c){
  const typical = PREP_PRICES[c.id]; if (!typical) return '';
  const ours = MCLEARN_PRICE.course[c.id] || MCLEARN_PRICE.default;
  const what = c.division === 'academic' ? 'prep for this exam' : 'courses like this';
  return `<p class="pricecmp small" style="margin:12px 0;padding:10px 14px;border-left:4px solid var(--brand);background:var(--paper);border-radius:8px">
    <b>Typical paid ${what}:</b> ${esc(typical)}. <b>McLearn: ${esc(ours)}.</b>
    <span class="muted tiny">Prices found online as of ${esc(PRICES_AS_OF)}; they change often.</span></p>`;
}
const _coursePrice = V.course;
V.course = c => { const html = _coursePrice(c), line = priceLine(c); if (!line) return html;
  /* right after the course header card (its facts list closes it) */
  const f = html.indexOf('<dl class="facts">'), e = f < 0 ? -1 : html.indexOf('</dl></div>', f);
  return e < 0 ? html + line : html.slice(0, e + 11) + line + html.slice(e + 11); };

if (typeof ES === 'object' && typeof ES_PATTERNS === 'object') {
  Object.assign(ES, { 'Typical paid prep for this exam:': 'Precio típico de la preparación pagada para este examen:', 'McLearn: Free.': 'McLearn: gratis.' });
  ES_PATTERNS.push([/^Prices found online as of (.+); they change often\.$/, (m, a) => `Precios encontrados en internet en ${a.replace('Dec', 'dic.')}; cambian a menudo.`]);
}

/* ===================== Visual layer (art.js) =====================
   Original McLearn Media artwork: course covers, the dashboard picture, progress rings,
   readiness gauge, mastery charts and stat icons. Everything is hand-made SVG and CSS:
   no images to download, no outside services, works offline. Styles: source/premium.css.
   To give a new course its own cover, add an entry to COVERS keyed by the course id;
   courses without one get a cover generated from their division and title. */

Object.assign(I, {
  book:'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21a2 2 0 0 1 2-2h13v2"/><path d="M8 7h7"/>',
  clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
  flag:'<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>',
  flame:'<path d="M12 3c1 3 5 5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 1.5 1 2.5 2 2.5-1-3 0-6 1-8z"/>',
  check:'<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
  spark:'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
  trophy:'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9 17h6"/>',
  brain:'<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3h1V4z"/><path d="M15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3h-1V4z"/>',
  sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'
});

/* ---------- Course covers ---------- */
const W = 'fill="#fff"', WS = 'fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round"';
const COVERS = {
  praxis5358:{c:['#2a2466','#6b4fd8'], a:'#ffd36e', code:'Praxis 5358', art:a => `
    <g ${WS} stroke-width="2" opacity=".55"><path d="M70 150 120 96 178 120 236 62 300 86 350 40"/></g>
    ${[[70,150,5],[120,96,6],[178,120,5],[236,62,7],[300,86,5],[350,40,9]].map(([x,y,r]) => `<circle cx="${x}" cy="${y}" r="${r}" ${W}/>`).join('')}
    <path d="M350 18l5 15 16 1-12 10 4 16-13-9-13 9 4-16-12-10 16-1z" fill="${a}"/>
    ${[[40,40],[96,30],[150,52],[208,26],[270,150],[330,140],[380,110],[30,110]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="1.8" ${W} opacity=".7"/>`).join('')}`},
  praxis5412:{c:['#0d3b4f','#1f8a8a'], a:'#ffcf73', code:'Praxis 5412', art:a => `
    <path d="M150 170V96l60-36 60 36v74z" ${W} opacity=".16"/><path d="M150 96l60-36 60 36" ${WS} stroke-width="3" opacity=".7"/>
    <g ${W} opacity=".5">${[0,1,2].map(i => `<rect x="${166 + i * 30}" y="108" width="16" height="22" rx="3"/>`).join('')}<rect x="196" y="140" width="28" height="30" rx="14"/></g>
    <g transform="translate(318 66)"><circle r="34" ${WS} stroke-width="2.5" opacity=".7"/><path d="M0-26 8 0 0 26-8 0z" fill="${a}"/><path d="M0 26-8 0" fill="#fff" opacity=".5"/>
    <path d="M-26 0h-6M32 0h-6M0-32v6" ${WS} stroke-width="2.5" opacity=".7"/></g>
    <path d="M210 60V30h26l-7 7 7 7h-26" fill="${a}"/>`},
  praxis5362:{c:['#9c2f2a','#f08a4b'], a:'#ffe08a', code:'Praxis 5362', art:a => `
    <path d="M110 40h120a18 18 0 0 1 18 18v44a18 18 0 0 1-18 18h-70l-30 26v-26h-20a18 18 0 0 1-18-18V58a18 18 0 0 1 18-18z" ${W} opacity=".22"/>
    <path d="M220 86h110a16 16 0 0 1 16 16v38a16 16 0 0 1-16 16h-12v22l-26-22h-72a16 16 0 0 1-16-16v-38a16 16 0 0 1 16-16z" fill="${a}" opacity=".9"/>
    <text x="150" y="94" font-family="Georgia,serif" font-size="38" ${W}>Aa</text>
    <text x="246" y="136" font-family="Georgia,serif" font-size="30" fill="#7a2620">¡Hola!</text>
    <g ${W} opacity=".55"><circle cx="60" cy="150" r="5"/><circle cx="78" cy="150" r="5"/><circle cx="96" cy="150" r="5"/></g>`},
  praxis5355:{c:['#164a3c','#3f9b78'], a:'#ffd88a', code:'Praxis 5355', art:a => `
    <g ${WS} stroke-width="3" opacity=".75"><circle cx="150" cy="92" r="40"/><circle cx="200" cy="92" r="40"/><circle cx="175" cy="132" r="40"/></g>
    <circle cx="175" cy="105" r="10" fill="${a}"/>
    <g ${W} opacity=".35"><rect x="262" y="140" width="40" height="30" rx="4"/><rect x="302" y="110" width="40" height="60" rx="4"/><rect x="342" y="80" width="40" height="90" rx="4"/></g>
    <path d="M270 128l26-24 34-28 34-22" ${WS} stroke-width="2.5" stroke-dasharray="2 8"/><path d="M362 46l10 6-8 9" ${WS} stroke-width="2.5"/>`},
  for890:{c:['#7a3412','#e0913a'], a:'#fff1c9', code:'Test 890', art:a => `
    <path d="M110 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" ${W} opacity=".9"/><path d="M200 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" fill="${a}"/>
    <path d="M200 62v88" stroke="#7a3412" stroke-width="2" opacity=".4"/>
    <g stroke="#7a3412" stroke-width="3" stroke-linecap="round" opacity=".35"><path d="M124 82h60M124 98h52M124 114h60M214 82h60M214 98h48M214 114h56"/></g>
    ${[['A',56,62,'#fff'],['b',40,118,a],['c',336,54,a],['D',352,120,'#fff']].map(([t,x,y,f]) => `<g transform="translate(${x} ${y})"><rect width="34" height="34" rx="8" fill="${f}" opacity=".95"/><text x="17" y="25" text-anchor="middle" font-family="Georgia,serif" font-size="22" fill="#7a3412">${t}</text></g>`).join('')}`},
  praxis_plt:{c:['#4b1d52','#b5487a'], a:'#ffd36e', code:'PLT', art:a => `
    <rect x="70" y="44" width="180" height="110" rx="10" ${W} opacity=".16"/><rect x="70" y="44" width="180" height="110" rx="10" ${WS} stroke-width="3" opacity=".6"/>
    <g ${WS} stroke-width="3" opacity=".7"><path d="M92 76h80M92 98h120M92 120h64"/><path d="M182 124l12 12 22-26"/></g>
    <g transform="translate(316 92)"><circle cy="-10" r="34" fill="${a}"/><path d="M-12 26h24M-9 36h18" ${WS} stroke-width="4"/><path d="M-8 6l8-14 8 14" fill="none" stroke="#4b1d52" stroke-width="3" stroke-linejoin="round"/>
    <path d="M-50-40l-10-8M50-40l10-8M-56 0h-12M56 0h12" ${WS} stroke-width="3" opacity=".7"/></g>`},
  praxis5752:{c:['#1c3a6b','#3aa0c8'], a:'#ffd36e', code:'Core 5752', art:a => `
    <g transform="rotate(-24 200 100)"><rect x="70" y="86" width="220" height="30" rx="4" ${W} opacity=".9"/><g stroke="#1c3a6b" stroke-width="2" opacity=".5">${[...Array(21)].map((_, i) => `<path d="M${80 + i * 10} 86v${i % 5 ? 8 : 14}"/>`).join('')}</g></g>
    <g transform="rotate(30 300 90)"><rect x="236" y="80" width="130" height="20" rx="3" fill="${a}"/><path d="M366 80l22 10-22 10z" fill="#ffe9c4"/><rect x="226" y="80" width="12" height="20" rx="3" fill="#ff9c8a"/></g>
    <text x="48" y="60" font-family="Georgia,serif" font-size="34" ${W} opacity=".8">∑</text><text x="330" y="176" font-family="Georgia,serif" font-size="28" ${W} opacity=".7">¾</text>
    <text x="60" y="176" font-family="Georgia,serif" font-size="26" ${W} opacity=".6">x²</text>`},
  praxis5205:{c:['#1f4d2e','#58a65c'], a:'#ffe08a', code:'Praxis 5205', art:a => `
    <path d="M90 150c28-10 56-10 84 0V70c-28-10-56-10-84 0z" ${W} opacity=".85"/><path d="M174 150c28-10 56-10 84 0V70c-28-10-56-10-84 0z" ${W} opacity=".6"/>
    <g transform="translate(290 82)"><circle r="36" ${WS} stroke-width="8" stroke="${a}"/><circle r="36" fill="#fff" opacity=".18"/><path d="M26 26l34 34" stroke="${a}" stroke-width="12" stroke-linecap="round"/></g>
    <text x="276" y="92" font-family="Georgia,serif" font-size="26" ${W}>ab</text>`},
  nbpts_ens:{c:['#3b1f5c','#8a5cc2'], a:'#ffd36e', code:'NB ENS', art:a => `
    <g transform="translate(110 100)"><circle r="56" ${W} opacity=".9"/><path d="M0-40l11 24 26 3-19 18 5 26-23-13-23 13 5-26-19-18 26-3z" fill="${a}"/></g>
    <g transform="translate(250 60)" opacity=".85">${[0,1,2].map(i => `<rect x="${i * 44}" y="${70 - i * 24}" width="34" height="${30 + i * 24}" rx="4" ${W} opacity="${.6 + i * .15}"/>`).join('')}</g>
    <text x="232" y="48" font-family="Georgia,serif" font-size="24" ${W} opacity=".75">I–XII</text>`},
  workkeys:{c:['#12404a','#2a9d8f'], a:'#ffd166', code:'WorkKeys', art:a => `
    <g transform="translate(70 70)"><rect width="150" height="96" rx="8" ${W} opacity=".9"/>${[22,46,34,64,52].map((h, i) => `<rect x="${16 + i * 26}" y="${84 - h}" width="16" height="${h}" fill="${i === 3 ? a : '#2a9d8f'}" opacity="${i === 3 ? 1 : .75}"/>`).join('')}</g>
    <g transform="translate(300 98)"><circle r="44" fill="${a}"/><circle r="32" fill="none" stroke="#12404a" stroke-width="3" opacity=".5"/><path d="M-14 2l10 10 20-22" fill="none" stroke="#12404a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-26 38l-8 34 22-12 12 22 6-40" fill="#fff" opacity=".75"/></g>
    <text x="250" y="40" font-family="Georgia,serif" font-size="24" ${W} opacity=".7">3–7</text>`},
  act:{c:['#7d1424','#e0553b'], a:'#ffd36e', code:'ACT', art:a => `
    <g transform="translate(300 100)">${[70,52,34,16].map((r, i) => `<circle r="${r}" fill="${i % 2 ? '#fff' : 'none'}" ${i % 2 ? 'opacity=".2"' : `${WS} stroke-width="3" opacity=".7"`}/>`).join('')}<circle r="8" fill="${a}"/>
    <path d="M-6 6 70-70" ${WS} stroke-width="4"/><path d="M58-74l14 2 2 14" ${WS} stroke-width="4"/></g>
    ${[0,1,2,3].map(r => `<g>${['A','B','C','D'].map((t, k) => `<circle cx="${60 + k * 30}" cy="${52 + r * 32}" r="10" ${(r + k) % 3 === 1 ? `fill="${a}"` : `${WS} stroke-width="2" opacity=".7"`}/>`).join('')}</g>`).join('')}`},
  sat:{c:['#16205e','#3d5bd9'], a:'#7ee0c3', code:'Digital SAT', art:a => `
    <rect x="96" y="32" width="208" height="140" rx="14" ${W} opacity=".14"/><rect x="96" y="32" width="208" height="140" rx="14" ${WS} stroke-width="3" opacity=".7"/>
    <g ${WS} stroke-width="2" opacity=".35"><path d="M120 140h160M120 110h160M120 80h160"/></g>
    <path d="M120 140l36-22 30 10 36-38 28 8 30-36" fill="none" stroke="${a}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
    ${[[156,118],[186,128],[222,90],[250,98],[280,62]].map(([x,y]) => `<circle cx="${x}" cy="${y}" r="5" ${W}/>`).join('')}
    <g ${W} opacity=".6"><circle cx="50" cy="60" r="10"/><circle cx="350" cy="150" r="14"/><circle cx="356" cy="52" r="6"/></g>`},
  entrepreneurship:{c:['#0e4d3a','#25a56f'], a:'#ffd36e', code:'McLearn Original', art:a => `
    <rect x="70" y="96" width="150" height="76" rx="4" ${W} opacity=".2"/><path d="M62 76h166l-10 26H72z" fill="${a}"/>
    <g fill="#0e4d3a" opacity=".25">${[0,1,2,3,4].map(i => `<path d="M${72 + i * 30} 76h15l-3 26h-12z"/>`).join('')}</g>
    <rect x="128" y="120" width="34" height="52" rx="3" ${W} opacity=".7"/><rect x="82" y="112" width="34" height="28" rx="3" ${W} opacity=".5"/><rect x="174" y="112" width="34" height="28" rx="3" ${W} opacity=".5"/>
    <g ${W} opacity=".85"><rect x="262" y="130" width="22" height="40" rx="3"/><rect x="294" y="108" width="22" height="62" rx="3"/><rect x="326" y="80" width="22" height="90" rx="3"/></g>
    <path d="M256 110 300 76l22 14 44-50" ${WS} stroke-width="4"/><path d="M350 38h18v18" ${WS} stroke-width="4"/>`},
  filmmaking:{c:['#1b1420','#8e2b46'], a:'#ffcf73', code:'McLearn Original', art:a => `
    <path d="M330 0 210 200h-90L300 0z" fill="${a}" opacity=".14"/>
    <g transform="translate(96 70)"><rect y="30" width="150" height="90" rx="8" ${W} opacity=".92"/><g transform="rotate(-14)"><rect width="150" height="26" rx="5" fill="${a}"/>
    <g fill="#1b1420">${[0,1,2,3,4].map(i => `<path d="M${10 + i * 30} 0h14l-10 26H0z" transform="translate(6 0)"/>`).join('')}</g></g>
    <g stroke="#1b1420" stroke-width="3" opacity=".35"><path d="M16 56h118M16 76h80M16 96h100"/></g></g>
    <g transform="translate(286 118)"><rect width="100" height="56" rx="6" ${W} opacity=".2"/>${[0,1,2,3].map(i => `<rect x="${8 + i * 24}" y="6" width="14" height="8" rx="2" ${W} opacity=".7"/><rect x="${8 + i * 24}" y="42" width="14" height="8" rx="2" ${W} opacity=".7"/>`).join('')}</g>`},
  music:{c:['#3d1466','#c23fa3'], a:'#7ee0e8', code:'McLearn Original', art:a => `
    <g transform="translate(0 70)" fill="#fff" opacity=".9">${[...Array(36)].map((_, i) => { const h = 8 + Math.abs(Math.sin(i * .55) * 34 + Math.sin(i * 1.7) * 12); return `<rect x="${28 + i * 10}" y="${-h / 2}" width="5" height="${h}" rx="2.5" ${i > 12 && i < 24 ? `fill="${a}"` : ''}/>`; }).join('')}</g>
    <g transform="translate(60 128)"><rect width="280" height="52" rx="6" ${W}/>${[...Array(13)].map((_, i) => `<path d="M${i * 21.5} 0v52" stroke="#3d1466" stroke-width="1.5" opacity=".35"/>`).join('')}
    <g fill="#3d1466">${[1,2,4,5,6,8,9,11,12].map(i => `<rect x="${i * 21.5 - 6}" width="12" height="32" rx="2"/>`).join('')}</g></g>`},
  publishing:{c:['#1d2b4f','#b0573a'], a:'#ffd9a0', code:'McLearn Original', art:a => `
    <g><rect x="80" y="140" width="150" height="24" rx="4" ${W} opacity=".9"/><rect x="92" y="116" width="128" height="24" rx="4" fill="${a}"/><rect x="74" y="92" width="140" height="24" rx="4" ${W} opacity=".55"/>
    <g stroke="#1d2b4f" stroke-width="2" opacity=".3"><path d="M100 152h90M110 128h70M90 104h80"/></g></g>
    <g transform="translate(296 118) rotate(32)"><path d="M0-96c26 22 30 60 10 92L0 8l-10-12c-20-32-16-70 10-92z" ${W} opacity=".92"/><path d="M0-80V0" stroke="#1d2b4f" stroke-width="2" opacity=".4"/><path d="M-4 8 0 30 4 8" fill="${a}"/></g>
    <path d="M250 172c20-10 40 6 60-4s30-8 50 0" ${WS} stroke-width="3" opacity=".6"/>`},
  ai:{c:['#0b1a3a','#1d8fb0'], a:'#8ef0d0', code:'McLearn Original', art:a => { const L = [[[90,50],[90,100],[90,150]],[[180,36],[180,82],[180,128],[180,170]],[[270,60],[270,140]],[[340,100]]];
    let s = '<g stroke="#fff" stroke-width="1.5" opacity=".35">'; for (let i = 0; i < L.length - 1; i++) L[i].forEach(p => L[i + 1].forEach(q => { s += `<path d="M${p[0]} ${p[1]}L${q[0]} ${q[1]}"/>`; })); s += '</g>';
    return s + L.map((col, i) => col.map(([x, y], k) => `<circle cx="${x}" cy="${y}" r="${i === 3 ? 16 : 10}" ${i === 3 || (i + k) % 3 === 0 ? `fill="${a}"` : W}/>`).join('')).join('')
      + `<g ${W} opacity=".5"><rect x="26" y="40" width="30" height="6" rx="3"/><rect x="26" y="96" width="22" height="6" rx="3"/><rect x="26" y="146" width="30" height="6" rx="3"/></g>`; }},
  leadership:{c:['#5a2a10','#d68a2e'], a:'#fff1c9', code:'McLearn Original', art:a => `
    <path d="M30 180 140 70l46 46 54-74 140 138z" ${W} opacity=".22"/><path d="M200 70 240 42l32 44" fill="${a}" opacity=".9"/>
    <path d="M240 42V8" ${WS} stroke-width="3"/><path d="M240 8h34l-8 9 8 9h-34" fill="${a}"/>
    <path d="M70 180c30-30 70-20 90-46s60-30 80-92" ${WS} stroke-width="3" stroke-dasharray="3 9"/>
    ${[[96,170],[150,140],[200,110]].map(([x,y], i) => `<g transform="translate(${x} ${y})"><circle cy="-14" r="7" ${W}/><path d="M-10 6c0-10 4-14 10-14s10 4 10 14z" ${W}/></g>`).join('')}`}
};
function hashN(s){ let h = 7; for (const ch of String(s)) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return h; }
const FALLBACK = [['#2a2466','#6b4fd8'],['#0d3b4f','#1f8a8a'],['#7a3412','#e0913a'],['#164a3c','#3f9b78'],['#1c3a6b','#3aa0c8']];
function coverFor(c){
  const k = COVERS[c.id]; if (k) return k;
  const pal = FALLBACK[hashN(c.id) % FALLBACK.length], acad = c.division === 'academic', m = /^(Praxis [0-9]+|[A-Z]{2,}[^:]*?)(?::|\s\()/.exec(c.title || '');
  return {c:pal, a:'#ffd36e', code: acad ? (m ? m[1] : 'Exam prep') : 'McLearn Original', art:a => `
    <path d="M120 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" ${W} opacity=".85"/><path d="M210 150c30-12 60-12 90 0V62c-30-12-60-12-90 0z" ${W} opacity=".55"/>
    <path d="M330 40l6 18 18 2-14 11 5 18-15-10-15 10 5-18-14-11 18-2z" fill="${a}"/>`};
}
/* The art is decorative (the course title is always printed beside it), so it is hidden from screen readers. */
function cover(c, size){
  const k = coverFor(c);
  return `<div class="cover ${size || ''}" style="--c1:${k.c[0]};--c2:${k.c[1]}" aria-hidden="true"><svg viewBox="0 0 400 200" preserveAspectRatio="${size === 'wide' ? 'xMaxYMid meet' : 'xMidYMid slice'}" focusable="false">${k.art(k.a)}</svg><span class="cover-code">${esc(k.code)}</span></div>`;
}

/* ---------- Charts ---------- */
/* Progress ring: role=img with a spoken label. */
function ring(p, label, size){
  const r = 26, C = +(2 * Math.PI * r).toFixed(1), v = Math.max(0, Math.min(100, p || 0));
  return `<svg class="ring ${size || ''}" viewBox="0 0 64 64" role="img" aria-label="${esc(label || v + '% complete')}"><circle class="trk" cx="32" cy="32" r="${r}"/>
  <circle class="val" cx="32" cy="32" r="${r}" style="--full:${C};stroke-dasharray:${C};stroke-dashoffset:${(C * (1 - v / 100)).toFixed(1)}" transform="rotate(-90 32 32)"/>
  <text x="32" y="37" text-anchor="middle">${v}%</text></svg>`;
}
/* Readiness gauge: a half dial from 0 to 100% with the likely range shaded and the target marked. */
function gauge(lo, hi){
  const pt = (v, r) => { const a = Math.PI * (1 - v / 100); return [(100 + r * Math.cos(a)).toFixed(1), (100 - r * Math.sin(a)).toFixed(1)]; };
  const arc = (a, b, r) => { const [x1, y1] = pt(a, r), [x2, y2] = pt(b, r); return `M${x1} ${y1}A${r} ${r} 0 0 1 ${x2} ${y2}`; };
  const T = typeof TARGET === 'number' ? TARGET : 70, Cl = typeof CLOSE === 'number' ? CLOSE : 60, [tx1, ty1] = pt(T, 64), [tx2, ty2] = pt(T, 96);
  return `<svg class="gauge" viewBox="0 0 200 116" role="img" aria-label="Likely range ${lo} to ${hi} percent. Target ${T} percent.">
  <path class="g-low" d="${arc(0, Cl, 80)}"/><path class="g-mid" d="${arc(Cl, T, 80)}"/><path class="g-good" d="${arc(T, 100, 80)}"/>
  <path class="g-range" d="${arc(lo, Math.max(lo + 1, hi), 80)}"/>
  <path class="g-tgt" d="M${tx1} ${ty1}L${tx2} ${ty2}"/>
  <text x="100" y="92" text-anchor="middle" class="g-big">${lo}–${hi}%</text><text x="100" y="110" text-anchor="middle" class="g-small">likely range · target ${T}%</text></svg>`;
}
/* Horizontal mastery bars per test category. */
function masteryChart(rows){
  const T = typeof TARGET === 'number' ? TARGET : 70;
  return `<div class="mbars" role="img" aria-label="Accuracy by category. ${rows.map(r => `${r.label}: ${r.acc === null ? 'not practiced yet' : r.acc + '%'}`).join('. ')}">
  ${rows.map(r => `<div class="mb"><span class="mb-l">${esc(r.label)}</span><span class="mb-t"><i class="${r.acc === null ? '' : r.acc >= T ? 'good' : r.acc >= T - 10 ? 'mid' : 'low'}" style="width:${r.acc || 0}%"></i><b style="left:${T}%"></b></span><span class="mb-v">${r.acc === null ? '–' : r.acc + '%'}</span></div>`).join('')}</div>`;
}

/* ---------- Dashboard picture ---------- */
const HERO = `<svg class="heroart" viewBox="0 0 440 300" role="img" aria-label="Illustration of the McLearn Media learning headquarters: an academic wing and an originals wing joined by a central tower, with a path leading to the door">
<defs><linearGradient id="hqSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky1)"/><stop offset="1" stop-color="var(--sky2)"/></linearGradient>
<linearGradient id="hqTower" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--brand)"/><stop offset="1" stop-color="var(--brand-deep)"/></linearGradient></defs>
<rect x="8" y="8" width="424" height="284" rx="28" fill="url(#hqSky)"/>
<circle cx="350" cy="74" r="30" fill="var(--sun)"/><circle cx="350" cy="74" r="44" fill="var(--sun)" opacity=".25"/>
<g fill="var(--paper)" opacity=".85"><path d="M64 70a16 16 0 0 1 30-6 12 12 0 0 1 18 10H52a12 12 0 0 1 12-4z"/><path d="M262 48a12 12 0 0 1 22-4 9 9 0 0 1 14 8h-44a9 9 0 0 1 8-4z"/></g>
<path d="M8 220c70-24 150-26 214-10s140 14 210-8v62a28 28 0 0 1-28 28H36a28 28 0 0 1-28-28z" fill="var(--hill)"/>
<g><rect x="40" y="134" width="124" height="92" rx="8" fill="var(--brand)"/><path d="M34 138l68-30 68 30z" fill="var(--brand-deep)"/>
<g fill="var(--win)">${[0,1,2,3].map(i => [0,1].map(j => `<rect x="${54 + i * 26}" y="${150 + j * 30}" width="16" height="20" rx="3"/>`).join('')).join('')}</g></g>
<g><rect x="276" y="134" width="124" height="92" rx="8" fill="var(--sage)"/><path d="M270 138l68-30 68 30z" fill="var(--sage-deep)"/>
<g fill="var(--win)">${[0,1,2,3].map(i => [0,1].map(j => `<rect x="${290 + i * 26}" y="${150 + j * 30}" width="16" height="20" rx="3"/>`).join('')).join('')}</g></g>
<rect x="160" y="66" width="120" height="164" rx="10" fill="url(#hqTower)"/>
<path d="M220 66V30" stroke="var(--ink)" stroke-width="3"/><path d="M220 30h34l-9 9 9 9h-34z" fill="var(--gold)"/>
<circle cx="220" cy="98" r="18" fill="var(--paper)"/><text x="220" y="106" text-anchor="middle" font-family="Fraunces Variable,Georgia,serif" font-size="22" font-weight="700" fill="var(--brand)">M</text>
<g fill="var(--win)">${[0,1,2].map(i => [0,1].map(j => `<rect x="${178 + i * 30}" y="${128 + j * 30}" width="20" height="20" rx="3"/>`).join('')).join('')}</g>
<rect x="202" y="190" width="36" height="40" rx="18" fill="var(--paper)"/>
<path d="M220 230c-6 18-40 28-36 62h72c4-34-30-44-36-62z" fill="var(--path)"/>
<g fill="var(--sage-deep)"><circle cx="30" cy="214" r="14"/><circle cx="418" cy="212" r="16"/><circle cx="252" cy="246" r="7"/></g>
<g font-family="Inter Variable,system-ui,sans-serif" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle"><text x="102" y="250">Academic</text><text x="338" y="250">Originals</text></g>
<g fill="var(--gold)"><path d="M120 40l3 8 8 1-6 5 2 8-7-5-7 5 2-8-6-5 8-1z"/><circle cx="160" cy="28" r="3"/><circle cx="300" cy="104" r="2.5"/></g>
</svg>`;

/* ---------- Put the artwork on the screens ---------- */
const _card = card;
card = c => { const html = _card(c), p = cpct(c);
  return html.replace('<article class="card">', `<article class="card has-cover">${cover(c)}<div class="card-body">`)
    .replace(/<div class="meter"[\s\S]*?<\/div>\s*<div class="meta">/, `<div class="meta">`)
    .replace(/<div class="meta">([\s\S]*?)<\/div>/, (m, inner) => `<div class="meta"><span class="meta-ring">${ring(p, p + '% of ' + c.title + ' complete', 'sm')}</span>${inner.replace(/<span>\d+%<\/span>$/, '')}</div>`)
    .replace(/<\/article>$/, '</div></article>'); };

const _homeArt = V.home;
V.home = () => _homeArt().replace(HQ, HERO).replace('<section class="hero">', '<section class="hero hero-premium">');

const _courseArt = V.course;
V.course = c => _courseArt(c).replace('<div class="band chead">', `<div class="band chead has-cover">${cover(c, 'wide')}`)
  .replace(/<div><dt>Progress<\/dt><dd>(\d+)%[\s\S]*?<\/dd><\/div>/, (m, p) => `<div class="prog-row"><dt>Progress</dt><dd>${ring(+p, p + '% of this course complete', 'lg')}</dd></div>`);

const _divArt = divisionView;
divisionView = d => _divArt(d).replace('<h1 tabindex="-1">', `<div class="divhead ${d === 'academic' ? 'acad' : 'orig'}"><span class="divico" aria-hidden="true">${ico(d)}</span><div><h1 tabindex="-1">`).replace(/(<\/h1>)/, '$1</div></div>');

if (typeof readinessView === 'function') {
  const _ready = readinessView;
  readinessView = c => _ready(c).replace(/<div class="meter" role="img" aria-label="Likely range (\d+) to (\d+) percent">[\s\S]*?<\/i><\/div>/, (m, lo, hi) => gauge(+lo, +hi));
}

if (V.insights) {
  const _ins = V.insights;
  V.insights = () => { let html = _ins();
    if (typeof catGroups !== 'function' || typeof catStats !== 'function') return html;
    courses.filter(c => EXAMS[c.id] && c.full).forEach(c => {
      const mark = `<h2>${esc(c.title)}</h2><p>Mastery by category on the real test</p>`, at = html.indexOf(mark); if (at < 0) return;
      const t = html.indexOf('<table class="stack">', at); if (t < 0) return;
      const rows = catGroups(c).filter(g => g.idx.length).map(g => ({label:g.label, acc:catStats(c, g).acc}));
      html = html.slice(0, t) + masteryChart(rows) + html.slice(t);
    });
    return html; };
}

/* Spanish interface: the visual layer's own words (i18n.js translates them after each screen is drawn). */
if (typeof ES === 'object' && typeof ES_PATTERNS === 'object') {
  Object.assign(ES, {
    'McLearn Original':'Original de McLearn', 'Test 890':'Prueba 890', 'Originals':'Originales', 'Exam prep':'Preparación de exámenes',
    'Illustration of the McLearn Media learning headquarters: an academic wing and an originals wing joined by a central tower, with a path leading to the door':
      'Ilustración del centro de aprendizaje de McLearn Media: un ala académica y un ala de originales unidas por una torre central, con un camino hasta la puerta'
  });
  ES_PATTERNS.push(
    [/^likely range · target (\d+)%$/, (m, a) => `rango probable · meta ${a}%`],
    [/^Likely range (\d+) to (\d+) percent\. Target (\d+) percent\.$/, (m, a, b, c) => `Rango probable: de ${a} a ${b} por ciento. Meta: ${c} por ciento.`],
    [/^(\d+)% of (.+) complete$/, (m, a, b) => `${a}% de ${b === 'this course' ? 'este curso' : b} completado`],
    [/^Accuracy by category\. ([\s\S]*)$/, (m, a) => `Precisión por categoría. ${a.replace(/not practiced yet/g, 'aún sin practicar')}`]
  );
}

/* Icons for the stat tiles, chosen from each tile's label. */
const STAT_ICONS = [[/lesson/i, 'book'], [/time/i, 'clock'], [/question|answer|accuracy/i, 'target'], [/goal/i, 'flag'], [/streak/i, 'flame'], [/memory|review/i, 'brain'], [/course/i, 'academic'], [/exam|score/i, 'trophy']];
function artAfterRender(){
  document.querySelectorAll('#main .stat:not(.iced)').forEach(s => {
    const l = s.querySelector('span'); if (!l) return; const hit = STAT_ICONS.find(([re]) => re.test(l.textContent));
    s.classList.add('iced'); if (hit) s.insertAdjacentHTML('afterbegin', `<span class="stat-ico" aria-hidden="true">${ico(hit[1])}</span>`);
  });
}
const _afterRenderArt = afterRender;
afterRender = function(){ _afterRenderArt.apply(this, arguments); artAfterRender(); };
if (/[?&]arttest\b/.test(location.search)) window.__art = {gauge, masteryChart, ring, cover};  // used by tests/run-art.js only

/* ===================== Readiness score report (report.js) =====================
   A diagnostic report for every exam course, modeled on how official score reports break results down by
   content category. It reuses the readiness estimate in exam.js and the official-outline crosswalk built by
   merge.py (course.crosswalk), and adds:
   - a breakdown by official category, with each category's share of the real test,
   - a ranking of categories by the real-test questions they are likely costing the learner
     (real-test questions in the category x the learner's miss rate there), with a study tip and lesson links,
   - the readiness range (never a single predicted score), labeled as an estimate,
   - the learner's own saved state passing score (the app stores none itself),
   - a copy and print version at #report-<course slug>.
   Nothing here invents a cut score, a scaled-score conversion or an error band: the weights come from EXAMS
   (exam.js) or, for tests split by section (ACT, SAT), from the official ranges written in the crosswalk. */

/* Real-test weight for a crosswalk row on a test whose sections are not split into categories in EXAMS.
   Uses an exact count from the section's rcs list when there is one; otherwise the midpoint of the official
   percent range in the crosswalk's weight text, times the section's real question count. */
function rpSectionWeight(E, row){
  const name = lc(row.bank[0] || ''), secs = E.sections.filter(s => s.match && s.match.some(m => name.startsWith(lc(m))));
  if (!secs.length) return null;
  const optional = secs.some(s => s.optional), total = secs.reduce((n, s) => n + s.count, 0);
  /* Sections split into modules (SAT) each carry their own rcs list, so add the count across them. */
  const rcw = secs.reduce((n, s) => n + ((s.rcs || []).find(([x]) => lc(x) === name) || [0, 0])[1], 0);
  const section = secs[0].name.replace(/, module \d/, '').replace(/ \(optional\)/, '');
  if (rcw) return {w:rcw, optional, section, secTotal:total};
  const m = /(\d+(?:\.\d+)?)(?:\s*-\s*(\d+(?:\.\d+)?))?%/.exec(row.weight || '');
  if (!m) return null;
  const mid = m[2] ? (+m[1] + +m[2]) / 2 : +m[1];
  return {w:total * mid / 100, optional, section, secTotal:total};
}

/* One row per official category: real-test weight, the learner's practice record and the matching lessons. */
function readyRows(c){
  const R = readiness(c); if (!R) return null;
  const E = R.E, X = c.crosswalk, xrows = X ? X.rows.filter(r => !r.group && r.bank && r.bank.length) : [];
  const key = q => lc(q.rc || q.category), stat = idx => {
    const a = idx.filter(i => S.qLast[c.id + ':' + i] !== undefined), right = a.filter(i => S.qLast[c.id + ':' + i] === 1).length;
    return {answered:a.length, right, acc:a.length ? pct(right, a.length) : null}; };
  const lessonsOf = xr => { const L = []; (xr ? xr.topics : []).forEach(t => (t.lessons || []).forEach(i => { if (c.lessons[i] && !L.includes(i)) L.push(i); })); return L; };
  let rows;
  if (E.sections.some(s => s.cats)) {
    const multi = E.sections.filter(s => s.cats && !s.optional).length > 1;
    const cats = E.sections.filter(s => s.cats && !s.optional).flatMap(s => s.cats.map(x => [...x, multi ? s.name : null]));
    rows = cats.map(([label, w, names, section]) => {
      const idx = c.questions.map((q, i) => inCat(q, names) ? i : -1).filter(i => i >= 0);
      const xr = xrows.find(r => r.bank.some(b => names.some(n => lc(n) === lc(b))));
      if (section && !lc(label).startsWith(lc(section.replace(/ \(.*$/, '')))) label = section.replace(/ \(.*$/, '') + ': ' + label;
      return {label, w, section, idx, xr, lessons:lessonsOf(xr), topics:xr ? xr.topics.map(t => t.t) : [], ...stat(idx)};
    });
  } else {
    rows = xrows.map(xr => {
      const sw = rpSectionWeight(E, xr); if (!sw || sw.optional) return null;
      const names = xr.bank.map(lc), idx = c.questions.map((q, i) => names.includes(key(q)) ? i : -1).filter(i => i >= 0);
      return {label:xr.cat, w:sw.w, section:sw.section, secTotal:sw.secTotal, idx, xr, lessons:lessonsOf(xr), topics:xr.topics.map(t => t.t), ...stat(idx)};
    }).filter(Boolean);
  }
  const total = rows.reduce((n, r) => n + r.w, 0) || 1;
  /* Tests scored by section (ACT, SAT, Core, WorkKeys) show each category's share of its own section. */
  rows.forEach(r => { const st = r.section ? (r.secTotal || rows.filter(x => x.section === r.section).reduce((n, x) => n + x.w, 0)) : total;
    r.share = Math.round(r.w / st * 100); r.shareText = r.section && r.share >= 100 ? 'all of ' + r.section.replace(/ \(.*$/, '') : r.section ? `${r.share}% of ${r.section.replace(/ \(.*$/, '')}` : `${r.share}%`; r.measured = r.answered >= CAT_MIN; r.lost = r.measured ? r.w * (100 - r.acc) / 100 : null; });
  const ranked = rows.filter(r => r.measured).sort((a, b) => b.lost - a.lost), unmeasured = rows.filter(r => !r.measured);
  return {R, E, rows, ranked, unmeasured, total};
}

const rpQ = n => n >= 10 ? String(Math.round(n)) : (Math.round(n * 10) / 10).toString(), rpW = n => String(Math.max(1, Math.round(n)));
function rpTip(r){
  if (!r.measured) return `Not measured yet: answer at least ${CAT_MIN} practice questions here (you have ${r.answered}) so this category can be ranked.`;
  if (r.acc < CLOSE) return `Top priority. Re-read the lessons below, write down the rule behind each miss, then practice this category until you reach ${TARGET}%.`;
  if (r.acc < TARGET) return `Close. Retry the questions you missed here, re-read the explanation for each, then practice 15 new ones to push past ${TARGET}%.`;
  return 'Strong. Keep it fresh with daily review so it stays strong on test day.';
}
function rpPracticeBtn(c, r, cls){
  if (!r.idx.length) return '';
  return `<button class="btn sm ${cls || 'quiet'}" data-act="practiceRp" data-c="${c.slug}" data-l="${esc(r.label)}">Practice 15 in this category</button>`;
}
const rpLessons = (c, r, max) => r.lessons.slice(0, max || 4).map(i => `<a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a>`).join('; ');
const rpStateScore = c => (S.passScore || {})[c.id] || {};

/* Short version inside the course's readiness section. */
function readyTeaser(c){
  const D = readyRows(c); if (!D || !D.rows.length) return '';
  const top = D.ranked.filter(r => r.lost > 0).slice(0, 3), max = Math.max(1, ...top.map(r => r.lost));
  return `<h3 id="rp-where">Where your points are going</h3>
    <p class="small">Each official category is ranked by the real-test questions it is likely costing you: the number of questions it has on the real test times the share you are missing in practice. Fix the top one first.</p>
    ${top.length ? `<ol class="rp-rank">${top.map(r => `<li><div class="rp-head"><b>${esc(r.label)}</b> <span class="small muted">· ${r.acc}% correct · about ${rpQ(r.lost)} of ${rpW(r.w)} real-test questions missed</span></div>
      <div class="rp-bar" aria-hidden="true"><i style="width:${Math.max(4, Math.round(r.lost / max * 100))}%"></i></div>
      <p class="small" style="margin:6px 0">${esc(rpTip(r))}</p>${r.lessons.length ? `<p class="small" style="margin:0 0 6px"><b>Lessons:</b> ${rpLessons(c, r, 3)}</p>` : ''}${rpPracticeBtn(c, r)}</li>`).join('')}</ol>`
      : `<div class="empty">${D.ranked.length ? 'No category is losing points in your recent practice. Keep reviewing to hold it there.' : `Answer at least ${CAT_MIN} practice questions in a category to see it ranked here.`}</div>`}
    <div class="row"><a class="btn quiet" href="#report-${c.slug}">Open my full readiness report</a></div>`;
}

/* The full report, printable, at #report-<slug>. */
CV.report = c => {
  const D = readyRows(c);
  if (!D) return `<div class="band"><h1 tabindex="-1">Readiness report</h1><p>This course has no practice exam, so there is no readiness report.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const {R, E} = D, g = R.range, ps = rpStateScore(c), today = fmtDate(new Date().toISOString());
  const statusText = !g ? 'No estimate yet' : g.lo >= TARGET ? 'On track' : g.hi < CLOSE ? 'Not yet' : 'Close';
  const need = [R.answered < READY_MIN ? `answer ${READY_MIN - R.answered} more practice questions` : '', R.full.length ? '' : 'take one timed full-length practice exam'].filter(Boolean);
  const hasState = /^praxis|^for890$/.test(c.id);
  return `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a></p>
  <div class="sech"><div><h1 tabindex="-1">My readiness report</h1><p>${esc(c.title)} · ${esc(S.name || 'Learner')} · ${esc(today)}</p></div>
    <div class="row noprint"><button class="btn" data-act="copyReadyReport" data-c="${c.slug}">Copy my report</button><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note rp-est"><b>Estimate only. This is not an official score.</b> It comes from your practice in this app. Only ${esc(c.publisher || 'the test maker')} can give you an official score.</p>
  <section class="sec band"><h2>Overall</h2>
    <dl class="facts"><div><dt>Status</dt><dd>${esc(statusText)}</dd></div><div><dt>Likely percent correct</dt><dd>${g ? `${g.lo}% to ${g.hi}%` : '–'}</dd></div>
      <div><dt>Practice answers</dt><dd>${R.answered}</dd></div><div><dt>Full-length exams</dt><dd>${R.full.length}</dd></div></dl>
    ${g ? `<p class="small">A range, not a single number, because a few hundred practice answers can't pin a score down exactly. Your result on test day could fall anywhere in it, and a change of a few points between reports is normal and may not mean real progress or loss.</p>`
      : `<p class="small">An estimate needs enough evidence to mean something. To unlock it, ${esc(need.join(' and '))}.</p>`}
    ${hasState ? (ps.score ? `<p class="small"><b>Your passing score:</b> ${esc(ps.state || 'Your state')} requires ${esc(String(ps.score))} (saved by you from the official requirements page). That is a scaled score. It can't be converted exactly from a percent correct, because the conversion changes from one test form to the next, so this report does not predict a scaled score. Aim for the low end of your range to clear ${TARGET}%.</p>`
      : `<p class="small"><b>Your passing score:</b> not saved yet. Each state sets its own, so look it up on the official requirements page and save it in the <a href="#course-${c.slug}">course's exam section</a>.</p>`)
      : `<p class="small">${esc(E.pass)}</p>`}
  </section>
  <section class="sec band"><h2>By official category</h2>
    <p class="small">Ranked by the real-test questions each category is likely costing you. Categories with fewer than ${CAT_MIN} answers are listed last, because they can't be measured yet.</p>
    <table class="stack"><thead><tr><th class="num">Rank</th><th>Official category</th><th class="num">Share of the real test</th><th class="num">You've answered</th><th class="num">Your accuracy</th><th class="num">Real-test questions likely missed</th></tr></thead><tbody>
    ${[...D.ranked, ...D.unmeasured].map((r, k) => `<tr><td class="num" data-l="Rank">${r.measured ? k + 1 : '–'}</td><td>${esc(r.label)}</td><td class="num wrap" data-l="Share of the real test">${esc(r.shareText)} (about ${rpW(r.w)} questions)</td><td class="num" data-l="You've answered">${r.answered}</td><td class="num" data-l="Your accuracy">${r.acc === null ? '–' : r.acc + '%'}</td><td class="num" data-l="Real-test questions likely missed">${r.measured ? 'about ' + rpQ(r.lost) : 'not measured'}</td></tr>`).join('')}
    </tbody></table>
    <div class="rp-bars" aria-hidden="true">${[...D.ranked, ...D.unmeasured].map(r => `<div class="rp-brow"><span>${esc(r.label)}</span><div class="rp-bar"><i class="rp-share" style="width:${r.share}%"></i>${r.measured ? `<i class="rp-lost" style="width:${Math.max(1, r.share * (100 - r.acc) / 100)}%"></i>` : ''}</div></div>`).join('')}
      <p class="tiny muted">Light bar: the category's share of the real test. Dark bar: the part of that share you are likely missing now.</p></div>
  </section>
  <section class="sec band"><h2>What to study next</h2>
    <ol class="rp-rank">${[...D.ranked, ...D.unmeasured].map(r => `<li><div class="rp-head"><b>${esc(r.label)}</b>${r.measured ? ` <span class="small muted">· ${r.acc}% correct</span>` : ''}</div>
      <p class="small" style="margin:6px 0">${esc(rpTip(r))}</p>
      ${r.topics.length ? `<p class="small" style="margin:0 0 4px"><b>Topics in the official outline</b> (McLearn's wording): ${esc(r.topics.join('; '))}.</p>` : ''}
      ${r.lessons.length ? `<p class="small" style="margin:0 0 6px"><b>Lessons:</b> ${rpLessons(c, r, 6)}</p>` : ''}<span class="noprint">${rpPracticeBtn(c, r)}</span></li>`).join('')}</ol>
  </section>
  ${R.exams.length ? `<section class="sec band"><h2>My practice exams</h2><table class="stack"><thead><tr><th>Date</th><th>Length</th><th class="num">Score</th></tr></thead><tbody>${R.exams.slice(0, 6).map(h => `<tr><td>${esc(fmtDate(h.date))}</td><td data-l="Length">${h.half ? 'Half' : 'Full'}</td><td class="num" data-l="Score">${h.score}/${h.total} (${pct(h.score, h.total)}%)</td></tr>`).join('')}</tbody></table></section>` : ''}
  <section class="sec"><h2>How this report works</h2>
    <ul class="small">
      <li>Category shares come from the official test outline${c.crosswalk ? ` (${esc(c.crosswalk.source)})` : ''}. Where the test maker gives a range, the middle of the range is used, so shares are approximate.</li>
      <li>Your accuracy uses your most recent answer to each practice question in the category.</li>
      <li>"Real-test questions likely missed" is the category's number of real-test questions times the share you are missing in practice. It shows where extra study is likely to gain you the most points.</li>
      <li>The overall range blends your practice accuracy with your latest full-length exam. It is a percent correct, not a scaled score. The app does not convert it to a scaled score, because testing programs adjust that conversion for each test form and do not publish one fixed table.</li>
      <li>McLearn Media is not affiliated with ${esc(c.publisher || 'the test maker')}. No score or pass is guaranteed.</li>
    </ul></section>`;
};

/* Plain-text version for Copy my report. */
function readyReportText(c){
  const D = readyRows(c); if (!D) return '';
  const {R, E} = D, g = R.range, ps = rpStateScore(c), L = [];
  L.push(`McLearn Media readiness report: ${c.title}`, `${S.name || 'Learner'} · ${fmtDate(new Date().toISOString())}`, 'ESTIMATE ONLY. This is not an official score.', '');
  L.push(g ? `Likely percent correct: ${g.lo}% to ${g.hi}% (${g.lo >= TARGET ? 'on track' : g.hi < CLOSE ? 'not yet' : 'close'})` : 'No estimate yet: needs more practice answers and one full-length exam.');
  L.push(`Practice answers: ${R.answered}. Full-length exams: ${R.full.length}.`);
  if (/^praxis|^for890$/.test(c.id)) L.push(ps.score ? `My passing score: ${ps.state || 'my state'} requires ${ps.score} (scaled score, saved by me from the official requirements page).` : 'My passing score: not saved yet.');
  else L.push(E.pass);
  L.push('', 'By official category, ranked by real-test questions likely missed:');
  [...D.ranked, ...D.unmeasured].forEach((r, k) => {
    L.push(`${r.measured ? k + 1 + '.' : '-'} ${r.label}: ${r.shareText}${r.section ? '' : ' of the test'}; ${r.answered} answered; ${r.acc === null ? 'no accuracy yet' : r.acc + '% correct'}; ${r.measured ? 'about ' + rpQ(r.lost) + ' real-test questions likely missed' : 'not measured yet'}`);
    L.push(`   Next: ${rpTip(r)}`);
    if (r.lessons.length) L.push(`   Lessons: ${r.lessons.slice(0, 4).map(i => c.lessons[i].title).join('; ')}`);
  });
  L.push('', 'Category shares come from the official test outline; ranges use their midpoint. McLearn Media is not affiliated with the test maker. No score or pass is guaranteed.');
  return L.join('\n');
}

Object.assign(A, {
  copyReadyReport(b){ const c = bySlug(b.dataset.c); if (c) copy(readyReportText(c), 'Report copied. Paste it into an email or a note.'); },
  practiceRp(b){ const c = bySlug(b.dataset.c), D = c && readyRows(c), r = D && D.rows.find(x => x.label === b.dataset.l); if (!r || !r.idx.length) return;
    const unseen = shuffle(r.idx.filter(i => S.qLast[c.id + ':' + i] === undefined)), rest = shuffle(r.idx.filter(i => S.qLast[c.id + ':' + i] !== undefined)).sort((x, y) => (S.qLast[c.id + ':' + x] || 0) - (S.qLast[c.id + ':' + y] || 0));
    P = newSession(c.slug, [...unseen, ...rest].slice(0, 15).map(qi => ({c:c.id, qi}))); const h = '#practice-' + c.slug; if (location.hash === h) redraw(); else location.hash = h; }
});

/* Add the label and the ranked teaser to the readiness section on every exam course page. */
if (typeof readinessView === 'function') {
  const _rv = readinessView;
  readinessView = c => {
    let h = _rv(c); if (!h) return h;
    h = h.replace('<h3>Readiness estimate</h3>', '<h3>Readiness estimate</h3><p class="small rp-est"><b>Estimate only. This is not an official score.</b></p>');
    const k = h.indexOf('<h3>Readiness checklist</h3>');
    return k < 0 ? h + readyTeaser(c) : h.slice(0, k) + readyTeaser(c) + h.slice(k);
  };
}

/* Spanish interface text (see i18n.js). */
if (typeof ES !== 'undefined') Object.assign(ES, {
  'Where your points are going':'A dónde se van tus puntos', 'Open my full readiness report':'Abrir mi informe completo de preparación',
  'My readiness report':'Mi informe de preparación', 'Copy my report':'Copiar mi informe', 'Print or save PDF':'Imprimir o guardar PDF',
  'Estimate only. This is not an official score.':'Solo una estimación. No es un puntaje oficial.', 'Overall':'Resumen general', 'Status':'Estado',
  'Likely percent correct':'Porcentaje de aciertos probable', 'Practice answers':'Respuestas de práctica', 'Full-length exams':'Exámenes completos',
  'By official category':'Por categoría oficial', 'Rank':'Puesto', 'Official category':'Categoría oficial', 'Share of the real test':'Parte del examen real',
  "You've answered":'Has respondido', 'Your accuracy':'Tu precisión', 'Real-test questions likely missed':'Preguntas del examen real que probablemente fallarías',
  'What to study next':'Qué estudiar ahora', 'My practice exams':'Mis exámenes de práctica', 'How this report works':'Cómo funciona este informe',
  'Practice 15 in this category':'Practicar 15 de esta categoría', 'Lessons:':'Lecciones:', 'Your passing score:':'Tu puntaje para aprobar:',
  'On track':'Vas bien', 'Close':'Cerca', 'Not yet':'Todavía no', 'No estimate yet':'Aún no hay estimación', 'not measured':'sin medir',
  'Readiness report':'Informe de preparación', 'Back to the course':'Volver al curso',
  'Light bar: the category\'s share of the real test. Dark bar: the part of that share you are likely missing now.':'Barra clara: la parte del examen real que ocupa la categoría. Barra oscura: la parte que probablemente estás fallando ahora.',
  'Each official category is ranked by the real-test questions it is likely costing you: the number of questions it has on the real test times the share you are missing in practice. Fix the top one first.':'Cada categoría oficial se ordena según las preguntas del examen real que probablemente te está costando: el número de preguntas que tiene en el examen real por la parte que fallas en la práctica. Empieza por la primera.',
  'Top priority. Re-read the lessons below, write down the rule behind each miss, then practice this category until you reach 70%.':'Máxima prioridad. Vuelve a leer las lecciones de abajo, anota la regla detrás de cada error y practica esta categoría hasta llegar al 70%.',
  'Close. Retry the questions you missed here, re-read the explanation for each, then practice 15 new ones to push past 70%.':'Cerca. Repite las preguntas que fallaste aquí, vuelve a leer cada explicación y practica 15 nuevas para superar el 70%.',
  'Strong. Keep it fresh with daily review so it stays strong on test day.':'Fuerte. Mantenlo fresco con el repaso diario para que siga fuerte el día del examen.'
});
if (typeof ES_PATTERNS !== 'undefined') ES_PATTERNS.push(
  [/^· (\d+)% correct · about ([\d.]+) of ([\d.]+) real-test questions missed$/, (m, a, b, c) => `· ${a}% de aciertos · unas ${b} de ${c} preguntas del examen real falladas`],
  [/^· (\d+)% correct$/, (m, a) => `· ${a}% de aciertos`], [/^(\d+)% to (\d+)%$/, (m, a, b) => `${a}% a ${b}%`],
  [/^(\d+)% \(about ([\d.]+) questions\)$/, (m, a, b) => `${a}% (unas ${b} preguntas)`], [/^(\d+)% of (.+) \(about (\d+) questions\)$/, (m, a, b, c) => `${a}% de ${b} (unas ${c} preguntas)`], [/^about ([\d.]+)$/, (m, a) => `unas ${a}`]
);

/* ===================== Study roadmap (roadmap.js) =====================
   A personal, step-by-step path to the learner's exam or license goal, built from their own scores.
   #roadmap lists every exam course the learner has started; #roadmap-<course slug> shows, for one course:
   - where they stand now: a level on a four-step ladder (Starting, Building, Nearly ready, Likely ready),
     with exactly what it takes to reach the next step,
   - their weakest and strongest official categories (from readyRows in report.js, which uses only the
     verified category weights in EXAMS and the crosswalk),
   - the single best next step, and
   - a week-by-week plan to the test date that is rebuilt from their latest answers every time they open it.
   "Likely ready" is an estimate against the program's cautious 70% practice target. It never means a pass
   is guaranteed, and nothing here invents a cut score or converts to a scaled score: a state passing score
   is shown only when the learner saved it themselves. Everything stays on the device. */

I.roadmap = '<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>';
NAV.push(['roadmap', 'My exam roadmap']);

const RM_LEVELS = [
  {n:'Not started', cls:'l0', what:'No practice answers yet.'},
  {n:'Starting', cls:'l1', what:'Learning the content. Practice accuracy is under 60%, or too few categories have been measured to say more.'},
  {n:'Building', cls:'l2', what:'Most of the content is in place. Practice accuracy is between 60% and 70%.'},
  {n:'Nearly ready', cls:'l3', what:'Practice accuracy is at 70% or better. A few checks are still open, such as a full-length timed exam or a category that hasn\'t been measured.'},
  {n:'Likely ready', cls:'l4', what:'Every category measured, a full-length exam at 70% or better, and the whole likely range at or above 70%. Still an estimate, not a promise.'}];
const rmHours = c => ((S.roadHours || {})[c.id]) || 6, rmWeeksSet = c => ((S.roadWeeks || {})[c.id]) || 8;

/* Everything the roadmap needs for one course, computed fresh from the learner's latest answers. */
function roadData(c){
  const D = readyRows(c); if (!D) return null;
  const {R, rows, ranked, unmeasured} = D, E = R.E, g = R.range;
  const score = g ? g.mid : R.est;                         // blended with the latest full exam once there is one
  const allMeasured = rows.length > 0 && rows.every(r => r.measured), lowCat = ranked.filter(r => r.acc < CLOSE);
  const fullOk = R.bestFull !== null && R.bestFull >= TARGET;
  const halfMeasured = rows.filter(r => r.measured).length * 2 >= rows.length;
  let lv = 0;
  if (R.answered) lv = score === null || score < CLOSE || !halfMeasured ? 1 : score < TARGET ? 2 : 3;
  if (lv === 3 && g && g.lo >= TARGET && allMeasured && fullOk && !lowCat.length) lv = 4;
  /* The checks that lift the learner to the next step. */
  const next = lv === 0 ? [[`Answer your first practice questions (the diagnostic is the fastest start)`, false]]
    : lv === 1 ? [[`Answer at least ${CAT_MIN} questions in at least half of the categories (${rows.filter(r => r.measured).length} of ${rows.length} so far)`, halfMeasured],
        [`Reach ${CLOSE}% overall in practice (${score === null ? 'not measured yet' : 'now ' + score + '%'})`, score !== null && score >= CLOSE]]
    : lv === 2 ? [[`Reach ${TARGET}% overall in practice (now ${score}%)`, score >= TARGET]]
    : lv === 3 ? [[`Answer at least ${CAT_MIN} questions in every category (${rows.filter(r => r.measured).length} of ${rows.length} measured)`, allMeasured],
        [`Lift every category to at least ${CLOSE}%${lowCat.length ? ` (${lowCat.length} below now)` : ''}`, !lowCat.length],
        [`Score ${TARGET}% or better on a timed full-length practice exam${R.bestFull !== null ? ` (best so far ${R.bestFull}%)` : ''}`, fullOk],
        [`Get the low end of your likely range to ${TARGET}%${g ? ` (now ${g.lo}% to ${g.hi}%)` : ' (needs a full-length exam first)'}`, !!g && g.lo >= TARGET]]
    : [];
  const weak = [...unmeasured.filter(r => r.answered > 0), ...ranked.filter(r => r.acc < TARGET)].slice(0, 3);
  const weakRanked = ranked.filter(r => r.acc < TARGET);
  const strong = ranked.filter(r => r.acc >= TARGET).sort((a, b) => b.acc - a.acc || b.answered - a.answered).slice(0, 3);
  const best = strong.length ? strong : ranked.filter(r => !weak.includes(r)).sort((a, b) => b.acc - a.acc).slice(0, 1);
  rows.forEach(r => { r.gain = r.measured && r.acc < TARGET ? r.w * (TARGET - r.acc) / 100 : 0; });
  return {D, R, E, g, score, lv, next, weak:weakRanked, weakAll:weak, strong, best, rows, ranked, unmeasured, allMeasured, fullOk};
}

/* WorkKeys and other level-scored tests: a level per test from practice answers (q.d holds each item's level). */
function rmLevels(c, E){
  if (!E.levels) return null;
  return E.sections.filter(s => !s.optional).map(s => {
    const names = s.cats ? s.cats.flatMap(x => x[2]) : null, t = {};
    c.questions.forEach((q, i) => { if (!q.d) return; if (names ? !inCat(q, names) : !inMatch(q, s.match)) return; const r = S.qLast[c.id + ':' + i]; if (r === undefined) return; t[q.d] = t[q.d] || [0, 0]; t[q.d][1]++; if (r === 1) t[q.d][0]++; });
    const n = Object.values(t).reduce((a, x) => a + x[1], 0);
    return {name:s.name, n, est:n >= CAT_MIN ? levelEstimate(t, E) : undefined};
  });
}

/* The one thing to do next. Returns [text, html for the action]. */
function rmNextStep(c, d){
  const {R, weak, unmeasured} = d, pBtn = r => rpPracticeBtn(c, r, ' ');
  if (!R.answered) return [S.diag[c.id] ? 'Practice 15 questions to start measuring each category.' : 'Take the diagnostic. It samples every official category in about 30 minutes and tells you where to begin.',
    S.diag[c.id] ? (d.rows[0] ? pBtn(d.rows[0]) : '') : `<a class="btn" href="#diagnostic-${c.slug}">Take the diagnostic</a>`];
  const um = unmeasured.slice().sort((a, b) => b.w - a.w)[0];
  if (um && R.answered < READY_MIN) return [`Measure ${um.label}. It is about ${rpW(um.w)} real-test questions and you have answered ${um.answered} here, so the app can't tell yet how you're doing.`, pBtn(um)];
  const w = weak[0];
  if (w) { const li = w.lessons.find(i => !done(c, i));
    if (li !== undefined && w.acc < CLOSE) return [`Rebuild ${w.label}, your weakest category (${w.acc}% correct). Read the lesson first, then practice.`, `<a class="btn" href="#lesson-${c.slug}-${li}">Lesson: ${esc(c.lessons[li].title)}</a>${pBtn(w).replace('btn sm  ', 'btn quiet ')}`];
    if (!R.full.length && R.answered >= READY_MIN) return ['Take your first timed full-length practice exam. It unlocks your likely range and shows how you hold up under the clock.', `<button class="btn" data-act="startExam" data-k="${c.slug}">Start the full-length exam</button>`];
    return [`Practice ${w.label}, your weakest category (${w.acc}% correct). Raising it to ${TARGET}% would win back about ${rpQ(w.gain)} real-test questions.`, pBtn(w)]; }
  if (um) return [`Measure ${um.label}: answer ${CAT_MIN - um.answered} more questions there.`, pBtn(um)];
  if (!d.fullOk) return [`Take a timed full-length practice exam and aim for ${TARGET}% or better.`, `<button class="btn" data-act="startExam" data-k="${c.slug}">Start the full-length exam</button>`];
  const n = dueCount(c.id);
  if (n) return [`Keep it fresh: ${n} review item${n === 1 ? ' is' : 's are'} due.`, `<button class="btn" data-act="startReview" data-c="${c.id}">Start review</button>`];
  return ['Hold your level: a half-length timed exam each week and daily review until test day.', `<button class="btn" data-act="startExam" data-k="${c.slug}" data-half="1">Half-length exam</button>`];
}

/* A week-by-week plan to the test date (or a chosen number of weeks), rebuilt from the latest answers. */
function roadPlan(c, d){
  const E = d.E, ymd = S.examDate[c.id], days = ymd ? daysUntil(ymd) : null;
  const n = days !== null && days >= 0 ? Math.max(1, Math.min(16, Math.ceil((days + 1) / 7))) : rmWeeksSet(c);
  const budget = rmHours(c) * 60, exMin = examMin(E);
  /* Focus order: categories not measured yet (biggest first), then those below target by points lost, then strong ones to maintain. */
  const Q = [...d.unmeasured.slice().sort((a, b) => b.w - a.w), ...d.weak], keep = d.strong;
  const focusLessons = [...new Set(Q.flatMap(r => r.lessons))].filter(i => !done(c, i));
  const left = [...focusLessons, ...c.lessons.map((l, i) => i).filter(i => !done(c, i) && !focusLessons.includes(i))];
  const W = []; let li = 0;
  for (let k = 0; k < n; k++) {
    const start = new Date(today0() + k * 7 * DAY), end = new Date(Math.min(today0() + (k * 7 + 6) * DAY, ymd && days >= 0 ? today0() + days * DAY : Infinity));
    const final = n >= 2 && k === n - 1, examWk = n >= 3 && k === n - 2, midExam = n >= 6 && !d.R.full.length && k === Math.floor(n / 2) - 1;
    const t = []; let used = 0;
    const add = (text, min, href, act) => { t.push({text, min, href, act}); used += min; };
    if (final) {
      add('Light daily review of your one-page sheet of rules and terms you keep missing', 60, '#review');
      if (!days || days >= 4) add(`Half-length timed exam early in the week (${fmtMin(exMin / 2)}), then review every miss`, exMin / 2 + 30, null, `<button class="btn sm quiet" data-act="startExam" data-k="${c.slug}" data-half="1">Start</button>`);
      add(`Confirm your test date, time, location and ID with ${c.publisher || 'the test maker'}`, 15);
      add('Rest the day before. No new material.', 0);
      W.push({k, start, end, title:'Test week', focus:[], t, min:used}); continue;
    }
    if (k === 0 && !S.diag[c.id] && !d.R.answered) add('Take the diagnostic to find your starting point', 35, `#diagnostic-${c.slug}`);
    if (examWk || midExam) add(`Timed full-length practice exam (${fmtMin(exMin)}), under real conditions, then review every miss`, exMin + 45, null, `<button class="btn sm quiet" data-act="startExam" data-k="${c.slug}">Start</button>`);
    add('Daily review, about 10 minutes a day (spaced flashcards and missed questions)', 70, '#review');
    const fc = Q.length ? [Q[(2 * k) % Q.length], Q[(2 * k + 1) % Q.length]].filter((r, i, a) => a.indexOf(r) === i) : keep.slice(0, 1);
    fc.forEach(r => add(`Practice 15 in ${r.label}${r.measured ? ` (now ${r.acc}%)` : ' (not measured yet)'}, then retry every miss`, 30, null, rpPracticeBtn(c, r, 'quiet')));
    if (!fc.length) add('Practice 15 mixed questions, then retry every miss', 30, `#practice-${c.slug}`);
    /* Lessons fill what is left of the week's hours; the focus categories' lessons come first. */
    const studyWeeks = Math.max(1, n - (n >= 2 ? 1 : 0) - (n >= 3 ? 1 : 0)), share = k < studyWeeks ? Math.ceil((left.length - li) / (studyWeeks - k)) : 0;
    let taken = 0;
    while (li < left.length && taken < share) {
      const i = left[li], L = c.lessons[i], m = (L.min || 15) + 10;
      if (taken > 0 && used + m > budget) break;
      add(`Lesson ${i + 1}: ${L.title}`, m, `#lesson-${c.slug}-${i}`); li++; taken++;
    }
    if (used < budget - 40 && fc[0]) add(`Re-read the explanation for every miss in ${fc[0].label} and write the rule behind each one`, 30);
    W.push({k, start, end, title:examWk ? 'Full-length exam week' : midExam ? 'Checkpoint exam' : k === 0 ? 'This week' : `Week ${k + 1}`, focus:fc.map(r => r.label), t, min:used});
  }
  const unfit = left.length - li;
  return {W, n, days, unfit, budget, need:Math.ceil(W.reduce((a, w) => a + w.min, 0) / 60 / Math.max(1, n))};
}

/* Keep one snapshot a day so learners can see their level move. */
function rmRecord(c, d){
  S.roadHist = S.roadHist || {}; const H = S.roadHist[c.id] = S.roadHist[c.id] || [], today = localDay();
  const snap = {d:today, lv:d.lv, s:d.score}, last = H[H.length - 1];
  if (last && last.d === today) { if (last.lv !== snap.lv || last.s !== snap.s) { H[H.length - 1] = snap; save(); } }
  else if (d.R.answered && (!last || last.lv !== snap.lv || last.s !== snap.s)) { H.push(snap); S.roadHist[c.id] = H.slice(-60); save(); }
  return S.roadHist[c.id];
}

const rmBadge = lv => `<span class="lvl rm-${RM_LEVELS[lv].cls}">${RM_LEVELS[lv].n}</span>`;
const rmLadder = lv => `<ol class="rm-ladder" aria-label="Your level: ${RM_LEVELS[lv].n}">${RM_LEVELS.slice(1).map((L, k) => `<li class="${k + 1 < lv ? 'done' : k + 1 === lv ? 'cur' : ''}"${k + 1 === lv ? ' aria-current="step"' : ''}><span class="dot" aria-hidden="true">${k + 1 < lv ? '✓' : k + 1}</span><b>${L.n}</b></li>`).join('')}</ol>`;
const rmCatLine = (c, r, kind) => `<li><div class="rp-head"><b>${esc(r.label)}</b> <span class="small muted">· ${r.measured ? r.acc + '% correct' : 'not measured yet'} · ${esc(r.shareText)} of the real test</span></div>
  ${r.measured ? `<div class="rp-bar" aria-hidden="true"><i class="${kind === 'strong' ? 'rm-good' : ''}" style="width:${Math.max(3, r.acc)}%"></i></div>` : ''}
  <p class="small" style="margin:6px 0">${kind === 'strong' ? (r.acc >= TARGET ? 'A strength. Keep it in daily review so it stays strong on test day.' : 'Your best category so far, though still under the ' + TARGET + '% target.')
    : r.measured ? `${esc(rpTip(r))} Raising it to ${TARGET}% would win back about ${rpQ(r.gain)} real-test questions.` : esc(rpTip(r))}</p>
  ${kind !== 'strong' && r.lessons.length ? `<p class="small" style="margin:0 0 6px"><b>Lessons:</b> ${rpLessons(c, r, 3)}</p>` : ''}${kind !== 'strong' ? rpPracticeBtn(c, r) : ''}</li>`;

CV.roadmap = c => {
  const d = roadData(c);
  if (!d) return `<div class="band"><h1 tabindex="-1">Study roadmap</h1><p>This course has no practice exam, so there is no exam roadmap. Use the <a href="#pathway">pathway planner</a> instead.</p><a class="btn" href="#course-${c.slug}">Back to the course</a></div>`;
  const {E, g, score, lv} = d, P = roadPlan(c, d), H = rmRecord(c, d), [nsText, nsAct] = rmNextStep(c, d), ps = rpStateScore(c), lvls = rmLevels(c, E);
  const hasState = /^praxis|^for890$/.test(c.id), goal = E.noPass ? 'your score goal' : 'the exam';
  return `<p class="small noprint"><a href="#course-${c.slug}">${esc(c.title)}</a> · <a href="#roadmap">All my roadmaps</a></p>
  <div class="sech"><div><h1 tabindex="-1">My study roadmap</h1><p>${esc(c.title)} · ${esc(S.name || 'Learner')} · updated ${esc(fmtDate(new Date().toISOString()))}</p></div>
    <div class="row noprint"><a class="btn quiet" href="#report-${c.slug}">Readiness report</a><button class="btn quiet" data-act="print">Print or save PDF</button></div></div>
  <p class="note rp-est"><b>Estimate only. This is not an official score.</b> Your roadmap comes from your practice in this app and rebuilds itself every time you practice. Only ${esc(c.publisher || 'the test maker')} can give you an official score, and no level here guarantees a pass.</p>

  <section class="sec band" aria-labelledby="rm-now"><h2 id="rm-now">Where you are now</h2>
    <div class="rm-now"><div><p class="rm-level">${rmBadge(lv)}</p><p class="small">${esc(RM_LEVELS[lv].what)}</p></div>
      <dl class="facts"><div><dt>Practice accuracy</dt><dd>${score === null ? '–' : score + '%'}</dd></div><div><dt>Likely range</dt><dd>${g ? `${g.lo}% to ${g.hi}%` : '–'}</dd></div><div><dt>Practice answers</dt><dd>${d.R.answered}</dd></div><div><dt>Test date</dt><dd>${S.examDate[c.id] ? esc(fmtDate(S.examDate[c.id] + 'T12:00')) + (P.days >= 0 ? ` (${P.days} days)` : '') : 'Not set'}</dd></div></dl></div>
    ${rmLadder(lv)}
    ${lv < 4 && d.next.length ? `<h3>To reach ${RM_LEVELS[Math.min(4, Math.max(1, lv + 1))].n}</h3><ul class="checks">${d.next.map(([t, ok]) => `<li class="${ok ? 'ok' : ''}"><span aria-hidden="true">${ok ? '✓' : '○'}</span> ${esc(t)}<span class="sr">${ok ? ' (done)' : ' (not yet)'}</span></li>`).join('')}</ul>`
      : lv === 4 ? `<p class="small"><b>You're at the top step.</b> Hold it with daily review and a half-length timed exam each week until test day.</p>` : ''}
    ${lvls ? `<h3>Your level on each test (from practice)</h3><table class="stack"><thead><tr><th>Test</th><th class="num">Practice answers</th><th class="num">Level estimate</th></tr></thead><tbody>${lvls.map(x => `<tr><td>${esc(x.name)}</td><td class="num" data-l="Practice answers">${x.n}</td><td class="num" data-l="Level estimate">${x.est === undefined ? 'not measured yet' : x.est === null ? 'Below ' + E.levels.range[0] : 'Level ' + x.est}</td></tr>`).join('')}</tbody></table>
      ${lvls.every(x => x.est !== undefined) ? (() => { const low = lvls.every(x => x.est !== null) ? Math.min(...lvls.map(x => x.est)) : null, tier = E.levels.tiers.find(([, L]) => low !== null && low >= L); return `<p class="small"><b>Certificate estimate: ${tier ? esc(tier[0]) : 'not yet at Bronze'}.</b> The lowest of the three levels sets the certificate, so raise your lowest test first.</p>`; })() : ''}
      <p class="tiny muted">McLearn's estimate from the level of each practice question you answered, not ACT scoring. A timed practice test gives a firmer estimate.</p>` : ''}
    ${hasState ? (ps.score ? `<p class="small"><b>Your goal:</b> ${esc(ps.state || 'your state')} requires a scaled score of ${esc(String(ps.score))} (saved by you). The app can't convert a percent into a scaled score, so it uses ${TARGET}% in practice as a cautious target.</p>`
      : `<p class="small"><b>Your goal:</b> each state sets its own passing score. Look yours up on the official requirements page and save it in the <a href="#course-${c.slug}">course's exam section</a>. Until then the roadmap aims for ${TARGET}% in practice.</p>`)
      : `<p class="small"><b>Your goal:</b> ${esc(E.pass)} The roadmap aims for ${TARGET}% in practice, a cautious target.</p>`}
    ${H.length > 1 ? `<h3>Your progress</h3>${spark(H.filter(x => x.s !== null).map(x => x.s))}<p class="small muted">${H.slice(-5).map(x => `${fmtDate(x.d + 'T12:00')}: ${RM_LEVELS[x.lv].n}${x.s !== null ? ' (' + x.s + '%)' : ''}`).join(' · ')}</p>` : ''}
  </section>

  <section class="sec band rm-next" aria-labelledby="rm-ns"><h2 id="rm-ns">Your next step</h2><p>${esc(nsText)}</p><div class="row noprint">${nsAct}</div></section>

  <section class="sec two">
    <div class="band"><h2>Needs the most work</h2><p class="small muted">Ranked by the real-test questions each category is likely costing you.</p>
      ${d.weakAll.length ? `<ol class="rp-rank">${d.weakAll.map(r => rmCatLine(c, r, 'weak')).join('')}</ol>` : `<div class="empty">${d.ranked.length ? `Every measured category is at ${TARGET}% or better. Keep reviewing.` : `Answer at least ${CAT_MIN} questions in a category to see where you need work.`}</div>`}
      ${d.unmeasured.filter(r => !r.answered).length ? `<p class="small"><b>Not started yet:</b> ${esc(d.unmeasured.filter(r => !r.answered).map(r => r.label).join('; '))}.</p>` : ''}</div>
    <div class="band"><h2>Your strongest areas</h2><p class="small muted">Your highest accuracy, in categories with at least ${CAT_MIN} answers.</p>
      ${d.best.length ? `<ol class="rp-rank">${d.best.map(r => rmCatLine(c, r, 'strong')).join('')}</ol>` : `<div class="empty">${d.ranked.length ? `No category has reached ${TARGET}% yet. Your strengths will show here as your scores rise.` : `Not measured yet. Strengths show up once you have ${CAT_MIN} answers in a category.`}</div>`}</div>
  </section>

  <section class="sec band" aria-labelledby="rm-plan"><div class="sech"><div><h2 id="rm-plan">Week-by-week plan</h2><p>${P.n} week${P.n === 1 ? '' : 's'}${S.examDate[c.id] && P.days >= 0 ? ' to your test date' : ''} · about ${rmHours(c)} hours a week</p></div></div>
    <div class="row noprint rm-set"><label for="rm-date" style="margin:0">Test date</label><input id="rm-date" type="date" data-act="setExamDate" data-c="${c.id}" value="${esc(S.examDate[c.id] || '')}" min="${localDay()}" style="max-width:190px">
      ${S.examDate[c.id] ? '' : `<label for="rm-w" style="margin:0">or plan for</label><select id="rm-w" data-act="roadWeeks" data-c="${c.id}" style="max-width:140px">${[2, 4, 6, 8, 10, 12, 16].map(w => `<option value="${w}" ${w === rmWeeksSet(c) ? 'selected' : ''}>${w} weeks</option>`).join('')}</select>`}
      <label for="rm-h" style="margin:0">Hours a week</label><select id="rm-h" data-act="roadHours" data-c="${c.id}" style="max-width:110px">${[3, 4, 6, 8, 10, 12, 15].map(h => `<option value="${h}" ${h === rmHours(c) ? 'selected' : ''}>${h}</option>`).join('')}</select></div>
    ${P.unfit > 0 ? `<p class="note small">${P.unfit} lesson${P.unfit === 1 ? '' : 's'} don't fit in ${rmHours(c)} hours a week. Add hours, choose more weeks, or skim the lessons for categories you already know.</p>` : ''}
    ${S.examDate[c.id] && P.days < 0 ? '<p class="note small">Your saved test date has passed. Set your next one above.</p>' : ''}
    <p class="small muted">The plan puts your weakest and unmeasured categories first and moves as your scores change. Practice something today and the next weeks reshuffle.</p>
    <ol class="plan rm-weeks">${P.W.map(w => `<li class="${w.k === 0 ? 'cur' : ''}"><b>${esc(w.title)}</b> <span class="muted small">· ${esc(w.start.toLocaleDateString(undefined, {month:'short', day:'numeric'}))} to ${esc(w.end.toLocaleDateString(undefined, {month:'short', day:'numeric'}))} · about ${fmtMin(Math.round(w.min / 15) * 15)}</span>
      ${w.focus.length ? `<p class="small" style="margin:4px 0"><b>Focus:</b> ${esc(w.focus.join('; '))}</p>` : ''}
      <ul>${w.t.map(x => `<li>${x.href ? `<a href="${x.href}">${esc(x.text)}</a>` : esc(x.text)}${x.act ? ' <span class="noprint">' + x.act.replace('btn sm quiet', 'btn sm quiet rm-mini') + '</span>' : ''}</li>`).join('')}</ul></li>`).join('')}</ol>
  </section>

  <section class="sec"><h2>How your roadmap works</h2><ul class="small">
    <li>Levels use your most recent answer to each practice question, weighted by how many questions each official category has on the real test${c.crosswalk ? ` (${esc(c.crosswalk.source)})` : ''}. Once you take a full-length exam, your latest exam is blended in.</li>
    <li>${RM_LEVELS.slice(1).map(L => `${L.n}: ${L.what}`).join(' ')}</li>
    <li>${TARGET}% is McLearn's cautious practice target, not ${goal}'s cut score. Real tests convert raw points to scaled scores that change by test form${E.noPass ? '' : ' and state'}.</li>
    <li>McLearn Media is not affiliated with ${esc(c.publisher || 'the test maker')}. No score or pass is guaranteed.</li></ul></section>`;
};

/* #roadmap: every exam course the learner is working on, with level and next step. */
V.roadmap = () => {
  const ex = courses.filter(c => EXAMS[c.id]), mine = ex.filter(c => prog(c.id).started || S.diag[c.id] || S.examDate[c.id] || S.regionalPlan.bundledCourses.includes(c.id) || Object.keys(S.qLast).some(k => k.startsWith(c.id + ':')));
  if (needCourses(mine.map(c => c.id))) return `<div class="band"><h1 tabindex="-1">My exam roadmap</h1><p class="muted" role="status">Reading your scores…</p>${meter(40)}</div>`;
  const rest = ex.filter(c => !mine.includes(c));
  return `<h1 tabindex="-1">My exam roadmap</h1><p class="muted reading">Where you stand on the way to your license or test goal, what to study next, and a week-by-week plan built from your own scores. Estimates only, never a guarantee.</p>
  ${mine.length ? `<div class="grid rm-grid">${mine.map(c => { const d = c.full ? roadData(c) : null; if (!d) return ''; const [t] = rmNextStep(c, d), w = d.weakAll[0], s = d.best[0];
    return `<article class="card"><h3><a href="#roadmap-${c.slug}">${esc(c.title)}</a></h3><p>${rmBadge(d.lv)}${d.score !== null ? ` <span class="small muted">${d.score}% in practice</span>` : ''}</p>
      ${w ? `<p class="small"><b>Needs work:</b> ${esc(w.label)}</p>` : ''}${s ? `<p class="small"><b>Strongest:</b> ${esc(s.label)}</p>` : ''}<p class="small"><b>Next:</b> ${esc(t)}</p>
      <a class="btn sm" href="#roadmap-${c.slug}">Open my roadmap</a></article>`; }).join('')}</div>`
    : '<div class="empty">You haven\'t started an exam course yet. Pick one below and take its diagnostic to get your first roadmap.</div>'}
  ${rest.length ? `<section class="sec band"><h2>${mine.length ? 'Other exam courses' : 'Choose your exam'}</h2><ul class="rm-list">${rest.map(c => `<li><a href="#roadmap-${c.slug}">${esc(c.title)}</a></li>`).join('')}</ul></section>` : ''}`;
};

Object.assign(A, {
  roadWeeks(t){ S.roadWeeks = S.roadWeeks || {}; S.roadWeeks[t.dataset.c] = +t.value; save(); redraw(); },
  roadHours(t){ S.roadHours = S.roadHours || {}; S.roadHours[t.dataset.c] = +t.value; save(); redraw(); }
});
document.addEventListener('change', e => { const a = e.target.dataset && e.target.dataset.act; if (a === 'roadWeeks' || a === 'roadHours') A[a](e.target); });

/* Links from the screens learners already use. */
{
  const _c = V.course;
  V.course = c => { const h = _c(c); if (!EXAMS[c.id] || !c.full) return h;
    return h.replace('<div class="capgrid">', `<div class="capgrid"><a class="cap" href="#roadmap-${c.slug}"><b>My study roadmap</b><span>Your level, weakest areas and a week-by-week plan</span></a>`); };
  const _rv = readinessView;
  readinessView = c => { const h = _rv(c); return h ? h.replace('<a class="btn quiet" href="#report-' + c.slug + '">Open my full readiness report</a>', `<a class="btn" href="#roadmap-${c.slug}">Open my study roadmap</a><a class="btn quiet" href="#report-${c.slug}">Open my full readiness report</a>`) : h; };
  const _pw = V.pathway;
  V.pathway = () => _pw().replace('</p>', '</p><div class="note small"><b>Studying for a licensing or admissions test?</b> Your <a href="#roadmap">exam roadmap</a> shows your level, weakest and strongest areas, and a week-by-week plan from your scores.</div>');
}

/* Spanish interface text (see i18n.js). */
if (typeof ES !== 'undefined') Object.assign(ES, {
  'My exam roadmap':'Mi ruta al examen', 'My study roadmap':'Mi ruta de estudio', 'Study roadmap':'Ruta de estudio', 'All my roadmaps':'Todas mis rutas',
  'Where you are now':'Dónde estás ahora', 'Your next step':'Tu próximo paso', 'Needs the most work':'Lo que más necesita trabajo', 'Your strongest areas':'Tus áreas más fuertes',
  'Week-by-week plan':'Plan semana por semana', 'How your roadmap works':'Cómo funciona tu ruta', 'Your progress':'Tu progreso', 'Readiness report':'Informe de preparación',
  'Not started':'Sin empezar', 'Starting':'Comenzando', 'Building':'Avanzando', 'Nearly ready':'Casi listo', 'Likely ready':'Probablemente listo',
  'Practice accuracy':'Precisión en la práctica', 'Likely range':'Rango probable', 'Test date':'Fecha del examen', 'Not set':'Sin fijar', 'Hours a week':'Horas por semana', 'or plan for':'o planear para',
  'Open my roadmap':'Abrir mi ruta', 'Open my study roadmap':'Abrir mi ruta de estudio', 'Other exam courses':'Otros cursos de examen', 'Choose your exam':'Elige tu examen',
  'Test week':'Semana del examen', 'This week':'Esta semana', 'Full-length exam week':'Semana del examen completo', 'Checkpoint exam':'Examen de control', 'Focus:':'Enfoque:',
  'Needs work:':'Necesita trabajo:', 'Strongest:':'Lo más fuerte:', 'Next:':'Siguiente:', 'Your goal:':'Tu meta:', 'Not started yet:':'Aún sin empezar:', 'Start':'Empezar',
  'Take the diagnostic':'Hacer el diagnóstico', 'Start the full-length exam':'Empezar el examen completo', 'Half-length exam':'Examen de media duración', 'Start review':'Empezar el repaso',
  'Your level on each test (from practice)':'Tu nivel en cada prueba (según la práctica)', 'Level estimate':'Nivel estimado', 'Test':'Prueba',
  'Ranked by the real-test questions each category is likely costing you.':'Ordenadas según las preguntas del examen real que probablemente te cuesta cada categoría.',
  'The plan puts your weakest and unmeasured categories first and moves as your scores change. Practice something today and the next weeks reshuffle.':'El plan pone primero tus categorías más débiles y las que aún no se han medido, y cambia cuando cambian tus resultados. Practica algo hoy y las próximas semanas se reorganizan.',
  'Where you stand on the way to your license or test goal, what to study next, and a week-by-week plan built from your own scores. Estimates only, never a guarantee.':'Dónde estás en el camino hacia tu licencia o tu meta de examen, qué estudiar ahora y un plan semana por semana creado con tus propios resultados. Solo estimaciones, nunca una garantía.',
  'Daily review, about 10 minutes a day (spaced flashcards and missed questions)':'Repaso diario, unos 10 minutos al día (tarjetas espaciadas y preguntas falladas)',
  'Rest the day before. No new material.':'Descansa el día anterior. Nada de material nuevo.',
  'A strength. Keep it in daily review so it stays strong on test day.':'Un punto fuerte. Mantenlo en el repaso diario para que siga fuerte el día del examen.'
});
if (typeof ES_PATTERNS !== 'undefined') ES_PATTERNS.push(
  [/^· (\d+)% correct · (.+) of the real test$/, (m, a, b) => `· ${a}% de aciertos · ${b.replace(/ of /, ' de ')} del examen real`],
  [/^· not measured yet · (.+) of the real test$/, (m, b) => `· sin medir · ${b.replace(/ of /, ' de ')} del examen real`],
  [/^To reach (.+)$/, (m, a) => `Para llegar a ${({Starting:'Comenzando', Building:'Avanzando', 'Nearly ready':'Casi listo', 'Likely ready':'Probablemente listo'})[a] || a}`],
  [/^(\d+) weeks?( to your test date)? · about (\d+) hours a week$/, (m, a, b, c) => `${a} semana${a === '1' ? '' : 's'}${b ? ' hasta tu examen' : ''} · unas ${c} horas por semana`],
  [/^Week (\d+)$/, (m, a) => `Semana ${a}`], [/^(\d+) weeks$/, (m, a) => `${a} semanas`], [/^(\d+)% in practice$/, (m, a) => `${a}% en la práctica`],
  [/^Practice 15 in (.+?)( \(now (\d+)%\)| \(not measured yet\)), then retry every miss$/, (m, a, b, n) => `Practica 15 de ${a}${n ? ` (ahora ${n}%)` : ' (sin medir)'} y repite cada error`],
  [/^Lesson (\d+): (.+)$/, (m, a, b) => `Lección ${a}: ${b}`]
);

/* Unit study aids (data in src<tag>/aids.py, stored as unit.aids by merge.py): a quick-reference table, memory
   anchors and video search ideas for each unit. Shown inside each unit of the course outline and at the end of every
   lesson in that unit. Video ideas are search topics that open a YouTube search; McLearn does not pick the videos. */
function aidsHTML(c, u, ui, open){
  const a = u && u.aids; if (!a) return '';
  const t = a.table, es = a.lang === 'es', yt = s => 'https://www.youtube.com/results?search_query=' + encodeURIComponent(s);
  const L = es ? {sum:`Apoyos de estudio de la unidad ${ui + 1}`, sub:'tabla de referencia rápida, claves para recordar, ideas de videos', anc:'Claves para recordar', vid:'Temas de video para buscar',
      note:'Estos enlaces abren una búsqueda en YouTube, así que los resultados vienen de YouTube, no de McLearn. Verifica que el video sea correcto y actual, y revísalo antes de mostrarlo a niños.'}
    : {sum:`Unit ${ui + 1} study aids`, sub:'quick-reference table, memory anchors, video ideas', anc:'Memory anchors', vid:'Video topics to search',
      note:'These open a YouTube search, so results come from YouTube, not McLearn. Check that a video is accurate and recent, and preview it before sharing with children.'};
  return `<details class="aids" lang="${es ? 'es' : 'en'}"${open ? ' open' : ''}><summary><b>${L.sum}</b> <span class="muted small">· ${L.sub}</span></summary>
    <div class="aidsbody"><h3>${esc(t.title)}</h3>
    <table class="stack"><thead><tr>${t.head.map(h => `<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${t.rows.map(r => `<tr>${r.map((v, k) => k ? `<td data-l="${esc(t.head[k])}">${esc(v)}</td>` : `<th scope="row">${esc(v)}</th>`).join('')}</tr>`).join('')}</tbody></table>
    <h3>${L.anc}</h3><ul class="list">${a.anchors.map(([cue, m]) => `<li><b>${esc(cue)}</b>: ${esc(m)}</li>`).join('')}</ul>
    <h3>${L.vid}</h3><p class="muted small">${L.note}</p>
    <ul class="list">${a.videos.map(v => `<li><a href="${esc(yt(v))}" target="_blank" rel="noopener">${esc(v)}</a></li>`).join('')}</ul></div></details>`;
}
function lessonAidsHTML(c, i){
  if (!c.units) return '';
  let n = 0;
  for (let ui = 0; ui < c.units.length; ui++){ n += c.units[ui].lessons.length; if (i < n) return aidsHTML(c, c.units[ui], ui, false); }
  return '';
}

/* ===================== Lesson goals, hints, unit mastery checks, "Was this clear?" (mastery.js) =====================
   Added after aids.js by buildpage.py. Everything here is free and stays on the learner's device.
   - goalsHTML: "By the end of this lesson, you will be able to…" built from the lesson's own objective and key terms,
     plus the success check (quick check + Apply it). Nothing is invented: it only restates what the lesson teaches.
   - Hints on untimed practice questions (never in timed exams, the diagnostic or unit checks). A hint first gives the
     first worked step when the question has one, then rules out wrong choices using the question's own why-not
     rationales. A hint never names the right answer; reasons that mention it are skipped.
   - Unit mastery checks (#mastery-<slug>): 10 questions per unit, 80% to master. Later units show a recommendation to
     pass the earlier unit's check first, with a clear "Continue anyway". Never a lock: self-paced learners decide.
   - "Was this lesson clear?" after every lesson: saved in S.clarity; a confusing lesson can be sent through the
     existing Report a problem flow (saved in S.reports, opens the learner's email app, nothing sent until they press send). */

const MASTER_PCT = 80, MCHECK_N = 10;
const esUI = () => typeof uiLang === 'function' && uiLang() === 'es';
const tx = (en, es) => esUI() ? es : en;
const mObj = k => (S[k] && typeof S[k] === 'object' && !Array.isArray(S[k])) ? S[k] : (S[k] = {});

/* ---------- Lesson goals ---------- */
const lowerFirst = s => { s = String(s || '').trim(); const w = s.split(/\s+/)[0] || ''; return /^[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+,?$/.test(w) ? s.charAt(0).toLowerCase() + s.slice(1) : s; };
const andList = (a, es) => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + (es ? ' y ' : ' and ') + a[a.length - 1];
function goalsHTML(c, l){
  const es = l.lang === 'es' || esUI(), ce = l.lang === 'es';
  const terms = (l.terms || []).map(t => String(t.t || '').trim()).filter(Boolean), shown = terms.slice(0, 4);
  const items = [];
  if (l.objective) items.push(`<span lang="${ce ? 'es' : 'en'}" data-ct>${esc(lowerFirst(l.objective).replace(/\.$/, ''))}.</span>`);
  if (shown.length) items.push(`${es ? 'definir y usar' : 'define and use'} ${es ? (terms.length > shown.length ? 'términos clave como' : 'estos términos clave:') : (terms.length > shown.length ? 'key terms such as' : 'these key terms:')} <span lang="${ce ? 'es' : 'en'}" data-ct>${esc(andList(shown, ce))}</span>.`);
  if (l.apply) items.push(es ? 'aplicarlo en una tarea práctica (Aplícalo) y guardar tu trabajo en tu portafolio.' : 'apply it in a short task (Apply it) and save your work to your portfolio.');
  const nq = (l.quiz || []).length;
  const check = nq ? (es ? `Sabrás que lo lograste cuando respondas bien las ${nq} preguntas de la comprobación rápida sin volver a mirar la lección.` : `You'll know you've got it when you can answer all ${nq} quick-check questions correctly without looking back at the lesson.`) : '';
  return `<div class="objective goals"><p style="margin:0 0 6px"><b>${es ? 'Al final de esta lección podrás:' : 'By the end of this lesson, you will be able to:'}</b></p><ul class="list tight" style="margin:0">${items.map(x => `<li>${x}</li>`).join('')}</ul>${check ? `<p class="small" style="margin:8px 0 0"><b>${es ? 'Cómo saberlo:' : 'How you will know:'}</b> ${check}</p>` : ''}</div>`;
}

/* ---------- Units ---------- */
function unitOf(c, i){ if (!c.units) return -1; let n = 0; for (let u = 0; u < c.units.length; u++){ n += c.units[u].lessons.length; if (i < n) return u; } return -1; }
function mUnitLessons(c, u){ let n = 0; for (let k = 0; k < u; k++) n += c.units[k].lessons.length; return c.units[u].lessons.map((_, k) => n + k); }
/* Original courses: each bank category belongs to one unit (12 questions per unit topic). Exam courses: bank questions
   whose wording uses one of the unit's own key terms. Either way, the check also uses the unit's quick-check questions. */
const UNIT_CATS = {
  entrepreneurship:[['Opportunity and validation'], ['Business model and pricing'], ['Legal and setup'], ['Money and cash flow'], ['Marketing and sales'], ['Operations, team and growth']],
  filmmaking:[['Story development'], ['Screenwriting'], ['Pre-production and producing'], ['Directing and cinematography'], ['Sound and production'], ['Post-production and distribution']],
  music:[['Music foundations'], ['Songwriting'], ['Recording'], ['Mixing and mastering'], ['Rights and royalties'], ['Release and career']],
  publishing:[['Storytelling craft'], ['Drafting and revision'], ['Drafting and revision'], ['Traditional publishing'], ['Self-publishing'], ['Author platform and marketing', 'Writing career and rights']],
  ai:[['Digital productivity'], ['Understanding AI'], ['Prompting'], ['AI at work and school'], ['Responsible AI'], ['Automation and workflows']],
  leadership:[['Leading yourself'], ['Communication'], ['Feedback and coaching'], ['Teams and trust'], ['Decisions and conflict'], ['Leading change and growth']]
};
const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function unitBank(c, u){
  const cats = UNIT_CATS[c.id] && UNIT_CATS[c.id][u];
  if (cats) return c.questions.map((q, qi) => cats.includes(q.category) ? qi : -1).filter(qi => qi >= 0);
  const terms = mUnitLessons(c, u).flatMap(i => (c.lessons[i].terms || []).map(t => String(t.t || '').replace(/\s*\(.*?\)/g, '').trim())).filter(t => t.length >= 5);
  if (!terms.length) return [];
  const re = new RegExp('(^|[^A-Za-z0-9])(' + terms.map(reEsc).join('|') + ')(?![A-Za-z0-9])', 'i');
  return c.questions.map((q, qi) => !q.p && re.test(q.q) ? qi : -1).filter(qi => qi >= 0);
}
function unitPool(c, u){
  const quiz = shuffle(mUnitLessons(c, u).flatMap(i => (c.lessons[i].quiz || []).map((_, k) => ({t:'quiz', i, k}))));
  const bank = shuffle(unitBank(c, u)).slice(0, Math.max(5, MCHECK_N - quiz.length)).map(qi => ({t:'bank', qi}));
  const list = [...bank, ...quiz].slice(0, MCHECK_N);
  return shuffle(list).map(x => ({...x, order:choiceOrder(mQ(c, x))}));
}
const mQ = (c, x) => x.t === 'bank' ? c.questions[x.qi] : c.lessons[x.i].quiz[x.k];
const mKey = (c, u) => c.id + ':' + u;
const mRec = (c, u) => mObj('mastery')[mKey(c, u)] || null;
const mastered = (c, u) => { const r = mRec(c, u); return !!(r && r.best >= MASTER_PCT); };

function unitMasteryHTML(c, u){
  if (!c.full || !c.units) return '';
  const r = mRec(c, u);
  const st = !r ? tx('Not taken yet', 'Aún no la tomas') : r.best >= MASTER_PCT ? tx(`Mastered (${r.best}%)`, `Dominada (${r.best}%)`) : tx(`Best so far ${r.best}%. ${MASTER_PCT}% masters it.`, `Mejor resultado ${r.best}%. Con ${MASTER_PCT}% la dominas.`);
  return `<div class="row mchk" style="margin:10px 0;align-items:center"><span class="small"><b>${tx('Unit mastery check', 'Prueba de dominio de la unidad')}:</b> ${esc(st)}</span><button class="btn sm ${r && r.best >= MASTER_PCT ? 'quiet' : ''}" data-act="mStart" data-c="${c.slug}" data-u="${u}">${r ? tx('Take it again', 'Tomarla de nuevo') : tx(`Take the Unit ${u + 1} check`, `Tomar la prueba de la unidad ${u + 1}`)}</button></div>`;
}
const masteryChip = (c, u) => c.full && mastered(c, u) ? ` <span class="pill small">${tx('Mastered', 'Dominada')}</span>` : '';

/* Recommendation shown at the top of a lesson in a later unit when the unit before it is not mastered yet. */
function masteryBanner(c, i){
  if (!c.full || !c.units) return '';
  const u = unitOf(c, i); if (u < 1) return '';
  const p = u - 1; if (mastered(c, p) || mObj('masterySkip')[mKey(c, u)]) return '';
  return `<div class="note small mrec" role="note"><b>${tx('Recommended first:', 'Recomendado primero:')}</b> ${tx(`Unit ${u + 1} builds on Unit ${p + 1}. Pass the Unit ${p + 1} mastery check (${MCHECK_N} questions, ${MASTER_PCT}% to pass) so you start this unit on solid ground. If you already know it, the check takes a few minutes.`, `La unidad ${u + 1} se basa en la unidad ${p + 1}. Aprueba la prueba de dominio de la unidad ${p + 1} (${MCHECK_N} preguntas, ${MASTER_PCT}% para aprobar) para empezar esta unidad con buena base. Si ya lo sabes, la prueba toma pocos minutos.`)}
    <div class="row" style="margin-top:8px"><button class="btn sm" data-act="mStart" data-c="${c.slug}" data-u="${p}">${tx(`Take the Unit ${p + 1} check`, `Tomar la prueba de la unidad ${p + 1}`)}</button><button class="btn sm quiet" data-act="mSkip" data-c="${c.id}" data-u="${u}">${tx('Continue with this unit anyway', 'Seguir con esta unidad de todos modos')}</button></div></div>`;
}

/* ---------- The check itself ---------- */
let MC = null;
CV.mastery = c => {
  const back = `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p>`;
  if (!c.units) return back + `<div class="band"><h1 tabindex="-1">${tx('Unit mastery checks', 'Pruebas de dominio')}</h1><p>${tx('This course has no units yet.', 'Este curso aún no tiene unidades.')}</p></div>`;
  if (!MC || MC.cid !== c.id) {
    const n = c.units.filter((_, u) => mastered(c, u)).length;
    return back + `<div class="band"><h1 tabindex="-1">${tx('Unit mastery checks', 'Pruebas de dominio de las unidades')}</h1>
      <p class="muted">${tx(`Each unit has a ${MCHECK_N}-question check. Score ${MASTER_PCT}% or better to master the unit. We recommend mastering a unit before starting the next one, but you can always go on: you are in charge of your pace. Checks mix the unit's quick-check questions with practice questions on the same topics, so some will be new to you. No hints during a check.`, `Cada unidad tiene una prueba de ${MCHECK_N} preguntas. Con ${MASTER_PCT}% o más dominas la unidad. Te recomendamos dominar una unidad antes de empezar la siguiente, pero siempre puedes seguir: tú decides tu ritmo. Las pruebas mezclan preguntas de las comprobaciones rápidas con preguntas de práctica de los mismos temas, así que algunas serán nuevas. Sin pistas durante la prueba.`)}</p>
      <p><b>${tx(`${n} of ${c.units.length} units mastered`, `${n} de ${c.units.length} unidades dominadas`)}</b></p>
      <table class="stack"><thead><tr><th>${tx('Unit', 'Unidad')}</th><th class="num">${tx('Best', 'Mejor')}</th><th>${tx('Status', 'Estado')}</th><th></th></tr></thead><tbody>
      ${c.units.map((un, u) => { const r = mRec(c, u); return `<tr><td>${tx('Unit', 'Unidad')} ${u + 1}: ${esc(un.title)}</td><td class="num" data-l="${tx('Best', 'Mejor')}">${r ? r.best + '%' : '–'}</td><td data-l="${tx('Status', 'Estado')}">${!r ? tx('Not taken', 'Sin tomar') : r.best >= MASTER_PCT ? '✓ ' + tx('Mastered', 'Dominada') : tx('Not yet', 'Todavía no')}</td>
        <td class="num" data-l=""><button class="btn sm ${r && r.best >= MASTER_PCT ? 'quiet' : ''}" data-act="mStart" data-c="${c.slug}" data-u="${u}">${r ? tx('Retake', 'Repetir') : tx('Start', 'Empezar')}</button></td></tr>`; }).join('')}</tbody></table>
      <p class="tiny muted">${tx('Informal practice result saved on this device. Not an official score.', 'Resultado de práctica informal guardado en este dispositivo. No es una calificación oficial.')}</p></div>`;
  }
  const un = c.units[MC.u], head = `${back}<div class="band qbox"><p class="muted small">${tx('Unit', 'Unidad')} ${MC.u + 1} ${tx('mastery check', '· prueba de dominio')}: ${esc(un.title)}</p>`;
  if (MC.done) {
    const p = pct(MC.score, MC.list.length), ok = p >= MASTER_PCT, nx = MC.u + 1 < c.units.length ? mUnitLessons(c, MC.u + 1)[0] : null;
    const weak = [...new Set(MC.missed.map(x => x.t === 'quiz' ? x.i : null).filter(x => x !== null))];
    return head + `<h1 tabindex="-1">${ok ? tx('Unit mastered', 'Unidad dominada') : tx('Not mastered yet', 'Todavía no dominada')}</h1><div class="score">${MC.score}/${MC.list.length}</div>
      <p>${p}%. ${ok ? tx(`You reached ${MASTER_PCT}%. You're ready for the next unit.`, `Llegaste a ${MASTER_PCT}%. Estás listo para la siguiente unidad.`) : tx(`${MASTER_PCT}% masters the unit. Review the lessons below, then try the check again: you'll get a new mix of questions.`, `Con ${MASTER_PCT}% dominas la unidad. Repasa las lecciones de abajo y vuelve a intentarlo: tendrás una mezcla nueva de preguntas.`)}</p>
      ${!ok && weak.length ? `<h2>${tx('Lessons to review', 'Lecciones para repasar')}</h2><ul class="list">${weak.map(i => `<li><a href="#lesson-${c.slug}-${i}">${esc(c.lessons[i].title)}</a></li>`).join('')}</ul>` : ''}
      ${MC.missed.length ? `<h2>${tx('Review what you missed', 'Repasa lo que fallaste')}</h2>${MC.missed.map(x => { const q = mQ(c, x); return `<details><summary>${esc(q.q)}</summary><p style="margin-top:10px"><b>${tx('Answer', 'Respuesta')}:</b> ${esc(q.choices[q.answer])}</p><p>${esc(q.explanation)}</p>${typeof solveHTML === 'function' ? solveHTML(q) : ''}</details>`; }).join('')}` : ''}
      <div class="row" style="margin-top:12px">${ok && nx !== null ? `<a class="btn" href="#lesson-${c.slug}-${nx}">${tx(`Start Unit ${MC.u + 2}`, `Empezar la unidad ${MC.u + 2}`)}</a>` : ''}<button class="btn ${ok ? 'quiet' : ''}" data-act="mStart" data-c="${c.slug}" data-u="${MC.u}">${tx('Try a new check', 'Intentar otra prueba')}</button><button class="btn ghost" data-act="mHome">${tx('All unit checks', 'Todas las pruebas')}</button></div>
      <p class="tiny muted">${tx('Informal practice result. Not an official score.', 'Resultado de práctica informal. No es una calificación oficial.')}</p></div>`;
  }
  const x = MC.list[MC.i], q = mQ(c, x), ans = MC.picked !== null;
  return head + `${meter(pct(MC.i, MC.list.length))}<p class="muted small">${tx('Question', 'Pregunta')} ${MC.i + 1} ${tx('of', 'de')} ${MC.list.length}</p>
    ${x.t === 'bank' && typeof psg === 'function' ? psg(c, q) : ''}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1>
    <div class="opts" role="group" aria-label="${tx('Answer choices', 'Opciones de respuesta')}">${x.order.map((k, n) => { const cls = ans ? (k === q.answer ? 'right' : k === MC.picked ? 'wrong' : '') : ''; return `<button class="opt ${cls}" data-act="mAnswer" data-k="${k}" ${ans ? 'disabled' : ''}><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`; }).join('')}</div>
    ${ans ? `<div class="fb ${MC.picked === q.answer ? 'good' : 'bad'}" role="status"><b>${MC.picked === q.answer ? tx('Correct.', 'Correcto.') : tx('Not quite.', 'No exactamente.')}</b> ${MC.picked === q.answer ? '' : tx('The answer is ', 'La respuesta es ') + esc(q.choices[q.answer]) + '.'}<p style="margin:8px 0 12px">${esc(q.explanation)}</p>
    <button class="btn" data-act="mNext" id="nextq">${MC.i + 1 === MC.list.length ? tx('See results', 'Ver resultados') : tx('Next question', 'Siguiente pregunta')}</button></div>` : ''}</div>`;
};

/* ---------- Hints for untimed practice ---------- */
const normT = s => String(s || '').toLowerCase().replace(/[^a-z0-9áéíóúñ%$.\/-]+/g, ' ').replace(/\.(\s|$)/g, ' ').replace(/\s+/g, ' ').trim();
const bigWords = s => normT(s).split(' ').filter(w => w.length >= 5 && !/^\d/.test(w));
function hintSteps(q){
  /* A reason or step is held back when it names the right answer, or uses one of the right answer's own longer words
     that the question and the ruled-out choice do not already use, so a hint never points at the answer. */
  const right = normT(q.choices[q.answer]), given = new Set(bigWords(q.q));
  const names = (t, ch) => { if (right.length >= 1 && (' ' + normT(t) + ' ').includes(' ' + right + ' ')) return true;
    const tw = new Set(bigWords(t)), cw = new Set(bigWords(ch || '')); return bigWords(q.choices[q.answer]).some(w => tw.has(w) && !given.has(w) && !cw.has(w)); };
  const tells = /correct answer|the answer is|right answer|is correct|is the answer|the key is/i, out = [];
  if (Array.isArray(q.steps) && q.steps.length >= 3 && !names(q.steps[0]) && !tells.test(q.steps[0])) out.push({kind:'step', text:q.steps[0]});
  const wrong = q.choices.map((ch, k) => k).filter(k => k !== q.answer);
  const why = q.lang !== 'es' && Array.isArray(q.whyNot) ? new Map(q.whyNot.filter(x => x && x[1]).map(x => [x[0], x[1]])) : new Map();
  const safe = wrong.filter(k => why.has(q.choices[k]) && !names(why.get(q.choices[k]), q.choices[k]) && !tells.test(why.get(q.choices[k])));
  safe.sort((a, b) => why.get(q.choices[a]).length - why.get(q.choices[b]).length);   // shortest reason first: it gives the least away
  const rest = wrong.filter(k => !safe.includes(k)), maxOut = q.choices.length - 2;   // always leave at least two choices
  if (maxOut < 1) return out;
  [...safe, ...rest].slice(0, Math.min(2, maxOut)).forEach(k => out.push({kind:'cut', k, text:safe.includes(k) ? why.get(q.choices[k]) : ''}));
  return out;
}
function hintHTML(q, it){
  const hs = hintSteps(q); if (!hs.length) return '';
  const n = Math.min(it.hint || 0, hs.length);
  const shown = hs.slice(0, n).map(h => h.kind === 'step' ? `<li><b>${tx('Start here', 'Empieza aquí')}:</b> <span lang="en" data-ct>${esc(h.text)}</span></li>`
    : `<li><b>${tx('Rule out', 'Descarta')}:</b> <span data-ct>${esc(q.choices[h.k])}</span>${h.text ? ` <span class="muted" lang="en" data-ct>(${esc(h.text)})</span>` : ''}</li>`).join('');
  return `<div class="hintbox" style="margin-top:10px">${n ? `<ul class="list small" role="status">${shown}</ul>` : ''}${n < hs.length ? `<button class="btn sm quiet" data-act="hint">${n ? tx('Another hint', 'Otra pista') : tx('Need a hint?', '¿Necesitas una pista?')}</button>` : ''}${n ? `<p class="tiny muted" style="margin:6px 0 0">${tx('Hints never give the answer away. Try it, then read the explanation.', 'Las pistas nunca dan la respuesta. Inténtalo y luego lee la explicación.')}</p>` : ''}</div>`;
}

/* ---------- "Was this lesson clear?" ---------- */
const CLEAR = [['yes', 'Yes, clear', 'Sí, clara'], ['partly', 'Partly', 'En parte'], ['no', 'No, confusing', 'No, confusa']];
function lessonClearHTML(c, i){
  if (!c.full) return '';
  const key = c.id + ':' + i, r = mObj('clarity')[key], es = (c.lessons[i] || {}).lang === 'es' || esUI();
  const L = (en, sp) => es ? sp : en;
  return `<section class="clear noprint" style="margin:22px 0" aria-labelledby="clh"><h2 id="clh">${L('Was this lesson clear?', '¿Te quedó clara esta lección?')}</h2>
    <div class="row" role="group" aria-labelledby="clh">${CLEAR.map(([v, en, sp]) => `<button class="btn sm ${r && r.r === v ? '' : 'quiet'}" data-act="clear" data-c="${c.id}" data-i="${i}" data-v="${v}" aria-pressed="${!!(r && r.r === v)}">${L(en, sp)}</button>`).join('')}</div>
    ${r && r.r === 'yes' ? `<p class="small muted" role="status" style="margin-top:8px">${L('Thanks! Your answer is saved on this device.', '¡Gracias! Tu respuesta se guardó en este dispositivo.')}</p>` : ''}
    ${r && r.r !== 'yes' ? `<div style="margin-top:10px"><label for="clnote">${L('What was confusing? (optional)', '¿Qué no quedó claro? (opcional)')}</label><textarea id="clnote" maxlength="1500" placeholder="${L('For example: the second example skipped a step.', 'Por ejemplo: el segundo ejemplo se saltó un paso.')}">${esc(r.note || '')}</textarea>
      <div class="row" style="margin-top:8px"><button class="btn sm quiet" data-act="clearSave" data-c="${c.id}" data-i="${i}">${L('Save', 'Guardar')}</button>${typeof reportMail === 'function' ? `<button class="btn sm" data-act="clearSend" data-c="${c.id}" data-i="${i}">${typeof REQUEST_EMAIL !== 'undefined' && REQUEST_EMAIL ? L('Save and email to McLearn Media', 'Guardar y enviar a McLearn Media') : L('Save as a problem report', 'Guardar como reporte')}</button>` : ''}</div>
      <p class="tiny muted" style="margin-top:6px">${L('Saved on this device. Emailing opens your own email app, so nothing is sent until you press send. Please leave out private information.', 'Se guarda en este dispositivo. Enviar abre tu propia app de correo, así que nada se envía hasta que presiones enviar. No incluyas información privada.')}</p>
      ${r.r === 'no' || r.r === 'partly' ? `<p class="small" style="margin-top:6px">${L('Want it explained another way?', '¿Quieres otra explicación?')} ${c.lessons[i] && c.lessons[i].example ? L('Re-read the Show me example, ', 'Vuelve a leer el ejemplo, ') : ''}${L('try the flashcards, or ask the tutor.', 'usa las tarjetas o pregúntale al tutor.')}</p>` : ''}</div>` : ''}</section>`;
}

Object.assign(A, {
  mStart(b){ const c = bySlug(b.dataset.c), u = +b.dataset.u, go = () => { MC = {cid:c.id, u, list:unitPool(c, u), i:0, picked:null, score:0, missed:[], done:false}; const h = '#mastery-' + c.slug; if (location.hash === h) render(); else location.hash = h; };
    const w = ensureFull(c); if (w) w.then(go, () => toast(tx('This course could not be loaded. Check your connection and try again.', 'No se pudo cargar este curso. Revisa tu conexión e inténtalo de nuevo.'))); else go(); },
  mHome(){ MC = null; render(); },
  mAnswer(b){ if (!MC || MC.picked !== null) return; const c = byId(MC.cid), x = MC.list[MC.i], q = mQ(c, x), k = +b.dataset.k, ok = k === q.answer;
    MC.picked = k; S.questionAttempts++; if (ok) { MC.score++; S.correctAnswers++; } else MC.missed.push(x); if (x.t === 'bank') S.qLast[c.id + ':' + x.qi] = ok ? 1 : 0; save(); redraw(); const n = $('#nextq'); if (n) n.focus(); },
  mNext(){ const c = byId(MC.cid); MC.i++; MC.picked = null;
    if (MC.i >= MC.list.length) { MC.done = true; const p = pct(MC.score, MC.list.length), m = mObj('mastery'), k = mKey(c, MC.u), r = m[k] || {best:0, tries:0};
      m[k] = {best:Math.max(r.best, p), last:p, tries:r.tries + 1, date:new Date().toISOString()}; startCourse(c);
      log(`Unit ${MC.u + 1} mastery check (${c.title}): ${MC.score}/${MC.list.length}${p >= MASTER_PCT ? ', mastered' : ''}`); }
    save(); render(); },
  mSkip(b){ mObj('masterySkip')[b.dataset.c + ':' + b.dataset.u] = new Date().toISOString(); save(); redraw(); },
  hint(){ if (!P || P.exam || P.picked !== null) return; const it = P.list[P.i]; it.hint = (it.hint || 0) + 1; redraw(); const h = document.querySelector('.hintbox [role=status]'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({preventScroll:true}); } },
  clear(b){ const key = b.dataset.c + ':' + b.dataset.i, m = mObj('clarity'), old = m[key] || {}; m[key] = {r:b.dataset.v, note:b.dataset.v === 'yes' ? '' : (old.note || ''), date:new Date().toISOString()}; save(); redraw(); },
  clearSave(b){ const key = b.dataset.c + ':' + b.dataset.i, m = mObj('clarity'), ta = $('#clnote'); if (!m[key]) return; m[key].note = ta ? ta.value.trim().slice(0, 1500) : ''; save(); toast(tx('Saved. Thank you.', 'Guardado. Gracias.')); },
  clearSend(b){ const c = byId(b.dataset.c), i = +b.dataset.i, key = c.id + ':' + i, m = mObj('clarity'), ta = $('#clnote'), l = c.lessons[i]; if (!m[key]) return;
    m[key].note = ta ? ta.value.trim().slice(0, 1500) : ''; m[key].sent = new Date().toISOString();
    const r = {id:uid(), course:c.title, kind:'This lesson was unclear', note:(m[key].r === 'partly' ? 'Partly clear. ' : 'Confusing. ') + (m[key].note || ''), where:`Course: ${c.title}\nLesson ${i + 1}: ${l ? l.title : ''}`, page:location.hash || '#home', date:new Date().toISOString()};
    if (typeof reportList === 'function') { reportList().unshift(r); S.reports = S.reports.slice(0, 100); }
    log('Lesson feedback: ' + (l ? l.title : '')); save(); toast(tx('Saved. Thank you.', 'Guardado. Gracias.')); if (typeof reportMail === 'function') reportMail(r); }
});
if (typeof REPORT_KINDS !== 'undefined' && !REPORT_KINDS.includes('This lesson was unclear')) REPORT_KINDS.splice(REPORT_KINDS.length - 1, 0, 'This lesson was unclear');

/* Course page: add a link to the unit checks next to the other study tools. */
function masteryAfterRender(){
  const m = (location.hash.slice(1)).match(/^course-(.+)$/), c = m && bySlug(m[1]);
  if (!c || !c.full || !c.units) return;
  const g = document.querySelector(`#main a[href="#guide-${c.slug}"]`);
  if (g && !document.querySelector(`#main a[href="#mastery-${c.slug}"]`)) g.insertAdjacentHTML('afterend', `<a class="btn sm quiet" href="#mastery-${c.slug}">${tx('Unit mastery checks', 'Pruebas de dominio')}</a>`);
}
const _afterRenderMastery = afterRender;
afterRender = function(){ _afterRenderMastery.apply(this, arguments); masteryAfterRender(); };

/* ===================== Course status and verification stamp on every course page =====================
   Status is derived from evidence, never typed by hand. The evidence lives in source/evidence.json; catalog.py turns it
   into CATALOG[id].status at build time:
   - Preview: the content exists, but a dated, documented content review (naming the reviewer) is missing.
   - Reviewed: a dated, documented content review exists.
   - Verified Alignment (official exam prep only): the official specification was compared line by line, named and
     qualified subject-matter and assessment reviews are recorded, every official topic maps to lessons and practice,
     and every bank question explains why each wrong choice is wrong.
   No reviewer is ever invented: blank reviews keep a course at Preview. Every course is re-checked by its next date,
   and within 30 days of any official blueprint change. */
const addMonths = (d, m) => { const x = new Date(d + 'T12:00'); x.setMonth(x.getMonth() + m); return x.toISOString().slice(0, 10); };
var STATUS_INFO = {
  'Preview':'Content is complete and checked by McLearn, but no documented outside review has been recorded yet.',
  'Reviewed':'A dated, documented content review is on record.',
  'Verified Alignment':'Checked line by line against the official specification, reviewed by named, qualified subject-matter and assessment reviewers, with every official topic covered.'
};
function verifyInfo(c){
  const k = CATALOG[c.id]; if (!k || !k.evidence || !k.status) return null; const v = k.evidence;
  const spec = c.crosswalk && c.crosswalk.source ? c.crosswalk.source : c.division === 'original' ? 'McLearn Media course syllabus and rubric' : (c.publisher ? `${c.publisher} published test outline` : 'Published course outline');
  const next = v.next || addMonths(v.aligned, EVIDENCE_NEXT_MONTHS);
  return {...v, spec, next, due:new Date() > new Date(next + 'T23:59'), status:k.status, stats:k};
}
function courseStatus(c){ return (CATALOG[c.id] && CATALOG[c.id].status) || null; }
function statusBadge(c){ const s = courseStatus(c); return s ? `<span class="tag status-${s.level.split(' ')[0].toLowerCase()}" title="${esc(STATUS_INFO[s.level])}">${esc(s.level)}</span>` : ''; }
const verifyStamp = c => { const v = verifyInfo(c); if (!v) return '';
  const rv = (v.reviews || []).filter(r => r && r.by && r.date);
  return `<section class="sec band verify-stamp" aria-label="Verification status"><h2>Verification status</h2>
    <p><b>Course status:</b> ${statusBadge(c)} ${esc(STATUS_INFO[v.status.level])}</p>
    <p><b>Aligned to:</b> ${esc(v.spec)}, as of ${esc(fmtDate(v.aligned + 'T12:00'))}.</p>
    <p class="small">${esc(v.checked)}</p>
    <p class="small"><b>Expert review:</b> ${rv.length ? rv.map(r => `${esc(r.by)}${r.credential ? ', ' + esc(r.credential) : ''} (${esc(r.kind || 'content')} review, ${esc(fmtDate(r.date + 'T12:00'))})${r.record ? ` <a href="${esc(r.record)}" target="_blank" rel="noopener">record</a>` : ''}`).join('; ') : 'Not yet reviewed by an outside subject-matter expert.'} <b>Next review:</b> ${esc(fmtDate(v.next + 'T12:00'))}${v.due ? ' (due now)' : ''}, or within 30 days of any change to the official outline.</p>
    ${v.status.missing.length ? `<details class="small"><summary>What this course still needs for ${v.status.level === 'Preview' ? 'the next level' : 'Verified Alignment'}</summary><ul>${v.status.missing.map(m => `<li>${esc(m)}</li>`).join('')}</ul></details>` : ''}
    <p class="tiny muted">Spot an error? Use Report a problem on any lesson or question. Corrections are made as reports come in.</p></section>`; };
const _courseVerify = V.course;
V.course = c => { const html = _courseVerify(c), st = verifyStamp(c); if (!st) return html;
  const mk = '<section class="sec band" id="lessons">'; return html.includes(mk) ? html.replace(mk, st + mk) : html + st; };

/* ===================== Offline: course files on demand =====================
   The service worker (learn/sw.js) installs only the app itself. Each course file is saved for offline use the
   first time it is opened. Learners who want everything offline (for a trip, or a classroom with weak Wi-Fi)
   can save every course at once from Settings. */
const offlineBox = () => `<section class="band"><h2>Use courses offline</h2>
  <p class="small">The app works offline after your first visit. Each course is saved on this device the first time you open it, so a first visit downloads only what you use. To study any course without internet, save them all now (about ${Math.round(Object.keys(FULL).length * 0.6)} MB).</p>
  <button class="btn quiet" data-act="saveAllOffline">Save every course for offline use</button></section>`;
Object.assign(A, {
  async saveAllOffline(b){ if (!navigator.onLine) { toast('Connect to the internet first.'); return; }
    b.disabled = true; let ok = 0; const ids = Object.keys(FULL);
    for (const id of ids) { b.textContent = `Saving ${ok + 1} of ${ids.length}…`; try { const r = await fetch(FULL[id].file); if (r.ok) ok++; } catch (e) {} }
    b.disabled = false; b.textContent = 'Save every course for offline use';
    toast(ok === ids.length ? `All ${ok} courses are saved on this device.` : `${ok} of ${ids.length} courses saved. Try again for the rest.`); }
});
const _prefsOffline = V.preferences;
V.preferences = () => { const h = _prefsOffline(), mk = '<section class="band"><h2>Back up your progress</h2>'; return h.includes(mk) ? h.replace(mk, offlineBox() + mk) : h + offlineBox(); };


/* ===================== Boot ===================== */
/* Five learner areas, then a separate instructor workspace (collapsed unless you are in it). */
const NAVG = [['Home', ['home','coach','counselor']], ['Learn', ['explore','academic','original','pathway','mississippi','professor','packs']],
  ['Practice', ['practice','review','roadmap','tutor','insights','testday']], ['My progress', ['learning','record','portfolio','achievements','rewards','groups']],
  ['My account', ['account','preferences','help','request','privacy','terms']]];
const NAVX = ['Instructor workspace', ['instructor','studio','classkit','school']];
const navLabel = k => (NAV.find(n => n[0] === k) || [k, k])[1];
const navLinks = ks => ks.filter(k => NAV.some(n => n[0] === k)).map(k => `<a href="#${k}">${ico(k === 'preferences' ? 'settings' : I[k] ? k : ['terms','privacy'].includes(k) ? 'legal' : 'home')}${navLabel(k)}</a>`).join('');
$('#nav').innerHTML = NAVG.map(([h, ks]) => `<div class="navh">${h}</div><div class="nav">${navLinks(ks)}</div>`).join('')
  + `<details class="navx"${NAVX[1].includes((location.hash.slice(1).split(/[\/-]/)[0]) || '') ? ' open' : ''}><summary class="navh">${NAVX[0]}</summary><p class="tiny muted navxp">For teachers, tutors and course authors</p><div class="nav">${navLinks(NAVX[1])}</div></details>`;
$('#tabs').innerHTML = TABS.map(k => `<a href="#${k}">${ico(I[k] ? k : 'home')}${({home:'Home',explore:'Learn',practice:'Practice',learning:'My progress',account:'My account'})[k]}</a>`).join('');
$('#menuBtn').innerHTML = ico('menu'); $('#themeBtn').innerHTML = ico('moon');
$('#menuBtn').addEventListener('click', () => { const o = !$('#side').classList.contains('open'); $('#side').classList.toggle('open', o); $('#scrim').classList.toggle('open', o); $('#menuBtn').setAttribute('aria-expanded', String(o)); });
$('#scrim').addEventListener('click', closeMenu);
$('#themeBtn').addEventListener('click', () => { S.theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; save(); applyTheme(); if (location.hash === '#preferences') redraw(); });
if (window.matchMedia) matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => S.theme === 'system' && applyTheme());
window.addEventListener('hashchange', render);
$('#year').textContent = new Date().getFullYear(); $('.offline-badge').textContent = 'Offline';
if (S.examLive) P = S.examLive;
applyTheme(); applyTextSize(); render(); if (S.activity.length) persist();
if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol) && window.self === window.top) navigator.serviceWorker.register('./sw.js').catch(() => {});
}
