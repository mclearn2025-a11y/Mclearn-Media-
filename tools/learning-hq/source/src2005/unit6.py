UNIT = {
"title": "Automation and workflows",
"summary": "Finding tasks to automate, no-code automation tools, building AI-assisted workflows, and sustainable digital habits.",
"lessons": [
{
"title": "Finding tasks to automate",
"objective": "Identify repetitive tasks and decide whether to automate, simplify or eliminate them.",
"content": """Automation means using technology to perform tasks with little human effort. Before automating, make sure the task is worth doing at all.

The order of improvement:
1. Eliminate: Does this task need to happen? Many reports, meetings and steps exist only from habit.
2. Simplify: Can it be done with fewer steps or clearer standards?
3. Automate: Can a tool do it reliably?
4. Delegate: Should someone else do it?
Automating a bad process just makes bad results faster.

Good candidates for automation:
- Repetitive: done daily or weekly in the same way.
- Rule-based: clear if-then steps.
- Time-consuming relative to their value.
- Error-prone when done manually, such as copying data between systems.
Examples: sending reminder emails, saving attachments to folders, copying form responses into a spreadsheet, creating calendar events from bookings, posting scheduled social updates, generating standard reports.

Poor candidates:
- Tasks needing judgment, empathy or relationships.
- Rare or constantly changing tasks.
- High-risk tasks where errors would be costly without review.

Time audit. Track your tasks for a week, noting how long each takes and how often. Multiply time by frequency to find the biggest opportunities. A five-minute task done 20 times a week is over an hour and a half.

Calculating value. Compare the time to set up and maintain automation with time saved. The classic rule: if setting it up takes 2 hours and saves 15 minutes a week, it pays back in 8 weeks.

Built-in automation. Before adding new tools, check features you already have:
- Email filters, templates and scheduled send.
- Calendar booking pages and recurring events.
- Spreadsheet formulas, data validation and macros.
- Phone shortcuts and routines.
- Form tools that send confirmations automatically.
- Text expanders that turn short codes into full phrases.

Document processes first. Writing a task's steps as a checklist makes it easier to simplify, automate or hand off.""",
"example": """A freelance photographer does a time audit and finds she spends three hours a week sending booking confirmations, reminders and invoices by hand.

She eliminates a redundant confirmation step, uses her calendar's booking page to send automatic confirmations and reminders, and sets up invoice templates. She saves about two and a half hours a week.""",
"terms": [
{"t": "Automation", "d": "Using technology to perform tasks with minimal human effort."},
{"t": "Time audit", "d": "Tracking how time is spent to find improvement opportunities."},
{"t": "Payback period", "d": "How long it takes for time saved to exceed the time invested in setup."}
],
"apply": "Do a one-week time audit. List your five most repetitive tasks, apply eliminate, simplify, automate or delegate to each and calculate the payback period for automating the top one.",
"quiz": [
{"q": "Before automating a task, you should first ask", "choices": ["Which app is newest", "Whether the task needs to exist at all", "How to make it longer", "Who to blame"], "answer": 1, "explanation": "Eliminate unnecessary work first."},
{"q": "Which task is the best candidate for automation?", "choices": ["Comforting an upset client", "Copying form responses into a spreadsheet every day", "Deciding company strategy", "A one-time event plan"], "answer": 1, "explanation": "It's repetitive and rule-based."},
{"q": "Setup takes 3 hours and saves 30 minutes a week. Payback period?", "choices": ["3 weeks", "6 weeks", "10 weeks", "30 weeks"], "answer": 1, "explanation": "180 ÷ 30 = 6 weeks."}
]
},
{
"title": "No-code automation tools",
"objective": "Build simple automations using triggers, actions and conditions without writing code.",
"content": """No-code automation tools connect apps so that an event in one triggers actions in others. They let non-programmers build workflows.

Core concepts:
- Trigger: the event that starts the automation, such as a new form response, a new email with an attachment, a calendar event or a scheduled time.
- Action: what happens next, such as add a spreadsheet row, send an email, create a task or post a message.
- Conditions or filters: rules that decide whether to continue, such as only if the order total is over $100.
- Data mapping: passing information from the trigger into the action, such as putting the form's name field into the email greeting.
- Multi-step workflows: chains of several actions and branches.

Types of tools:
- Built-in automations inside apps you use: email rules, spreadsheet scripts, form notifications, project board automations.
- Integration platforms that connect many apps; many have free tiers with limits on tasks or steps.
- Phone automation: shortcuts and routines on mobile devices.
- Spreadsheet scripting for more advanced users.
Choose the simplest tool that does the job and check pricing limits before relying on a workflow.

Building an automation:
1. Write the workflow in plain language: When someone submits the volunteer form, add them to the volunteer sheet, send a welcome email and notify the coordinator.
2. Identify trigger, actions, conditions and data fields.
3. Build it in the tool, connecting accounts with the least access needed.
4. Test with sample data, including edge cases like missing fields.
5. Turn it on and monitor it for the first weeks.
6. Document what it does and who owns it.

Reliability and safety:
- Automations can fail silently when apps change; set up error notifications and check periodically.
- Avoid loops, where an automation triggers itself repeatedly.
- Be careful with automations that send messages or delete data; add review steps where errors are costly.
- Review connected accounts' permissions and remove unused connections.
- Follow privacy rules for any personal data moving between apps.""",
"example": """A community garden uses a free form for plot applications. The coordinator builds an automation: when a form is submitted, add a row to the waiting list spreadsheet, send the applicant a confirmation email with their position, and post a message in the organizers' chat.

A filter sends applications marked accessibility needs to a separate priority list. Testing with three fake applications catches a typo in the email template.""",
"terms": [
{"t": "Trigger", "d": "The event that starts an automation."},
{"t": "Action", "d": "A task an automation performs after a trigger."},
{"t": "Data mapping", "d": "Passing specific fields from one app to another in an automation."}
],
"apply": "Write one workflow in plain language with its trigger, actions, conditions and data fields. Build it with a built-in feature or a free tool, test it with three sample inputs including one edge case and document it.",
"quiz": [
{"q": "In an automation, a new form submission that starts the workflow is the", "choices": ["Action", "Trigger", "Filter", "Loop"], "answer": 1, "explanation": "Triggers start workflows."},
{"q": "Testing an automation with edge cases helps", "choices": ["Make it slower", "Catch failures with unusual or missing data", "Avoid documentation", "Increase costs"], "answer": 1, "explanation": "Edge cases reveal weaknesses."},
{"q": "An automation that triggers itself repeatedly is called a", "choices": ["Loop", "Filter", "Template", "Backup"], "answer": 0, "explanation": "Loops can run out of control."}
]
},
{
"title": "Building AI-assisted workflows",
"objective": "Design repeatable workflows that combine AI, templates and human review.",
"content": """The biggest gains come not from one-off AI chats but from repeatable workflows where AI handles predictable parts and people handle judgment.

Design a workflow:
1. Choose a recurring task: weekly reports, meeting notes, customer replies, lesson plans, social posts, study guides.
2. Map the steps: inputs, processing, outputs, reviewers.
3. Identify which steps AI can help with: summarizing, drafting, classifying, extracting information, formatting.
4. Create reusable prompts or templates for those steps.
5. Add human checkpoints for accuracy, tone and decisions.
6. Store outputs in an organized place.
7. Measure time saved and quality.

Examples:
- Meeting workflow: record with consent, transcribe, AI drafts summary and action items, the meeting owner reviews and corrects, then sends to attendees and adds tasks to the project board.
- Customer support: AI suggests replies based on approved help articles; staff review and personalize before sending; complex or sensitive issues go to a person directly.
- Study workflow: after each class, paste notes, AI creates flashcards and practice questions, you verify against the textbook and practice with spaced review.
- Content workflow: brainstorm topics, outline, draft, human edit and fact-check, AI suggests headlines and social versions, human approves.

Custom instructions and assistants. Many tools let you save custom instructions, such as your role, preferred style and standard formats, or create specialized assistants for recurring tasks. Keep sensitive data out unless the tool is approved for it.

AI agents. Some tools can take actions, such as browsing, filling forms, sending emails or editing files, on your behalf. They can save time but raise risks: mistakes, prompt injection and actions you didn't intend. Start with read-only or draft-only permissions, require confirmation before sending or purchasing, and monitor closely.

Quality control. Create a checklist for reviewing AI outputs in each workflow: accuracy, completeness, tone, privacy and policy compliance.

Iterate. Review the workflow monthly: what's working, what still takes too long, what errors appeared? Improve prompts and steps over time.""",
"example": """A teacher spends four hours each week creating differentiated reading questions. She builds a workflow: paste the reading passage, use a saved prompt to generate questions at three levels with an answer key, review and edit for accuracy and fit, then save to her class folder.

Her prep time drops to about 90 minutes, and she spends the saved time giving students feedback.""",
"terms": [
{"t": "Workflow", "d": "A repeatable sequence of steps to complete a task."},
{"t": "Human checkpoint", "d": "A step where a person reviews and approves work before it continues."},
{"t": "AI agent", "d": "An AI system that can take actions such as browsing, editing or sending on a user's behalf."}
],
"apply": "Design an AI-assisted workflow for one recurring task with mapped steps, saved prompts, human checkpoints and a quality checklist. Run it twice and measure time saved.",
"quiz": [
{"q": "In an AI-assisted workflow, human checkpoints mainly ensure", "choices": ["Slower work", "Accuracy, tone and good decisions", "More AI use", "Fewer steps always"], "answer": 1, "explanation": "People verify and decide."},
{"q": "When first using an AI agent that can send emails, a safe practice is to", "choices": ["Give full access immediately", "Require confirmation before it sends anything", "Let it run unmonitored", "Share your password"], "answer": 1, "explanation": "Start with limited permissions."},
{"q": "Which task is best handled by AI in a support workflow?", "choices": ["Handling a sensitive complaint alone", "Drafting replies from approved help articles for staff review", "Deciding refunds without review", "Firing staff"], "answer": 1, "explanation": "AI drafts; people review."}
]
},
{
"title": "Sustainable digital habits and your AI plan",
"objective": "Build healthy digital habits and a personal plan for continuing to learn and use AI.",
"content": """Productivity tools should give you more time and focus, not less. Sustainable habits protect your attention, health and growth.

Managing attention:
- Turn off nonessential notifications; batch checking of messages.
- Use focus modes and do-not-disturb schedules.
- Keep your phone out of reach during deep work.
- Close unused tabs and apps.
- Single-task on important work; frequent switching costs time and accuracy.

Digital wellbeing:
- Set boundaries between work and personal time, such as no work email after a certain hour.
- Take regular breaks; follow the 20-20-20 rule for eye strain: every 20 minutes, look at something 20 feet away for 20 seconds.
- Set up an ergonomic workspace: screen at eye level, supported posture, good lighting.
- Notice how apps make you feel and adjust use.
- Prioritize sleep, movement and offline relationships.

Keeping your skills current. AI changes quickly. Continue learning by:
- Following reputable sources: official guidance from organizations such as NIST, CISA and the FTC, and trustworthy news and educators.
- Trying new features on low-stakes tasks first.
- Sharing tips and workflows with classmates or colleagues.
- Reflecting on what saves time and what creates more work.

Thinking about careers. AI is changing many jobs by automating some tasks and creating new ones. Skills that grow in value include critical thinking, communication, creativity, collaboration, domain expertise, ethics and the ability to use AI effectively and responsibly. Combine AI skills with expertise in a field you care about.

Your personal AI and productivity plan should include:
- Your goals: what you want to achieve in work, school or personal projects.
- Your core system: task manager, calendar, file structure and backup.
- Your approved AI tools and what you'll use each for.
- Your prompt library and templates.
- Your verification and privacy rules.
- Two or three automations or workflows.
- Digital wellbeing boundaries.
- A learning plan with a monthly review.

Capstone. Bring together everything in this course into a documented personal system and demonstrate one complete AI-assisted workflow with measured results.""",
"example": """A community college student builds her plan: one task app, color-coded calendar, cloud folders with backups, a prompt library for studying and writing feedback, a verification checklist, an automation that saves class announcements to her notes and no-phone study blocks.

After a semester, she reports more free time, better grades and less stress, and updates the plan each month.""",
"terms": [
{"t": "Digital wellbeing", "d": "Using technology in ways that support health, focus and balance."},
{"t": "Context switching", "d": "Shifting attention between tasks, which costs time and focus."},
{"t": "20-20-20 rule", "d": "Every 20 minutes, look 20 feet away for 20 seconds to reduce eye strain."}
],
"apply": "Capstone: write your personal AI and productivity plan with all eight parts. Run one complete AI-assisted workflow from start to finish, measure time saved and quality, and schedule a monthly review.",
"quiz": [
{"q": "Frequent switching between tasks usually", "choices": ["Saves time", "Costs time and accuracy", "Has no effect", "Improves sleep"], "answer": 1, "explanation": "Context switching has costs."},
{"q": "The 20-20-20 rule helps reduce", "choices": ["Email volume", "Eye strain", "Data use", "Bias"], "answer": 1, "explanation": "It gives eyes regular breaks."},
{"q": "Skills that grow in value alongside AI include", "choices": ["Ignoring technology", "Critical thinking, communication and responsible AI use", "Memorizing app menus only", "Avoiding collaboration"], "answer": 1, "explanation": "Human skills plus AI skills are powerful."}
]
}
]
}
