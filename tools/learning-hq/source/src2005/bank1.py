# AI and digital productivity practice bank, part 1. Answer index is the position of the correct choice (merge.py reshuffles).
CAT = "Digital productivity"
Q = [
("Capturing every task in one trusted place mainly helps you", ["Forget less and think more clearly", "Work longer hours", "Avoid planning", "Delete email"], 0, "A trusted system frees your mind."),
("Assigning calendar blocks to specific work is called", ["Batching", "Time blocking", "Archiving", "Syncing"], 1, "Time blocking schedules focus."),
("Grouping similar tasks, such as answering email twice a day, is", ["Batching", "Phishing", "Bleeding", "Prompting"], 0, "Batching reduces switching."),
("The Pomodoro technique uses", ["Two-hour sessions without breaks", "Short focused intervals followed by breaks", "Only evening work", "Multitasking"], 1, "Typically 25 minutes on, 5 off."),
("Which file name follows a good convention?", ["final FINAL v3 (2).docx", "2026-05-02_Grant_Report_v2.docx", "stuff.docx", "Document1.docx"], 1, "Date-first, descriptive, versioned."),
("Cloud sync differs from backup because sync", ["Is slower", "Also copies deletions and errors", "Can't hold documents", "Costs more"], 1, "Sync mirrors mistakes."),
("The 3-2-1 backup rule calls for", ["Three passwords, two emails, one phone", "Three copies, two storage types, one offsite", "Three folders", "Backing up every three years"], 1, "Copies, media and location."),
("An email filter", ["Automatically sorts or labels incoming mail", "Deletes all mail", "Encrypts messages", "Writes replies"], 0, "Filters automate sorting."),
("A clear email subject line is like", ["Hello", "Decision needed by Friday: event venue", "Important!!!", "Question"], 1, "It states the topic and deadline."),
("Multi-factor authentication requires", ["Two passwords", "A second proof such as an app code or security key", "A longer username", "No password"], 1, "A second factor blocks most takeovers."),
("A message urging you to log in within an hour through a misspelled link is likely", ["A legitimate alert", "Phishing", "A calendar invite", "A backup"], 1, "Urgency and odd links signal phishing."),
("A password manager helps you", ["Reuse one password", "Use strong, unique passwords for every account", "Share passwords", "Skip MFA"], 1, "It generates and stores unique passwords."),
]
CAT2 = "Understanding AI"
Q2 = [
("Machine learning systems", ["Follow only hand-written rules", "Learn patterns from data", "Are always correct", "Need no data"], 1, "They learn from examples."),
("A large language model is trained mainly to", ["Store a database of facts", "Predict and generate text", "Browse the web live", "Edit photos"], 1, "LLMs predict text."),
("Models process text in chunks called", ["Pixels", "Tokens", "Cells", "Bytes only"], 1, "Tokens are word pieces."),
("A confident but false AI answer is a", ["Token", "Hallucination", "Prompt", "Filter"], 1, "Hallucinations are fabricated outputs."),
("A model's knowledge cutoff means", ["It knows the future", "It may lack information after its training date", "It can't answer questions", "It deletes old data"], 1, "Training data ends at a point."),
("Raising a model's temperature setting usually makes outputs", ["More predictable", "More varied", "Shorter only", "Error-free"], 1, "Higher temperature adds randomness."),
("Which is a strong AI use?", ["Final legal decisions", "Brainstorming ideas", "Diagnosing illness alone", "Signing contracts"], 1, "Brainstorming suits AI."),
("Human in the loop means", ["AI runs without oversight", "A person reviews and approves AI outputs", "Humans are replaced", "Only experts use AI"], 1, "People stay accountable."),
("A multimodal model can work with", ["Only text", "More than one type of data such as text and images", "Only numbers", "Only audio"], 1, "Multimodal handles several types."),
("Before choosing an AI tool for work, you should check", ["Its logo", "Its privacy terms and whether it's approved", "Its launch party", "Its color scheme"], 1, "Data handling and policy matter."),
("Tools that ground answers in retrieved sources", ["Eliminate all errors", "Reduce but don't eliminate errors", "Never cite", "Can't search"], 1, "Still verify the sources."),
("AI tools can reflect biases because", ["They are designed to be biased", "They learn from human-created data that contains biases", "Bias is impossible", "They have opinions"], 1, "Training data carries patterns."),
]
CAT3 = "Prompting"
Q3 = [
("Which prompt element tells the AI who the output is for?", ["Audience", "Delimiter", "Token", "Temperature"], 0, "Audience shapes language and depth."),
("Show the AI examples of the output you want is called", ["Zero-shot", "Few-shot prompting", "Phishing", "Batching"], 1, "Examples guide format and style."),
("Triple quotes around pasted text in a prompt act as", ["Delimiters", "Passwords", "Filters", "Triggers"], 0, "They separate instructions from content."),
("Asking the AI to say when information is missing helps reduce", ["Formatting", "Made-up answers", "Word count", "Tokens"], 1, "It discourages guessing."),
("Which follow-up is most effective?", ["Better", "Cut it to 80 words and add a deadline in the first line", "Again", "Hmm"], 1, "Specific feedback works best."),
("Breaking a project into stages where each output feeds the next is", ["Prompt chaining", "Time blocking", "Archiving", "Syncing"], 0, "Chaining staged prompts."),
("Giving an AI a role such as editor", ["Gives it real credentials", "Shapes its style and approach", "Guarantees accuracy", "Removes bias"], 1, "Roles set expectations only."),
("A reusable prompt with blanks to fill in is a", ["Template", "Token", "Trigger", "Filter"], 0, "Templates save time."),
("For learning, a good prompt is", ["Do my homework", "Quiz me one question at a time and explain my mistakes", "Write my essay", "Give me answers only"], 1, "Active practice builds learning."),
("When a long chat drifts off track, it often helps to", ["Keep going without changes", "Restate key requirements or start a new conversation", "Use all caps", "Close your laptop forever"], 1, "Fresh context focuses the model."),
("Asking the AI to list the criteria behind a recommendation helps you", ["Spot errors in its reasoning", "Avoid reading it", "Increase tokens", "Hide sources"], 0, "Visible criteria are checkable."),
("Which is the strongest prompt for a summary?", ["Summarize", "Summarize the report below in five bullets for a busy manager, including deadlines", "Short please", "Tell me stuff"], 1, "It gives format, audience and focus."),
]
