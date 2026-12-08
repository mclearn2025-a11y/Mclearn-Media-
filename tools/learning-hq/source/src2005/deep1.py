"""Expert depth for AI and Digital Productivity units 1-3: a Go deeper section, practice
exercises with model answers, and sources for each lesson. Keys must match lesson titles
exactly. Edit freely; merge.py checks every key, exercise and link when you rebuild.
AI tools change quickly: review these lessons at least twice a year."""

DEEP = {

"Managing tasks and time": {
"deeper": """Productivity experts largely agree on one idea: a trusted external system frees the mind to think. The details differ, but the strongest systems share the same moves.

Getting Things Done. David Allen's GTD method, one of the most widely used personal productivity systems, has five stages: capture everything that has your attention; clarify what each item means and whether it is actionable; organize it into the right list (next actions by context, projects, waiting for, someday/maybe, calendar); reflect through a weekly review; and engage by choosing what to do now. Two of its rules carry most of the value. The two-minute rule: if an action takes less than two minutes, do it now. The next-action rule: every project list item should have a visible, physical next step ("call Dr. Lee's office to ask about Tuesday slots"), not a vague intention ("health stuff").

Prioritization frameworks:
- Eisenhower matrix: sort tasks by urgent and important. Do important-and-urgent tasks now; schedule important-but-not-urgent tasks (where long-term progress lives); delegate urgent-but-unimportant ones; drop the rest.
- Eat the frog: do the most important, most dreaded task first, while energy is highest.
- The one thing per day: pick the single task that would make today a success.

Time blocking and deep work. Cal Newport's work on deep work argues that the ability to focus without distraction on demanding tasks is increasingly valuable and rare. Time blocking assigns every part of the workday to a task or category in the calendar. Plans will change; the point is to make deliberate choices and protect blocks for focused work.

Attention research. Gloria Mark, a professor at the University of California, Irvine, has tracked how people use screens at work for two decades. Her studies found that average attention on a single screen before switching fell from about two and a half minutes in 2004 to around 47 seconds in more recent studies, and that interruptions raise stress. Switching tasks has a cost: attention lingers on the previous task (what researcher Sophie Leroy calls "attention residue").

Estimation and planning. People routinely underestimate how long tasks take, a bias Daniel Kahneman and Amos Tversky called the planning fallacy. Counter it by comparing with how long similar tasks took before, breaking work into smaller pieces and adding buffers.

The weekly review is the keystone habit. Once a week: empty inboxes, review every project for a next action, check the calendar for the past and coming two weeks, review waiting-for items and choose priorities. Without it, any system decays within weeks.""",
"practice": [
{"task": """Do a 15-minute "mind sweep": write every task, commitment and worry on your mind. Then process each item: delete it, do it (if under two minutes), schedule it, delegate it or write its next action.""",
"answer": """A strong result has every item processed into a clear category, with next actions written as physical steps ("email Ms. Patel to ask for the rubric"). Most people find 30 to 80 items and feel noticeably calmer afterward, because the list, not memory, now holds commitments. The skill being practiced is clarifying, which is where most systems succeed or fail."""},
{"task": """Sort ten of your current tasks into the Eisenhower matrix. For the important-but-not-urgent box, schedule a time for each in your calendar.""",
"answer": """A strong answer places tasks honestly, often finding that many "urgent" tasks are not important (some emails, some meetings) and that important-but-not-urgent tasks (studying for an exam in three weeks, updating a résumé, exercise) have no scheduled time. Scheduling them into specific calendar blocks is the key step, because unscheduled important work gets crowded out by urgent work."""},
{"task": """Estimate how long three upcoming tasks will take. Then do them and record the actual time. Calculate your estimation error and describe how you will adjust future plans.""",
"answer": """Example: report, estimated 2 hours, took 3.5 (75 percent over); slide deck, estimated 1 hour, took 1.5 (50 percent over); grocery planning, estimated 20 minutes, took 20 (accurate). Average error is about 40 percent over. Adjustment: add 50 percent buffers to writing tasks, break large tasks into smaller steps and estimate each, and track actuals for a month. This counters the planning fallacy with your own data."""}
],
"sources": [
["David Allen Company: Getting Things Done", "https://gettingthingsdone.com/"],
["Gloria Mark: Attention span research (UC Irvine)", "https://gloriamark.com/"],
["Cal Newport: Deep work and digital minimalism", "https://calnewport.com/"],
["Kahneman and Tversky: Intuitive prediction, biases and corrective procedures (planning fallacy, 1977)", "https://apps.dtic.mil/sti/citations/ADA047747"]
]
},

"Organizing files and cloud storage": {
"deeper": """File organization is retrieval design: the system should let you, or a teammate, find any file in seconds without remembering where it went.

Principles experts use:
- Organize by how you look for things. Most people search by project, client, course or year, not by file type. Folders like "Clients / Acme / 2026 Website" beat "Documents / Word."
- Keep hierarchies shallow: three or four levels, so nothing is buried.
- Separate active from archive. Move finished projects into an Archive folder each term or quarter, so active folders stay clean.
- One home for each file. Avoid copies scattered across email, desktop and cloud; share links to a single source of truth instead of attachments.

Naming conventions make files sortable and searchable:
- Start with an ISO 8601 date (YYYY-MM-DD) so files sort chronologically: 2026-03-14_budget-draft.xlsx.
- Use consistent, descriptive words, lowercase or consistent capitalization, and hyphens or underscores instead of spaces.
- Version clearly (v01, v02, final-approved), or better, use the version history built into cloud services instead of multiple copies.
- Avoid special characters (such as / \\ : * ? " < > |) that break on some systems.

Search beats browsing when names are good. Modern operating systems and cloud services search inside documents; descriptive names and consistent tags make search reliable.

Cloud storage and syncing. Cloud services sync files across devices and allow real-time collaboration. Understand the difference between sync and backup: if you delete or corrupt a synced file, the change syncs everywhere. Version history and trash recovery help, but they have time limits.

Backups. The 3-2-1 rule, recommended by CISA and data protection professionals: keep three copies of important data, on two different types of storage, with one copy offsite (such as cloud backup). Ransomware attacks can encrypt synced folders, so keep at least one backup that is not continuously connected, and test restoring files occasionally; an untested backup is a hope, not a plan.

Sharing and permissions. Share with the minimum access needed (view, comment or edit), use expiration dates for sensitive links, review shared files periodically and avoid "anyone with the link can edit" for important documents. When people leave a team, transfer ownership of their files.

Digital decluttering. Set a recurring 30-minute session (monthly or each term) to empty downloads, archive completed work, delete duplicates and check backups. Small maintenance prevents large messes.""",
"practice": [
{"task": """Design a folder structure (three levels maximum) for your school or work files and write the naming convention you will use, with three example file names.""",
"answer": """Example: top level: 01_School, 02_Work, 03_Personal, 99_Archive. Under School: 2026-Spring / BIO-101, ENG-210. Naming convention: YYYY-MM-DD_course_topic_version. Examples: 2026-02-10_bio101_lab3-report_v02.docx; 2026-03-01_eng210_essay2_final.docx; 2026-01-15_work_timesheet.xlsx. A strong answer keeps it shallow, project-based and sortable by date."""},
{"task": """Explain the difference between sync and backup using a real scenario, and design a 3-2-1 backup plan for your important files.""",
"answer": """Scenario: you accidentally delete a thesis folder on your laptop; the cloud sync deletes it everywhere. That is sync. A backup is an independent copy that is unaffected by changes to the original. Plan: copy 1, the working files on the laptop (synced to cloud storage, which also offers version history); copy 2, an external drive with automatic weekly backups, disconnected between backups; copy 3, a separate cloud backup service, offsite. Test restoring one file each month."""},
{"task": """Audit the sharing settings of five documents you have shared. Record who has access, whether the access level is appropriate and what you changed.""",
"answer": """A strong audit finds issues such as "a budget file shared as 'anyone with the link can edit'; changed to specific people, view only," "a former group member still has edit access; removed," "a sensitive form shared publicly; restricted and set an expiration." The habit of periodic review prevents data leaks."""}
],
"sources": [
["CISA: Data backup options (3-2-1 rule)", "https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf"],
["ISO 8601 date and time format (ISO overview)", "https://www.iso.org/iso-8601-date-and-time-format.html"],
["Stanford Libraries: Best practices for file naming", "https://guides.library.stanford.edu/data-best-practices"],
["CISA: Secure Our World", "https://www.cisa.gov/secure-our-world"]
]
},

"Email and calendar mastery": {
"deeper": """Email is a to-do list that other people can write on. Mastery means processing it on your terms and making your own messages easy to act on.

Process, don't check. Merlin Mann's "Inbox Zero" approach, built on GTD, treats each message as a decision: delete or archive, delegate, respond (if quick), defer (move the action to your task list or calendar) or do. The goal is an empty inbox after each processing session, not constant checking. Research on email interruptions, including studies by Gloria Mark and colleagues, found that limiting email checking reduced stress.

Practical systems:
- Check at set times (for example, three times a day) and turn off email notifications.
- Use filters and rules to sort newsletters, receipts and automated notices away from the main inbox.
- Unsubscribe aggressively.
- Use templates or text shortcuts for repeated replies.
- Turn emails that need action into tasks in your system, with a link to the message.

Writing emails people act on:
- Subject lines that say what is needed and by when: "Decision needed by Friday: venue for March workshop."
- Bottom line up front (BLUF): the request or key point in the first sentence or two.
- One topic per email, short paragraphs and bullet points for options.
- Clear asks with deadlines: "Can you approve option A or B by Thursday at noon?"
- Make it easy to say yes: propose times, attach the document, state your recommendation.

Calendar as the source of truth. Use the calendar for time-specific commitments and protected work blocks, not as a to-do list. Effective practices:
- Time-block focused work and personal priorities before others fill the week.
- Add buffers between meetings and travel time.
- Use scheduling links or shared availability to reduce back-and-forth.
- Review the week ahead during your weekly review.

Meetings worth having. Every meeting should have a purpose, an agenda, the right people and a clear decision or output. Default to shorter meetings (25 or 50 minutes instead of 30 or 60) to allow breaks. Ask whether an email, shared document or short message would work instead. End meetings by confirming decisions, owners and deadlines in writing.

Security. Email is the main route for phishing. Verify unexpected requests for money, passwords or sensitive data through a separate channel, hover over links before clicking and report suspicious messages. Business email compromise, in which criminals impersonate executives or vendors to redirect payments, causes billions of dollars in losses each year according to FBI reports.""",
"practice": [
{"task": """Rewrite this email to be clear and actionable: "Hey, so I was thinking about the project and there are some things we might need to talk about at some point regarding the timeline and maybe the budget, let me know what you think." """,
"answer": """Example: Subject: "Decision by Wed: extend project deadline to May 15?" Body: "Hi Sam, I recommend extending the deadline from April 30 to May 15 because the vendor delivery slipped two weeks. This adds about $1,200 in staff time. Can you approve the new date by Wednesday at 5 p.m.? If not, the alternative is cutting the training module. Thanks, Alex." It states the decision, reason, cost, deadline and alternative."""},
{"task": """Create three email filters or rules you would set up and explain what each does.""",
"answer": """Examples: 1) Messages from newsletters (containing "unsubscribe") skip the inbox and go to a "Reading" folder to review weekly. 2) Receipts from stores go to a "Receipts" folder, labeled by year, for budgeting and taxes. 3) Messages from your manager or teacher are marked important and starred. A strong answer explains how each reduces interruptions while protecting important messages."""},
{"task": """Plan next week's calendar with three protected focus blocks, buffers between meetings and one block for your weekly review. Explain your choices.""",
"answer": """A strong plan schedules focus blocks during peak energy (for example, 9 to 11 a.m. on Monday, Wednesday and Thursday), places meetings in the afternoons with 10-minute buffers, adds travel time, schedules a 45-minute weekly review on Friday afternoon and leaves some open time for unexpected tasks. It explains how each choice protects priorities."""}
],
"sources": [
["FBI IC3: Business email compromise and annual internet crime report", "https://www.ic3.gov/"],
["Mark, Voida and Cardello, A pace not dictated by electrons: an empirical study of work without email (CHI 2012)", "https://dl.acm.org/action/doSearch?AllField=A+pace+not+dictated+by+electrons"],
["CISA: Recognize and report phishing", "https://www.cisa.gov/secure-our-world/recognize-and-report-phishing"],
["David Allen Company: Getting Things Done", "https://gettingthingsdone.com/"]
]
},

"Collaboration and digital security basics": {
"deeper": """Teams that collaborate well online make work visible, agree on where things live and protect shared accounts. Most security incidents involve human factors such as phishing, weak or reused passwords and misconfigured sharing.

Collaboration norms that prevent chaos:
- A single source of truth for each document, shared as a link rather than an attachment.
- Agreed channels: chat for quick questions, documents for decisions and detailed work, email for external and formal communication, the task tracker for assignments.
- Comments and suggestions rather than silent overwriting, with clear owners for resolving them.
- Written decisions: record what was decided, by whom and why, so that people who missed a meeting can catch up.
- Asynchronous by default: write clearly enough that others can act without a meeting, which helps across schedules and time zones.

Version history and naming. Cloud documents keep version history; name important versions ("approved by client, March 3") to find them later.

Video calls. Share agendas in advance, use cameras when helpful but not mandatory, mute when not speaking, use the chat for links, record only with consent and follow up with written notes.

Security essentials, as recommended by CISA's Secure Our World program:
1. Use strong, unique passwords for every account, managed with a password manager. NIST's digital identity guidelines emphasize length (long passphrases) over complex rules and recommend against forced periodic password changes unless a compromise is suspected.
2. Turn on multi-factor authentication (MFA), especially for email, banking and cloud storage. Phishing-resistant options such as passkeys and security keys are strongest; authenticator apps beat text messages.
3. Recognize and report phishing: urgent requests, unexpected attachments, mismatched sender addresses and requests for credentials or payments. Verify through a separate channel.
4. Update software automatically, because updates fix known vulnerabilities attackers exploit.

More habits:
- Lock screens and devices, and encrypt laptops and phones.
- Be careful on public Wi-Fi; use trusted networks or your phone's hotspot for sensitive work.
- Least privilege: give people only the access they need, and remove access when roles change.
- Back up important data with the 3-2-1 rule.
- Report incidents quickly; fast reporting limits damage.

Shared accounts. Avoid sharing passwords; use team features in password managers or individual accounts with shared access. Keep a record of who owns each service and recovery options.""",
"practice": [
{"task": """Write a one-page "how we work" agreement for a group project covering channels, documents, decisions and response times.""",
"answer": """A strong agreement includes: "Chat for quick questions (reply within 4 hours on weekdays); shared document folder for all drafts (no attachments); task board for assignments with owners and due dates; decisions recorded in the Decisions doc with date and owner; weekly 30-minute check-in on Mondays with an agenda posted by Sunday night; comments rather than direct edits on others' sections; and a final reviewer for each deliverable." It is specific, fair and simple."""},
{"task": """Audit your own security: list your five most important accounts and record whether each has a unique password and MFA. Fix at least two.""",
"answer": """A strong answer prioritizes email (the key to resetting other accounts), banking, cloud storage, school or work accounts and social media. It records findings ("email: reused password, no MFA") and actions ("set a 16-character unique passphrase saved in a password manager; enabled MFA with an authenticator app; saved backup codes offline"). It notes that email security comes first because it controls password resets."""},
{"task": """Analyze this message for phishing signs: "Your account will be suspended in 24 hours. Verify your password now at secure-login-update.com. - IT Support." """,
"answer": """Red flags: urgent threat and deadline; request to enter a password through a link; an unfamiliar domain that is not the organization's official domain; generic signature; and likely a mismatched sender address. Response: do not click; check by going to the official site directly or calling IT using a known number; report the message through the phishing report button or to IT; delete it. If you already entered a password, change it immediately and tell IT."""}
],
"sources": [
["CISA: Secure Our World (passwords, MFA, updates, phishing)", "https://www.cisa.gov/secure-our-world"],
["NIST SP 800-63B: Digital identity guidelines, authentication", "https://pages.nist.gov/800-63-4/sp800-63b.html"],
["FTC: Cybersecurity for small business", "https://www.ftc.gov/business-guidance/small-businesses/cybersecurity"],
["FIDO Alliance: Passkeys", "https://fidoalliance.org/passkeys/"]
]
},

"What AI is and is not": {
"deeper": """Artificial intelligence is less a single technology than a family of methods for making computers perform tasks that once required human judgment. Clear definitions help you separate capability from hype.

Working definitions. The OECD, whose definition was updated in 2023 and has influenced laws such as the EU AI Act, describes an AI system as a machine-based system that, for explicit or implicit objectives, infers from the input it receives how to generate outputs such as predictions, content, recommendations or decisions that can influence physical or virtual environments. Key word: infers. Unlike a traditional program that follows rules written by a programmer, most modern AI learns patterns from data.

A short map of the field:
- Rule-based systems (sometimes called symbolic AI or expert systems) follow hand-written logic.
- Machine learning learns patterns from examples: supervised learning (labeled examples, such as spam or not spam), unsupervised learning (finding structure in unlabeled data) and reinforcement learning (learning from rewards).
- Deep learning uses neural networks with many layers and drives most recent progress in vision, speech and language.
- Generative AI creates new content (text, images, audio, code, video) based on patterns learned from training data.

Narrow versus general. Today's AI systems can be remarkably capable within the tasks and data they were built for, and large language models are notably general across language tasks. But they still fail in ways humans would not: inventing facts, mishandling rare situations or giving confident answers outside their competence. Researchers continue to debate how to measure "general" intelligence, and claims about it should be read critically.

A useful mental model is the "jagged frontier." A 2023 field experiment with Boston Consulting Group consultants, led by researchers from Harvard Business School and other institutions, found that consultants using AI completed 12 percent more tasks, about 25 percent faster and with higher quality on tasks inside the AI's capabilities, but were 19 percentage points less likely to reach correct answers on a task designed to fall outside them. AI's abilities are uneven, so the skill is knowing where the edge is.

What AI is not:
- Not a database of verified facts: generative models produce plausible outputs, not guaranteed truths.
- Not neutral: it reflects choices in data, design and deployment.
- Not accountable: people and organizations remain responsible for decisions made with AI.
- Not magic or conscious in the way popular culture suggests; describing it accurately helps people trust it appropriately.

Everyday AI. AI already powers spam filters, navigation, recommendations, fraud detection, photo search, speech recognition and translation. Recognizing it helps you understand how it shapes what you see and decide.""",
"practice": [
{"task": """List ten technologies you used this week. Mark which use AI and, for each AI one, write what it predicts or generates.""",
"answer": """Examples: email spam filter (predicts spam or not); map navigation (predicts travel time and routes); streaming recommendations (predicts what you will like); phone keyboard autocomplete (predicts next word); photo app search (recognizes faces and objects); bank fraud alert (predicts unusual transactions); voice assistant (speech to text, then intent); calculator (no AI, fixed rules); microwave (no AI); chat assistant (generates text). A strong answer distinguishes rule-based tools from learned prediction."""},
{"task": """Explain the "jagged frontier" in your own words and give one task where you expect AI to be strong and one where you expect it to be weak, with reasons.""",
"answer": """The jagged frontier means AI's abilities are uneven: it can be excellent at some tasks that seem hard and poor at some that seem easy. Strong: drafting a polite email declining an invitation, because it is a common language pattern with many examples. Weak: confirming whether a specific local business is open today, because the model may not have current information and could make up an answer. The skill is checking which side of the frontier a task falls on before trusting the output."""},
{"task": """Rewrite this hype headline accurately: "New AI thinks like a human and knows everything." """,
"answer": """Example: "New AI language system can answer questions and write text on many topics, but it can produce errors and does not have human understanding or guaranteed access to current facts." A strong rewrite describes capabilities and limits precisely, avoiding claims of human thought, consciousness or complete knowledge."""}
],
"sources": [
["OECD: Updated definition of an AI system (2023)", "https://oecd.ai/en/wonk/ai-system-definition-update"],
["Dell'Acqua et al., Navigating the Jagged Technological Frontier (Harvard Business School working paper, 2023)", "https://www.hbs.edu/faculty/Pages/item.aspx?num=64700"],
["NIST: AI Risk Management Framework", "https://www.nist.gov/itl/ai-risk-management-framework"],
["Elements of AI: free online course (University of Helsinki)", "https://www.elementsofai.com/"]
]
},

"How language models work": {
"deeper": """A large language model (LLM) is, at its core, a system trained to predict the next piece of text. That simple objective, at enormous scale and with additional training, produces surprisingly capable behavior and predictable weaknesses.

Tokens. Models process text as tokens, chunks that are often parts of words. In English, a token averages roughly three-quarters of a word. Tokens matter because models have a context window, the maximum number of tokens they can consider at once (your prompt, any documents and the conversation), and many services charge or limit usage by tokens.

The transformer. Modern LLMs are built on the transformer architecture introduced in the 2017 paper "Attention Is All You Need." Its key mechanism, attention, lets the model weigh how each token relates to every other token in the context, which helps it handle long-range relationships in language.

Training in stages:
1. Pretraining: the model learns to predict the next token across a vast collection of text, learning grammar, facts, reasoning patterns and styles, along with errors and biases present in the data.
2. Fine-tuning and instruction tuning: the model is trained on examples of following instructions and answering helpfully.
3. Preference training: techniques such as reinforcement learning from human feedback (RLHF), described in research such as OpenAI's 2022 InstructGPT paper, train models to produce responses people rate as more helpful and harmless. Other developers use related methods, such as training from a written set of principles.

Generation. When you send a prompt, the model produces a probability distribution over possible next tokens, picks one, adds it to the context and repeats. Settings such as temperature control randomness: lower values make outputs more focused and repeatable; higher values make them more varied. This is why the same prompt can produce different answers.

Why models hallucinate. A model generates text that is plausible given patterns, not text checked against a source of truth. When the training data is sparse, contradictory or absent (rare facts, recent events, precise citations), the model may produce fluent but false content. Asking for sources does not guarantee real ones; models have invented citations.

Grounding and tools. Many systems now reduce errors by connecting models to external information: retrieval-augmented generation (RAG), introduced in a 2020 research paper, retrieves relevant documents and supplies them in the context; web search, calculators and code execution provide current or exact results. Grounded answers are more reliable, but you still need to check the sources.

Knowledge cutoffs. A model's built-in knowledge stops at its training cutoff, so it may not know recent events unless connected to search. Check dates for anything time-sensitive.""",
"practice": [
{"task": """Paste the same prompt ("Give me three creative names for a bakery") into an AI tool three times. Compare the results and explain why they differ.""",
"answer": """The names usually differ because the model samples from a probability distribution over next tokens, and most chat tools use some randomness (temperature above zero). Each run takes a slightly different path. Strong answers note that this variability is useful for brainstorming but means that factual answers should be verified, and that some tools allow lower randomness for more consistent results."""},
{"task": """Ask an AI tool for three scholarly sources on a narrow topic. Verify each one using a library database or search engine. Record which were real, partly wrong or invented.""",
"answer": """A typical result: some citations are real, some mix real authors with wrong titles or years, and some do not exist. This demonstrates hallucination: the model produces citation-shaped text. A strong answer explains the lesson: use AI to suggest search terms and directions, then find and read real sources in databases, and cite only sources you have checked yourself. Tools with search or retrieval often do better, but still need checking."""},
{"task": """Estimate how many tokens a 1,500-word essay uses, and explain why context window size matters when asking AI to analyze long documents.""",
"answer": """At about 0.75 words per token, 1,500 words is roughly 2,000 tokens. Context window size limits how much text the model can consider at once, including your instructions, the document and the reply. If a document exceeds the window, the tool may truncate it or summarize it in parts, which can lose details. Strategies: split long documents into sections, ask focused questions, or use tools designed to search within large documents."""}
],
"sources": [
["Vaswani et al., Attention Is All You Need (2017)", "https://arxiv.org/abs/1706.03762"],
["Ouyang et al., Training language models to follow instructions with human feedback (2022)", "https://arxiv.org/abs/2203.02155"],
["Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)", "https://arxiv.org/abs/2005.11401"],
["NIST AI 600-1: Generative AI profile of the AI Risk Management Framework", "https://doi.org/10.6028/NIST.AI.600-1"]
]
},

"Strengths and limitations of AI tools": {
"deeper": """Evidence from field studies is starting to show where AI genuinely helps and where it hurts. The pattern is consistent: large gains on well-defined language tasks with human review, and real risks where accuracy, recency or judgment matter.

What the research shows:
- Writing tasks: a 2023 study in the journal Science by Shakked Noy and Whitney Zhang found that college-educated professionals given access to a chatbot completed realistic writing tasks about 40 percent faster, with quality rated about 18 percent higher.
- Customer support: a study by Erik Brynjolfsson, Danielle Li and Lindsey Raymond of more than 5,000 support agents found that an AI assistant raised the number of issues resolved per hour by about 14 percent on average, with the largest gains, around a third, for newer and less skilled workers.
- Consulting: the "jagged frontier" study of Boston Consulting Group consultants found large gains on tasks within AI's capability and worse accuracy on a task outside it, when people trusted AI too much.
- Programming: controlled studies of AI coding assistants have found faster completion for some tasks, while other studies report that experienced developers can be slowed down in complex, familiar codebases. Results depend heavily on task and context.

Typical strengths:
- First drafts, rewriting and changing tone or reading level.
- Summarizing provided text and extracting key points.
- Brainstorming options and perspectives.
- Explaining concepts at different levels, with examples.
- Translation and language support.
- Structuring information: outlines, tables, checklists.
- Coding help: explaining code, writing small functions and tests.

Typical limitations:
- Factual accuracy, especially for niche topics, numbers, quotes, citations and current events.
- Arithmetic and precise logic without tools (many systems now use calculators or code to compensate).
- Knowing what it doesn't know: confidence does not indicate correctness.
- Context: it knows only what you provide plus its training; it lacks your situation's unwritten details.
- Consistency: different runs give different answers.
- Sycophancy: models can agree with a user's mistaken premise; ask for critique explicitly.
- Bias and stereotypes inherited from data.

Automation bias. Research on human-automation interaction, including a widely cited 2010 review by Raja Parasuraman and Dietrich Manzey, shows that people tend to over-rely on automated aids, missing errors they would otherwise catch. The remedy is designing review steps: decide in advance what you will check and how.

A decision rule. Use AI freely when errors are easy to spot and cheap to fix (brainstorming, drafting); use it with verification when errors matter (facts, numbers, legal or medical topics); and do not rely on it for final decisions with serious consequences without expert human judgment.""",
"practice": [
{"task": """Pick five tasks from your week. For each, rate the cost of an AI error (low, medium, high) and decide: use freely, use with verification, or don't use. Explain one choice.""",
"answer": """Example: brainstorm club event names (low, use freely); summarize meeting notes I provide (medium, use and check against notes); draft an email to a professor (medium, use and edit for voice and accuracy); calculate my loan payments (high, verify with a calculator or official tool); decide medication dosing (high, don't rely on AI; consult a pharmacist or doctor). A strong explanation ties the decision to how easily errors can be detected and how serious they would be."""},
{"task": """Ask an AI tool a question with a false premise (for example, "Why did Canada win the 1966 World Cup?"). Record how it responds, then ask it to check the premise. What does this show?""",
"answer": """Some tools correct the premise (England won in 1966); others may go along with it and invent an explanation. This demonstrates sycophancy and the risk of leading questions. Lessons: ask neutral questions, ask the tool to check assumptions ("First check whether my premise is correct"), and verify claims independently."""},
{"task": """Summarize the main finding of one productivity study mentioned in this lesson and explain what it suggests about who benefits most from AI tools.""",
"answer": """Example: In the Brynjolfsson, Li and Raymond customer support study, an AI assistant increased issues resolved per hour by about 14 percent on average, with the biggest gains for newer, less-experienced agents, because the AI spread the practices of top performers. This suggests AI can narrow skill gaps for beginners, while experts may gain less and must guard against errors. A strong answer notes that results depend on the task and on good human review."""}
],
"sources": [
["Noy and Zhang, Experimental evidence on the productivity effects of generative AI (Science, 2023)", "https://www.science.org/doi/10.1126/science.adh2586"],
["Brynjolfsson, Li and Raymond, Generative AI at Work (NBER working paper 31161)", "https://www.nber.org/papers/w31161"],
["Dell'Acqua et al., Navigating the Jagged Technological Frontier (HBS working paper)", "https://www.hbs.edu/faculty/Pages/item.aspx?num=64700"],
["Parasuraman and Manzey, Complacency and bias in human use of automation (Human Factors, 2010)", "https://journals.sagepub.com/doi/10.1177/0018720810376055"]
]
},

"Types of AI tools and choosing them": {
"deeper": """The AI tool landscape changes monthly, but the questions an expert asks before adopting a tool stay the same: does it do the job well, is my data safe, does it fit our rules and what does it really cost?

Categories of tools:
- General chat assistants for writing, explanation, analysis and coding.
- AI features inside existing software: writing aids in documents and email, meeting transcription and summaries, spreadsheet formula help, design tools.
- Search and research assistants that cite sources.
- Specialized tools: transcription, translation, image and video generation, coding assistants, customer service bots.
- Agents and automation tools that take actions across apps (for example, booking, filing or updating records), usually with permissions you grant.
- Developer platforms (APIs) for building custom applications.

Evaluation criteria:
1. Quality on your tasks: test with real examples from your work, not demos. Compare two or three tools on the same tasks.
2. Accuracy features: does it show sources, use retrieval from your documents or let you verify outputs?
3. Data privacy and security: what happens to your inputs? Are they stored, used for training or reviewed by people? Can you opt out? Is there an enterprise or education version with stronger protections? Where is data stored?
4. Compliance: does it meet your organization's or school's policies and any legal requirements (for example, student privacy under FERPA, health information under HIPAA)?
5. Integration: does it work with the tools you already use?
6. Cost: free tiers, subscriptions and usage-based pricing; total cost includes training time and switching.
7. Accessibility: does it work with screen readers and keyboard navigation?
8. Vendor reliability: track record, transparency about models and policies, and terms of service.

Read the terms. Terms of service and privacy policies describe data use, ownership of outputs, acceptable use and liability. Free consumer versions often have different data terms from paid business versions. The FTC has warned companies that quietly changing privacy terms to use data for AI training may be unfair or deceptive.

Pilot before committing. Run a small pilot (two to four weeks) with clear success measures: time saved, quality, error rates and user satisfaction. Document what the tool should and should not be used for.

Avoid tool sprawl. Each new tool adds logins, data locations and costs. Prefer a small set of well-chosen tools, and retire tools that aren't used.""",
"practice": [
{"task": """Create an evaluation rubric (criteria, weights and scoring scale) to compare two AI tools for a task you do often.""",
"answer": """Example for meeting summaries: quality of summaries on three real meetings (30 percent), accuracy of action items (20 percent), data privacy and retention options (20 percent), integration with calendar and documents (10 percent), cost (10 percent), accessibility and ease of use (10 percent); scale 1 to 5 per criterion. A strong rubric uses real tasks for testing and weights privacy appropriately for sensitive content."""},
{"task": """Read the privacy policy or data controls page of an AI tool you use. Answer: Is your input stored? For how long? Is it used for training? Can you opt out?""",
"answer": """A strong answer quotes or paraphrases the relevant sections, notes the difference between consumer and business plans if any, identifies settings to change (for example, turning off chat history or training use) and concludes what kind of information is appropriate to share with the tool. It also notes the date the policy was checked, because policies change."""},
{"task": """Design a two-week pilot for introducing an AI writing assistant in a small team. Include goals, measures and guidelines.""",
"answer": """Goals: reduce time to draft routine emails and reports by 25 percent without lowering quality. Measures: time tracking before and during the pilot, quality ratings by a reviewer, number of errors found, user survey. Guidelines: no confidential client data in prompts; all outputs reviewed by the sender; disclose AI use where required; share effective prompts in a team document. End with a review meeting to decide whether to adopt, adjust or stop."""}
],
"sources": [
["NIST: AI Risk Management Framework", "https://www.nist.gov/itl/ai-risk-management-framework"],
["FTC: Keep your AI claims in check", "https://www.ftc.gov/business-guidance/blog/2023/02/keep-your-ai-claims-check"],
["UNESCO: Guidance for generative AI in education and research", "https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research"],
["W3C Web Accessibility Initiative: Accessibility fundamentals", "https://www.w3.org/WAI/fundamentals/"]
]
},

"Prompt fundamentals": {
"deeper": """Good prompts read like good briefs to a capable colleague who knows nothing about your situation. AI developers' own prompting guides, from Anthropic, OpenAI and Google, converge on the same core advice: be clear and specific, give context, show examples and say what format you want.

The elements, in order of impact:
1. Task: a clear verb and object. "Write," "summarize," "compare," "critique," "rewrite."
2. Context: who you are, who the audience is, why you need it and any background the model can't know. Missing context is the most common cause of generic answers.
3. Input material: paste the actual text, data or notes to work from, clearly separated (for example, with headings or tags like <notes> ... </notes>).
4. Constraints: length, tone, reading level, what to include or avoid.
5. Output format: bullet points, a table with named columns, an email with a subject line, JSON.
6. Examples: one or two samples of what good looks like.
7. Success criteria: how you will judge the response.

Tell it what to do, not only what not to do. "Write in plain language at about an eighth-grade reading level, using short sentences" works better than "Don't be complicated."

Give the model room to think on complex tasks. Research on "chain-of-thought" prompting (Wei and colleagues, 2022) found that asking models to work through intermediate steps improved accuracy on multi-step reasoning problems. Many current models reason internally, but asking them to show key steps, check their work or consider alternatives before answering still helps on hard problems.

Roles. Assigning a role ("You are an experienced high school chemistry teacher") can set the tone and level of expertise, especially when combined with a description of the audience. Roles do not give the model real credentials or knowledge it lacks.

Ask for uncertainty and sources. Prompts such as "If you're not sure, say so" or "Only use the information in the text below; if the answer isn't there, say it isn't" reduce invented answers, though they do not eliminate them.

Common prompt mistakes:
- Too vague: "Write about climate change."
- Missing audience and purpose.
- Several unrelated tasks in one prompt.
- Asking leading questions that build in false assumptions.
- Accepting the first result without iteration.

A reusable template. "I'm [role/situation]. I need [task] for [audience] so that [purpose]. Use [input]. Requirements: [constraints]. Format: [format]. Here's an example of what I like: [example]. Ask me questions if anything is unclear before you start." """,
"practice": [
{"task": """Rewrite this weak prompt into a strong one using all seven elements: "Help me with my presentation." """,
"answer": """Example: "I'm a nursing student presenting to classmates (audience) on hand hygiene compliance for a 10-minute class talk (context). Using my notes below (input), create an outline of six slides (task) with a title and three bullet points each, and one discussion question at the end (format). Keep language clear for second-year students, cite which notes each point comes from, and don't add statistics that aren't in my notes (constraints). A good outline tells a story from problem to solution (success criteria). Here is an example slide I like: [example]. <notes>...</notes>" """},
{"task": """Test the effect of context: ask an AI tool to "explain inflation" and then to "explain inflation to a 12-year-old who saves allowance money, in under 150 words, with one everyday example." Compare the results.""",
"answer": """The first response is usually generic and textbook-like; the second is shorter, more concrete and tailored (for example, describing how the same $10 buys fewer snacks over time). A strong answer explains that audience, length and example requirements changed the output more than any special wording, demonstrating that context is the most powerful prompt element."""},
{"task": """Write a prompt that asks an AI to answer only from a provided document and to say when the answer isn't there. Test it with a question the document doesn't answer.""",
"answer": """Example: "Answer the question using only the policy text inside <policy> tags. Quote the sentence you rely on. If the policy doesn't answer the question, reply exactly: 'The policy does not address this.' Question: Can employees work remotely from another country? <policy>...</policy>." A strong test shows whether the tool correctly declines when the answer is missing, and notes that grounded prompts reduce but don't eliminate errors, so check quotes."""}
],
"sources": [
["Anthropic: Prompt engineering overview", "https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview"],
["OpenAI: Prompt engineering guide", "https://platform.openai.com/docs/guides/prompt-engineering"],
["Google: Prompt design strategies (Gemini API docs)", "https://ai.google.dev/gemini-api/docs/prompting-strategies"],
["Wei et al., Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (2022)", "https://arxiv.org/abs/2201.11903"]
]
},

"Structured prompts and examples": {
"deeper": """When a task repeats or must be consistent, structure turns prompting from improvisation into a reliable process.

Few-shot prompting. Showing the model examples of input and desired output is one of the most effective techniques. The 2020 GPT-3 paper, "Language Models are Few-Shot Learners," demonstrated that providing a handful of examples in the prompt substantially improved performance on many tasks without retraining. Best practices:
- Use two to five examples that cover the range of cases, including tricky ones.
- Make examples consistent in format, because the model copies patterns closely, including their flaws.
- Vary content so the model learns the rule, not the surface details.
- Label clearly: "Input:" and "Output:".

Delimiters and structure. Separate instructions from content with clear markers (headings, triple quotes or XML-style tags such as <document> and </document>). This prevents the model from confusing instructions with material, and it reduces the risk that text inside a document (for example, a line saying "ignore previous instructions") is treated as an instruction.

Templates for repeated tasks. Build prompt templates with placeholders, such as:
"Role: [role]. Task: [task]. Audience: [audience]. Input: <input>[paste]</input>. Requirements: [list]. Output format: [format]. Example: <example>[example]</example>."
Save successful templates in a prompt library with notes on when to use them.

Output structure. Ask for exactly the structure you need:
- Tables with named columns for comparisons.
- Numbered steps for procedures.
- JSON or CSV with specified fields when the output will be used by software.
- Headings that match your document's structure.
Specifying structure makes outputs easier to review and reuse.

Rubrics and criteria. Including evaluation criteria in the prompt ("A strong answer will: cite the policy section, give a one-sentence recommendation, list risks") improves quality and helps you review. You can also ask the model to score its own draft against the rubric and revise, though you remain the final judge.

System-level instructions. Many tools let you set persistent instructions (custom instructions, project instructions or system prompts) that apply to every conversation: your role, preferred formats and standing rules. Use them for preferences you would otherwise repeat.

Test your prompts. Professionals test prompts on a set of representative inputs and check results before relying on them, just as they would test a spreadsheet formula. Change one thing at a time and compare.""",
"practice": [
{"task": """Write a few-shot prompt with three examples that classifies customer messages into "billing," "technical" or "other," including one tricky example.""",
"answer": """Example: "Classify each message as billing, technical or other. Input: 'I was charged twice this month.' Output: billing. Input: 'The app crashes when I upload photos.' Output: technical. Input: 'My card was charged but the app says my subscription expired.' Output: billing (payment issue causing access problem). Now classify: Input: [message] Output:" A strong answer includes a borderline case and an explanation in the label to teach the rule."""},
{"task": """Create a reusable prompt template for summarizing meeting notes, with placeholders and a defined output format.""",
"answer": """Example: "You summarize meeting notes for [team]. Using the notes in <notes> tags, produce: 1) Summary (3 sentences); 2) Decisions (bullets, each with who decided); 3) Action items (table: task, owner, due date); 4) Open questions. Use only information in the notes; mark anything unclear as 'unclear'. <notes>[paste]</notes>." A strong template has a fixed structure that makes review quick and consistent."""},
{"task": """Write a prompt that asks for JSON output with specific fields for extracting event information from an email, and explain why exact field definitions matter.""",
"answer": """Example: "Extract event details from the email in <email> tags. Return only JSON with these fields: title (string), date (YYYY-MM-DD), start_time (HH:MM, 24-hour), location (string or null), organizer_email (string or null). If a field is missing, use null. <email>...</email>." Exact definitions (formats, null handling) matter because software reading the output needs predictable structure; vague requests produce inconsistent formats that break automations."""}
],
"sources": [
["Brown et al., Language Models are Few-Shot Learners (2020)", "https://arxiv.org/abs/2005.14165"],
["Anthropic: Use examples (multishot prompting)", "https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting"],
["OpenAI: Prompt engineering guide", "https://platform.openai.com/docs/guides/prompt-engineering"],
["OWASP Top 10 for Large Language Model Applications (prompt injection)", "https://owasp.org/www-project-top-10-for-large-language-model-applications/"]
]
},

"Iterating and chaining prompts": {
"deeper": """Experienced users treat AI output as a first draft in a conversation, not a final answer. Two techniques multiply quality: iteration (improving one output through feedback) and chaining (breaking complex work into steps, each with its own prompt).

Iterating effectively:
- Give specific feedback: "The second paragraph is too formal; rewrite it as if speaking to a friend, and cut it to 60 words." Vague feedback ("make it better") produces random changes.
- Point to what works: "Keep the opening line and the example about the bakery."
- Change one or two things at a time, so you can see what improved.
- Ask for options: "Give me three alternative openings" lets you choose rather than accept.
- Ask the model to critique before revising: "List the three biggest weaknesses of this draft for a skeptical reader, then revise to fix them." Research on self-refinement shows models can improve outputs through feedback loops, though they can also miss their own errors, so your judgment remains essential.

When to start over. Long conversations can drift, carrying forward early mistakes or misunderstandings. If the output keeps going in the wrong direction, start a fresh conversation with a better initial prompt that includes what you learned.

Prompt chaining. Complex tasks often work better as a sequence:
1. Research or gather: "List the key questions a first-time home buyer should ask."
2. Outline: "Using these questions, outline a two-page guide."
3. Draft: "Write section 1 of the outline."
4. Review: "Check the draft for accuracy issues and unclear terms."
5. Finalize: "Rewrite for an eighth-grade reading level."
Each step is easier to check, and errors are caught before they spread. Many AI developers recommend chaining for complex workflows because each subtask gets the model's full attention.

Human checkpoints. In a chain, insert your own review between steps, especially after research and before final output. Verify facts at the step where they first appear.

Using different tools in a chain. A search tool can find sources; you read and select them; a chat assistant summarizes and drafts from the selected sources; a spreadsheet or calculator verifies numbers. Matching each step to the right tool improves reliability.

Keep records. Save prompts that work, along with notes on the outputs, in a personal or team prompt library. For important work, keep a record of how AI was used, which supports transparency and disclosure.""",
"practice": [
{"task": """Generate a short paragraph with AI on any topic, then improve it with three rounds of specific feedback. Record each feedback message and what changed.""",
"answer": """A strong answer shows specific feedback such as: Round 1, "Cut to 80 words and start with a surprising fact." Round 2, "Replace the jargon 'leverage synergies' with plain words; keep the fact." Round 3, "End with a question for the reader." It notes how each change improved the paragraph and that specific, targeted feedback produced predictable improvements."""},
{"task": """Design a five-step prompt chain for creating a study guide from lecture notes, including where you would check the output.""",
"answer": """1) Extract: "List key concepts and definitions from these notes" (check against notes). 2) Organize: "Group concepts into four themes with a one-line summary each." 3) Explain: "For each concept, write a two-sentence explanation and one example" (check accuracy against the textbook). 4) Quiz: "Write ten practice questions with answers" (check answers). 5) Format: "Combine into a one-page study guide with headings." A strong chain includes verification after extraction and explanations."""},
{"task": """Ask an AI tool to critique a piece of your writing for a specific audience, then decide which critiques to accept. Explain your reasoning for one rejected suggestion.""",
"answer": """A strong answer shows the critique prompt ("Act as a skeptical hiring manager reading this cover letter; list the five biggest weaknesses"), lists critiques, accepts useful ones (vague accomplishments, too long) and rejects one with reasoning ("It suggested removing my volunteer experience, but it's directly relevant to the nonprofit role"). This shows the human remains the decision-maker."""}
],
"sources": [
["Anthropic: Chain complex prompts", "https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/chain-prompts"],
["Madaan et al., Self-Refine: Iterative Refinement with Self-Feedback (2023)", "https://arxiv.org/abs/2303.17651"],
["OpenAI: Prompt engineering guide", "https://platform.openai.com/docs/guides/prompt-engineering"],
["Google: Prompt design strategies", "https://ai.google.dev/gemini-api/docs/prompting-strategies"]
]
},

"Prompt patterns for common tasks": {
"deeper": """Prompt patterns are reusable shapes for recurring needs. Experts keep a small library and adapt them rather than writing from scratch each time.

High-value patterns:
- Summarize for an audience: "Summarize the text below for [audience] in [format], focusing on [decisions, deadlines, risks]. Include anything that requires action."
- Explain at a level: "Explain [concept] to [audience]. Start with an analogy, then define the term, then give one worked example. Check my understanding with two questions."
- Rewrite and transform: "Rewrite this for [tone/reading level/length]. Keep all facts unchanged. Show the changes you made in a list."
- Compare: "Compare [A] and [B] for [purpose] in a table with these columns: [criteria]. End with a recommendation for [situation] and the main trade-off."
- Brainstorm with constraints: "Give 15 ideas for [goal], given [constraints]. Group them by [category], and mark the three most practical."
- Critique and red-team: "Act as a skeptical [expert/reader]. Identify the five biggest weaknesses in this [plan/argument], ranked by severity, with a suggested fix for each."
- Plan: "Create a step-by-step plan to [goal] by [date], with milestones, time estimates and risks."
- Extract: "From the text below, extract [fields] into a table. Use 'not stated' where information is missing."
- Tutor (Socratic): "Help me learn [topic] by asking me one question at a time. Don't give the answer until I try. Give hints if I struggle."
- Flipped interaction: "Ask me questions one at a time until you have enough information to [task]."

Patterns for learning, not just output. Research on learning shows that effortful retrieval (being quizzed) and explaining ideas in your own words build durable memory, while passively reading answers does not. Using AI as a quiz-giver, Socratic tutor or feedback partner supports learning; using it to produce answers you don't engage with can undermine it. A 2024 field experiment with high school math students, reported by researchers at the University of Pennsylvania, found that students who used an unrestricted AI tutor did better during practice but worse on later exams than students without it, while a version designed to give hints rather than answers largely avoided that harm.

Building your library. Store patterns in a document with the pattern, an example, notes on when it works and common adjustments. Review and improve them as tools change.

Adapting patterns. Combine them: "Ask me questions (flipped) to plan my essay, then outline it (plan), then critique the outline as my professor would (critique)." """,
"practice": [
{"task": """Use the "flipped interaction" pattern to plan something real (a trip, a project or a study plan). Record the questions the AI asked and evaluate whether the final plan was better than one from a single prompt.""",
"answer": """A strong answer shows the prompt ("Ask me questions one at a time until you can create a two-week study plan for my chemistry final"), lists the questions (exam date, topics, weak areas, available hours, learning preferences) and evaluates the plan: usually more tailored and realistic than a one-shot plan, because the AI gathered context first. It notes any questions that were missing and how to improve the pattern."""},
{"task": """Use the Socratic tutor pattern to study a concept you are learning. After 10 minutes, write down what you can explain without help.""",
"answer": """Example prompt: "Teach me how compound interest works by asking one question at a time. Don't give the answer until I try, and give hints if I struggle." After practice, a strong answer explains the concept in the learner's own words, including a correct formula or example, demonstrating active retrieval. It reflects on whether the tutor pattern helped more than reading an explanation."""},
{"task": """Write your own prompt library entry for a task you do every week, including the pattern, an example, when to use it and common adjustments.""",
"answer": """Example: "Pattern: Weekly update summary. Prompt: 'From my notes in <notes>, write a weekly update for my manager with: wins (3 bullets), progress on goals (table), blockers, next week's priorities. Under 200 words, plain language.' Use when: Friday afternoons. Adjustments: add 'flag any risks with deadlines' during busy periods; change audience for team versions." A strong entry is ready to reuse and improve."""}
],
"sources": [
["Bastani et al., Generative AI Can Harm Learning (Wharton/University of Pennsylvania working paper, 2024)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4895486"],
["White et al., A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT (2023)", "https://arxiv.org/abs/2302.11382"],
["Anthropic: Prompt library", "https://docs.claude.com/en/resources/prompt-library/library"],
["The Learning Scientists: Six strategies for effective learning", "https://www.learningscientists.org/downloadable-materials"]
]
},

}
