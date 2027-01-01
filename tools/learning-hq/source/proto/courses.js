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
    id:"praxis5001",
    division:"academic",
    category:"Educator preparation",
    title:"Praxis Elementary Education: Multiple Subjects (5001)",
    description:"Prepare for all four Praxis 5001 subtests: Reading and Language Arts, Mathematics, Social Studies and Science, with timed practice for each subtest.",
    level:"Intermediate",
    duration:30,
    lessons:[
      {
        title:"How Praxis 5001 works",
        content:`Praxis 5001 has four separately timed subtests: Reading and Language Arts (5002), Mathematics (5003), Social Studies (5004) and Science (5005), 4 hours 35 minutes in all.`,
        objective:"Describe the four subtests of Praxis 5001."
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
    title:"National Board for Gifted, Part 1: The Component 1 Test",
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
    id:"nbpts_ens_portfolio",
    division:"academic",
    category:"Educator preparation",
    title:"National Board for Gifted, Part 2: The Portfolio (Components 2 to 4)",
    description:"A step-by-step guide to the National Board Exceptional Needs portfolio for teachers of gifted students: scoring and the 110 standard, Component 2 differentiation, Component 3 videos and Component 4 assessment and reflection.",
    level:"Advanced",
    duration:20,
    lessons:[
      {
        title:"How the portfolio works",
        content:`Components 2, 3 and 4 are portfolio entries you prepare in your own classroom. Component 2 counts for 15 percent, Component 3 for 30 percent and Component 4 for 15 percent of the total score.`,
        objective:"Describe the weights and scoring of the three portfolio components."
      }
    ]
  },

  {
    id:"nbpts_gifted",
    division:"academic",
    category:"Educator preparation",
    title:"National Board for Gifted, Part 3: Gifted Education Mastery",
    description:"The gifted education knowledge underneath National Board Component 1 and the portfolio: development and theorists, law and ethics, fair identification and test scores, curriculum and acceleration, social-emotional and twice-exceptional support, and written-response practice.",
    level:"Advanced",
    duration:18,
    lessons:[
      {
        title:"How this course fits the National Board for Gifted path",
        content:`Gifted and talented teachers earn the National Board Exceptional Needs Specialist certificate; there is no separate gifted certificate. Part 3 builds the knowledge underneath Component 1 and the portfolio.`,
        objective:"Explain how Part 3 connects to Component 1 and the portfolio."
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
  },

  {
    id:"black_history",
    division:"original",
    category:"History",
    title:"Black History: Before Adam, Beyond the Chains",
    description:"Worldwide Black history from the first humans to today: ancient kingdoms, the Bible, Black people in North America before 1619, the slave trade and its laws, Haiti and Ethiopia, the first Black presidents, freedom movements in every region and around the world, COVID-19, how we honor the dead, and a timeline of every century. Choose your own state or country to see its history. Big claims are labeled by how well they are proven. Built from the book by Michael Shun McLaurin.",
    level:"High school",
    duration:43,
    lessons:[
      {
        title:"Africa, the cradle of humanity",
        content:`Fossils such as those from Jebel Irhoud in Morocco, about 300,000 years old, and genetic evidence show that Homo sapiens evolved in Africa. Every person alive today has African ancestors.`,
        objective:"Explain the fossil and genetic evidence that modern humans evolved in Africa."
      }
    ]
  },

  {
    id:"civil_service",
    division:"academic",
    category:"Career and government jobs",
    title:"Civil Service Exam Prep: Federal, State and Local Government Jobs",
    description:"Get ready for the written tests used to hire federal, Postal Service, state, county and city workers: reading, English, arithmetic, clerical speed and accuracy, reasoning and judgment, plus the licenses those jobs ask for. Independent prep; each agency sets its own exam.",
    level:"Beginner",
    duration:8,
    lessons:[
      {
        title:"What civil service is and why there are exams",
        content:`Civil service jobs are government jobs filled by merit, usually through an exam or a ranked review of applicants.`,
        objective:"Explain what civil service is and why governments use exams to hire."
      }
    ]
  },

  {
    id:"medterm",
    division:"original",
    category:"Health careers",
    title:"Medical Terminology and the Human Body",
    description:"The foundation of every healthcare career: how medical words are built from roots, prefixes and suffixes, safe abbreviations, and the anatomy, conditions, tests and procedures of every body system, ending with turning a chart note into plain language. Education, not medical advice.",
    level:"Beginner",
    duration:8,
    lessons:[
      {
        title:"Word parts: roots, combining forms, prefixes and suffixes",
        content:`Most medical words are built from a small set of reusable parts. Learn the root, the prefix, the suffix and the combining vowel, and you can read words you have never seen.`,
        objective:"Identify the parts of a medical term and define it from its parts."
      }
    ]
  },

  {
    id:"tech_plus",
    division:"academic",
    category:"Technology careers",
    title:"Computer and IT Fundamentals (CompTIA Tech+ Prep)",
    description:"Learn how computers, networks, software, data and security work, and prepare for the CompTIA Tech+ (FC0-U71) exam. Independent prep, not affiliated with or endorsed by CompTIA.",
    level:"Beginner",
    duration:8,
    lessons:[
      {
        title:"How computers work: input, processing, output and storage",
        content:`Every computer follows the same cycle: it takes input, processes it, gives output and stores results.`,
        objective:"Describe the input, processing, output and storage cycle."
      }
    ]
  },

  {
    id:"cna",
    division:"academic",
    category:"Health careers",
    title:"Nurse Aide (CNA) Exam and Career Prep",
    description:"Prepare for the state nurse aide (CNA) knowledge exam: residents' rights, communication, infection control, safety, daily care, vital signs, mobility and what the skills test asks for. Independent prep; hands-on training comes from your state-approved program.",
    level:"Beginner",
    duration:8,
    lessons:[
      {
        title:"What a nurse aide does",
        content:`Nurse aides give hands-on daily care under the supervision of a licensed nurse: bathing, dressing, feeding, moving clients safely, measuring vital signs and reporting changes.`,
        objective:"Describe the nurse aide's duties and who supervises them."
      }
    ]
  },

  {"id": "mental_wellness", "division": "original", "category": "Health and human development", "title": "Mental Health and Wellness", "description": "A complete McLearn Media course for teens and adults in eight units: understanding mental health, mental fatigue and burnout, common conditions, coping skills, finding care, supporting someone, mental health at home, school and work, and crisis help with a safety plan. Educational and awareness content only. McLearn Media is not a healthcare provider, therapist or accredited institution. This course does not diagnose, treat or replace licensed medical or mental health care. If you or someone else is in immediate crisis in the U.S., call or text 988 (Suicide & Crisis Lifeline) or call 911.", "tagline": "Understand mental health, cope with hard days, find care and help someone you love.", "level": "Beginner", "duration": 16, "lessons": [{"title": "What mental health is", "content": "Everyone has mental health, the same way everyone has physical health. It is about how you think, how you feel, how you treat people and how you get through a hard day. It can be strong one month and shaky the next.", "objective": "Describe mental health as a range that moves, and tell a hard day from a health condition."}, {"title": "Mental fatigue", "content": "You read the same line four times. You stare into the fridge and cannot pick. Someone asks a simple question and you want to cry. You are not lazy. Your mind is tired.", "objective": "Tell mental fatigue from laziness and plan a real recovery break."}, {"title": "Anxiety and panic", "content": "Everyone gets anxious. Your hands sweat before a speech, and then it is over. An anxiety disorder is different. The fear is bigger than the danger, it stays for months, and it starts to run your life.", "objective": "Describe anxiety disorders and panic attacks, and say what helps."}, {"title": "Settling the body", "content": "When a wave of feeling hits, you do not have to fix your life. You have to get through the next few minutes without making things worse. That is a skill, and you can practice it before you need it.", "objective": "Practice three ways to steady yourself and choose the one that suits you."}, {"title": "When and how to ask for help", "content": "Most people wait too long. They wait until it is \"bad enough.\" But you do not wait until a tooth falls out to see a dentist. If something has gone on for two weeks or more, or it gets in the way of sleep, work, school, eating or the people you love, that is enough.", "objective": "Decide when to reach out, and make a first call with a simple script."}, {"title": "Warning signs and 988", "content": "If you are in crisis right now, you can stop reading. Call or text 988. If a life is in danger, call 911. You do not need to finish a lesson to deserve help.", "objective": "Name signs of a suicide crisis, and explain what happens when you contact 988."}]},
  {"id": "substance_recovery", "division": "original", "category": "Health and human development", "title": "Substance Use, Addiction and Recovery", "description": "A complete McLearn Media course for teens and adults in seven units: understanding addiction, knowing the substances, spotting the signs and responding to an overdose, treatment that works, coping and recovery, living with a mental health condition and a substance use disorder at the same time, and helping someone get help. Educational and awareness content only. McLearn Media is not a healthcare provider, detox facility, treatment center or accredited institution. This course does not diagnose, treat or replace licensed medical, mental health or addiction care. Stopping alcohol, benzodiazepines or some other substances suddenly can be dangerous. Talk with a medical professional first. In the U.S., call 911 in an emergency. Call or text 988 in a mental health or substance use crisis. For free, private treatment referrals at any hour, call SAMHSA at 1-800-662-4357.", "tagline": "Understand addiction, spot the signs, act in an overdose, find treatment and help someone you love.", "level": "Beginner", "duration": 18, "lessons": [{"title": "Use, misuse and addiction", "content": "Most people know someone touched by this. Maybe it is you. In 2025, a large national survey estimated that about 44.6 million people in the United States, aged 12 or older, had a substance use disorder in the past year. Most of them got no treatment. So if you feel alone with this, you are not. You are in a very large room where many people are afraid to speak first.", "objective": "Sort everyday situations into use, misuse and signs of a disorder."}, {"title": "Opioids and fentanyl", "content": "Opioids include medicines such as morphine, oxycodone and hydrocodone, and street drugs such as heroin and illegally made fentanyl. They block pain. They can also bring a wave of calm. And they slow breathing. Too much, and breathing stops. That is how an opioid overdose kills.", "objective": "Explain why opioids can stop breathing, and why street drugs are so unpredictable now."}, {"title": "Overdose: see it and act", "content": "This may be the most important lesson in the course. It is always open, and you can come back to it at any time. If this is happening now, call 911 and put the phone on speaker.", "objective": "Recognize an opioid overdose, and put the emergency steps in order."}, {"title": "What treatment is", "content": "When people hear \"treatment,\" they picture a building in the hills where someone goes for 28 days and comes home fixed. Real care is wider than that, and most of it happens while people sleep in their own beds.", "objective": "Match levels of care to needs, and explain what happens in a first visit."}, {"title": "Riding out a craving", "content": "A craving feels like a command. It is not. It is a wave. It climbs, it peaks and it falls, whether you use or not. Most people who have not learned this think that it will climb forever unless they give in. So the first tool is a fact: it will pass.", "objective": "Use three tools to get through a craving without using."}, {"title": "Why both happen together", "content": "Some people carry one heavy bag. Some carry two, and the two are tied together. When a person has a mental health condition and a substance use disorder at the same time, professionals call it co-occurring disorders. You may also hear \"dual diagnosis.\"", "objective": "Explain what co-occurring disorders are, and draw the two-way cycle between them."}]},
  {
    id:"autism",
    division:"original",
    category:"Health and human development",
    title:"Understanding and Living with Autism",
    description:"Everything to know, and what most people don't know, about autism and living with autism: diagnosis, history and myths, sensory needs, communication and AAC, supports and the ABA debate, school rights under IDEA and 504 with Mississippi contacts, and adult life. For families, teachers, autistic teens and adults. Education, not diagnosis.",
    level:"Beginner to intermediate",
    duration:12,
    lessons:[
      {
        title:"Autism: a different way of developing",
        content:`Autism is a lifelong neurodevelopmental condition. The CDC's 2022 data found about 1 in 31 eight-year-olds had been identified as autistic. Each autistic person has their own mix of strengths and support needs.`,
        objective:"Describe autism as a lifelong neurodevelopmental difference and explain what spectrum means."
      }
    ]
  },

  {
    id:"financial_literacy",
    division:"finance",
    category:"Personal finance",
    title:"Financial Literacy: Build, Manage and Protect Your Money",
    description:"The foundation course: budgeting, banking, saving, credit, debt, taxes, benefits, investing basics, fraud protection and insurance, ending with your own personal financial action plan. Also the high school personal finance course for homeschool. Education only, not financial advice.",
    level:"Beginner",
    duration:16,
    lessons:[
      {
        title:"Understanding income, expenses and cash flow",
        content:"Financial literacy begins with understanding where money comes from and where it goes.",
        objective:"Distinguish income, expenses, assets, liabilities, net worth and cash flow, and calculate cash flow and net worth for a household."
      }
    ]
  },

  {
    id:"money_basics",
    division:"finance",
    category:"Personal finance",
    title:"Money Basics: Budgeting and Saving",
    description:"Budgeting, paychecks, banking, saving, smart spending, scams and insurance: the money skills everyone needs, with worked examples and your own one-page money plan. Education only, not financial advice.",
    level:"Beginner",
    duration:12,
    lessons:[
      {
        title:"How money works in your life",
        content:"Money comes in as income and goes out as expenses. Seeing that flow, and the trade-offs in every choice, is where financial literacy begins.",
        objective:"Describe the flow of income and expenses in a household and explain needs, wants and opportunity cost with your own examples."
      }
    ]
  },

  {
    id:"credit_debt",
    division:"finance",
    category:"Personal finance",
    title:"Credit and Debt: Build Credit, Borrow Wisely, Get Out of Debt",
    description:"Credit reports and scores, building credit from scratch, credit cards, car and home loans, high-cost credit, paying off debt, and your rights with collectors and courts, ending with your own credit and debt plan. Education only, not financial or legal advice.",
    level:"Beginner",
    duration:12,
    lessons:[
      {
        title:"What credit is and why it matters",
        content:"Credit is trust turned into money.",
        objective:"Define credit, compare revolving, installment and open credit, calculate the cost of borrowing, and explain who uses credit information and why."
      }
    ]
  },

  {
    id:"college_pay",
    division:"finance",
    category:"Personal finance",
    title:"Paying for College: Aid, Scholarships and Smart Borrowing",
    description:"The real cost of college and training, the FAFSA, grants, Mississippi state aid and scholarships, federal and private student loans after the 2026 changes, repayment and forgiveness, and finishing on time, ending with your own college funding plan. Education only, not financial advice.",
    level:"Beginner",
    duration:12,
    lessons:[
      {
        title:"The real cost of college and training",
        content:"The cheapest degree is the one you finish.",
        objective:"Break down cost of attendance, distinguish sticker price from net price, and compare costs across community colleges, public and private universities and career training."
      }
    ]
  },

  {
    id:"investing_basics",
    division:"finance",
    category:"Personal finance",
    title:"Investing Basics: Grow Your Money for the Long Term",
    description:"Compound growth, risk and return, stocks, bonds, Treasuries and funds, diversification and fees, 401(k)s, IRAs, HSAs and accounts for kids with 2026 limits, investment taxes, choosing help and avoiding fraud, ending with your own investment plan. Education only, no investment picks.",
    level:"Beginner",
    duration:12,
    lessons:[
      {
        title:"Why invest: compound growth and inflation",
        content:"Time in the market beats timing the market.",
        objective:"Explain how compound growth builds wealth over time, how inflation erodes cash, and estimate growth with the Rule of 72."
      }
    ]
  },

  {
    id:"taxes101",
    division:"finance",
    category:"Personal finance",
    title:"Taxes 101: Understand, File and Plan Your Taxes",
    description:"How federal and Mississippi taxes work with 2026 brackets, paychecks and the W-4, first-job rules, the new tips and overtime deductions, filing and free help, the Child Tax Credit, EITC and education credits, side income and estimated taxes, IRS notices and scams, ending with your own year-round tax plan. Education only, not tax advice.",
    level:"Beginner",
    duration:12,
    lessons:[
      {
        title:"Why we pay taxes and the main types",
        content:"File on time, even if you can't pay.",
        objective:"Identify the main types of taxes individuals pay, what each one funds, and which level of government collects it."
      }
    ]
  },

  {
    id:"small_biz_money",
    division:"finance",
    category:"Personal finance",
    title:"Money for Small Business: Start, Price, Fund and Protect",
    description:"The money side of starting and running a small business, with Mississippi rules: testing an idea and startup costs, structures and registrations, pricing, markup and margin, break-even and the P&L, cash flow and budgets, invoicing and inventory, funding from savings, grants, loans and investors (explained, never matched), business taxes, payroll and owner retirement plans, and insurance, contracts and fraud, ending with your own business financial plan. Education only, not financial, tax or legal advice.",
    level:"Beginner",
    duration:12,
    lessons:[
      {
        title:"From idea to business: testing demand and startup costs",
        content:"Customers first, equipment later.",
        objective:"Test whether customers will pay for an idea, estimate startup costs, and decide whether to start small as a side business."
      }
    ]
  },

  {
    id:"management",
    division:"original",
    category:"Business and management",
    title:"Advanced Management Accelerator",
    description:"For experienced managers and future general managers: how finance, operations, people and strategy connect; financial statements and managerial economics; bottlenecks, Lean, scorecards and budgets; leading managers, psychological safety and decisions under pressure; change, digital strategy and responsible AI, remote teams and partnerships; a manager-as-coach track; and a management simulation and action learning capstone.",
    level:"Advanced",
    duration:16,
    lessons:[
      {
        title:"How the parts of a business connect",
        content:`Every organization promises value, delivers it, turns it into money and depends on people. These are four views of one system, so a decision in one function moves the others. Advanced managers trace each decision through all four before approving it.`,
        objective:"Explain how decisions in one function (sales, operations, finance, people) create effects in the others, and trace one decision through the whole business before approving it."
      }
    ]
  }
  ,
  {
    id:"electrician",
    division:"original",
    category:"Skilled trades",
    title:"Electrician Training: Safety, Theory, Code and Licensing Prep",
    description:"For future electricians, apprentices and journeyman exam candidates: the path to a license, shock and arc flash safety, lockout/tagout and PPE, how the NEC works; Ohm's law, AC and three-phase power, transformers, motors and voltage drop; conductors, wiring methods, grounding, bonding and protection; branch circuits, switching, commercial work and conduit bending; meters, troubleshooting, solar, EV charging and generators; licensing exams, load calculations, contracting and a capstone. Preparation only; licenses come from your state.",
    level:"Beginner to Intermediate",
    duration:18,
    lessons:[
      {
        title:"The electrician's trade and the path to a license",
        content:`Electricians install, maintain and repair the wiring that brings power safely to homes and businesses. In the U.S., the right to do electrical work for others comes from a state or local licensing authority after supervised apprenticeship hours and an exam. This course prepares you for that path; it cannot license you.`,
        objective:"Describe the main kinds of electrical work and the usual U.S. path from helper or apprentice to journeyman, master and contractor, and identify the official body that licenses electricians where you live."
      }
    ]
  }
  ,
  {
    id:"plumbing",
    division:"original",
    category:"Skilled trades",
    title:"Plumbing Training: Safety, Systems, Code and Licensing Prep",
    description:"For future plumbers, apprentices and journeyman exam candidates: the path to a license, trench, confined space and hot work safety, the IPC and UPC, materials and plumbing math; water service, sizing, water heaters, backflow and water quality; traps, drain sizing, venting, sewers and septic; fixtures, rough-in, fuel gas and accessible fixtures; service calls, leaks, drain cleaning and troubleshooting; licensing exams, specialty credentials, estimating, ethics and a bathroom-addition capstone. Preparation only: licenses come from your state.",
    level:"Beginner to Intermediate",
    duration:18,
    lessons:[
      {
        title:"The plumber's trade and the path to a license",
        content:`Plumbers protect public health by bringing clean water in and carrying wastewater safely out. In the U.S., the right to do plumbing work for others comes from a state or local licensing authority after supervised apprenticeship hours and an exam. This lesson maps the path from apprentice to journeyman, master and contractor.`,
        objective:"Describe the kinds of plumbing work and the usual U.S. path from apprentice to journeyman, master and contractor, and identify the official body that licenses plumbers where you live."
      }
    ]
  }
  ,
  {
    id:"hvac",
    division:"original",
    category:"Skilled trades",
    title:"HVAC Training: Heating, Air Conditioning, Refrigeration and EPA 608 Prep",
    description:"A complete McLearn Media course for future and early-career HVACR technicians, helpers, career changers and anyone preparing for the EPA Section 608 exam or a state or local mechanical license. Six units cover the trade, safety, heat, pressure, humidity and HVAC math; the refrigeration cycle, superheat and subcooling, EPA 608 Core and Types I, II and III, recovery, evacuation and the A2L refrigerant transition; electrical basics, motors, capacitors, thermostats, wiring diagrams and safety controls; gas furnaces, combustion and carbon monoxide safety, heat pumps, boilers and no-heat troubleshooting; load calculations, ducts and static pressure, indoor air quality, efficiency ratings and installing and commissioning a split system; and no-cool service, commercial HVAC and refrigeration, exam preparation, running an honest business and a heat pump replacement capstone. Preparation only: McLearn does not grant EPA 608 certification, NATE certification or any license.",
    level:"Beginner to Intermediate",
    duration:18,
    lessons:[
      {
        title:"The HVAC trade and the path to a career",
        content:"Heating, ventilation, air conditioning and refrigeration (HVACR) technicians keep people comfortable, keep food cold and medicine safe, and keep buildings healthy. In heat waves and cold snaps, their work protects lives. The trade combines mechanical skill, electrical troubleshooting, refrigeration science and customer service.",
        objective:"Describe the kinds of HVACR work, the usual paths into the trade, and the difference between federal EPA Section 608 certification, voluntary industry certifications and the state or local licenses that apply where you live."
      }
    ]
  }
  ,
  {
    id:"ministry",
    division:"original",
    category:"Faith and ministry",
    title:"Ministry and Preaching: Foundations for Pastoral Service",
    description:"A complete McLearn Media course for people sensing a call to ministry, licensed and lay ministers, deacons, chaplains in training, and anyone preparing for a church's licensing or ordination process. Six units cover discerning a call, ordination and licensing across traditions, theological education and the minister's spiritual life; how the Bible came to us, study tools and interpreting every kind of biblical writing; sermon forms, finding a central idea, structure, illustration, application, delivery and preaching traditions; listening, hospital and hospice visits, grief and funerals, crisis and mental health, and marriage preparation; worship and sacraments, church governance, discipleship and volunteers, church money, clergy taxes and the law, and outreach and chaplaincy; and ethics, safeguarding, burnout, officiating and a capstone ministry portfolio. Respectful across Christian traditions. Preparation only: McLearn does not ordain, license or endorse anyone.",
    level:"Beginner to Intermediate",
    duration:18,
    lessons:[
      {
        title:"What ministry is and understanding a call",
        content:"Ministry means service. In the New Testament, the Greek word diakonia, often translated ministry, describes everything from waiting tables to proclaiming the gospel. Every Christian tradition teaches that all believers are called to serve, and most also set apart some people for public, recognized leadership: pastors, priests, ministers, elders, deacons, chaplains and evangelists. This course is about preparing for that recognized, public kind of ministry, especially preaching and pastoral care.",
        objective:"Describe the main kinds of Christian ministry and explain how churches commonly help a person test an inner sense of calling through prayer, community, gifts and experience."
      }
    ]
  }
  ,
  {
    id:"jobsite_safety",
    division:"original",
    category:"Skilled trades",
    title:"Jobsite Safety: OSHA 10 and 30 Construction Prep",
    description:"A complete McLearn Media course for construction workers, apprentices, new and future supervisors, career changers and anyone getting ready for an OSHA 10- or 30-hour construction class. Six units cover why jobsite safety matters, how OSHA works and your rights; falls, ladders, scaffolds, fall arrest, rescue and aerial lifts; struck-by, trenching and excavation, machinery and lockout, electrical hazards, power lines, cranes and rigging; hazard communication, silica, lead, asbestos, noise, heat and cold and confined spaces; PPE, hand and power tools, fire and hot work, materials handling, housekeeping, ergonomics and emergencies; and supervising safety, OSHA inspections and recordkeeping, incident investigation, fatigue, impairment and mental health, with a site-specific safety plan capstone. Preparation only: McLearn is not an OSHA-authorized trainer and does not issue OSHA 10 or 30 cards.",
    level:"Beginner to Intermediate",
    duration:16,
    lessons:[
      {
        title:"Why jobsite safety matters and how OSHA works",
        content:"Every worker deserves to go home safe at the end of the day. Construction builds homes, schools, roads and hospitals, but it is also one of the most dangerous kinds of work in the United States. Learning to recognize and control hazards is the first skill every tradesperson needs, whether you plan to be an electrician, plumber, HVAC technician, carpenter, welder or laborer.\n\nWhat this course is, and what it is not. This McLearn Media course teaches the safety knowledge covered in OSHA 10-hour and 30-hour construction outreach courses: OSHA and your rights, the Focus Four hazards (falls, struck-by, caught-in or between, and electrocution), health hazards, tools, equipment, fire, emergencies and supervising safety. McLearn is not an OSHA-authorized outreach training provider, and this course does not give you an OSHA 10 or 30 card (a Department of Labor completion card). Lesson 1.3 explains how to get a real card. Finishing this course earns a McLearn Course Completion Record. Hands-on safety skills, such as inspecting a harness or using a gas monitor, must be learned with qualified trainers and your employer.\n\nThe numbers. According to the Bureau of Labor Statistics Census of Fatal Occupational Injuries, 5,070 workers died from work injuries in the United States in 2024. Construction and extraction occupations had 1,032 of those deaths, and 370 of them were falls, slips and trips. In 2023, the construction industry accounted for about one in five worker deaths in the country. Behind every number is a family. Thousands more workers are injured every year, many with injuries that change their lives.\n\nThe Focus Four. OSHA calls the leading causes of construction deaths the Focus Four (also called the Fatal Four): falls, struck-by, caught-in or between, and electrocution. In 2023, according to OSHA's analysis of BLS data, these four hazards caused more than half of construction worker deaths, and falls alone caused about 39 percent. Units 2 and 3 cover them in depth.\n\nThe OSH Act and OSHA. Congress passed the Occupational Safety and Health Act in 1970. It created the Occupational Safety and Health Administration (OSHA), part of the U.S. Department of Labor, to set and enforce workplace safety and health standards and provide training and assistance. The law also created NIOSH, the National Institute for Occupational Safety and Health, part of the CDC, which researches workplace hazards and recommends ways to prevent them.\n\nOSHA standards. OSHA's rules are published in Title 29 of the Code of Federal Regulations (CFR). Construction standards are in Part 1926; general industry standards, which cover factories, warehouses, maintenance and many other workplaces, are in Part 1910. When you see a reference like 1926.501, it means Part 1926, section 501, the construction fall protection rule. The standards are free to read online at osha.gov and ecfr.gov.\n\nThe General Duty Clause. Not every hazard has its own standard. Section 5(a)(1) of the OSH Act, called the General Duty Clause, requires every employer to keep the workplace free from recognized serious hazards that are causing or likely to cause death or serious physical harm. OSHA has used it for hazards such as heat and workplace violence.\n\nState plans. States may run their own OSHA-approved safety programs, called State Plans, which must be at least as effective as federal OSHA and can be stricter. According to OSHA, 22 State Plans cover both private employers and state and local government workers, and 7 cover only state and local government workers. In other states, federal OSHA covers private employers. Find out which applies to your jobsite at osha.gov/stateplans.\n\nWho is not covered. OSHA does not cover self-employed people with no employees, immediate family members of farm employers, or workplaces regulated by another federal agency (such as mines, covered by MSHA). Public employees in states without a State Plan may not be covered by OSHA at all.\n\nSafety is everyone's job. Laws set the minimum. Real safety comes from people who speak up, plan their work, use the right equipment and look out for each other.",
        objective:"Explain why construction is one of the most dangerous industries, describe how OSHA, its standards and state plans work, and find the safety rules that apply where you work."
      }
    ]
  }
  ,
  {
    id:"carpentry",
    division:"original",
    category:"Skilled trades",
    title:"Carpentry and Construction Training: Tools, Framing, Finishing and Career Prep",
    description:"A complete McLearn Media course for future carpenters, construction apprentices, career changers, DIY homeowners and anyone getting ready for a carpentry or construction program. Six units cover the trade, safety, hand and power tools and lumber; construction math, estimating, drawings, codes and layout; foundations, concrete, sill plates, floor framing and materials handling; wall and roof framing, stairs, sheathing, weather barriers, flashing, windows and doors; roofing, siding, insulation, drywall, trim, cabinets, remodeling and decks; and communication, estimating and contracts, contractor licensing and business, exam preparation and a backyard shed capstone plan. Training only: it is not an NCCER credential, apprenticeship hours or a contractor license.",
    level:"Beginner to Intermediate",
    duration:16,
    lessons:[
      {
        title:"The carpentry trade and the path to a career",
        content:"Carpenters build and repair the frameworks and finishes of buildings, bridges, forms for concrete and much more. On a house, carpenters lay out walls, frame floors and roofs, set windows and doors, hang drywall, install trim and cabinets, and build decks and stairs. On commercial jobs they build concrete forms, metal stud walls, scaffolds and finish interiors. It is one of the oldest trades and still one of the most in demand.\n\nWhat this course is, and what it is not. This McLearn Media course teaches the knowledge behind the trade: safety, tools, materials, construction math, drawings, layout, foundations, framing, the building envelope, finishing work and the business side. It prepares you for an apprenticeship, a construction program, industry credential exams and contractor licensing exams. It cannot give you a credential, apprenticeship hours or a license, and hands-on skills must be learned on real work under a qualified person.\n\nKinds of carpentry work:\n1. Rough carpentry and framing: floors, walls, roofs and sheathing.\n2. Finish carpentry: trim, doors, stairs, cabinets and built-ins.\n3. Concrete form carpentry: building forms for footings, walls, slabs and columns.\n4. Commercial interiors: metal studs, ceilings, doors and hardware.\n5. Remodeling and repair: older homes, additions, kitchens, baths and decks.\n6. Specialty work: scaffolding, timber framing, millwork and set carpentry.\nMany carpenters later become foremen, superintendents, estimators, inspectors or contractors.\n\nPay and outlook. According to the U.S. Bureau of Labor Statistics (BLS), the median annual wage for carpenters was $60,580 in May 2025. BLS projects employment to grow about 4 percent from 2025 to 2035, with about 62,800 openings a year, mostly to replace workers who retire or leave. Pay varies a lot by region, union status, specialty and experience, so check local wage data on CareerOneStop or your state labor agency.\n\nPaths into the trade:\n1. Registered apprenticeship: paid on-the-job training under journey-level carpenters plus related classroom instruction, often three to four years. Apprenticeships are run by unions (such as carpenters' union training centers), contractor associations and employers, and are registered with the U.S. Department of Labor or a state apprenticeship agency. Apprenticeship.gov lists openings.\n2. Career and technical education: high school construction programs, community colleges and Job Corps.\n3. Starting as a helper or laborer and learning on the job.\n4. Pre-apprenticeship programs that prepare people to apply, including programs for women, veterans and people returning from incarceration.\n\nCredentials, apprenticeship and licenses are different things:\n1. McLearn learning: this course and its Course Completion Record.\n2. Industry credentials: for example, NCCER (the National Center for Construction Education and Research) issues credentials when you complete its curriculum and assessments through an NCCER-accredited training sponsor. Its Core curriculum, a common starting point, covers basic safety, construction math, hand and power tools, construction drawings, basic rigging, communication, employability and materials handling. McLearn is not affiliated with NCCER.\n3. Apprenticeship: hours and completion certificates come only from a registered program.\n4. Licensing: many states, cities or counties license general or residential contractors, and some license specific trades; rules vary widely. Employees usually work under a licensed contractor. Check your state's contractor licensing board and your city's building department.\n\nWhat makes a good carpenter. Accuracy with measurements, comfort with math, problem solving, physical stamina, careful safety habits, teamwork and pride in craftsmanship. Reliability matters: showing up on time, ready to work, is the first thing employers notice.\n\nIs carpentry a good fit? Carpentry suits people who like working with their hands, solving practical problems and seeing visible results at the end of the day. It is physical work, often outdoors and in all seasons, with early starts. If you are unsure, try a short pre-apprenticeship, a Habitat for Humanity build or a school shop class before committing. Talking with working carpenters about their best and worst days is one of the most useful things you can do.",
        objective:"Describe the kinds of carpentry and construction work, the usual paths into the trade, and the difference between McLearn training, industry credentials such as NCCER, apprenticeship and state or local contractor licensing."
      }
    ]
  }
];

// CAREER_FOUNDATIONS_RELEASE: scoped short courses, not full training programs.
courses.push(...[
  {
    "id": "adn",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to the Associate Degree in Nursing (ADN)",
    "description": "Plan prerequisite study, academic workload and supervised clinical education for an associate nursing route. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Plan prerequisite study, academic workload and supervised clinical education for an associate nursing route.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Prerequisite map",
        "content": "Program prerequisites differ. Build a table from each college's current admissions page rather than relying on a friend's transcript. Identify course sequence, grades, recency rules, accepted transfers and deadlines. A prerequisite is a requirement before a later course; a corequisite is taken alongside it. A missed prerequisite can delay an entire cohort.",
        "objective": "Explain prerequisite map and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "automotive",
    "division": "original",
    "category": "Trade career foundations",
    "title": "Introduction to Automotive Service",
    "description": "Explore vehicle systems, diagnostic thinking and supervised training requirements. Three focused lessons, guided application tasks and a short formative self-check. Independent trade career orientation, not operating instructions, apprenticeship hours, OSHA training, approved hands-on instruction or a trade license. Verify training and legal requirements locally.",
    "tagline": "Explore vehicle systems, diagnostic thinking and supervised training requirements.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "trades",
    "tags": [
      "career",
      "trades",
      "trades"
    ],
    "lessons": [
      {
        "title": "Systems overview",
        "content": "Vehicles contain powertrain, electrical, braking, steering and other interacting systems. A symptom can have multiple causes; gather context before concluding which component failed. Safety-critical vehicle work requires trained technicians and appropriate equipment.",
        "objective": "Explain systems overview and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "billing_coding",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Medical Billing and Coding",
    "description": "Learn the distinction between clinical documentation, code systems, billing workflow and ethical review. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Learn the distinction between clinical documentation, code systems, billing workflow and ethical review.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Claims and code systems",
        "content": "A medical code represents documented information in a standardized system. Diagnosis and procedure code sets serve different purposes; a claim communicates information to a payer. Codes must be supported by the actual authorized record and official coding rules. This course introduces workflow, not official code assignment or reimbursement advice.",
        "objective": "Explain claims and code systems and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "biomed_tech",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Biomedical Equipment Technology",
    "description": "Explore medical equipment maintenance concepts, service records and safe escalation without servicing live equipment. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore medical equipment maintenance concepts, service records and safe escalation without servicing live equipment.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Asset lifecycle",
        "content": "Biomedical equipment technicians support the lifecycle of healthcare equipment: acquisition, inventory, maintenance, service and retirement. Safety-critical equipment requires authorized personnel, service procedures and testing. A student can learn asset management on fictional records without operating or modifying clinical equipment.",
        "objective": "Explain asset lifecycle and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "bloodborne",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Bloodborne Pathogens",
    "description": "Learn occupational exposure-control concepts and why employer-specific safety training is necessary. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Learn occupational exposure-control concepts and why employer-specific safety training is necessary.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Exposure control",
        "content": "Bloodborne pathogens are microorganisms that can be transmitted through infected blood. OSHA's requirements address employers with occupational exposure. An exposure control plan describes how a workplace manages risk through controls, training and procedures. This primer is not OSHA-required employer training.",
        "objective": "Explain exposure control and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "bsn",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to the Bachelor of Science in Nursing (BSN)",
    "description": "Prepare for bachelor's-level reading, evidence interpretation and population-focused academic work. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Prepare for bachelor's-level reading, evidence interpretation and population-focused academic work.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "From question to evidence",
        "content": "An evidence question describes the concern, the population and what outcome matters. Different study designs answer different questions; one article rarely settles a clinical issue. Appraise who was studied, how the comparison was made, missing data and whether results apply to a new population. This course does not authorize treatment decisions.",
        "objective": "Explain from question to evidence and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "cloud_foundations",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to Cloud Computing",
    "description": "Explore deployment, storage, compute, permissions and cost controls in sandbox environments. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Explore deployment, storage, compute, permissions and cost controls in sandbox environments.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Service models",
        "content": "Cloud services provide computing resources over a network. Compute runs workloads; storage holds data; managed services shift some operational responsibility to a provider. Users remain responsible for appropriate access, data handling and configured limits. Read a provider's actual pricing and permissions before connecting any account.",
        "objective": "Explain service models and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "community_health",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Community Health Work",
    "description": "Learn resource navigation, communication, community trust and referral boundaries. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Learn resource navigation, communication, community trust and referral boundaries.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Resource navigation",
        "content": "Community health workers may help people navigate services, understand resources and connect with appropriate professionals. The role is not a substitute for clinical diagnosis or legal advice. Keep a current resource directory with eligibility, contact and last-checked date.",
        "objective": "Explain resource navigation and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "cybersecurity",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to Cybersecurity",
    "description": "Build defensive security literacy: assets, access control, phishing and incident response. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Build defensive security literacy: assets, access control, phishing and incident response.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Risk and least privilege",
        "content": "An asset is something of value, a threat is a potential harmful event, and a vulnerability is a weakness. Risk depends on context and potential consequences. Least privilege grants the minimum access needed for an authorized task. Regular review prevents old access from accumulating.",
        "objective": "Explain risk and least privilege and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "data_analytics",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to Data Analytics",
    "description": "Study tidy data, measures, descriptive analysis and honest visualization. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Study tidy data, measures, descriptive analysis and honest visualization.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Data structure",
        "content": "Tidy datasets have a clear observation per row and variable per column. Define each field, unit and missing-value convention before analysis. Avoid treating blanks as zeros unless that assumption is documented and justified. Keep the original file and create a working copy.",
        "objective": "Explain data structure and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "database",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to Databases and SQL",
    "description": "Learn tables, constraints, SQL queries, safe updates and backups with local synthetic records. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Learn tables, constraints, SQL queries, safe updates and backups with local synthetic records.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Tables and keys",
        "content": "A relational table has rows and columns; a primary key identifies a row uniquely. A foreign key can connect a record to another table. Constraints protect consistency and help prevent duplicate or invalid records. Use synthetic training data, not personal records.",
        "objective": "Explain tables and keys and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "dental_assistant",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Dental Assisting",
    "description": "Explore dental-office workflow, infection prevention awareness, documentation and career readiness. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore dental-office workflow, infection prevention awareness, documentation and career readiness.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Team roles",
        "content": "Dental offices include clinicians and support professionals with distinct responsibilities. Dental assistants may support scheduling, preparation and authorized chairside tasks. Permitted duties vary by state and training, particularly when additional credentials are required. Do not perform procedures from online explanations.",
        "objective": "Explain team roles and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "ekg",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to EKG Technician Work",
    "description": "Understand ECG terminology, signal quality and scope, without diagnosing rhythms or performing procedures. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Understand ECG terminology, signal quality and scope, without diagnosing rhythms or performing procedures.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Electrical signals",
        "content": "An electrocardiogram records electrical activity as a waveform over time. The tracing is a representation, not the heart itself. A technician's training includes signal acquisition and quality checks, while clinical interpretation is performed by authorized professionals. Learning the vocabulary helps you understand why clear recordings and documentation matter.",
        "objective": "Explain electrical signals and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "ems",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Emergency Medical Services (EMS)",
    "description": "Explore EMT and paramedic roles, system communication and training pathways without emergency-response instructions. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore EMT and paramedic roles, system communication and training pathways without emergency-response instructions.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "EMS systems",
        "content": "EMS includes communications, field care, transport and coordination with receiving facilities. EMTs and paramedics have different training and authorized scope. This course builds vocabulary and career understanding; emergency care skills require approved instruction and practical assessment.",
        "objective": "Explain eMS systems and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "health_admin",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Medical Office and Health Administration",
    "description": "Develop scheduling, records, workflow and quality vocabulary for healthcare administration. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Develop scheduling, records, workflow and quality vocabulary for healthcare administration.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Scheduling and access",
        "content": "Scheduling is a coordination problem: capacity, appointment type, availability and access needs can conflict. Use the office's procedures for prioritization and do not perform clinical triage unless authorized and trained. Record clearly what is booked and what needs follow-up.",
        "objective": "Explain scheduling and access and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "hipaa",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to HIPAA and Health Privacy",
    "description": "Introduce privacy concepts, responsible access and incident escalation; not legal advice or employer compliance certification. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Introduce privacy concepts, responsible access and incident escalation; not legal advice or employer compliance certification.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Protected information",
        "content": "The HIPAA Privacy Rule governs protected health information in covered entities and relevant arrangements. A record may identify a person indirectly through details or metadata. Learn your organization's policy and role restrictions rather than assuming an online course makes data sharing permissible.",
        "objective": "Explain protected information and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "home_health",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Home Health and Personal Care",
    "description": "Explore home health aide and personal care assistant roles, boundaries and documentation. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore home health aide and personal care assistant roles, boundaries and documentation.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Home versus facility",
        "content": "A home is a person's private space. Support workers respect routines, choices, property and privacy while following the authorized service plan. Home health and personal care roles can differ by program and jurisdiction. Clarify assigned duties with the supervisor rather than accepting an informal expansion of the role.",
        "objective": "Explain home versus facility and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "imaging",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Medical Imaging",
    "description": "Explore imaging modalities, image quality, privacy and education pathways without performing imaging. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore imaging modalities, image quality, privacy and education pathways without performing imaging.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Modalities",
        "content": "Imaging modalities produce different types of information. X-ray-based methods, MRI and ultrasound rely on different physical principles and have distinct safety considerations. The appropriate modality is determined by authorized clinical professionals. Learn the vocabulary to understand the roles and training options, not to select an exam for a real patient.",
        "objective": "Explain modalities and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "industrial",
    "division": "original",
    "category": "Trade career foundations",
    "title": "Introduction to Industrial Maintenance and Automation",
    "description": "Learn maintenance reliability, documentation and automation concepts without servicing energized machinery. Three focused lessons, guided application tasks and a short formative self-check. Independent trade career orientation, not operating instructions, apprenticeship hours, OSHA training, approved hands-on instruction or a trade license. Verify training and legal requirements locally.",
    "tagline": "Learn maintenance reliability, documentation and automation concepts without servicing energized machinery.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "trades",
    "tags": [
      "career",
      "trades",
      "trades"
    ],
    "lessons": [
      {
        "title": "Reliability vocabulary",
        "content": "Preventive maintenance is scheduled to reduce failure likelihood; corrective maintenance responds to faults; predictive approaches use condition evidence. Work orders track authorized tasks, observations and results. Machinery servicing requires appropriate isolation, training and authorization.",
        "objective": "Explain reliability vocabulary and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "it_support",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to IT Support",
    "description": "Learn reproducible troubleshooting, hardware and software vocabulary, tickets and basic secure support. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Learn reproducible troubleshooting, hardware and software vocabulary, tickets and basic secure support.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Troubleshooting sequence",
        "content": "Troubleshooting begins with defining the symptom, gathering context, isolating one variable and testing a reversible hypothesis. Distinguish a symptom from its cause. Record what changed and verify the user's original problem is resolved. Before changing data or settings, confirm authorization and backups.",
        "objective": "Explain troubleshooting sequence and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "lab_tech",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Medical Laboratory Work",
    "description": "Explore specimen workflow, measurement quality, laboratory roles and credential pathways. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore specimen workflow, measurement quality, laboratory roles and credential pathways.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Laboratory phases",
        "content": "Laboratory testing has preanalytical, analytical and postanalytical phases. Identity, quality and chain of information matter at every stage. A laboratory technician works within assigned procedures and supervision, while interpretation and diagnosis require appropriate expertise. Actual sample handling must be learned in approved practical training.",
        "objective": "Explain laboratory phases and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "long_term_care",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Long-Term Care",
    "description": "Study dignity, continuity, aging-service settings and teamwork for long-term care career exploration. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Study dignity, continuity, aging-service settings and teamwork for long-term care career exploration.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Care settings",
        "content": "Long-term care describes support provided over time in settings such as residences, home services and nursing facilities. These settings differ in staffing, services and rules. Preserve dignity and autonomy rather than assuming a person wants the same routine as another resident.",
        "objective": "Explain care settings and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "lpn",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Practical Nursing (LPN/LVN)",
    "description": "Explore practical nursing, scope, clear documentation and preparation for an approved program. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore practical nursing, scope, clear documentation and preparation for an approved program.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Role and scope",
        "content": "Practical and vocational nurses work within a legally defined scope that varies by jurisdiction. Compare the tasks authorized by the local board, the employer's policy and your own demonstrated competence; permission in one setting does not transfer automatically to another. A care team communicates uncertainty rather than improvising outside assigned duties.",
        "objective": "Explain role and scope and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "medical_assistant",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Medical Assisting",
    "description": "Learn ambulatory workflow, administrative support and role boundaries. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Learn ambulatory workflow, administrative support and role boundaries.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Clinic flow",
        "content": "Medical assistants may support both front-office and clinical workflows. Appointments, intake, documentation, room readiness and follow-up depend on a consistent handoff. Requirements and permitted tasks vary by state, credential and employer. Identify the responsible clinician whenever an issue goes beyond an assigned role.",
        "objective": "Explain clinic flow and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "mental_health",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Behavioral Health Support",
    "description": "Explore support roles, respectful communication, boundaries and escalation; no diagnosis, therapy or crisis-management certification. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore support roles, respectful communication, boundaries and escalation; no diagnosis, therapy or crisis-management certification.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Support without diagnosis",
        "content": "Behavioral health support workers may help maintain structured environments, observe and communicate within assigned roles. Mental health diagnoses and treatment plans require appropriately qualified professionals. Use person-first or identity-first language according to preference and distinguish observed behavior from assumptions.",
        "objective": "Explain support without diagnosis and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "networking",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to Computer Networking",
    "description": "Understand addressing, name resolution, packet flow and network troubleshooting. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Understand addressing, name resolution, packet flow and network troubleshooting.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Address and name",
        "content": "An IP address identifies a network interface in its context; DNS resolves names to information such as addresses. A network may appear broken when only name resolution fails. Separate address reachability, name resolution and application behavior when troubleshooting.",
        "objective": "Explain address and name and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "ot",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Occupational Therapy and OTA Careers",
    "description": "Learn occupation-centered practice, participation, adaptation and differences among OT, OTA and aide roles. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Learn occupation-centered practice, participation, adaptation and differences among OT, OTA and aide roles.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Occupation and participation",
        "content": "In occupational therapy, occupation means meaningful activities of everyday life, not just paid employment. Tasks, environments and personal preferences all influence participation. Occupational therapy professionals assess and support participation within their training and scope. Study fictional examples rather than designing real treatment.",
        "objective": "Explain occupation and participation and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "patient_care_tech",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Patient Care Technician Work",
    "description": "Explore patient-care support, reporting and teamwork beyond the CNA starting point. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore patient-care support, reporting and teamwork beyond the CNA starting point.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Team assignments",
        "content": "Patient care technician titles and responsibilities vary by institution. Some duties overlap with nurse aide work; others require additional supervised training. The assigned care plan, current instructions and employer policies define what the technician may do. Clarify ambiguous assignments before taking action.",
        "objective": "Explain team assignments and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "patient_rights",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Patient Rights and Respectful Care",
    "description": "Explore respectful communication, consent literacy and equitable access without legal or clinical advice. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore respectful communication, consent literacy and equitable access without legal or clinical advice.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Respect and choice",
        "content": "Respect includes listening to individual preferences, explaining what you can do and protecting privacy. A person's choice is not inferred from age, disability, culture or family wishes. When a consent or capacity issue arises, follow facility policy and refer to the appropriate qualified professional.",
        "objective": "Explain respect and choice and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "patient_safety",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Patient Safety and Infection Prevention",
    "description": "Understand patient safety culture, infection prevention concepts and reporting boundaries. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Understand patient safety culture, infection prevention concepts and reporting boundaries.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Safety culture",
        "content": "A safety culture encourages people to speak up about hazards, near misses and ambiguous instructions. A near miss is a situation that could have caused harm but did not. Reporting routes and investigation policies belong to the facility; the purpose of learning is to prevent repeated failures. Confidential details should not be shared in this app.",
        "objective": "Explain safety culture and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "pharmacy_tech",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Pharmacy Technician Work",
    "description": "Explore medication information literacy, inventory accuracy and pharmacist-supervised workflow; no dosing advice. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore medication information literacy, inventory accuracy and pharmacist-supervised workflow; no dosing advice.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Role boundaries",
        "content": "Pharmacy technicians help pharmacists with authorized dispensing support, inventory and records. The pharmacist is the appropriate professional for clinical medication counseling; state requirements differ. A technician must know when a question needs the pharmacist rather than treating a familiar-looking name as sufficient evidence.",
        "objective": "Explain role boundaries and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "phlebotomy",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Phlebotomy",
    "description": "Understand specimen workflow, terminology, traceability and training requirements; no hands-on collection instructions. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Understand specimen workflow, terminology, traceability and training requirements; no hands-on collection instructions.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Specimen journey",
        "content": "A specimen travels from an order to collection, identification, transport, laboratory processing and reporting. The collection process must be learned in supervised training. Traceability means the lab can connect the specimen to the correct person and order. A break in identity or documentation can make otherwise accurate testing unusable.",
        "objective": "Explain specimen journey and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "project_management",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to Project Management",
    "description": "Plan scope, schedule, risks and stakeholder communication using a practical fictional project. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Plan scope, schedule, risks and stakeholder communication using a practical fictional project.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Scope and deliverables",
        "content": "Scope defines the work included and excluded; a deliverable is an observable output. Acceptance criteria describe what must be true for stakeholders to accept the deliverable. Clear criteria prevent disagreement late in a project. Change requests should record impact and approval.",
        "objective": "Explain scope and deliverables and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "pt",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Physical Therapy and PTA Careers",
    "description": "Understand rehabilitation roles, function, measurement and education pathways; no exercise prescription. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Understand rehabilitation roles, function, measurement and education pathways; no exercise prescription.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Movement and function",
        "content": "Rehabilitation often distinguishes body functions from activities and participation. A person may have a movement limitation and still participate using an adaptation or support. Physical therapists assess and provide care within their professional scope; assistants and aides have different training and supervision requirements.",
        "objective": "Explain movement and function and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "respiratory",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Respiratory Therapy",
    "description": "Understand the profession, respiratory vocabulary and measurement literacy without treatment directions. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Understand the profession, respiratory vocabulary and measurement literacy without treatment directions.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Respiration concepts",
        "content": "Ventilation is movement of air; gas exchange is transfer of gases across surfaces. These concepts are related but not identical. Respiratory therapists evaluate and support respiratory care within licensed practice where applicable. A measurement or symptom on its own does not authorize a learner to recommend treatment.",
        "objective": "Explain respiration concepts and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "rn",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Registered Nursing (RN)",
    "description": "Study the RN role, clinical reasoning vocabulary and professional teamwork before or alongside approved nursing education. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Study the RN role, clinical reasoning vocabulary and professional teamwork before or alongside approved nursing education.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "The reasoning cycle",
        "content": "Clinical reasoning means gathering relevant information, considering possible explanations, planning with the team, evaluating what happened and revising the plan. These are thinking skills rather than permission to diagnose or treat independently as an unlicensed learner. A useful study habit is to distinguish evidence from assumptions and identify missing information.",
        "objective": "Explain the reasoning cycle and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "rn_bsn",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to the RN-to-BSN Bridge",
    "description": "Explore degree-completion planning, professional reflection and quality improvement for licensed RNs. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore degree-completion planning, professional reflection and quality improvement for licensed RNs.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Bridge comparison",
        "content": "A bridge program builds on prior nursing education. Compare entry requirements, active licensure conditions, transfer evaluation, attendance expectations and capstone requirements. Obtain a written degree plan; titles alone do not establish credit equivalency or eligibility.",
        "objective": "Explain bridge comparison and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "sterile_processing",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Sterile Processing",
    "description": "Study instrument flow, traceability and quality systems; supervised processing and credential-specific preparation are separate. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Study instrument flow, traceability and quality systems; supervised processing and credential-specific preparation are separate.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Contamination and flow",
        "content": "Sterile processing is a controlled workflow that separates contaminated, cleaned, inspected and processed items. The distinction between cleaning and sterilization matters: cleaning removes soil; sterilization is a validated process addressing viable microorganisms. Staff follow device instructions, facility policies and supervised training. This course does not give operational sterilizer settings.",
        "objective": "Explain contamination and flow and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "surgical_tech",
    "division": "original",
    "category": "Healthcare career foundations",
    "title": "Introduction to Surgical Technology",
    "description": "Explore perioperative team roles, terminology, inventory awareness and approved training. Three focused lessons, guided application tasks and a short formative self-check. Independent career and academic orientation only. Not a clinical skills course, medical advice, state-approved training, accredited degree, exam eligibility, clinical hours, employer-required compliance training, certification or license. Verify local rules and approved programs.",
    "tagline": "Explore perioperative team roles, terminology, inventory awareness and approved training.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "health",
    "tags": [
      "career",
      "health",
      "healthcare"
    ],
    "lessons": [
      {
        "title": "Perioperative team",
        "content": "Operating-room teamwork includes multiple defined professionals, each contributing to safety and communication. Surgical technologists support the operative environment within their training and scope. A learner should distinguish preparation, coordination and observation from the licensed clinical decisions made by the appropriate professionals.",
        "objective": "Explain perioperative team and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "utility",
    "division": "original",
    "category": "Trade career foundations",
    "title": "Introduction to Water, Utilities and Infrastructure",
    "description": "Study public infrastructure systems, record quality and operator qualification pathways. Three focused lessons, guided application tasks and a short formative self-check. Independent trade career orientation, not operating instructions, apprenticeship hours, OSHA training, approved hands-on instruction or a trade license. Verify training and legal requirements locally.",
    "tagline": "Study public infrastructure systems, record quality and operator qualification pathways.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "trades",
    "tags": [
      "career",
      "trades",
      "trades"
    ],
    "lessons": [
      {
        "title": "Infrastructure map",
        "content": "Water and wastewater systems use different functions to deliver service and manage waste. Public infrastructure relies on monitoring, maintenance and documented quality controls. Operations must follow site procedures, permits and trained personnel. This course does not authorize operation or chemical adjustments.",
        "objective": "Explain infrastructure map and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "web_dev",
    "division": "original",
    "category": "Technology career foundations",
    "title": "Introduction to Web Development",
    "description": "Build semantic HTML, responsive layout, accessible interactions and a first tested web project. Three focused lessons, guided application tasks and a short formative self-check. Independent technology education. Practise only on your own or expressly authorized synthetic systems. Not an industry certification or employment guarantee.",
    "tagline": "Build semantic HTML, responsive layout, accessible interactions and a first tested web project.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "technology",
    "tags": [
      "career",
      "technology",
      "technology"
    ],
    "lessons": [
      {
        "title": "Structure",
        "content": "HTML describes the meaning and structure of a page. Use headings in a logical order, real links for navigation, form labels for inputs and buttons for actions. Semantic structure helps assistive technology and makes your code easier to maintain. Avoid replacing every element with a clickable generic container.",
        "objective": "Explain structure and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
  {
    "id": "welding",
    "division": "original",
    "category": "Trade career foundations",
    "title": "Introduction to Welding and Fabrication",
    "description": "Explore fabrication drawings, quality concepts and apprenticeship readiness without operational welding instructions. Three focused lessons, guided application tasks and a short formative self-check. Independent trade career orientation, not operating instructions, apprenticeship hours, OSHA training, approved hands-on instruction or a trade license. Verify training and legal requirements locally.",
    "tagline": "Explore fabrication drawings, quality concepts and apprenticeship readiness without operational welding instructions.",
    "level": "Beginner",
    "duration": 1,
    "format": "career-primer",
    "academy": "trades",
    "tags": [
      "career",
      "trades",
      "trades"
    ],
    "lessons": [
      {
        "title": "Drawings and measurement",
        "content": "Fabrication drawings communicate dimensions, tolerances and relationships. A tolerance specifies an acceptable variation, not a target to exceed. Read units and revision history before estimating materials. Welding processes require supervised instruction and appropriate safety controls.",
        "objective": "Explain drawings and measurement and apply the key distinction to a fictional or authorized study example."
      }
    ]
  },
{
  "id": "citizenship",
  "division": "original",
  "category": "Civics and citizenship",
  "title": "U.S. Citizenship and Green Card Prep: Civics, English, the N-400 and Permanent Residence",
  "description": "A complete McLearn Media course for permanent residents, future green card holders and families helping them. Six units cover the path to citizenship, naturalization eligibility, Form N-400, good moral character and how to get real legal help and avoid notario fraud; green cards through family, work, investment, the diversity lottery and humanitarian protection, adjustment of status and consular processing, and conditional residence; American government and American history for the civics test (2008 and 2025 versions); the English speaking, reading and writing tests and the age and disability exceptions; and the interview, a full mock interview, results, the oath ceremony and life as a new citizen. Education only: not legal advice, and not affiliated with or endorsed by USCIS.",
  "level": "Beginner to Intermediate",
  "duration": 12,
  "lessons": [
    {
      "title": "Citizenship, green cards and how this course helps",
      "content": "Welcome. This course helps you get ready for two big goals: becoming a lawful permanent resident of the United States (getting a green card) and becoming a U.S. citizen through naturalization. Many people work toward both, one after the other, so the course covers both.\n\nThree different statuses. People often mix these up, so let's separate them.\n1. A visa is a travel document a U.S. consulate places in a passport. It lets you ask to enter the United States for a purpose, such as visiting, studying or working. Many visas are temporary (nonimmigrant). An immigrant visa is used by people coming to live here permanently.\n2. Lawful permanent residence means you may live and work in the United States permanently. The card that proves it is the Permanent Resident Card, Form I-551, which people call a green card. A permanent resident is not a citizen.\n3. Citizenship is the full membership in the nation. People become citizens by birth in the United States, through a U.S. citizen parent, or by naturalization, the legal process for permanent residents who meet the requirements.\n\nThe usual path. For most adults, the order is: get a green card through family, work, humanitarian protection or another category; live in the United States as a permanent resident for the required years; then apply to naturalize with Form N-400, Application for Naturalization.\n\nThe naturalization steps at a glance.\n1. Check that you are eligible.\n2. Prepare and file Form N-400 with U.S. Citizenship and Immigration Services (USCIS), online or on paper, with the fee or a fee request.\n3. Attend a biometrics appointment (fingerprints and photo), if USCIS schedules one.\n4. Attend your interview, where an officer reviews your application and gives you the English and civics tests.\n5. Receive a decision.\n6. Take the Oath of Allegiance at a ceremony. You become a citizen when you take the oath, not when the interview ends.\n\nWhat this course is. It is free education: plain-language lessons on the process, civics lessons for the naturalization civics test, English practice for the reading, writing and speaking parts, a mock interview, and practice questions with every answer explained.\n\nWhat this course is not. McLearn Media is not USCIS, is not part of the U.S. government and is not affiliated with or endorsed by USCIS. This course is not legal advice. Immigration law is complicated, it changes often, and a mistake can have serious results, including denial or removal from the country. For advice about your own case, talk to a licensed immigration attorney or a Department of Justice accredited representative working for a recognized organization. Unit 1, Lesson 5 shows you how to find one, and how to avoid scams.\n\nThe official sources. The official place for forms, fees, the civics test questions and policy updates is uscis.gov. The free USCIS Citizenship Resource Center has the official study materials. When this course and USCIS ever differ, follow USCIS.",
      "objective": "Explain the difference between a visa, lawful permanent residence (a green card) and U.S. citizenship, name the main steps of naturalization, and describe what this course can and cannot do for you."
    }
  ]
},
  {
    id:"thinking",
    division:"original",
    category:"Personal development",
    title:"Thinking Skills",
    description:"A complete McLearn Media course in clear thinking for real life. Learn to pay attention, find patterns, reason from facts, remember what matters, put steps in order and solve problems. You practice with short, plain lessons and with the games in the Thinking Gym. This is instructional practice. It is not an official IQ test, and it is not a health or memory check.",
    tagline:"Practice patterns, reasoning, memory, planning and problem solving.",
    level:"Beginner",
    duration:15,
    lessons:[
      {title:"What thinking skills are, and what this course is not",content:"You think all day long. You choose what to wear, guess how long a drive will take, and work out why the sink is leaking. This course takes four of those skills and makes them stronger with practice you can see.",objective:"Name four kinds of thinking skill and state what a practice score can and cannot show."},
      {title:"Number patterns",content:"Look at this list: 4, 7, 10, 13. What comes next? You may see it right away. If not, there is a method that works almost every time. Look at the gaps.",objective:"Find the rule in a list of numbers and use it to give the next number."},
      {title:"If-then thinking",content:"If it is raining, then the grass is wet. That is an if-then rule. It has two parts. The \"if\" part is the condition. The \"then\" part is what must follow.",objective:"Use an if-then rule in the right direction and spot two common mistakes."},
      {title:"How memory works",content:"Memory has three jobs. Get it in. Keep it. Find it again. When you forget, one of the three broke down.",objective:"Describe how a memory is made, kept and found, and give a reason that people forget."},
      {title:"What comes first",content:"You cannot put on your shoes and then your socks. Well, you can, but people will talk. Some steps must come before others. Finding those is the heart of putting things in order.",objective:"Put steps in order by finding what must happen before each one."},
      {title:"What is the real problem?",content:"A lot of hard work goes into solving the wrong problem. So before you fix it, find out what it is.",objective:"State a problem clearly by naming the goal, the facts, what is missing and what is in the way."}
    ]
  },
  {
    id:"prompting",
    division:"original",
    category:"Technology",
    title:"The Complete Guide to Prompting",
    description:"A complete McLearn Media course on how to talk to AI and get what you need. Learn how AI reads your words, build strong prompts with a six-part recipe, save time, space and tokens, fix prompts that went wrong and stay safe and honest. Then use it all for writing, study, numbers, code, pictures, video, music and AI agents, and for every course in this app. You practice in the Prompt Lab, and you keep a library of ready-to-use prompts.",
    level:"Beginner",
    duration:24,
    lessons:[
      {title:"What a prompt is",content:"A prompt is what you give an AI tool so it knows what to do. It can be one word, one question or two full pages. It can also include a photo, a file or a voice message. What comes back is called the output.",objective:"Explain what a prompt is and spot the difference between a weak prompt and a strong one."},
      {title:"Start with the goal",content:"Most bad prompts fail before the first word is typed. The person has not decided what they want. They hope the AI will figure it out. So the first part of a strong prompt is the goal.",objective:"Write a one-sentence goal that says what you want done and why."},
      {title:"Show it an example",content:"Try to describe your favorite song to someone who has never heard it. Now just play it for them. Showing beats telling. It is the same with AI.",objective:"Use one or more examples to get the style and shape you want."},
      {title:"Trim a prompt without losing meaning",content:"Many people talk to AI the way they talk to a stranger at the door: \"Hi there, I hope you are doing well today. I was just wondering if maybe you could possibly help me out with something, if it is not too much trouble.\" That is 30 words, and nothing has been asked yet.",objective:"Cut extra words from a prompt and keep every fact that changes the answer."},
      {title:"Find out why it went wrong",content:"When a car will not start, a good mechanic does not replace every part. First comes the question: What is it doing? A click means one thing. Silence means another. Bad answers from AI give you clues in the same way. Read the clue, and you will know what to fix.",objective:"Match a bad answer to the missing part of the prompt that caused it."},
      {title:"The do's and don'ts of prompting",content:"Here is the whole course so far on one page. Every rule has a reason, because a rule you understand is a rule you will use.",objective:"List the main do's and don'ts of prompting and explain the reason for each."},
      {title:"Writing and editing",content:"Writing is the job people bring to AI the most. It is also where it is easiest to end up sounding like everyone else. The trick is to know which kind of help you need. Writing has stages, and each one wants a different prompt.",objective:"Write prompts that help you draft, edit and polish writing in your own voice."},
      {title:"Test prep: ACT, SAT, Praxis, WorkKeys and more",content:"Studying for a big test without a plan is like mopping a floor with the water still running. You work hard and get nowhere. AI can help you find where the water is coming from.",objective:"Write prompts that find weak spots, build a study plan and practice for any exam."}
    ]
  }
]);
