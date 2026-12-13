# Crosswalk for Civil Service Exam Prep. There is no single official civil service exam: each federal agency, the
# Postal Service, every state and many counties and cities write or buy their own tests. Rows list the subject areas
# that published exam announcements and test guides commonly name (for example New York State's entry-level clerical
# test subjects, California POST's PELLETB sections and the USPS Virtual Entry Assessment), checked by web search on
# 2026-12-13. Weights are McLearn's practice-exam mix, not any agency's.
CROSSWALK = {
 "source": "Subject areas commonly named in federal, Postal Service, state and local exam announcements and test guides",
 "note": "No single official outline exists for civil service exams. These rows list subject areas that published announcements and test guides commonly name (checked by web search 2026-12-13). Weights show McLearn's general practice exam, not any agency's test. Always read your own exam announcement.",
 "rows": [
  {"cat": "Reading comprehension and written material", "weight": "20 of 100 practice questions", "status": "general practice; subject named in many announcements", "bank": ["Reading and Written Material"], "topics": [
    ["Understanding written material and answering from the passage", ["passage"]],
    ["Main idea, details and inference", ["main idea", "infer"]],
    ["Applying rules, policies and procedures", ["policy", "procedure"]],
    ["Preparing written material and ordering information", ["restate", "order"]]]},
  {"cat": "Spelling, grammar, punctuation and vocabulary", "weight": "20 of 100 practice questions", "status": "general practice; subject named in many announcements", "bank": ["English Usage"], "topics": [
    ["Spelling", ["spelling", "misspell"]],
    ["Grammar and usage", ["agreement", "pronoun"]],
    ["Punctuation and sentence structure", ["comma", "semicolon"]],
    ["Vocabulary and word meaning", ["vocabulary", "prefix"]],
    ["Capitalization and plain language", ["capitaliz", "plain language"]]]},
  {"cat": "Arithmetic and record keeping", "weight": "15 of 100 practice questions", "status": "general practice; subject named in many announcements", "bank": ["Arithmetic and Record Keeping"], "topics": [
    ["Whole numbers, decimals and money", ["decimal", "change"]],
    ["Fractions, ratios, proportions and percents", ["fraction", "ratio", "percent"]],
    ["Tables, totals and averages", ["table", "average"]],
    ["Time, rates and schedules", ["overtime", "schedule"]]]},
  {"cat": "Clerical speed and accuracy", "weight": "20 of 100 practice questions", "status": "general practice; subject named in many clerical and postal announcements", "bank": ["Clerical Speed and Accuracy"], "topics": [
    ["Name and number checking", ["checking"]],
    ["Alphabetizing and filing", ["alphabetiz", "filing"]],
    ["Coding and decoding", ["code"]],
    ["Directories, records and keyboarding", ["directory", "keyboard"]]]},
  {"cat": "Reasoning", "weight": "15 of 100 practice questions", "status": "general practice; common in public safety and administrative tests", "bank": ["Reasoning"], "topics": [
    ["Deductive reasoning", ["deductive"]],
    ["Inductive reasoning and series", ["inductive", "series"]],
    ["Information ordering", ["information ordering"]]]},
  {"cat": "Judgment, ethics and public service", "weight": "10 of 100 practice questions", "status": "general practice; used by USA Hire, the USPS VEA and many local tests", "bank": ["Judgment and Public Service"], "topics": [
    ["Situational judgment and customer service", ["situational judgment", "customer"]],
    ["Ethics and confidentiality", ["ethics", "confidential"]],
    ["Police, fire and corrections entry tests", ["PELLETB", "CPAT"]]]},
  {"cat": "Government hiring and certifications", "weight": "Practice only (not on the practice exam)", "status": "checked by web search 2026-12-13", "bank": ["Government Hiring and Certifications"], "topics": [
    ["Federal hiring and USAJOBS", ["USAJOBS", "USA Hire"]],
    ["Postal Service Virtual Entry Assessment", ["Virtual Entry Assessment"]],
    ["Eligible lists and the rule of three", ["eligible list", "rule of three"]],
    ["Veterans' preference", ["veterans' preference"]],
    ["Licenses and certifications", ["CDL", "NREMT"]],
    ["Applications, interviews and test day", ["minimum qualifications", "STAR", "accommodation"]]]},
 ]
}
