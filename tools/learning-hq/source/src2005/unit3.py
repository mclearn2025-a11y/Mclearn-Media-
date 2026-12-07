UNIT = {
"title": "Prompting skills",
"summary": "Prompt fundamentals, structured prompts with context and examples, iterating and chaining, and prompt patterns for common tasks.",
"lessons": [
{
"title": "Prompt fundamentals",
"objective": "Write clear prompts that state the task, context, audience and desired format.",
"content": """A prompt is the instruction or question you give an AI tool. Clear prompts get better results, just as clear instructions help a human assistant.

Elements of a strong prompt:
- Task: what you want done, with an action verb: summarize, draft, explain, compare, list, rewrite.
- Context: background the AI needs, such as your situation, goal and constraints.
- Audience: who the output is for: a 10-year-old, a hiring manager, a city council.
- Format: how the output should look: three bullet points, a table with columns X and Y, a 150-word email.
- Tone and style: friendly, formal, concise, encouraging.
- Constraints: length limits, what to include or avoid, reading level.

Compare:
- Weak: Write about climate change.
- Strong: Explain three main causes of climate change for a 7th-grade science class, in plain language, as a bulleted list with one everyday example for each. Keep it under 200 words.

Tips:
- Be specific rather than short. Extra detail usually helps.
- Say what you want, not only what you don't want.
- Give the AI a role when useful: Act as a patient math tutor or You are an editor for a local newspaper. Roles set expectations but don't add real expertise.
- Ask for questions: Before you answer, ask me any questions you need to give a good response.
- Split complex tasks into steps.

Provide source material. When summarizing, editing or answering questions about a document, paste or attach the text rather than relying on the AI's memory. Remove private information first.

Check the output. Read critically: does it answer the question, fit the audience and contain errors? Then refine.

Prompting is a conversation. Your first prompt rarely gives the perfect result. Follow-up prompts, such as Make it shorter or Add an example about small businesses, improve results quickly.""",
"example": """A small bakery owner first types: Write a social media post. The result is generic.

She tries again: Write an Instagram caption for my bakery announcing our new pumpkin bread, available Saturdays only. Audience: local families. Tone: warm and playful. Under 60 words, with one question to encourage comments and three relevant hashtags. The new caption is ready to post after one small edit.""",
"terms": [
{"t": "Prompt", "d": "The instruction or input given to an AI tool."},
{"t": "Context", "d": "Background information that helps an AI produce a relevant response."},
{"t": "Output format", "d": "The structure requested for a response, such as a list, table or word count."}
],
"apply": "Write a weak and a strong prompt for three real tasks you have. Include task, context, audience, format, tone and constraints in each strong prompt, and compare the results.",
"quiz": [
{"q": "Which prompt is strongest?", "choices": ["Write an email", "Write a polite 100-word email to my landlord asking to fix a leaking sink by Friday", "Email please", "Make something good"], "answer": 1, "explanation": "It gives task, audience, tone, length and details."},
{"q": "Giving the AI a role, such as Act as a tutor, mainly", "choices": ["Gives it real credentials", "Sets expectations for style and approach", "Makes it always correct", "Removes privacy risks"], "answer": 1, "explanation": "Roles shape responses but don't add real expertise."},
{"q": "When asking AI to summarize a report, it's best to", "choices": ["Give only the title", "Provide the report text, with private details removed", "Ask it to guess", "Skip reading the summary"], "answer": 1, "explanation": "Source text grounds the summary."}
]
},
{
"title": "Structured prompts and examples",
"objective": "Use examples, step-by-step instructions, delimiters and templates to get consistent, high-quality outputs.",
"content": """For more complex or repeated tasks, structure your prompt so the AI knows exactly what to do.

Examples (few-shot prompting). Show one or more examples of the input and output you want. Examples communicate style and format better than descriptions.
Example prompt: Rewrite product notes into customer-friendly descriptions. Example: Notes: cotton, 3 colors, machine wash. Description: Soft, breathable cotton in three colors, easy to toss in the wash. Now do: Notes: stainless steel, 24 oz, keeps cold 24h.

Step-by-step instructions. Break the task into numbered steps:
1. Read the customer email below.
2. Identify the main complaint.
3. Draft a reply that apologizes, explains the fix and offers a 10 percent discount code.
4. Keep it under 120 words.

Delimiters. Separate instructions from source material with clear markers such as triple quotes, headings or tags, so the AI doesn't confuse your instructions with the text it is processing. For example: Summarize the article between the lines of three dashes.

Ask for reasoning or criteria. For decisions and analysis, ask the AI to list the criteria it used or to show its steps, which makes errors easier to spot. For example: Compare these three laptops on price, battery life and weight in a table, then recommend one for a college student and explain why.

Specify what to do when unsure. Tell the AI: If information is missing, say so instead of guessing, or Only use the text provided. This reduces hallucinations.

Templates. Save prompts you use often with blanks to fill in, such as:
Act as [role]. My goal is [goal]. The audience is [audience]. Using the information below, create [output] in [format], in a [tone] tone, under [length]. If anything is unclear, ask me first. Information: [paste].
Many tools let you save custom instructions or reusable prompts.

Rubrics. For feedback tasks, give the AI your rubric: Score this essay draft on thesis, evidence and organization from 1 to 4 using the rubric below, and suggest one improvement for each.""",
"example": """A teacher wants consistent parent newsletter blurbs. She creates a template with delimiters, one example blurb and rules: under 80 words, friendly, one date, no student names.

Each week she pastes her notes into the template and gets a consistent draft, which she reviews before sending.""",
"terms": [
{"t": "Few-shot prompting", "d": "Including examples of desired inputs and outputs in a prompt."},
{"t": "Delimiter", "d": "A marker that separates instructions from source material in a prompt."},
{"t": "Prompt template", "d": "A reusable prompt with placeholders to fill in."}
],
"apply": "Create two reusable prompt templates for tasks you do often. Include an example, numbered steps, delimiters and an instruction for what to do when information is missing. Test each with real input.",
"quiz": [
{"q": "Few-shot prompting means", "choices": ["Using very short prompts", "Including examples of the desired output", "Asking only once", "Using images only"], "answer": 1, "explanation": "Examples guide style and format."},
{"q": "Delimiters help by", "choices": ["Making prompts shorter", "Separating instructions from source text", "Adding colors", "Translating text"], "answer": 1, "explanation": "They prevent confusion between instructions and content."},
{"q": "Telling the AI to say when information is missing helps", "choices": ["Reduce made-up answers", "Increase word count", "Speed up typing", "Change the font"], "answer": 0, "explanation": "It discourages guessing."}
]
},
{
"title": "Iterating and chaining prompts",
"objective": "Refine outputs through follow-up prompts and break large tasks into connected steps.",
"content": """Expert AI users rarely accept the first answer. They iterate: review, give specific feedback and refine.

Iterating with feedback. After each response, tell the AI what to change:
- Make the second paragraph more concise.
- Use simpler words; my readers are new to this topic.
- Add a real-world example for small businesses.
- The tone is too formal; make it conversational.
- You missed the deadline detail; include it in the first sentence.
Specific feedback works better than Make it better.

Ask for options. Request several versions: Give me five subject lines in different styles. Then pick the best or combine elements.

Ask the AI to critique. Ask it to review its own output against criteria: Review this draft for clarity and list three weaknesses, then revise. AI self-critique can catch some issues, but you still need to verify.

Prompt chaining breaks big tasks into stages, using each output as input for the next:
1. Brainstorm topics for a presentation.
2. Choose one and create an outline.
3. Draft speaker notes for each section.
4. Turn notes into slide titles and bullet points.
5. Create a five-question quiz for the audience.
Checking each stage prevents errors from carrying forward.

Managing conversations:
- Start a new conversation for a new topic, so old context doesn't confuse the AI.
- Restate key requirements if a long conversation drifts.
- Paste important context again when needed.
- Save useful prompts and outputs in your notes.

Know when to stop. If repeated prompts aren't improving results, the task may be a poor fit for AI, the AI may lack information, or you need to write that part yourself. AI is a tool, not the only path.""",
"example": """A job seeker asks AI to improve her resume summary. The first version is generic. She replies: Focus on my five years in retail management and my inventory system that cut waste 15 percent. Use active verbs and keep it to three lines.

The second version is strong. She then asks for three versions tailored to different job postings and edits the best one herself.""",
"terms": [
{"t": "Iteration", "d": "Refining an output through repeated feedback and revision."},
{"t": "Prompt chaining", "d": "Breaking a task into steps where each output feeds the next prompt."},
{"t": "Self-critique prompt", "d": "Asking an AI to evaluate and improve its own output against criteria."}
],
"apply": "Take one real task and complete it through at least four rounds of specific feedback. Then plan a five-step prompt chain for a larger project and run the first two steps.",
"quiz": [
{"q": "Which feedback is most useful?", "choices": ["Make it better", "Shorten it to 100 words and add one example about teachers", "Try again", "No"], "answer": 1, "explanation": "Specific feedback guides revision."},
{"q": "Prompt chaining is useful because", "choices": ["It hides errors", "Each step can be checked before moving on", "It avoids reading outputs", "It's faster to skip steps"], "answer": 1, "explanation": "Staged work catches mistakes early."},
{"q": "When switching to an unrelated topic, it's often best to", "choices": ["Continue the same long conversation", "Start a new conversation", "Delete your account", "Use all caps"], "answer": 1, "explanation": "Fresh context avoids confusion."}
]
},
{
"title": "Prompt patterns for common tasks",
"objective": "Apply proven prompt patterns for summarizing, explaining, brainstorming, rewriting and planning.",
"content": """Some prompt patterns work reliably across tools and tasks. Adapt these to your needs.

Summarize:
- Summarize the text below in five bullet points for a busy manager. Include any deadlines and decisions needed.
- Give me the main argument, the evidence used and one weakness.
Always compare the summary to the original for important details.

Explain and learn:
- Explain [concept] as if I'm a beginner, then give an example and a common misconception.
- Quiz me with five questions on [topic], one at a time, and give feedback after each answer.
- I think [explanation]. Check my understanding and correct any errors.
- Use the Feynman technique: I'll explain the concept, then you point out gaps.

Brainstorm:
- Give me 15 ideas for [goal], grouped by cost: free, low cost and higher cost.
- What are the strongest arguments for and against [position]?
- What questions should I ask before deciding [decision]?

Rewrite and edit:
- Rewrite this paragraph at an 8th-grade reading level without losing key details.
- Make this email more concise and friendly while keeping every request.
- Check this text for grammar and clarity; list changes rather than rewriting everything.

Plan:
- Create a four-week study plan for [exam] with 45 minutes a day, including review days.
- Break this project into tasks with estimated times and dependencies.
- Turn these meeting notes into action items with owners and due dates.

Analyze:
- Here is my budget data. Identify the three largest expense categories and suggest two ways to reduce each.
- Compare these options in a table using these criteria.

Role-play and practice:
- Act as a job interviewer for a customer service role. Ask me one question at a time and give feedback.
- Play a skeptical customer so I can practice handling objections.

Accessibility and translation:
- Translate this notice into Spanish in plain language, and note any phrases that may need a human translator to check.
- Create alt text for this image description.

Always verify facts, review tone and ensure outputs fit your purpose before you use them.""",
"example": """Preparing for an exam, a student pastes her class notes and asks the AI to quiz her with ten questions, one at a time, and explain any she gets wrong.

She then uses the explain-my-understanding pattern for the two topics she missed and builds a two-week study plan around them.""",
"terms": [
{"t": "Prompt pattern", "d": "A reusable structure for prompting a common type of task."},
{"t": "Feynman technique", "d": "Learning by explaining a concept simply and identifying gaps in understanding."},
{"t": "Alt text", "d": "A written description of an image for people using screen readers."}
],
"apply": "Build a personal prompt library with at least eight patterns from this lesson adapted to your work or studies. Test three of them on real tasks and note which worked best.",
"quiz": [
{"q": "Asking AI to quiz you one question at a time supports", "choices": ["Skipping study", "Active learning and practice", "Copying answers", "Formatting"], "answer": 1, "explanation": "Retrieval practice strengthens memory."},
{"q": "When asking AI to edit text, requesting a list of changes helps you", "choices": ["Lose your voice", "Review and decide on each change", "Hide edits", "Avoid reading"], "answer": 1, "explanation": "You stay in control of the edits."},
{"q": "For an important legal notice translated by AI, you should", "choices": ["Publish it immediately", "Have a qualified human translator check it", "Translate it back and forth randomly", "Remove the original"], "answer": 1, "explanation": "High-stakes translations need human review."}
]
}
]
}
