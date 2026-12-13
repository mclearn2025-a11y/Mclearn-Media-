# Business Writing practice (added 2026-12-10). The scoring guide paraphrases ACT's published Business Writing scoring
# guide (act.org, read 2026-12-10); prompts and model responses are McLearn originals, not ACT prompts.
GUIDE = [
    [5, "Ideas are well developed with relevant examples and specific details, and show insight. Organization is smooth with a clear, steady focus. Transitions are varied, sentences vary in length and structure, word choice is precise, the tone fits business writing, and there are few if any errors."],
    [4, "Most ideas are well developed with relevant examples and details. The writing is organized with a steady focus. Transitions work, sentences generally vary, word choice shows some precision, the tone fits business writing, and errors are few and don't get in the way."],
    [3, "Ideas are developed adequately but without much depth; examples are general and details may repeat. The writing is generally organized with minor lapses in focus. Transitions are simple, sentences are usually correct, and some errors appear but meaning stays clear."],
    [2, "Ideas are thin and may read like a list. Some organization shows, but the focus is unclear or wanders. Few transitions, simple or repetitive sentences, limited or sometimes wrong word choice, and errors that are noticeable."],
    [1, "Little or no development or organization. Sentence errors, poor word choice and frequent grammar and mechanics errors make the writing hard to understand. (ACT gives a 0 to a response that is off topic, inappropriate, not in English, blank or too short to score.)"],
]
WRITTEN = [
    {"kind": "business", "title": "Business Writing practice 1: a late shipment",
     "minutes": 30, "points": 5, "guide": GUIDE,
     "prompt": "You are the shipping coordinator at a small furniture company. A customer, the office manager at a dental clinic, was promised delivery of six waiting-room chairs on Monday. The truck broke down, and the chairs will now arrive on Thursday. The customer has patients coming in all week.\n\nWrite an email to the customer. Explain what happened, say when the chairs will arrive, and offer at least one way to make up for the delay. Use complete sentences and a professional tone.",
     "model": "Subject: Your chair delivery is now set for Thursday\n\nDear Ms. Rivera,\n\nI am writing to let you know that your order of six waiting-room chairs will not arrive on Monday as we promised. Our delivery truck broke down on Friday, and the repair will not be finished until Wednesday. I am sorry for the trouble this causes, especially with patients coming in all week.\n\nYour chairs are packed and ready, and they will be on the first truck out on Thursday morning. Our driver will call you about 30 minutes before arriving, so your staff can plan around appointments.\n\nTo help in the meantime, we can lend you six folding guest chairs at no cost. We can drop them off on Monday afternoon and pick them up when the new chairs arrive. We will also take 10 percent off your invoice for the delay.\n\nPlease reply to this email or call me at the number below to tell me whether you would like the loaner chairs. Thank you for your patience.\n\nSincerely,\nJordan Lee\nShipping Coordinator",
     "notes": "This model would likely score at the top of the scale: it explains the cause, gives a firm new date, offers two specific remedies, asks for a clear next step, and keeps a polite business tone. A common low score comes from a reply that only says sorry, gives no date or remedy, or blames the customer or the driver."},
    {"kind": "business", "title": "Business Writing practice 2: a new break schedule",
     "minutes": 30, "points": 5, "guide": GUIDE,
     "prompt": "You supervise eight workers on a packaging line. Right now, everyone takes a 30-minute lunch at noon, so the line stops for half an hour every day. Your manager wants the line to keep running. You plan to split the team into two lunch groups, 11:30 and 12:00.\n\nWrite a memo to your team that explains the change, the reason for it, when it starts, and how workers will be assigned to each group. Anticipate one concern workers may have and respond to it.",
     "model": "To: Packaging line team\nFrom: Sam Ortiz, Line Supervisor\nDate: March 3\nSubject: Two lunch groups starting Monday, March 10\n\nStarting Monday, March 10, we will take lunch in two groups instead of all at noon. Group A will take lunch from 11:30 to 12:00, and Group B from 12:00 to 12:30. Lunch is still a full 30 minutes.\n\nThe reason is simple. When the whole line stops at noon, we lose 30 minutes of packing every day, which adds up to more than two hours a week. With two groups, four people stay on the line while the other four eat, so orders keep moving and we are less likely to need Saturday overtime.\n\nI have posted a sign-up sheet in the break room. Please write your name under the group you prefer by Thursday. If one group fills up, I will balance the groups by seniority and will talk with anyone who is moved.\n\nSome of you have asked whether four people can run the line safely. They can: the line will run at its slower setting during lunch, and the lead operator will be in the group that stays. If you have other questions, please see me before Friday.",
     "notes": "This model would likely score at the top of the scale: it states the change, the reason with a specific detail, the start date, how groups are assigned, and answers a likely concern. A response that only announces the change, or that sounds like an order with no reason, would score lower."},
]

