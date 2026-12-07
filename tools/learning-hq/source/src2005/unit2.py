UNIT = {
"title": "Understanding AI",
"summary": "What AI is, how generative AI and language models work, their strengths and limits, and choosing tools.",
"lessons": [
{
"title": "What AI is and is not",
"objective": "Define artificial intelligence, machine learning and generative AI and give everyday examples.",
"content": """Artificial intelligence (AI) is a broad term for computer systems that perform tasks that normally require human intelligence, such as recognizing images, understanding language, making predictions or generating content.

Key terms:
- Machine learning (ML): systems that learn patterns from data instead of following only hand-written rules. A spam filter learns from millions of labeled emails what spam looks like.
- Deep learning: machine learning using large neural networks with many layers, loosely inspired by the brain. It powers modern speech recognition, image recognition and language tools.
- Generative AI: models that create new content such as text, images, audio, video or code, based on patterns learned from large amounts of training data.
- Large language model (LLM): a generative AI model trained on huge amounts of text to predict and generate language. Chat assistants are built on LLMs.
- Algorithm: a set of steps for solving a problem; AI systems use algorithms, but not all algorithms are AI.

Everyday AI. Many tools you already use rely on AI: navigation apps predicting traffic, streaming recommendations, photo search, voice assistants, autocorrect, fraud detection on credit cards and translation apps.

Narrow versus general AI. Today's AI systems are narrow or task-focused, even when they seem broadly capable. They can be impressively fluent yet lack human understanding, lived experience and reliable judgment. Claims about human-level general intelligence are debated; treat AI as a powerful tool, not a person.

What AI is not:
- It is not always right. AI outputs can be confidently wrong.
- It is not neutral by default. It reflects patterns, including biases, in its training data and design.
- It does not know you or your situation unless you provide context, and it may not have current information.
- It is not responsible for decisions. People remain accountable.

Why AI literacy matters. AI is changing how people learn and work. Understanding how it works, where it fails and how to use it responsibly helps you benefit from it while avoiding mistakes, misinformation and privacy risks.""",
"example": """A student asks a chat assistant for help with a biology concept and gets a clear explanation. She then asks for sources, and two of the citations it gives don't exist.

She learns the key lesson of AI literacy: AI can be very useful for explanation and brainstorming, but facts and sources must be checked.""",
"terms": [
{"t": "Machine learning", "d": "AI that learns patterns from data rather than following only explicit rules."},
{"t": "Generative AI", "d": "AI that creates new content such as text, images or audio."},
{"t": "Large language model", "d": "A generative AI model trained on large amounts of text to understand and produce language."}
],
"apply": "List ten tools or services you use that rely on AI. For each, write what task the AI performs and one way it could make a mistake.",
"quiz": [
{"q": "A spam filter that learns from labeled examples is an example of", "choices": ["Hand-written rules only", "Machine learning", "A spreadsheet", "Cloud storage"], "answer": 1, "explanation": "It learns patterns from data."},
{"q": "Generative AI is best described as AI that", "choices": ["Only sorts data", "Creates new content based on learned patterns", "Always tells the truth", "Replaces the internet"], "answer": 1, "explanation": "It generates text, images, audio and more."},
{"q": "Who is responsible for decisions made with AI help?", "choices": ["The AI", "The people who use and act on it", "No one", "The internet"], "answer": 1, "explanation": "Humans remain accountable."}
]
},
{
"title": "How language models work",
"objective": "Explain in plain terms how large language models generate text and why that matters for users.",
"content": """You don't need to be an engineer to use AI well, but a basic mental model helps you predict when it will succeed or fail.

Training. Large language models learn from enormous collections of text, such as books, websites, code and other sources. During training, the model repeatedly predicts the next piece of text and adjusts billions of internal settings, called parameters, to make better predictions. Through this, it learns grammar, facts, styles and patterns of reasoning, imperfectly.

Tokens. Models process text in chunks called tokens, often whole words or parts of words. Limits on how much text a model can consider at once, its context window, are measured in tokens.

Generating responses. When you send a prompt, the model generates a response one token at a time, each time choosing a likely next token based on your prompt, the conversation so far and its training. Settings such as temperature control randomness: lower is more predictable; higher is more varied.

Fine-tuning and instructions. After initial training, models are further trained to follow instructions, be helpful and avoid harmful outputs, often using human feedback. Developers also give system instructions that shape behavior.

What this means for you:
- Fluent does not mean true. The model produces plausible text; plausibility is not accuracy.
- Hallucinations are confident, false outputs, such as invented facts, quotes or citations. They happen because the model generates what sounds right.
- Knowledge has a cutoff. Models know about the world up to their training date unless connected to search or tools.
- Context matters. The model only knows what's in its training and in your conversation. Clear context improves results.
- Responses vary. The same prompt can give different answers.
- Some tools add retrieval: searching the web or your documents and grounding answers in sources. This reduces, but doesn't eliminate, errors.

Multimodal models can process and generate several types of data, such as text, images and audio, so you can ask questions about a photo or a chart.""",
"example": """A user asks an AI tool for the latest unemployment rate. The model, without web access, gives a number from its training data, out of date by over a year.

When the user enables a search feature, the tool finds the latest official figure and cites the government source, which the user checks directly.""",
"terms": [
{"t": "Token", "d": "A chunk of text, such as a word or part of a word, that a language model processes."},
{"t": "Hallucination", "d": "A confident but false or fabricated AI output."},
{"t": "Context window", "d": "The amount of text a model can consider at one time."}
],
"apply": "Ask an AI tool the same question three times and compare the answers. Then ask it about a recent event and check whether its information is current, noting its knowledge limits.",
"quiz": [
{"q": "Language models generate text by", "choices": ["Looking up a single correct answer in a database", "Predicting likely next tokens based on patterns", "Copying a website exactly", "Reading your mind"], "answer": 1, "explanation": "They predict text token by token."},
{"q": "A hallucination is", "choices": ["An image filter", "A confident but false AI output", "A type of prompt", "A slow response"], "answer": 1, "explanation": "Models can invent plausible-sounding falsehoods."},
{"q": "A model's knowledge cutoff means", "choices": ["It knows everything current", "It may lack information after its training date", "It can't answer questions", "It forgets your prompt"], "answer": 1, "explanation": "Training data ends at a point in time."}
]
},
{
"title": "Strengths and limitations of AI tools",
"objective": "Match tasks to AI strengths and recognize tasks where AI is risky or unhelpful.",
"content": """AI tools are excellent at some tasks and poor at others. Knowing the difference saves time and prevents errors.

AI is often strong at:
- Drafting and rewriting: emails, outlines, summaries, simpler versions of complex text.
- Brainstorming: generating many ideas, angles, names or questions quickly.
- Explaining concepts at different levels, with examples and analogies.
- Summarizing long text you provide.
- Translating and adjusting tone.
- Structuring information: tables, checklists, study guides.
- Coding help: explaining code, drafting simple scripts, finding bugs.
- Practice: quizzing you, role-playing interviews or conversations.

AI is weaker or risky at:
- Facts, statistics, citations and recent events without verified sources.
- Precise math and counting, unless it uses a calculator or code tool, which some do.
- Specialized advice where errors cause harm: medical, legal, financial and safety decisions need qualified professionals.
- Knowing your private context unless you provide it, which raises privacy questions.
- Judgment about values, ethics and people.
- Original insight from real experience: AI can remix but has no lived experience.
- Consistency over very long tasks without guidance.

The human-in-the-loop principle. Keep a person responsible for reviewing, editing and approving AI output, especially for anything shared, published, graded or acted on.

Decide when to use AI. Ask:
1. Is this a task AI does well?
2. What happens if the output is wrong, and can I check it?
3. Am I sharing information I shouldn't?
4. Am I allowed to use AI for this, under school or workplace rules?
5. Will using AI undermine learning I need to do myself?

Learning with AI. AI can be a patient tutor, but if it does your thinking for you, you don't learn. Use it to explain, quiz and give feedback, not to skip practice.""",
"example": """A manager uses AI to draft a job posting, turning her bullet notes into a clear description in minutes. She then edits it for accuracy and her company's voice.

For salary ranges and legal requirements in the posting, she checks her HR department and state law rather than trusting the AI's suggestions.""",
"terms": [
{"t": "Human in the loop", "d": "Keeping a person responsible for reviewing and approving AI outputs."},
{"t": "High-stakes task", "d": "A task where an error could cause serious harm, such as medical or legal decisions."},
{"t": "Augmentation", "d": "Using AI to support and extend human work rather than replace judgment."}
],
"apply": "List ten tasks from your work or studies. Mark each as a good AI fit, a use-with-caution fit or not appropriate, and explain why using the five questions from this lesson.",
"quiz": [
{"q": "Which task is a strong fit for AI?", "choices": ["Deciding a medical treatment alone", "Brainstorming 20 possible titles for a presentation", "Making a final legal decision", "Signing contracts"], "answer": 1, "explanation": "Brainstorming plays to AI strengths."},
{"q": "AI statistics and citations should be", "choices": ["Trusted automatically", "Checked against reliable sources", "Ignored", "Copied as is"], "answer": 1, "explanation": "Models can fabricate facts."},
{"q": "Using AI to do all your homework mainly risks", "choices": ["Faster learning", "Skipping the learning you need", "Better grades always", "Nothing"], "answer": 1, "explanation": "Practice builds skill."}
]
},
{
"title": "Types of AI tools and choosing them",
"objective": "Compare categories of AI tools and choose ones that fit your needs, budget and privacy requirements.",
"content": """AI is built into many products, from standalone assistants to features inside apps you already use.

Categories of AI tools:
- Chat assistants: general-purpose conversational tools for writing, explaining, brainstorming and analysis.
- AI search and research tools: answer questions with links to sources.
- Writing and editing assistants: built into word processors, email and grammar tools.
- Meeting and note tools: transcription, summaries and action items, with consent from participants.
- Image generators and editors: create or modify images from text descriptions.
- Audio tools: transcription, text-to-speech, voice cleanup and music generation.
- Video tools: editing, captions, generation and translation.
- Coding assistants: help write and explain code.
- Data and spreadsheet tools: analyze data, create formulas and charts.
- Automation tools: connect apps and run AI steps in workflows.
- Accessibility tools: captions, image descriptions, reading support and voice control.

Choosing a tool. Consider:
- Task fit: does it do what you need well? Test with a real example.
- Accuracy: does it cite sources? Can you check its work?
- Privacy and data use: read how your inputs are stored and whether they are used to train models; look for settings to opt out and for business or education plans with stronger protections.
- Security: account protections, sign-in options and data controls.
- Cost: many tools offer free tiers with limits; paid plans add features or capacity. Start free and pay only when value is clear.
- Policy: is the tool approved by your school or employer?
- Accessibility and ease of use.
- Reliability and support.

Free and low-cost options exist for nearly every category. Built-in AI features in tools you already have may be enough.

Avoid tool overload. Choose a small set of tools that cover your needs, learn them well and evaluate new tools against a specific problem rather than chasing every launch.

Tool landscape changes fast. Product names, features and prices change frequently. Focus on lasting skills: clear prompting, verification and responsible use transfer across tools.""",
"example": """A nonprofit coordinator compares three meeting transcription tools for board meetings. She tests each with a recorded sample, checks accuracy, reviews each privacy policy and confirms one offers an option not to use recordings for training.

She chooses the free tier of that tool, gets board consent to record, and saves two hours of note-taking per meeting.""",
"terms": [
{"t": "Free tier", "d": "A no-cost level of a service with usage limits or fewer features."},
{"t": "Training data opt-out", "d": "A setting that prevents a provider from using your inputs to train its models."},
{"t": "Multimodal", "d": "Able to work with more than one type of data, such as text, images and audio."}
],
"apply": "Choose one task you want help with. Test two AI tools on the same real example, compare results, review each tool's privacy policy and approval status, and pick one with written reasons.",
"quiz": [
{"q": "Before using an AI meeting recorder, you should", "choices": ["Record secretly", "Get participants' consent", "Share recordings publicly", "Turn off captions"], "answer": 1, "explanation": "Recording requires consent and may be legally required."},
{"q": "When choosing an AI tool, privacy review means checking", "choices": ["Its logo", "How inputs are stored and used", "Its launch date", "Its color scheme"], "answer": 1, "explanation": "Data handling matters."},
{"q": "Why focus on lasting AI skills rather than one tool's buttons?", "choices": ["Tools and features change quickly", "Buttons never change", "Skills are useless", "Only one tool exists"], "answer": 0, "explanation": "Transferable skills outlast products."}
]
}
]
}
