import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('cs_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L; H = _h

UNIT = {
"title": "Clerical speed and accuracy",
"summary": "The clerical skills tested for office, records, postal and many entry-level jobs: comparing names and numbers, alphabetizing and filing, coding and decoding, using a directory and keeping records, and working fast without losing accuracy, including keyboarding tests.",
"lessons": [

L("Name and number checking",
  "Compare names, addresses, letter groups and numbers quickly and spot every difference.",
  """
Comparison questions test one thing: can you see a difference that is easy to miss? County exam descriptions say these questions test your ability to tell apart sets of words, letters and numbers that are almost exactly alike. New York State's clerical guide includes comparing and checking under "operations with letters and numbers." The Postal Service's assessments are also reported to include checking information such as addresses. It sounds simple, but under time pressure most people miss one difference in ten. With practice, you can get close to perfect.

Common formats:
- Two columns, one pair per line: mark whether each pair is exactly alike.
- "How many of these pairs are exactly alike?" with four or five pairs.
- Compare one line against a list and find the matching item.
- A code: mark A if names and numbers both match, B if only the names match, C if only the numbers match, D if neither matches. Read the code carefully every time; it differs between tests.

Where differences hide. Test writers use the same kinds of changes over and over:
- Swapped digits: 4728 versus 4278.
- Doubled or dropped letters: Phillips versus Philips; Morrisson versus Morrison.
- Similar letters: rn versus m (Barnes versus Bames), cl versus d, O versus 0, l versus 1, S versus 5.
- Similar names: Ann versus Anne, Steven versus Stephen, McDonald versus MacDonald.
- Abbreviations: St. versus Ave., N versus S, Dr. versus Rd.
- Middle initials and suffixes: John R. Smith versus John P. Smith; Jr. versus Sr.
- Punctuation and spacing: O'Neil versus ONeil; 12-A versus 12A.

The method that works:
1. Compare in chunks, not as a whole. For a number, check it in groups of three or four digits: 4 728 193 versus 4 728 139. For a name, check first name, middle initial, last name, then suffix.
2. Use a finger or the cursor as a guide, so your eyes stay on one line.
3. Read the second item from right to left when you are tired. Reading backward breaks the habit of seeing what you expect.
4. Don't read for meaning. Your brain "corrects" familiar words. Look at letter shapes.
5. Decide and move on. Rechecking every item wastes time. Recheck only when something felt off.

Speed and accuracy together. These sections are usually timed so that many people don't finish. Some tests subtract points for wrong answers or score only correct answers; the announcement or the directions say how. If wrong answers don't cost more than blanks, answer every item. If they do, don't guess wildly on items you haven't looked at.

Training plan. Practice for 10 minutes a day:
- Week 1: accuracy only. Untimed sets; check every answer; note which kinds of differences you miss.
- Week 2: add a timer. Do a set of 20 and record time and errors.
- Week 3: push the time down while keeping errors at zero or one per set.
Most people improve quickly at this skill, so it's one of the best places to earn points.

Why it matters at work. A single wrong digit in a case number, an address or an account sends money, mail or a court notice to the wrong place. Employers test this skill because it predicts careful work.
""",
  """
How many pairs are exactly alike?
Theresa M. Gallagher — Theresa M. Galagher
1847 Westwood Ave. — 1847 Westwood Ave.
Order 30-5528-B — Order 30-5582-B
Raymond O'Toole Jr. — Raymond O'Toole Jr.
Check in chunks: pair 1 drops an l (Galagher); pair 2 matches; pair 3 swaps 28 and 82; pair 4 matches. Answer: 2 pairs are alike.
""",
  [("Transposition", "Two characters swapped in order, such as 4728 to 4278."),
   ("Chunking", "Checking a long item in small groups, such as three or four digits at a time."),
   ("Code key", "The directions that tell you which answer letter stands for which kind of match.")],
  "Copy 20 addresses from a phone directory, website or envelopes. Make a second list with exactly 7 small changes. A day later, compare the lists with a timer and count how many changes you find.",
  [("Which pair is exactly alike?",
    ["Kowalski, Anna 61-0047 — Kowalski, Anna 61-0047", "Kowalski, Anna 61-0047 — Kowalsky, Anna 61-0047", "Kowalski, Anna 61-0047 — Kowalski, Ana 61-0047", "Kowalski, Anna 61-0047 — Kowalski, Anna 61-0074"], 0,
    "Only the first pair matches; the others change a letter or swap digits."),
   ("Which method best reduces missed differences in long numbers?",
    ["Compare in chunks of three or four digits", "Read the number once quickly as a whole", "Read for meaning", "Check only the first and last digits"], 0,
    "Chunking keeps each comparison small enough to see a swap."),
   ("What is the difference between 'Barnes' and 'Bames'?",
    ["'rn' has been replaced by 'm'", "The names are identical", "A letter is doubled", "The order of two letters is swapped"], 0,
    "rn and m look alike at a glance; that is a common test change.")],
  [("Are '0815 N. Elm St.' and '0815 N. Elm St' exactly alike?", "No. The second is missing the period after St."),
   ("Code: A = both name and number match, B = only name, C = only number, D = neither. 'Lee, Sam 4402' vs 'Lee, Sam 4420'.", "B: the names match but the numbers differ.")],
  [H.NYCS_GUIDE, H.USPS_EXAMS]),

L("Alphabetizing and filing rules",
  "Put names and organizations in correct alphabetical filing order using standard indexing rules.",
  """
Alphabetizing is a named subject on New York State's entry-level clerical test, which describes it as the ability to file material in alphabetical order. Questions give you a name and ask where it belongs among others, or ask which of four names would be filed first, second or last.

Exact rules can differ by agency, and a test usually prints the rules it wants you to follow. When it does, follow those rules. When it doesn't, the standard filing rules below (based on records-management practice) are the safe choice.

Rule 1: Index names in units, last name first. "Maria Elena Lopez" is filed as Lopez, Maria Elena. Compare the last names first; only if they are identical do you compare first names, then middle names or initials.

Rule 2: Nothing comes before something. A shorter name that matches the start of a longer one comes first: Brown comes before Browne; Lee, J. comes before Lee, James. An initial comes before a full name that starts with the same letter: Smith, J. before Smith, John.

Rule 3: Letter by letter within a unit. Compare one letter at a time until there is a difference: Johnsen before Johnson (e before o); McAllister before McDonald (A before D).

Rule 4: Prefixes are part of the name. Mac, Mc, O', De, Van, Von and St. are filed as written, letter by letter, as one unit with the rest of the name. MacDonald files before McDonald (a before c). O'Brien is filed as OBrien. Van der Berg is filed as Vanderberg. (Some older systems filed Mc as if it were Mac, and St. as Saint; follow the test's rule if it gives one.)

Rule 5: Ignore punctuation, apostrophes and hyphens for order. Smith-Jones is filed as SmithJones (one unit). O'Neil as ONeil.

Rule 6: Titles and suffixes come last. Seniority suffixes (Jr., Sr., II, III) and titles (Dr., Mrs., Capt.) are used only to break a tie when everything else is identical. Some systems file numeric suffixes (II, III) before alphabetic ones (Jr., Sr.); the test usually tells you.

Rule 7: Businesses and organizations are filed as written, word by word, ignoring "The" at the start: "The City Diner" files as City Diner. Numbers in names are usually filed before letters, in numeric order (21st Street Bakery before A1 Auto), unless the test says to spell them out.

Rule 8: Government agencies are often filed under the name of the government first, then the department: "United States Government, Agriculture Department" or "Ohio State, Transportation Department." Follow the office's style.

Doing it fast on a test. For "where does this name go" questions:
1. Write the new name in indexing order (last, first, middle).
2. Find the first name in the list whose last name comes after it.
3. If last names match, repeat with first names.

For "which is filed third" questions, sort only as far as you need: find first, then second, then third. You don't have to sort the whole list.

Numbers and dates. Numeric filing goes by the whole number, not digit by digit like words: 99 comes before 100. Chronological filing usually goes by year, then month, then day; check whether the office wants newest first or oldest first.

Practice: sort your phone contacts or a page of names by hand, then check against the rules. Speed comes after the rules feel automatic.
""",
  """
File these in order: (1) Ruth O'Connor, (2) Ruth Oconnor-Hayes, (3) R. O'Connor, (4) Ruth O'Connell.
Index: O'Connor, Ruth → OConnor Ruth; OconnorHayes, Ruth; OConnor R.; OConnell Ruth.
Compare last names letter by letter: OConnell comes before OConnor (e before o at the 6th letter). OConnor comes before OconnorHayes (nothing before something). Within OConnor, R. comes before Ruth.
Order: O'Connell, Ruth; O'Connor, R.; O'Connor, Ruth; Oconnor-Hayes, Ruth.
""",
  [("Indexing unit", "Each part of a name used for filing, such as last name, first name and middle initial."),
   ("Nothing before something", "The rule that a shorter unit files before a longer one that begins the same way."),
   ("Letter by letter", "Comparing names one letter at a time until the first difference.")],
  "Write 15 names from a team roster, class list or contacts, including a Mc, a Mac, an O', a hyphenated name and two people with the same last name. Sort them using the eight rules and explain one tricky placement in writing.",
  [("Which name is filed first?",
    ["Brown, Al", "Browne, Al", "Browning, Al", "Brownlee, Al"], 0,
    "Nothing before something: Brown is shorter than every name that begins with Brown."),
   ("Using letter-by-letter filing with prefixes as written, which comes first?",
    ["MacDonald, Paul", "McDonald, Paul", "Mcdonnell, Paul", "MacDowell, Paul"], 0,
    "Mac-D-o-n beats Mac-D-o-w (n before w), and Mac before Mc (a before c)."),
   ("How is 'The Riverside Clinic' usually filed?",
    ["Riverside Clinic (ignore 'The')", "The Riverside Clinic, under T", "Clinic, Riverside", "Under C for clinic"], 0,
    "A leading 'The' is ignored in standard filing.")],
  [("Where does 'Garcia, Lina' go in: Garcia, Luis | Garza, Ana | Gardner, Tom?", "Before Garcia, Luis (Li before Lu): Garcia, Lina; Garcia, Luis; Gardner, Tom; Garza, Ana."),
   ("Put in order: Smith, John Jr.; Smith, John Sr.; Smith, John A.", "Smith, John Jr.; Smith, John Sr.; Smith, John A. The suffixes are used only to break ties, so both suffixed names compare as Smith, John, which files before Smith, John A. (nothing before something). Jr. then comes before Sr. to break the tie.")],
  [H.NYCS_GUIDE, ["ARMA International: records and information management", "https://www.arma.org/"]]),

L("Coding and decoding",
  "Apply a given coding table or set of rules quickly and accurately, and decode coded information.",
  """
Coding questions give you a key (a table or set of rules) and ask you to translate information into codes, or codes back into information. Exam descriptions say no knowledge of any coding system is needed, because complete directions are provided. The skill being tested is following new rules quickly and exactly, which is what clerks, dispatchers, claims processors and records staff do every day.

Common formats:
1. Letter-to-number tables. A table pairs letters with digits (for example R=1, K=2, T=3...). You're given a line of letters and a line of digits and asked whether they match the table, or how many lines are coded correctly.
2. Category codes. Items are coded by rules: "Code the type of complaint (N for noise, P for parking, W for water), then the district number, then the priority (1 urgent, 2 routine)." A routine parking complaint in district 4 is P42.
3. Ranges. A table gives code letters for ranges: "Account numbers 1000-2999 = A; 3000-4999 = B; 5000-7999 = C." You find the range for each number.
4. Multi-rule codes. Several rules apply in order, often with exceptions: "If the applicant is a veteran, add V at the end. If the file is incomplete, use code X instead of any other code."

How to work coding items:
- Read all the rules once before the first item. Notice exceptions and "instead of" rules; they are the main traps.
- For tables, find each letter in the key; don't trust memory for the first several items. Speed comes naturally after ten or twenty items.
- Work in the order the rules give. If rule 3 says "if both apply, use rule 2," settle that before you write a code.
- Check the boundaries in range tables. Is 3000 in the first range or the second? "1000-2999" and "3000-4999" make it clear; "under 3000" and "3000 and over" also do. Read exactly.
- For "how many lines are correct" items, check each character position. One wrong digit makes the line wrong.

Decoding. Some questions give a code and ask what it means: "What does W17 stand for?" Reverse the rules: W is water, 1 is the district, and 7 would be the priority. But the rules allow only priority 1 or 2, so W17 is not a valid code. Noticing that a code breaks its own rules is part of the skill. Reading the structure carefully is part of the skill.

Memory sets. Some tests show a short coding key, then take it away. If your test does this, learn the key in small groups (three or four pairs at a time) and say each pair aloud in your head. If the key stays on the page, don't waste time memorizing; look it up.

Accuracy habits:
- Keep your place with a finger or pencil on both the key and the item.
- Say the code silently as you write it.
- Don't skip the last character. Most errors are in the last position, where attention drops.

Why agencies test this. Codes are everywhere in public work: offense codes, case types, budget lines, inventory numbers, USPS ZIP+4 codes. Errors move money and cases to the wrong place. A person who follows a code exactly the first time saves hours of correction work later.
""",
  """
Key: A=5, E=2, L=8, M=0, N=7, R=3, S=1, T=4, W=6, Y=9.
Which line is coded correctly? (1) STEAM = 14250; (2) WRENS = 63271; (3) LYNET = 89724.
Check each letter: STEAM: S1 T4 E2 A5 M0 = 14250, correct. WRENS: W6 R3 E2 N7 S1 = 63271, correct. LYNET: L8 Y9 N7 E2 T4 = 89724, correct. All three are correct. Many test takers mark one wrong because they stop checking after the first letters match.
""",
  [("Coding key", "The table or rules that tell you how to turn information into codes."),
   ("Decoding", "Turning a code back into the information it stands for."),
   ("Range table", "A key that gives one code for every number within a range, such as 1000-2999.")],
  "Make your own key: assign codes to the five kinds of mail or email you get most (bills, school, work, family, ads) plus urgency (1 today, 2 this week, 3 later). Code your next 20 items and time how long it takes.",
  [("Using A=5, E=2, M=0, S=1, T=4, what is the code for 'MATES'?",
    ["05421", "05241", "50421", "05412"], 0,
    "M0 A5 T4 E2 S1 = 05421."),
   ("A rule says: 'If the form is incomplete, use code X instead of any other code.' An incomplete water complaint in district 3 would get which code?",
    ["X", "W3", "W3X", "XW3"], 0,
    "'Instead of any other code' means the X code replaces the usual code."),
   ("A range table says 1000-2999 = A and 3000-4999 = B. Which code goes with 3000?",
    ["B", "A", "Both A and B", "Neither"], 0,
    "3000 falls in the 3000-4999 range.")],
  [("Key: complaint type N/P/W + district digit + priority 1 or 2. Code a routine noise complaint from district 6.", "N62."),
   ("Same key: what is wrong with the code 'P83'?", "Priority must be 1 or 2, so 3 is not a valid priority; the code is invalid.")],
  [H.NYCS_GUIDE]),

L("Using a directory and keeping records current",
  "Look up information in a directory or record list, apply changes to it, and answer caller-style questions accurately.",
  """
New York State's entry-level clerical test added a subject called "using a directory," described as the ability to keep directory records and give callers accurate information over the phone. An older New York telephone operator guide explains a similar format: you apply name and room changes to a directory, then answer questions like those a caller would ask. The same skills appear in many jobs: front desk, 311 call centers, dispatch, court clerks, receptionists.

What a directory item looks like. You get a list such as:
- Department, name, room, extension, floor.
Then a set of changes ("Ms. Patel moves from Room 210 to Room 318; extension 4471 is reassigned to Mr. Ito; the Permits office closes on Fridays"). Then questions: "A caller asks for the extension of the person now in Room 318." "On which floor is the Permits office?"

The method:
1. Read the directory's layout first: what each column means, and how it's sorted (by name, by department, by room).
2. Mark changes right on the list as you read them. On paper, cross out and write in; on a computer test, keep a short scratch note ("Patel → 318"). Don't try to hold changes in your head.
3. Apply changes in order. A later change can undo or alter an earlier one.
4. Answer from the updated list, never from the original. The most common wrong answer is the old information.
5. Watch for chain questions: "the person who replaced Mr. Ito" requires finding Mr. Ito's job, then who now holds it.

Lookups by different keys. Callers rarely ask in the same order the list is sorted. A list sorted by name may be asked by department ("Who handles birth certificates?"). Scan the right column, and if the list is long, look for patterns (all Room 300s on floor 3).

Keeping records current. On the job, the skill is broader:
- Date every change, and note who made it and why.
- Keep one master copy, so two people don't keep two versions.
- When information conflicts (a memo says one room, the website another), ask the person responsible rather than guessing, and fix the record.
- Protect confidential information. Some records (home addresses of employees, victims' information, medical details) must never be given to callers. If a question asks whether to share such information, the right answer usually involves verifying the caller and the policy first.

Answering callers. Phone and counter questions on tests also check courtesy and accuracy together. The best response gives the correct information clearly, offers the next step (transfer, a form, a website), and doesn't promise what you can't guarantee. "I'm transferring you to Permits at extension 4410; if the call drops, you can call that number directly" beats "Permits will definitely help you."

Practice idea. Make a 15-line directory for an imaginary office. Write five changes and ten caller questions, then trade with a study partner. Time yourself, and track errors by type: old information, wrong row, or wrong column. Each type has a different fix: old-information errors mean you need to mark changes more clearly; wrong-row errors mean you need a ruler or finger guide; wrong-column errors mean rereading the question.
""",
  """
Directory: Benson, Room 104, ext. 2210 (Payroll); Cruz, Room 210, ext. 2235 (Records); Diaz, Room 212, ext. 2240 (Permits).
Changes: Cruz moves to Room 315. Diaz takes ext. 2235. Records gets a new extension, 2250, for Cruz.
Caller: "What's the extension for the person in Room 315?" Room 315 is Cruz (after the move), and Cruz's new extension is 2250. The old extension 2235 now belongs to Diaz, so 2235 is the trap answer.
""",
  [("Master copy", "The single official version of a record that everyone uses and updates."),
   ("Chain question", "A question that needs two or more lookups, such as 'the extension of the person who replaced Mr. Ito.'"),
   ("Confidential information", "Information that policy or law says must not be shared without proper authority.")],
  "Build the 15-line practice directory described in this lesson with five changes and ten caller questions. Answer them with a timer, then record each error as old information, wrong row or wrong column.",
  [("After a list of changes, where should you take your answers from?",
    ["The updated directory with every change applied", "The original directory", "Your memory of the first list", "Whichever version is shorter"], 0,
    "Questions ask about the directory after the changes; old information is the usual trap."),
   ("Two changes affect the same person: first she moves to Room 210, later to Room 318. Where is she now?",
    ["Room 318", "Room 210", "Both rooms", "Her original room"], 0,
    "Apply changes in order; the later change replaces the earlier one."),
   ("A caller asks for an employee's home address. What is the best response?",
    ["Explain that you can't share it and offer a way to leave a message", "Read the address from the directory", "Give the address if the caller sounds friendly", "Hang up without explaining"], 0,
    "Personal information is usually confidential; offer an appropriate alternative politely.")],
  [("In the example, a caller asks who uses extension 2235 now. What do you answer?", "Diaz (Permits), because the extension was reassigned."),
   ("Why should you date every change to a record?", "So anyone can tell which information is newest, and so errors can be traced and corrected.")],
  [H.NYCS_GUIDE, H.NYCS]),

L("Speed with accuracy: timing strategy and keyboarding tests",
  "Plan time on a timed clerical test, decide when to guess, and prepare for typing and data-entry tests.",
  """
Clerical sections are built to be speeded: many people don't finish. That changes how you should work. This lesson covers pacing, guessing, and the keyboarding tests many office jobs require.

Know the scoring rules. Read the directions and the announcement for:
- Whether wrong answers count against you. Many civil service multiple-choice tests score only correct answers, so a blank and a wrong answer cost the same; some speeded clerical tests subtract a fraction for wrong answers. If there's no penalty, never leave a blank. If there is one, guess only when you can eliminate at least one choice.
- Whether sections are timed separately. If a section ends when its time ends, pace each section on its own.

Pacing. Divide the time by the number of questions to get a target, and check yourself at quarter points. Example: 40 comparison items in 12 minutes is 18 seconds each, so you should be near item 10 at the 3-minute mark. If you're well behind, speed up on easy items; don't skip back and forth.

The first-pass method for mixed tests. On a test with several subjects:
1. Do quick, sure items first (clerical checking, short grammar items).
2. Mark longer items (record-keeping sets, reading passages) and come back.
3. Leave the last few minutes to fill in every unanswered item, if blanks earn nothing.
Make sure your answer sheet stays lined up when you skip: a skipped line on a bubble sheet can shift every later answer.

Accuracy under speed. Speed comes from routine, not hurry. Use the same steps every time (chunk, compare, decide). When you notice yourself rushing, slow down for one item, then resume. Fatigue causes most late-section errors, so in practice, train with full-length timed sets.

Keyboarding and typing tests. Many clerical, secretarial and data-entry jobs require a typing test, scored in net words per minute (WPM). Common facts:
- A "word" is counted as five keystrokes, including spaces.
- Net WPM usually means gross WPM minus a penalty for errors; some tests require a minimum accuracy percentage instead.
- Required speeds vary by job and agency; the announcement gives the minimum and, often, how to submit a certificate from an approved testing site or how the agency gives its own test.
Data-entry tests measure keystrokes per hour (KPH) on numbers, names and forms, again with accuracy rules.

How to raise typing speed:
1. Touch typing with correct finger placement (home row: ASDF and JKL;). Looking at the keys caps your speed.
2. Accuracy first. Practice at a speed where you make almost no errors, and raise speed gradually. Errors cost more than slowness on net WPM.
3. Short daily sessions (15 to 20 minutes) beat a long weekly one.
4. Practice the kind of text the test uses: business letters, numbers and addresses, not only single words.
5. Learn the numeric keypad for data-entry tests.
Free typing tutors and timed tests are easy to find online; use them, and record your best and your average net WPM each week.

Test-day habits for clerical sections:
- Use the scratch paper you're allowed for coding keys and directory changes.
- Don't change answers without a clear reason; first choices on checking items are usually right.
- Keep a steady breathing pattern. A calm, even pace is faster than a burst followed by mistakes.
""",
  """
A clerical section has 50 items in 15 minutes, with no penalty for wrong answers. Target: 18 seconds per item. At 5 minutes, Andre is on item 14 (target about 17). He speeds up slightly on the alphabetizing items he finds easy. With 1 minute left he is on item 46; he quickly answers 46 to 48 and fills in a guess for 49 and 50, since blanks earn nothing.
""",
  [("Speeded test", "A test with more items than most people can finish in the time allowed."),
   ("Net words per minute", "Typing speed after an adjustment for errors."),
   ("Guessing penalty", "A scoring rule that subtracts points for wrong answers, which changes when guessing makes sense.")],
  "Take three 5-minute online typing tests on different days and record gross WPM, net WPM and accuracy. Set a goal for net WPM four weeks from now and plan 15 minutes of practice a day.",
  [("A test counts only correct answers, with no penalty for wrong ones. With 30 seconds left and 4 unanswered items, what should you do?",
    ["Fill in an answer for every item", "Leave them blank", "Answer only one", "Erase your last answers"], 0,
    "When blanks and wrong answers both earn zero, a guess can only help."),
   ("On most typing tests, how many keystrokes count as one word?",
    ["5", "1", "10", "8"], 0,
    "Typing tests usually count five keystrokes, including spaces, as one word."),
   ("You have 12 minutes for 40 items. About how long should each item take?",
    ["18 seconds", "30 seconds", "12 seconds", "3 minutes"], 0,
    "720 seconds ÷ 40 items = 18 seconds each.")],
  [("Why can skipping items on a bubble sheet be risky?", "If you don't skip the matching line, every later answer shifts and is marked wrong."),
   ("Gross speed is 52 WPM with 4 errors in a 2-minute test, and the test subtracts 1 WPM per error per minute (4 ÷ 2 = 2). What is net WPM?", "52 - 2 = 50 net WPM. (Formulas differ by test; use the one the test gives.)")],
  [H.NYCS_HOW, H.NYCS_GUIDE]),

]}