META = {
    "id": "workkeys",
    "schema": 2,
    "title": "ACT WorkKeys Trainer: NCRC Applied Math, Graphic Literacy and Workplace Documents",
    "tagline": "A complete trainer for the three WorkKeys tests behind the National Career Readiness Certificate, plus trainers for Workplace Observation and Applied Technology.",
    "description": (
        "A complete, full-length trainer for ACT WorkKeys, the workplace skills tests that employers, workforce "
        "centers, high schools and colleges use, and that lead to the ACT WorkKeys National Career Readiness "
        "Certificate (NCRC). Unit 1 explains the tests and the Bronze, Silver, Gold and Platinum certificate levels. "
        "Units 2 and 3 teach Applied Math from level 3 to level 7, unit 4 teaches Graphic Literacy with real charts, "
        "tables, diagrams and floor plans, and units 5 and 6 teach Workplace Documents from level 3 to level 7. Unit 7 "
        "trains for Workplace Observation and Applied Technology, explains Talent, Fit and Business Writing, and shows "
        "how to use your certificate. Every lesson has a worked example, a quick check, an applied task, a Go deeper "
        "section, three practice exercises with worked answers and sources. Every practice question is tagged with "
        "the level its skills match, and the timed practice exam runs all three NCRC tests in the real format (34, 38 "
        "and 35 questions, 55 minutes each) and estimates your level on each test and your likely certificate level."
    ),
    "objectives": [
        "Explain how WorkKeys level scores work and how the lowest of three scores sets the NCRC level",
        "Solve workplace math problems from one-step money problems (level 3) to multi-step conversions, area and volume, and best-value decisions (level 7)",
        "Read tables, bar, line and pie graphs, flowcharts, floor plans and dashboards, find trends and use them to make decisions",
        "Find main ideas and details in memos, procedures, policies and regulations, and apply them to new situations",
        "Notice details, sequences and safety problems in workplace procedures (Workplace Observation)",
        "Reason about basic electrical, mechanical, fluid and thermal systems (Applied Technology)",
        "Build a study plan, manage 55-minute tests, and use the certificate in job and college applications",
    ],
    "outline": (
        "This course follows ACT's own WorkKeys pages (act.org, read 2026-12-10). The three tests that lead to the NCRC "
        "are Applied Math (34 questions), Graphic Literacy (38 questions) and Workplace Documents (35 questions). Each "
        "takes 55 minutes in English (70 minutes for the Spanish versions), is given online or on paper, and reports a "
        "level score from 3 to 7 (or below 3) plus a scale score. The certificate level is set by your lowest of the "
        "three level scores: level 3 on all three earns Bronze, 4 Silver, 5 Gold and 6 Platinum. ACT's official "
        "Applied Math practice form gives five answer choices per question, and its Graphic Literacy form gives four. "
        "Three more WorkKeys tests do not count toward the NCRC, and this course gives each a lighter trainer: "
        "Workplace Observation (online, 35 items about 12 workplace scenarios, 55 minutes, levels 1 to 5), Applied "
        "Technology (34 items, 55 minutes online or 45 on paper, levels 3 to 6) and Business Writing (online, one "
        "prompt, 30 minutes, a holistic score from 1 to 5 plus five analytic scores). The level topics in this course "
        "paraphrase ACT's published level descriptions; they are not ACT text."
    ),
    "blueprint": [
        {"category": "Applied Math (NCRC)", "share": "34 questions, 55 minutes, levels 3 to 7", "units": "Units 2 and 3"},
        {"category": "Graphic Literacy (NCRC)", "share": "38 questions, 55 minutes, levels 3 to 7", "units": "Unit 4"},
        {"category": "Workplace Documents (NCRC)", "share": "35 questions, 55 minutes, levels 3 to 7", "units": "Units 5 and 6"},
        {"category": "Workplace Observation (not part of the NCRC)", "share": "Online, 35 items on 12 scenarios, 55 minutes, levels 1 to 5", "units": "Unit 7 trainer"},
        {"category": "Applied Technology (not part of the NCRC)", "share": "34 items, 55 minutes online or 45 on paper, levels 3 to 6: electricity, mechanics, fluid dynamics, thermodynamics", "units": "Unit 7 trainer"},
        {"category": "Business Writing (not part of the NCRC)", "share": "Online, 1 prompt, 30 minutes, holistic score 1 to 5", "units": "Unit 7 and Written-response practice"},
    ],
    "refs": [
        ["ACT WorkKeys assessments (official list of current tests)", "https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-assessments.html"],
        ["ACT WorkKeys: information for examinees (lengths, test day, accommodations)", "https://www.act.org/content/act/en/products-and-services/act-workkeys/workkeys-info-for-examinees.html"],
        ["ACT WorkKeys National Career Readiness Certificate (NCRC)", "https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-ncrc.html"],
        ["ACT WorkKeys Applied Math: level descriptions and samples", "https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-assessments/applied-math.html"],
        ["ACT WorkKeys NCRC levels graphic (PDF)", "https://act.org/content/dam/act/unsecured/documents/ACT-WorkKeys-NCRC-Levels-Graphic.pdf"],
        ["CareerOneStop (U.S. Department of Labor): find your local American Job Center", "https://www.careeronestop.org/"],
        ["Khan Academy: free math practice from arithmetic to pre-algebra", "https://www.khanacademy.org/math/pre-algebra"],
        ["OpenStax: Prealgebra 2e (free textbook)", "https://openstax.org/details/books/prealgebra-2e"],
        ["NIST: unit conversion and the metric system", "https://www.nist.gov/pml/owm/metric-si/unit-conversion"],
    ],
    "reviewed": "2026-12-10",
    "reviewStatus": "Complete course written to ACT's published descriptions of the WorkKeys tests. On the date below, McLearn compared it with ACT's own pages for Applied Math, Graphic Literacy, Workplace Documents, Applied Technology, Business Writing, Workplace Observation, scores and the NCRC, and with ACT's online practice scoring key. That check fixed the Business Writing description, the Workplace Observation and Applied Technology level ranges and the five answer choices on Applied Math, and added level 5 to 7 Applied Math practice. No licensed or ACT reviewer has reviewed this course. This is independent study preparation, not affiliated with or endorsed by ACT, Inc., and practice levels here are McLearn estimates, not official WorkKeys scores.",
    "bankSegments": [572, 602],
    "writtenIntro": "ACT's Business Writing test (online, one prompt, 30 minutes) is not part of the NCRC, and many sites don't offer it, so ask your test site. A response gets one holistic score from 1 to 5 and five analytic scores.",
    "written": WRITTEN,
    "finalTest": {"count": 60, "note": "Not shown to learners. Exam courses use the timed practice exam instead, which has the same number of questions, time limit and sections as the real test; a half-length version is labeled as shorter."},
}
