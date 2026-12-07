UNIT = {
"title": "Science (optional section)",
"summary": "Reading graphs and tables, understanding experiments, comparing conflicting viewpoints, and the small amount of outside science knowledge the section expects.",
"lessons": [
{
"title": "Reading tables and graphs",
"objective": "Locate values, identify trends and interpolate or extrapolate from tables and graphs quickly and accurately.",
"content": """The ACT Science section is mainly a test of reading and reasoning with scientific data. A large share of questions can be answered by reading a table or graph correctly. Students who learn to read figures fast and carefully gain points quickly.

Read the figure, not the whole passage. Start with the question, identify which figure it refers to, and go there. Then read:
- The title, which says what is being shown.
- The axes or column headings, which name the variables.
- The units, such as grams, milliliters, degrees Celsius or seconds. Unit mistakes are a common source of wrong answers.
- The scale: is it linear or does it jump, such as 1, 10, 100? Does the y-axis start at zero?
- The legend or key, when a graph shows several lines or symbols.

Types of data questions:
1. Find a value: According to Figure 1, what was the temperature at 20 minutes? Find 20 on the x-axis, go up to the line, then across to the y-axis.
2. Identify a trend: As pressure increased, what happened to volume? Describe the direction: increased, decreased, increased then decreased, or stayed constant. A direct relationship means both increase together; an inverse relationship means one increases as the other decreases.
3. Interpolate: estimate a value between data points. If at 10 °C the rate is 4 and at 20 °C it is 8, at 15 °C it is likely about 6, assuming a steady trend.
4. Extrapolate: estimate a value beyond the data by extending the trend. If the trend is steady, continue it; if it is curving, continue the curve.
5. Compare: Which substance had the highest boiling point? Which trial showed the greatest change?
6. Combine figures: some questions require reading one table for one value and another figure for a related value.

Variables. The independent variable is the one the researcher changes or controls, usually on the x-axis. The dependent variable is the one measured in response, usually on the y-axis.

Common traps:
- Reading the wrong line on a graph with several lines.
- Ignoring units or the scale.
- Assuming a trend continues when the data show it leveling off or reversing.
- Choosing an answer about a variable that was never measured.

Answer choices often describe relationships, such as Increases only or Increases then decreases. Check the full range of data, not just the first two points.

Speed. Many data questions should take 20 to 40 seconds. Save time on these for the experimental and viewpoint questions that require more thought.""",
"example": """Table 1 shows plant height after 4 weeks at different amounts of daily light: 2 hours, 8 cm; 4 hours, 14 cm; 6 hours, 19 cm; 8 hours, 22 cm.

Question: Based on Table 1, at 5 hours of light, the plant's height would most likely be about A) 10 cm B) 16.5 cm C) 21 cm D) 25 cm. Interpolating between 14 cm and 19 cm gives about 16.5 cm. The answer is B.""",
"terms": [
{"t": "Independent variable", "d": "The variable the researcher changes, usually on the x-axis."},
{"t": "Interpolation", "d": "Estimating a value between measured data points."},
{"t": "Extrapolation", "d": "Estimating a value beyond the measured data by extending the trend."}
],
"apply": "Find three graphs in a science textbook or news article. For each, write the independent and dependent variables, the units, the trend and one interpolated value.",
"quiz": [
{"q": "As temperature rises, a gas's volume rises. This is", "choices": ["An inverse relationship", "A direct relationship", "No relationship", "A random pattern"], "answer": 1, "explanation": "Both increase together."},
{"q": "Estimating a value between two measured points is", "choices": ["Extrapolation", "Interpolation", "Hypothesis", "Control"], "answer": 1, "explanation": "Interpolation estimates within the range of data."},
{"q": "When reading a graph on the ACT, which should you check first?", "choices": ["The passage introduction", "The axes labels and units", "The answer choices", "The previous question"], "answer": 1, "explanation": "Labels and units tell you what the data mean."}
]
},
{
"title": "Experiments: design, variables and controls",
"objective": "Analyze experimental design, including hypotheses, independent and dependent variables, controls and the purpose of each trial.",
"content": """Research summary passages describe one or more experiments and their results. Questions test whether you understand how the experiments were designed and what they show.

Key parts of an experiment:
- Hypothesis: a testable prediction about how variables relate.
- Independent variable: what the experimenter deliberately changes, such as the concentration of a solution.
- Dependent variable: what is measured, such as the reaction rate.
- Controlled variables, or constants: factors kept the same in every trial so they don't affect the results, such as temperature and volume.
- Control group: a group that does not receive the treatment, used for comparison. In a drug study, a placebo group is the control.
- Trials and repetition: repeating measurements increases reliability.

Typical questions:
1. What was the purpose of Experiment 2? Compare it with Experiment 1. What changed? The purpose is to test the effect of whatever was varied.
2. Which variable was held constant? Look for factors that were the same in every trial.
3. Which was the control? The trial or group without the treatment or with a standard baseline condition.
4. How could the experiment be improved? Common answers include adding trials, controlling another variable, or testing a wider range.
5. If a new trial were conducted with a value between those tested, what result would you predict? Use the trend.
6. Which hypothesis do the results support? Match the hypothesis to the data. A hypothesis is supported only if the data show the predicted relationship.
7. Why did the researchers do X? For example, why rinse the equipment between trials? To prevent contamination that would affect results.

Reading experiment descriptions. Skim the setup, noting what changes between experiments, then go to the questions. Don't try to understand every procedural detail; return to it when a question asks.

Reasoning about design:
- To test the effect of one variable, change only that variable. If two things change between trials, you can't tell which caused the difference.
- Correlation is not causation. Unless variables were manipulated in a controlled experiment, a relationship might be due to another factor.
- Precision versus accuracy: precise measurements are consistent with each other; accurate measurements are close to the true value.
- Sample size: larger samples make results more reliable.

Scientific method vocabulary appears in questions: hypothesis, theory, law, observation, inference, variable, control, constant, trial and data. A scientific theory is a well-supported explanation, not a guess.""",
"example": """In Experiment 1, students grow bean plants in soil at pH 5, 6, 7 and 8, with the same light, water and temperature, and measure height after 3 weeks. In Experiment 2, they repeat it at pH 7 with different amounts of fertilizer.

Question: In Experiment 1, which was the independent variable? pH. What was held constant? Light, water and temperature. What is the purpose of Experiment 2? To test the effect of fertilizer amount on plant height at a constant pH.""",
"terms": [
{"t": "Controlled variable", "d": "A factor kept the same in all trials so it does not affect results."},
{"t": "Control group", "d": "A group that does not receive the experimental treatment, used for comparison."},
{"t": "Hypothesis", "d": "A testable prediction about the relationship between variables."}
],
"apply": "Design a simple experiment to test whether music affects how quickly people solve puzzles. Name the hypothesis, independent and dependent variables, three controlled variables and the control group.",
"quiz": [
{"q": "A researcher tests the effect of temperature on enzyme activity. The dependent variable is", "choices": ["Temperature", "Enzyme activity", "Type of enzyme", "Time of day"], "answer": 1, "explanation": "Activity is measured in response to temperature."},
{"q": "Why should only one variable be changed between trials?", "choices": ["To save money", "So differences in results can be attributed to that variable", "To make graphs easier", "Because it is required by law"], "answer": 1, "explanation": "Changing multiple variables confounds the results."},
{"q": "Repeating trials mainly improves", "choices": ["The hypothesis", "The reliability of results", "The independent variable", "The control group"], "answer": 1, "explanation": "Repetition reduces the effect of random error."}
]
},
{
"title": "Conflicting viewpoints",
"objective": "Compare scientists' or students' competing explanations, identifying what each claims, where they agree and differ, and what evidence would support each.",
"content": """One Science passage typically presents two or more viewpoints, often labeled Scientist 1 and Scientist 2, or Student 1, 2 and 3, offering different explanations of a phenomenon. Questions ask you to understand each view and compare them. Unlike data passages, this one is mostly text, so read it more carefully.

Approach:
1. Read the introduction to understand the phenomenon being explained.
2. Read each viewpoint and summarize it in a few words in the margin: S1: the asteroid impact caused extinction; S2: volcanic activity caused extinction.
3. Note key claims and evidence each uses.
4. Note where they agree, which questions often test.

Question types:
- What does Scientist 1 claim or assume? Answer only from Scientist 1's text.
- Which statement would both agree with? Find common ground, such as both accept that the extinction happened quickly.
- Which evidence would support or weaken Scientist 2's view? Choose a finding consistent or inconsistent with the specific mechanism Scientist 2 proposes.
- How would Scientist 1 respond to a new finding? Predict based on the logic of Scientist 1's explanation.
- Which viewpoint is consistent with a given result? Test the result against each view.

Common traps:
- Mixing up which scientist said what. Use your margin summaries.
- Answers that are scientifically true in the real world but not stated or implied by the viewpoint. The question is about the viewpoint, not about who is right.
- Answers that describe one viewpoint when the question asks about both.
- Overgeneralizing: a scientist may say a factor contributed, not that it was the only cause.

Evaluating evidence. A finding supports a viewpoint if the viewpoint predicts it. If Scientist 2 says volcanic gases caused cooling, then evidence of a large spike in volcanic ash at the right time supports Scientist 2. Evidence that the cooling happened before the volcanic activity weakens it.

Time management. Conflicting viewpoints passages often take longer to read. Some students save this passage for last; others do it first while fresh. Either way, aim for about six to seven minutes, and don't let it consume time needed for faster data questions.""",
"example": """Student 1 says ice floats because water expands when it freezes, making ice less dense. Student 2 says ice floats because air bubbles are trapped in it.

Question: Which finding would most weaken Student 2's view? A) Ice made from boiled, bubble-free water still floats. Since Student 2 attributes floating to bubbles, bubble-free ice that floats contradicts it. A is correct.""",
"terms": [
{"t": "Viewpoint", "d": "One scientist's or student's explanation of a phenomenon."},
{"t": "Common ground", "d": "Points on which competing viewpoints agree."},
{"t": "Weakening evidence", "d": "A finding that contradicts what a viewpoint predicts."}
],
"apply": "Choose a scientific debate, such as why dinosaurs went extinct. Write two short competing explanations, then write one finding that would support each and one that would weaken each.",
"quiz": [
{"q": "A question asks what both scientists would agree with. The correct answer must be", "choices": ["Stated by one scientist", "Consistent with both viewpoints", "True in the real world regardless of the passage", "The most detailed choice"], "answer": 1, "explanation": "Common ground must fit both."},
{"q": "Scientist 1 claims a disease spreads through water. Which finding supports Scientist 1?", "choices": ["Cases cluster around one contaminated well", "Cases occur randomly across the city", "The disease spreads through the air", "Water samples are clean"], "answer": 0, "explanation": "Clustering around a water source fits water transmission."},
{"q": "The best first step when reading a conflicting viewpoints passage is to", "choices": ["Skip the introduction", "Summarize each viewpoint in a few words", "Decide which scientist is correct", "Answer questions before reading"], "answer": 1, "explanation": "Short summaries prevent mixing up the views."}
]
},
{
"title": "Science reasoning and data relationships",
"objective": "Reason about data relationships, mathematical patterns and combinations of results from multiple experiments.",
"content": """Beyond reading single figures, the ACT asks you to reason with data: combine results, recognize mathematical relationships, and draw valid conclusions.

Mathematical relationships in data:
- Linear: equal changes in x produce equal changes in y. Doubling x does not necessarily double y unless the line passes through the origin.
- Directly proportional: y = kx; doubling x doubles y.
- Inversely proportional: y = k/x; doubling x halves y. Pressure and volume of a gas at constant temperature are a classic example.
- Exponential: y multiplies by a constant factor in equal intervals, such as bacterial growth doubling every 20 minutes.
- Leveling off: y increases and then plateaus, common in reaction rates and population growth.
Recognizing these lets you predict values quickly.

Combining experiments. Questions may require information from two experiments. For example, Experiment 1 shows that rate increases with temperature, and Experiment 2 shows rate increases with concentration. A question asks which condition would give the highest rate: the one with both the highest temperature and highest concentration tested, if the data support combining.

Drawing valid conclusions. A conclusion must be supported by the data collected:
- Don't conclude beyond the range tested without good reason.
- Don't claim causation from correlational data.
- Check whether the conclusion applies to all trials or only some.
- Distinguish observed data from the researchers' interpretations.

Calculations. Science questions sometimes require simple math: averages, differences, ratios and percentages. A calculator is not permitted on the Science section, so these are designed to be done by hand or estimation. Round sensibly and use answer choices to guide estimation.

Reading complex figures. Some figures show two y-axes, logarithmic scales or several variables. Read slowly: which axis goes with which line? On a log scale, each step multiplies by 10.

Outside knowledge. A few Science questions assume basic knowledge such as:
- The states of matter and phase changes; water boils at 100 °C and freezes at 0 °C at sea level.
- Density = mass/volume; objects less dense than water float.
- pH: below 7 is acidic, 7 is neutral, above 7 is basic.
- Basic cell biology, photosynthesis and respiration, and that DNA carries genetic information.
- Basic physics: force, speed = distance/time, and that heat flows from warmer to cooler objects.
- The periodic table organizes elements; atoms contain protons, neutrons and electrons.
These are a small fraction of questions; data reasoning dominates.""",
"example": """Table 1: at 1 atm a gas has volume 12 L; at 2 atm, 6 L; at 3 atm, 4 L. What volume is expected at 4 atm?

Pressure × volume = 12 in each case, an inverse relationship. At 4 atm, volume = 12/4 = 3 L.""",
"terms": [
{"t": "Inverse proportion", "d": "A relationship where y = k/x; as one doubles, the other halves."},
{"t": "Logarithmic scale", "d": "A scale where each equal step represents multiplication by a constant, often 10."},
{"t": "Valid conclusion", "d": "A conclusion supported by the data within the conditions tested."}
],
"apply": "Make three small data tables: one linear, one inversely proportional and one exponential. Trade with a partner and identify each relationship and predict the next value.",
"quiz": [
{"q": "If y is inversely proportional to x and y = 10 when x = 2, what is y when x = 5?", "choices": ["2", "4", "25", "50"], "answer": 1, "explanation": "xy = 20, so y = 20/5 = 4."},
{"q": "A solution with pH 3 is", "choices": ["Basic", "Neutral", "Acidic", "Salty"], "answer": 2, "explanation": "pH below 7 is acidic."},
{"q": "Is a calculator allowed on the ACT Science section?", "choices": ["Yes, any calculator", "No", "Only a scientific calculator", "Only on the last passage"], "answer": 1, "explanation": "Calculators are allowed only on the Math section."}
]
},
{
"title": "Science section strategy and pacing",
"objective": "Use a section-wide plan to finish the Science section and decide whether taking it fits your goals.",
"content": """Should you take Science? On the enhanced ACT, Science is optional and does not count in the Composite. It is reported separately and contributes to the STEM score. Consider taking it if:
- Colleges or programs you are applying to require or recommend it, especially for science, engineering or health majors.
- A state or scholarship program asks for it.
- You want a STEM score.
If none apply, you may skip it and save 40 minutes. Check current policies of the colleges you care about, since these may change.

Section structure. The section has several passages, each with a set of questions: data representation passages built on graphs and tables, research summaries describing experiments, and one conflicting viewpoints passage. You have about a minute per question.

Pacing plan:
- Aim for roughly six minutes per passage, varying with length.
- Do data-heavy passages quickly; many questions are lookups.
- Budget extra time for the conflicting viewpoints passage, or save it for last.
- Check the clock at each passage transition.

Passage order. You may skip around. A common strategy is to start with passages that have clear graphs and fewer words, bank time, then tackle the text-heavy passages.

Question strategies:
- Read the question first, then go to the referenced figure.
- Underline the variable and unit named in the question.
- Eliminate answers that describe variables not in the figure.
- For trend questions, check the full range of data.
- For hypothetical questions, if a new trial were run, predict using the existing trend.
- For conflicting viewpoints, use margin summaries.

Don't panic at unfamiliar science. Passages often use advanced terms such as specific enzymes, chemical compounds or astronomical phenomena. You do not need to know them. Treat the names as labels and focus on the variables and relationships.

Practice plan:
- Do one passage a day for a week, untimed, focusing on reading figures accurately.
- Then do full timed sections. Track which passage types slow you down.
- Review every error: was it a misread graph, a wrong variable, a unit error, or a misunderstood experiment?

Final tip. The Science section rewards calm, careful reading of data more than scientific knowledge. Students strong in reading graphs often score well even without advanced science coursework.""",
"example": """Leo is applying to engineering programs that recommend the Science section. He starts each timed section with the shortest graph passage and saves the conflicting viewpoints passage for last.

On his first practice section, he ran out of time with eight questions left. After adopting the question-first, figure-second approach for data passages, he finishes with two minutes to spare and his Science score rises from 22 to 26.""",
"terms": [
{"t": "STEM score", "d": "A score combining Math and Science for students who take the Science section."},
{"t": "Question-first approach", "d": "Reading the question, then going directly to the referenced figure."},
{"t": "Passage triage", "d": "Choosing the order of passages to bank time on easier ones first."}
],
"apply": "Check whether the colleges and scholarships on your list require or recommend the ACT Science section. Decide whether you will take it and note the reason in your study plan.",
"quiz": [
{"q": "On the enhanced ACT, the Science score", "choices": ["Is part of the Composite", "Is reported separately and contributes to the STEM score", "Replaces the Reading score", "Is not reported"], "answer": 1, "explanation": "Science is optional and reported separately."},
{"q": "A Science passage uses many unfamiliar technical terms. The best approach is to", "choices": ["Skip the whole section", "Treat the terms as labels and focus on variables and relationships", "Guess on every question", "Memorize the terms"], "answer": 1, "explanation": "Questions test reasoning about the data, not the terms."},
{"q": "About how much time is available per question on ACT Science?", "choices": ["30 seconds", "1 minute", "2 minutes", "3 minutes"], "answer": 1, "explanation": "40 questions in 40 minutes."}
]
}
]
}
