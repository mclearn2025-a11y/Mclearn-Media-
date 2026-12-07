UNIT = {
"title": "Responsible AI",
"summary": "Accuracy and accountability, privacy and security, bias and fairness, and integrity, disclosure and policy.",
"lessons": [
{
"title": "Accuracy and accountability",
"objective": "Apply a verification routine to AI outputs and take responsibility for how you use them.",
"content": """Responsible AI use starts with a simple principle: you are responsible for what you do with AI output.

Why AI makes mistakes:
- It generates plausible text rather than looking up guaranteed facts.
- Training data may be outdated, incomplete or wrong.
- It may misunderstand ambiguous prompts.
- It may follow patterns that don't fit your situation.
- Tools connected to search can still misread sources.

A verification routine:
1. Identify claims that matter: facts, numbers, names, dates, quotes, citations, instructions and recommendations.
2. Check them against reliable sources, especially for anything you will publish, submit, decide or act on.
3. Test instructions safely, such as code in a test environment or a formula on a sample.
4. Ask the AI for its uncertainties: What parts of this answer are you least sure about?
5. Get expert review for high-stakes topics: health, law, finance, safety and engineering.

Level of checking should match the stakes. A brainstorm of party themes needs little checking; a medication dose, legal deadline or financial decision needs authoritative confirmation from a professional or official source.

Automation bias is the tendency to trust automated systems too much, even when they are wrong. Counter it by staying skeptical, especially when output confirms what you hoped.

Accountability at work. Many organizations require that a human reviews AI-generated content before use, that AI decisions affecting people, such as hiring, lending or discipline, are explainable and fair, and that errors are reported and corrected. Frameworks such as the NIST AI Risk Management Framework guide organizations in managing AI risks: govern, map, measure and manage.

Correcting mistakes. If you shared AI-generated content that was wrong, correct it promptly and transparently, and adjust your process.

Over-reliance. Using AI for every thought can weaken your own skills. Keep practicing core skills: writing, calculating, reasoning and researching.""",
"example": """A small business owner asks AI for help with a sales tax question. The answer sounds confident but cites an outdated rule.

Because tax is high stakes, she checks her state revenue department's website, finds the current rule and confirms with her accountant. She adds this to her personal rule: AI for drafts and ideas, official sources for rules.""",
"terms": [
{"t": "Automation bias", "d": "The tendency to over-trust automated systems even when they err."},
{"t": "Verification routine", "d": "A consistent process for checking AI outputs before using them."},
{"t": "NIST AI RMF", "d": "A U.S. framework to help organizations manage AI risks: govern, map, measure, manage."}
],
"apply": "Write your personal AI verification routine with three levels of checking matched to low, medium and high stakes. Apply it to three recent AI outputs you used.",
"quiz": [
{"q": "Automation bias is", "choices": ["Bias in training data", "Over-trusting automated systems", "A type of prompt", "A security feature"], "answer": 1, "explanation": "People tend to trust machines too much."},
{"q": "AI advice about a medication dose should be", "choices": ["Followed directly", "Confirmed with a pharmacist, doctor or official source", "Ignored entirely", "Shared online"], "answer": 1, "explanation": "High-stakes health questions need experts."},
{"q": "How much should you verify AI output?", "choices": ["Never", "In proportion to the stakes", "Only on weekends", "Only when it looks wrong"], "answer": 1, "explanation": "Higher stakes need more checking."}
]
},
{
"title": "Privacy and security with AI",
"objective": "Protect personal and confidential information when using AI tools.",
"content": """AI tools often process what you type or upload on remote servers. Depending on the service and settings, inputs may be stored, reviewed by people for safety or quality, or used to improve models.

What not to share with unapproved AI tools:
- Personal identifiers: Social Security numbers, passport numbers, account numbers, passwords and security codes.
- Health information, especially about others.
- Student records and grades, which may be protected by laws such as FERPA in the U.S.
- Customer, client or employee data.
- Confidential business information: trade secrets, unreleased financials, contracts and code that isn't public.
- Private information about other people without their permission.

Protect yourself:
- Read the privacy policy and data settings: is chat history saved? Can you opt out of training? How long is data kept?
- Use approved enterprise or education versions at work and school, which often have stronger data protections.
- Anonymize: replace names and details with placeholders, such as Client A, before pasting.
- Share only the minimum needed.
- Delete chats with sensitive information when possible.
- Be careful with browser extensions and apps that request broad access to your email, documents or screen.

Security risks:
- Phishing and scams: AI makes scam messages more convincing and enables voice-cloning scams that impersonate family members or executives. Verify unusual requests for money or information through a separate trusted channel, such as calling a known number.
- Prompt injection: hidden instructions in web pages, documents or emails can try to manipulate AI tools that read them, such as an AI assistant summarizing your email. Be cautious about giving AI tools permission to take actions like sending messages or making purchases.
- Fake AI apps and sites that steal credentials or install malware: download tools only from official sources.

Privacy rights. Some states and countries give you rights to access, correct or delete personal data held by companies. Check providers' policies for how to make requests.""",
"example": """An HR assistant wants AI help writing performance review summaries. Rather than pasting employee names and details into a free public tool, she uses her company's approved AI system, replaces names with Employee 1 and 2, and removes salary information.

She checks the tool's settings to confirm conversations are not used for training.""",
"terms": [
{"t": "Anonymization", "d": "Removing or replacing identifying details in data."},
{"t": "Prompt injection", "d": "Hidden instructions in content that try to manipulate an AI system."},
{"t": "FERPA", "d": "A U.S. law protecting the privacy of student education records."}
],
"apply": "Review the privacy settings of one AI tool you use and adjust them. Write a personal rule list for what you will never share, and practice anonymizing a real document before using AI with it.",
"quiz": [
{"q": "Before pasting a client document into an AI tool, you should", "choices": ["Paste it as is", "Use an approved tool and remove or replace identifying details", "Post it publicly", "Email it to everyone"], "answer": 1, "explanation": "Protect client confidentiality."},
{"q": "A phone call from a familiar voice urgently asking for money could be", "choices": ["Always genuine", "A voice-cloning scam; verify through a known number", "A system update", "A prompt"], "answer": 1, "explanation": "Verify unusual requests separately."},
{"q": "Prompt injection is", "choices": ["Typing prompts quickly", "Hidden instructions in content that try to manipulate AI tools", "A medical procedure", "A spreadsheet function"], "answer": 1, "explanation": "It's an AI-specific security risk."}
]
},
{
"title": "Bias and fairness",
"objective": "Recognize how bias enters AI systems and reduce its effects in your work.",
"content": """AI systems learn from data created by people and societies, which contain historical inequalities and stereotypes. Without care, AI can repeat or amplify them.

How bias enters AI:
- Training data: if data underrepresents some groups or reflects past discrimination, outputs may too. For example, a hiring model trained on past hires may favor the groups that were hired before.
- Labels and design choices: what developers decide to measure and optimize.
- Deployment context: a system tested on one population may perform worse on another, such as facial recognition systems that research found less accurate for some demographic groups.
- User prompts: vague prompts may default to stereotypes, such as images of doctors and nurses that follow gender stereotypes.

Types of harm:
- Allocation harms: unfair distribution of opportunities or resources, such as jobs, loans or housing.
- Representation harms: stereotypes, erasure or demeaning portrayals of groups.
- Quality-of-service harms: tools that work worse for some people, such as speech recognition that struggles with certain accents.

Reducing bias in your use:
- Review outputs critically for stereotypes and missing perspectives.
- Prompt for diversity and inclusion when appropriate: Show a variety of ages, ethnicities and abilities.
- Test tools with varied inputs.
- Don't use general AI tools to make decisions about people, such as hiring, grading, discipline or eligibility, without proper review, policies and legal compliance.
- Include affected people in decisions about adopting AI.

Laws and guidance. Anti-discrimination laws apply to decisions made with AI. U.S. agencies, including the Equal Employment Opportunity Commission and the Federal Trade Commission, have warned that using AI does not excuse discrimination or deceptive practices. Some states and cities regulate AI in hiring, such as requiring bias audits.

Accessibility as fairness. Ensure AI-enabled tools work for people with disabilities, and use AI to increase access, such as captions and plain-language summaries, while checking quality.""",
"example": """A school club uses AI to generate images for a career fair poster about engineers. All the generated engineers are young men.

The students revise the prompt to request engineers of different genders, ages, ethnicities and abilities, and discuss why the first results looked the way they did.""",
"terms": [
{"t": "Algorithmic bias", "d": "Systematic unfairness in AI outputs that disadvantages certain groups."},
{"t": "Allocation harm", "d": "Unfair distribution of opportunities or resources caused by a system."},
{"t": "Bias audit", "d": "An evaluation of whether a system produces unfair outcomes across groups."}
],
"apply": "Test an AI tool with prompts about professions, families or communities and document any stereotypes. Rewrite the prompts to produce fairer results, and write three rules for using AI in decisions about people.",
"quiz": [
{"q": "A hiring tool trained on past hires that favored one group may", "choices": ["Correct the bias automatically", "Repeat that bias", "Become neutral", "Stop working"], "answer": 1, "explanation": "Models learn patterns in their data."},
{"q": "Speech recognition that works worse for certain accents is a", "choices": ["Quality-of-service harm", "Security feature", "Copyright issue", "Prompt pattern"], "answer": 0, "explanation": "Some users get worse service."},
{"q": "Using AI in hiring decisions", "choices": ["Exempts employers from discrimination law", "Remains subject to anti-discrimination laws", "Is always fair", "Needs no review"], "answer": 1, "explanation": "Laws still apply to AI-assisted decisions."}
]
},
{
"title": "Integrity, disclosure and AI policies",
"objective": "Follow academic and workplace AI policies and disclose AI use appropriately.",
"content": """Rules about AI use vary by school, class, employer, profession and publisher. Knowing and following them protects your reputation and others' trust.

Academic integrity. Schools set AI policies that may differ for each course or assignment:
- Some prohibit AI entirely for certain work.
- Some allow specific uses, such as brainstorming or grammar checking, but not drafting.
- Some allow broad use with disclosure.
When unsure, ask your instructor before using AI. Submitting AI-generated work as your own where it isn't permitted is generally treated like plagiarism.

Good academic practice:
- Keep notes or chat logs of how you used AI.
- Disclose use as required, often with a short statement or citation.
- Use AI to learn: explain, quiz and give feedback, rather than produce graded work for you.
- Be aware that AI detectors are unreliable and can falsely flag human writing; keeping drafts and version history helps show your process.

Workplace AI policies often address:
- Approved tools and accounts.
- What data may be entered.
- Required human review.
- Disclosure to clients or customers.
- Ownership of AI-assisted work.
- Use in decisions about people.
If your workplace has no policy, ask your manager, and follow conservative practices with confidential data.

Professional standards. Some professions have specific rules. For example, courts have sanctioned lawyers who filed briefs with AI-invented case citations, and many publishers, journals and contests require disclosure or limit AI-generated content.

Disclosure statements. A clear disclosure explains what AI did: AI was used to brainstorm headings and check grammar; all content was written and verified by the author. Match the detail to the context.

Honesty with audiences. Don't present AI-generated reviews, testimonials, credentials or images of real events as genuine. The FTC has warned that deceptive AI claims and fake reviews violate consumer protection law.

Creating your own policy. Individuals and small teams can write a short AI use policy: approved tools, allowed and prohibited uses, data rules, review requirements and disclosure practices.""",
"example": """A student's syllabus allows AI for brainstorming and feedback but not for drafting. She uses AI to generate essay topic ideas and later asks for feedback on her outline.

She writes the essay herself and includes a disclosure note describing both uses. When her instructor asks about her process, her version history and notes show her work.""",
"terms": [
{"t": "Academic integrity", "d": "Honesty and responsibility in learning and scholarship."},
{"t": "AI use policy", "d": "Rules defining approved tools, allowed uses, data handling and disclosure for AI."},
{"t": "Disclosure statement", "d": "A note explaining how AI was used in a piece of work."}
],
"apply": "Find the AI policy for one class, workplace or publication you're involved in and summarize it. Write a personal or team AI use policy and a sample disclosure statement for a recent project.",
"quiz": [
{"q": "If you're unsure whether AI is allowed on an assignment, you should", "choices": ["Use it secretly", "Ask your instructor first", "Assume it's allowed", "Avoid the assignment"], "answer": 1, "explanation": "Policies vary by course."},
{"q": "AI detectors are", "choices": ["Perfectly accurate", "Unreliable and can falsely flag human writing", "Required by law", "Used only by publishers"], "answer": 1, "explanation": "Keep drafts to show your process."},
{"q": "Lawyers who filed AI-invented case citations", "choices": ["Were praised", "Faced court sanctions", "Were required to by law", "Won every case"], "answer": 1, "explanation": "Courts have sanctioned unverified AI use."}
]
}
]
}
