import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('cs_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L; H = _h

UNIT = {
"title": "English usage: spelling, grammar and vocabulary",
"summary": "The English skills that clerical, police, corrections and many state tests check: spelling rules and commonly misspelled words, grammar and agreement, punctuation and sentence structure, vocabulary in context, and capitalization and word choice.",
"lessons": [

L("Spelling: rules and commonly misspelled words",
  "Apply the main English spelling rules and spell the words most often tested on civil service exams.",
  """
Spelling appears on many civil service tests: New York State's entry-level clerical test guide lists it as a subject, and California's police entry test (the PELLETB) has a spelling section. Spelling questions usually look like one of these:
- Choose the correctly spelled word from four choices.
- A sentence has one word missing; choose the correct spelling to fill it.
- A sentence has a misspelled word; find it, or answer "no error."

You don't need to memorize the dictionary. A handful of rules and a list of trouble words cover most items.

Rule 1: i before e, except after c, or when sounded like "ay." Believe, field, receive, ceiling, neighbor, weigh. Learn the common exceptions as a set: either, neither, seize, weird, height, foreign, leisure, their.

Rule 2: dropping the silent e. Drop a final silent e before a suffix that starts with a vowel: hope, hoping; use, usable; arrange, arranging. Keep it before a suffix that starts with a consonant: hopeful, arrangement, safety. Exceptions to know: argument, truly, judgment (the usual U.S. spelling), and words that keep e to protect a soft c or g: noticeable, manageable, courageous.

Rule 3: changing y to i. When a word ends in a consonant plus y, change y to i before most suffixes: carry, carried; happy, happiness; supply, supplies. Keep the y before -ing (carrying, supplying) and when a vowel comes before the y (employ, employed; delay, delays).

Rule 4: doubling the final consonant. Double the last consonant before a vowel suffix when the word is one syllable or stressed on the last syllable and ends in one vowel plus one consonant: stop, stopped; admit, admitted; occur, occurred, occurrence; refer, referred. Don't double when the stress moves away or isn't on the last syllable: benefit, benefited; travel, traveled (U.S.); refer, reference.

Rule 5: prefixes don't change the root. Mis + spell = misspell. Un + necessary = unnecessary. Dis + satisfied = dissatisfied. Il + legal = illegal. That's why these words have double letters.

Rule 6: -able or -ible, -ance or -ence. There is no perfect rule, so these are memory words: acceptable, available, responsible, eligible, attendance, maintenance, correspondence, existence, independence, occurrence.

Words most often tested on government exams (learn the trouble spot in capitals):
accomMOdate, acQUIRE, aCHIEVE, adEQUATE, apPARENT, calENDAR, cOMMITTEE, conSCIENTIOUS, defINITE, diSCIPLINE, emBARRASS, enVIRONMENT, eXCEED, govERNMENT, gRAMMAR, haRASS, immeDIATELY, indePENDENT, judGMENT, liAISon, liCENSE, maintENANCE, miscelLANEOUS, neCESSARY, noTICEABLE, occaSION, ocCURRED, perSEVERANCE, perMISSIBLE, posSESSION, preCEDE, privILEGE, proCEDURE, reCEIVE, recoMMEND, refERRED, sepARATE, sergEANT, suCCESSFUL, supERSEDE, thRESHOLD, tRULY, unNECESSARY, vacUUM.

Sound-alike words (homophones). Spelling tests love these, because spell checkers miss them: their, there, they're; its (belongs to it), it's (it is); your, you're; affect (usually a verb), effect (usually a noun); principal (main; head of a school), principle (rule); stationary (not moving), stationery (paper); complement (completes), compliment (praise); council (a group), counsel (advice or a lawyer); personal, personnel (staff); precede (go before), proceed (go ahead); lose, loose; accept, except; than, then.

How to study: make a list of the words you miss in practice, not all the words above. Write each one three times with the trouble spot underlined, use it in a sentence, and retest yourself two days later and one week later. Spaced retesting fixes spelling far better than rereading lists.
""",
  """
Item: "The committee will _____ the request at its next meeting." Choices: recomend, reccomend, recommend, reccommend. Method: re + commend (one c, two m's) gives recommend. Item 2: "Choose the misspelled word: separate, definite, occurence, privilege." Occurrence doubles the r (occur, stress on the last syllable) and ends in -ence, so occurence is misspelled.
""",
  [("Suffix", "A word ending such as -ing, -ed, -able or -ment that changes a word's form."),
   ("Homophones", "Words that sound alike but differ in spelling and meaning, such as their, there and they're."),
   ("Doubling rule", "Double a final consonant before a vowel suffix when the word ends in one vowel plus one consonant and the stress falls on the last syllable.")],
  "Take the 'most often tested' list above. Have someone read 20 of the words aloud while you write them. Keep the ones you miss on a card, and retest them in two days and again in a week.",
  [("Which word is spelled correctly?",
    ["accommodate", "accomodate", "acommodate", "accommadate"], 0,
    "Accommodate has two c's and two m's."),
   ("Which choice correctly completes: 'The new policy will _____ all staff'?",
    ["affect", "effect", "affeckt", "efect"], 0,
    "Affect is usually the verb meaning to influence; effect is usually the noun."),
   ("Why does 'misspell' have two s's?",
    ["The prefix mis- is added to spell without changing either part", "All words with mis double the s", "It follows the y-to-i rule", "It follows the silent-e rule"], 0,
    "Prefixes don't change the root: mis + spell = misspell.")],
  [("Add -ing to: hope, stop, carry, occur.", "hoping, stopping, carrying, occurring."),
   ("Choose: 'The (personal / personnel) office keeps all employee files.'", "Personnel (staff).")],
  [H.OWL, H.NYCS_GUIDE, H.POST_CA]),

L("Grammar: agreement, pronouns and verb tense",
  "Make subjects agree with verbs, choose correct pronouns, and keep verb tense consistent.",
  """
Grammar items on civil service tests usually ask you to find the sentence with an error, choose the correct word for a blank, or pick the best version of a sentence. A short list of rules explains most of them.

Subject-verb agreement. A singular subject takes a singular verb; a plural subject takes a plural verb. The traps are about finding the real subject.
- Words between the subject and verb don't change it: "The box of files IS on the desk." The subject is box, not files.
- Each, every, either, neither, anyone, everyone, somebody and nobody are singular: "Each of the officers HAS a radio."
- Compound subjects joined by and are plural: "The clerk and the supervisor ARE in the meeting."
- With or or nor, the verb agrees with the nearer subject: "Neither the manager nor the clerks WERE told." "Neither the clerks nor the manager WAS told."
- Collective nouns (committee, staff, jury, department) are usually singular in American English when they act as one: "The committee MEETS on Fridays."
- "There is" and "there are" agree with what follows: "There ARE three forms." "There IS a form."
- Amounts treated as one unit are singular: "Ten dollars IS the fee."

Pronoun case. Use subject pronouns (I, he, she, we, they, who) as subjects; object pronouns (me, him, her, us, them, whom) as objects, including after prepositions.
- "Send the report to Ms. Ruiz and ME." (Test it: send the report to me.)
- "Ms. Ruiz and I reviewed it." (Test it: I reviewed it.)
- "Between you and me" is correct; "between you and I" is not.
- Who for subjects, whom for objects: "the officer WHO responded"; "the person to WHOM the letter was sent."
- After than or as, finish the thought: "She types faster than I (do)."

Pronoun agreement and clarity. A pronoun must agree in number with the word it refers to, and that word must be clear. "Each applicant must bring HIS OR HER license," or rewrite as "All applicants must bring their licenses." Many style guides now accept singular "they," but test items often reward the plural rewrite. Avoid unclear pronouns: "When the supervisor met the clerk, she was upset." Who was upset? Name the person.

Verb tense. Keep the same tense unless the time really changes. "The officer arrived at 3 p.m. and SPEAKS to the witness" mixes past and present; use spoke. Know the forms of common irregular verbs: begin, began, have begun; bring, brought; choose, chose, chosen; do, did, done; go, went, gone; lay, laid (to put something down); lie, lay, lain (to recline); see, saw, seen; write, wrote, written. "He has went" and "I seen it" are classic test errors.

Lie and lay. Lay needs an object: "Lay the files on the table." Lie doesn't: "The files lie on the table." In the past: "Yesterday she laid the files down" and "Yesterday the files lay on the table."

Adjectives and adverbs. Use adverbs to describe verbs: "She types quickly" (not quick). "Feel bad" is correct (feel is a linking verb). "Did well" is correct when describing how something was done.

Parallel structure. Items in a list or pair should have the same form: "The job requires typing, filing and answering phones," not "typing, filing and to answer phones."

Test strategy. When a sentence "sounds fine" but you must find the error, cross out the phrases between subject and verb, then read the subject and verb together. Many errors appear only when the middle words are removed.
""",
  """
Sentence: "The list of approved vendors, along with the purchase forms, are kept in the second drawer." Cross out the middle: "The list... are kept." The subject is list (singular), so the verb should be "is kept." Phrases such as "along with" don't make a subject plural.
""",
  [("Subject-verb agreement", "Using a singular verb with a singular subject and a plural verb with a plural subject."),
   ("Pronoun case", "The form of a pronoun that shows its job: subject (I, she) or object (me, her)."),
   ("Parallel structure", "Using the same grammatical form for items in a list or pair.")],
  "Write ten sentences about your work using: each, neither/nor, a collective noun, 'between you and me,' who/whom, lie/lay and a three-item list. Underline the subject and verb in each and check agreement.",
  [("Which sentence is correct?",
    ["Each of the clerks has a key.", "Each of the clerks have a key.", "Each of the clerks are having a key.", "Each of the clerks have keys."], 0,
    "'Each' is singular, so the verb is 'has.'"),
   ("Choose the correct pronoun: 'Please send the schedule to Mr. Banks and ___.'",
    ["me", "I", "myself", "mine"], 0,
    "After the preposition 'to,' use the object pronoun 'me.'"),
   ("Which sentence has parallel structure?",
    ["The job requires typing, filing and answering phones.", "The job requires typing, filing and to answer phones.", "The job requires to type, filing and answers phones.", "The job requires typing, to file and answering phones."], 0,
    "All three items use the -ing form.")],
  [("Correct the sentence: 'Neither the officers nor the sergeant were at the briefing.'", "'Neither the officers nor the sergeant was at the briefing.' (The verb agrees with the nearer subject, sergeant.)"),
   ("Fill in: 'The forms (lie / lay) on the desk all day yesterday.'", "lay (past tense of lie, to rest).")],
  [H.OWL, H.PLAIN]),

L("Punctuation and sentence structure",
  "Use commas, semicolons, colons, apostrophes and quotation marks correctly, and fix fragments and run-on sentences.",
  """
Punctuation questions test whether you can write sentences other people can read correctly the first time. On a civil service test, you may need to find the punctuation error, pick the correctly punctuated sentence, or choose the best way to join two ideas.

Complete sentences. A sentence needs a subject and a verb and must express a complete thought.
- Fragment: "Because the office was closed." It has a subject and verb, but "because" leaves the thought unfinished. Fix: "Because the office was closed, the clerk mailed the form."
- Run-on (fused sentence): "The officer arrived she took a statement." Two sentences are jammed together.
- Comma splice: "The officer arrived, she took a statement." A comma alone can't join two complete sentences.
Fixes for run-ons and splices: a period ("arrived. She took"), a semicolon ("arrived; she took"), a comma plus a joining word ("arrived, and she took"), or a subordinate clause ("When the officer arrived, she took").

Commas. The comma rules that cover most test items:
1. Before and, but, or, so, yet when they join two complete sentences: "The form was late, but the clerk accepted it."
2. After an introductory word, phrase or clause: "However, the office is closed." "After the meeting, the staff left."
3. Between items in a series: "Bring a pen, your ID, and the letter." (The last comma, called the serial or Oxford comma, is optional in some styles; tests rarely mark either choice wrong unless the meaning changes.)
4. Around extra information that could be removed: "Ms. Ortiz, the new supervisor, starts Monday." But no commas when the information identifies which one: "The clerk who handles permits is out."
5. In dates and addresses: "On June 5, 2026, the office moved to 12 Main Street, Dover, Delaware."
6. With direct address and quotations: "Mr. Park, please sign here." She said, "I'll be there."

Common comma errors: a comma between a subject and its verb ("The applicants who applied late, were contacted"), and a comma before "because" clauses that are essential to the meaning in many cases.

Semicolons and colons. A semicolon joins two closely related complete sentences: "The road is closed; use Route 4." It also separates list items that already contain commas: "Offices are in Dover, Delaware; Salem, Oregon; and Austin, Texas." A colon introduces a list, an explanation or a quote after a complete sentence: "Bring three things: ID, proof of address and the fee." Don't put a colon after "are" or "include" in the middle of a sentence: "The items are ID, proof of address and the fee."

Apostrophes. Use them for possession and contractions, never for plain plurals.
- One owner: the clerk's desk. More than one owner ending in s: the clerks' desks. Plurals not ending in s: the children's room, the women's team.
- Contractions: it's = it is; they're = they are; who's = who is; can't, won't, doesn't.
- No apostrophe in possessive pronouns: its, yours, hers, ours, theirs, whose.
- Plurals: "three forms," not "three form's"; "the 1990s," not "the 1990's" in most styles.

Quotation marks. In U.S. style, periods and commas go inside the closing quotation mark: He said, "Sign here." Question marks go inside only if the quote is a question: She asked, "Is it ready?" Did he say "tomorrow"?

Capital letters and end marks are covered in lesson 5.

A quick check for any sentence: (1) Can each part separated by a period stand alone? (2) Is every comma doing one of the jobs above? (3) Does every apostrophe show possession or a contraction?
""",
  """
Which is correct? (A) "The clinic opens at 8, patients should arrive early." (B) "The clinic opens at 8; patients should arrive early." (C) "The clinic opens at 8 patients should arrive early." (D) "The clinic opens, at 8 patients should arrive early." A is a comma splice and C a run-on; D puts the comma in the wrong place. B joins two complete sentences with a semicolon. Answer: B.
""",
  [("Fragment", "A group of words punctuated as a sentence that lacks a subject, a verb or a complete thought."),
   ("Comma splice", "Two complete sentences joined only by a comma."),
   ("Possessive", "The form of a noun that shows ownership, usually with an apostrophe: the clerk's desk.")],
  "Find a paragraph you wrote recently (an email or message). Check every sentence with the three-question test in this lesson and fix any fragments, splices or apostrophe errors.",
  [("Which sentence is a comma splice?",
    ["The bus was late, we missed the hearing.", "The bus was late, so we missed the hearing.", "Because the bus was late, we missed the hearing.", "The bus was late; we missed the hearing."], 0,
    "Two complete sentences joined only by a comma form a splice."),
   ("Which phrase uses the apostrophe correctly for more than one employee?",
    ["the employees' lockers", "the employee's lockers (for many employees)", "the employees lockers'", "the employee's' lockers"], 0,
    "For a plural ending in s, add the apostrophe after the s: employees'."),
   ("Which is correct?",
    ["The department reviews its budget each spring.", "The department reviews it's budget each spring.", "The department reviews its' budget each spring.", "The department reviews it is budget each spring."], 0,
    "'Its' is the possessive; 'it's' means 'it is.'")],
  [("Fix the fragment: 'Although the form was signed.'", "Example: 'Although the form was signed, it was missing a date.'"),
   ("Add the needed commas: 'On March 3 2026 Ms. Lee the clerk opened the office.'", "'On March 3, 2026, Ms. Lee, the clerk, opened the office.'")],
  [H.OWL, H.PLAIN]),

L("Vocabulary in context and word parts",
  "Work out word meanings from context and word parts, and know the vocabulary common in government documents.",
  """
Vocabulary items appear on many government tests. California's PELLETB includes a vocabulary section, and reading sections often ask what a word means "as used in the passage." Two skills do most of the work: reading context clues and breaking words into parts.

Context clues. The sentence around a word often explains it:
- Definition: "The clerk will redact, or black out, private information before release."
- Example: "Perishable supplies, such as milk and fresh fruit, are delivered daily."
- Contrast: "Unlike the transient population at the shelter, most residents of the senior center are permanent." (Transient means temporary.)
- Cause and effect: "Because the witness was reluctant to speak, the officer waited and spoke gently." (Reluctant means unwilling.)

Substitution test. Put each answer choice in place of the word. The right choice keeps the sentence's meaning and fits the tone. Be careful with words that have several meanings. In "The agency will appropriate funds for repairs," appropriate is a verb meaning set aside money, not the adjective meaning suitable.

Word parts. Many English words, especially in legal and government writing, come from Latin and Greek parts.
Prefixes: ante- (before), anti- (against), circum- (around), contra- (against), de- (down, away), dis- (not, apart), ex- (out), inter- (between), intra- (within), mal- (bad), mis- (wrong), non- (not), post- (after), pre- (before), re- (again, back), sub- (under), trans- (across).
Roots: aud (hear), cred (believe), dict (say), duc/duct (lead), fid (faith), ject (throw), jud/jur (law, judge), mit/miss (send), port (carry), scrib/script (write), spec/spect (look), voc/vok (call).
Suffixes: -able/-ible (can be), -ify (make), -ology (study of), -ous (full of), -tion (act or state of).
So: "revoke" = call back (cancel); "jurisdiction" = the area where a law has authority to speak; "incredible" = not believable; "circumvent" = go around (avoid a rule).

Words common in government work. Learn these well, because they appear in passages and as test items:
- adjacent (next to), amend (change formally), applicant (person who applies), arbitrary (based on whim, not reason), audit (official review), authorize (give permission), comply (follow a rule), concise (brief and clear), confidential (private), defer (put off), deficient (lacking), discrepancy (difference that shouldn't be there), eligible (qualified), expedite (speed up), feasible (possible), impartial (fair, not taking sides), implement (carry out), inadvertent (accidental), mandatory (required), notify (inform), obsolete (out of date), prohibit (forbid), provisional (temporary, until made permanent), rescind (cancel), retain (keep), stipulate (state as a condition), subsequent (later), verify (check that it's true), waive (give up or set aside), voluntary (by choice).

Synonym and antonym items. Some tests ask for the word closest in meaning or opposite in meaning. Decide whether the word is positive or negative, then its part of speech. An adjective's synonym must be an adjective.

Study method: keep a vocabulary card for each new word with its meaning, word parts, a sentence from a real government document, and an antonym if there is one. Review cards in short daily sessions, and move a card out of your pile only after you know it on three different days.
""",
  """
"The supervisor will expedite requests from residents whose water service has been shut off." Context: water shutoffs are urgent. Parts: ex- (out) + ped (foot), to free the feet, move along. Substitution: "speed up" fits; "delay," "deny" and "review slowly" do not. Expedite means speed up.
""",
  [("Context clue", "Information in the surrounding words that helps explain an unknown word."),
   ("Root", "The core part of a word that carries its basic meaning, such as dict (say)."),
   ("Prefix", "A word part added to the front of a root that changes its meaning, such as re- (again).")],
  "Choose ten words from the government-words list that you didn't know well. Make a card for each with meaning, word parts, a sentence and an antonym. Quiz yourself on three different days.",
  [("In 'Attendance at the training is mandatory,' mandatory means",
    ["required", "optional", "free", "brief"], 0,
    "Mandatory means required."),
   ("Using word parts, 'revoke' most nearly means",
    ["cancel (call back)", "approve again", "speak loudly", "write down"], 0,
    "Re- (back) + voc (call): to call back, cancel."),
   ("In 'The audit found a discrepancy between the two ledgers,' discrepancy means",
    ["a difference that shouldn't be there", "an agreement", "a signature", "a late payment"], 0,
    "A discrepancy is an unexpected difference.")],
  [("Give the meaning and an antonym of 'temporary' using a word from this lesson.", "Lasting a short time; an antonym is permanent. A related word from the list: provisional."),
   ("What does 'inadvertent' mean in 'an inadvertent release of private records'?", "Accidental, not on purpose.")],
  [H.OWL, H.POST_CA, H.PLAIN]),

L("Capitalization, word choice and plain language",
  "Apply capitalization rules, choose precise and appropriate words, and edit sentences for plain, professional language.",
  """
The last group of English skills is about writing that looks professional and says exactly what you mean. Tests check it with "find the error" items, "choose the best word" items and "which sentence is best" items.

Capitalization. Capitalize:
- The first word of a sentence and of a direct quotation that is a full sentence: She said, "The office is closed."
- Proper nouns: names of people, places, organizations, agencies, days, months and holidays: Maria Lopez, Ohio, the Department of Labor, Tuesday, July, Labor Day.
- Titles before a name, but not usually after or alone: "Captain Reyes," but "Ana Reyes, the captain," and "the captain said."
- Specific courses, programs and documents with official names: the Freedom of Information Act, Form W-4.
Don't capitalize:
- Seasons (spring, fall) unless part of a name.
- General words: "the state," "a city council," "the department" (unless used as part of the full official name, which some agencies capitalize in their own writing).
- Directions unless they name a region: "drive north," but "the South."

Word choice. Precise words make reports and letters useful.
- Choose the specific word: "a 2019 white Ford van" instead of "a vehicle."
- Choose the right word among close pairs: fewer (things you can count) versus less (amounts): "fewer forms," "less paper." Number versus amount: "the number of requests," "the amount of time." Among (three or more) versus between (two, or clearly separate items). Imply (suggest) versus infer (conclude). Continual (repeated, with breaks) versus continuous (without stopping). Advise (verb) versus advice (noun). Ensure (make sure) versus insure (buy insurance).
- Avoid slang and text-speak in official writing: "The applicant was upset," not "The applicant was freaking out."
- Use respectful, neutral language: describe what a person did, not labels. Use people-first or identity-first language as the agency's style guide directs, and use the names and titles people give.

Wordiness. Government writing has a reputation for long, padded sentences. Plain language guidelines used by federal agencies ask for short sentences, common words and the active voice. Learn these swaps:
- in order to → to; due to the fact that → because; at this point in time → now; in the event that → if; with regard to → about; prior to → before; subsequent to → after; utilize → use; a large number of → many; make a decision → decide; is able to → can.

Redundancy. Cut words that repeat meaning: "past history," "end result," "advance planning," "true facts," "each and every," "basic fundamentals," "refer back," "reason why is because."

Tone. Letters to the public should be courteous and direct. Lead with what the reader needs to know, tell them what to do, and give a contact. "Your application is incomplete. Please send a copy of your license by May 1 to the address below. Call 555-0100 with questions" is better than two paragraphs of background first.

"Which sentence is best" items. Pick the choice that is correct (no grammar or spelling errors), clear (one meaning), concise (no padding) and complete (keeps every fact). If two choices are correct, the shorter clear one usually wins.
""",
  """
Original: "Due to the fact that the Office will be closed on monday, in the event that you need assistance prior to Tuesday, you should utilize the online portal." Fixed: "Because the office is closed Monday, please use the online portal if you need help before Tuesday." Changes: due to the fact that → because; Office → office (general word); monday → Monday; in the event that → if; prior to → before; utilize → use; assistance → help.
""",
  [("Proper noun", "The name of a specific person, place, organization or thing, which is capitalized."),
   ("Plain language", "Writing the reader can understand the first time: short sentences, common words, active voice."),
   ("Redundancy", "Using words that repeat a meaning already stated, such as 'end result.'")],
  "Find a form letter or notice from any agency or company. Rewrite one paragraph in plain language, using at least five of the swaps in this lesson, and check every capital letter.",
  [("Which words need capitals in this sentence? 'the captain met with mayor diaz on tuesday.'",
    ["The, Mayor, Diaz, Tuesday", "The, Captain, Mayor, Diaz, Tuesday", "Captain, Diaz, Tuesday", "The, Diaz"], 0,
    "Capitalize the first word, a title before a name (Mayor Diaz), the name and the day. 'Captain' alone, with no name after it, stays lowercase."),
   ("Choose the correct word: 'We received ___ complaints this month than last month.'",
    ["fewer", "less", "lesser", "littler"], 0,
    "Complaints can be counted, so use 'fewer.'"),
   ("Which is the plain-language version of 'prior to the commencement of the meeting'?",
    ["before the meeting starts", "previous to the meeting's beginning", "in advance of the meeting commencement", "at a time earlier than the meeting"], 0,
    "'Before the meeting starts' says it in the fewest common words.")],
  [("Cut the redundancy: 'Please refer back to the past history of the case.'", "'Please refer to the case history.'"),
   ("Choose: 'The new policy will (ensure / insure) that every caller gets a case number.'", "ensure (make sure).")],
  [H.PLAIN, H.OWL]),

]}
