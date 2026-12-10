# Official outline crosswalk for the enhanced ACT, checked 2026-12-10 line by line against ACT's official guide
# "Preparing for the ACT Test 2026|2027" (act.org PDF): section lengths, scored-item counts and every reporting
# category and range. Topic labels paraphrase the guide; they are not ACT text.
CROSSWALK = {
 "source": "ACT: Preparing for the ACT Test 2026|2027 (official guide, sections \"Overview of the ACT\" and \"Content of the ACT Sections\")",
 "note": "Every range below is ACT's published share of the section, read from ACT's 2026-2027 guide on 2026-12-10. Every practice question here is tagged with the reporting category it practices (McLearn's best fit from the question's text). Timed exams draw each section in these shares: English and Reading mostly as whole passages, topped up with single questions where a category runs short; Math and Science by category.",
 "rows": [
  {"cat": "English: Production of Writing", "weight": "38-43% of English", "status": "confirmed (ACT 2026-27 guide)", "bank": ["English: Production of Writing"], "topics": [
    ["Topic development: purpose, focus, relevance, whether a text meets its goal", ["add", "delet", "relevan", "purpose"]],
    ["Organization, unity and cohesion: logical order, flow, introductions and conclusions", ["transition", "organiz", "conclusion"]]]},
  {"cat": "English: Knowledge of Language", "weight": "18-23% of English", "status": "confirmed (ACT 2026-27 guide)", "bank": ["English: Knowledge of Language"], "topics": [
    ["Precise and concise word choice; consistent style and tone", ["concis", "redundan", "tone", "precise"]],
    ["NOT or LEAST acceptable alternatives", ["least acceptable", "not acceptable"]]]},
  {"cat": "English: Conventions of Standard English", "weight": "38-43% of English", "status": "confirmed (ACT 2026-27 guide)", "bank": ["English: Conventions of Standard English"], "topics": [
    ["Sentence structure and formation", ["fragment", "run-on", "comma splice"]],
    ["Punctuation", ["comma", "apostrophe", "colon", "dash"]],
    ["Usage: agreement, verbs, pronouns, modifiers", ["agreement", "pronoun", "modifier", "verb"]]]},
  {"cat": "Math: Preparing for Higher Math: Number and Quantity", "weight": "10-12% of Math", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Math: Number and Quantity"], "topics": [
    ["Real and complex number systems; integer and rational exponents", ["exponent", "radical", "complex"]],
    ["Vectors and matrices", ["vector", "matri"]]]},
  {"cat": "Math: Preparing for Higher Math: Algebra", "weight": "17-20% of Math", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Math: Algebra"], "topics": [
    ["Linear, polynomial, radical and exponential relationships", ["linear", "polynomial", "radical equation", "exponential"]],
    ["Systems of equations, including simple matrix equations", ["system", "matrix equation"]]]},
  {"cat": "Math: Preparing for Higher Math: Functions", "weight": "17-20% of Math", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Math: Functions"], "topics": [
    ["Function definition, notation, representation and graphs", ["function", "graph"]],
    ["Linear, radical, piecewise, polynomial, exponential and logarithmic functions", ["piecewise", "logarithm", "exponential"]]]},
  {"cat": "Math: Preparing for Higher Math: Geometry", "weight": "17-20% of Math", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Math: Geometry"], "topics": [
    ["Congruence, similarity, surface area and volume; composite figures", ["congruen", "similar", "surface area", "composite"]],
    ["Triangles, circles, trigonometric ratios and equations of conic sections", ["triangle", "circle", "trigonometr", "conic", "ellipse"]]]},
  {"cat": "Math: Preparing for Higher Math: Statistics and Probability", "weight": "12-15% of Math", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Math: Statistics and Probability"], "topics": [
    ["Center and spread of distributions; data collection methods", ["mean", "median", "standard deviation", "random sample", "survey"]],
    ["Bivariate data; probabilities from sample spaces", ["scatterplot", "bivariate", "probabilit", "sample space"]]]},
  {"cat": "Math: Integrating Essential Skills", "weight": "about 20% of Math", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Math: Integrating Essential Skills"], "topics": [
    ["Rates, percentages, proportional relationships, area and volume, average and median in multi-step problems", ["rate", "percent", "proportion", "average"]],
    ["Modeling (an overall score; each modeling question also counts in its content category)", ["model"]]]},
  {"cat": "Reading: Key Ideas and Details", "weight": "44-52% of Reading", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Reading: Key Ideas and Details"], "topics": [
    ["Central ideas, themes, summaries, inferences; sequence, comparison and cause-effect", ["main idea", "central idea", "detail", "infer", "theme"]]]},
  {"cat": "Reading: Craft and Structure", "weight": "26-33% of Reading", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Reading: Craft and Structure"], "topics": [
    ["Word and phrase meanings, word choice, text structure, purpose and point of view", ["meaning", "purpose", "point of view", "structure", "tone"]]]},
  {"cat": "Reading: Integration of Knowledge and Ideas", "weight": "19-26% of Reading", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Reading: Integration of Knowledge and Ideas"], "topics": [
    ["Claims, fact versus opinion, arguments and evidence across related texts", ["argument", "evidence", "paired", "opinion"]],
    ["Visual and quantitative information with a passage", ["graph", "table", "visual"]]]},
  {"cat": "Science (optional): Interpretation of Data", "weight": "38-50% of Science", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Science: Interpretation of Data"], "topics": [
    ["Tables, graphs and diagrams: trends, interpolation, extrapolation, translating data", ["table", "graph", "trend", "interpolat", "extrapolat"]]]},
  {"cat": "Science (optional): Scientific Investigation", "weight": "18-32% of Science", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Science: Scientific Investigation"], "topics": [
    ["Experimental tools, procedures and design; controls and variables; extending experiments", ["variable", "control", "experiment", "procedure"]]]},
  {"cat": "Science (optional): Evaluation of Scientific Arguments and Models with Evidence", "weight": "24-38% of Science", "status": "confirmed (ACT 2026-27 guide)", "bank": ["Science: Evaluation of Scientific Arguments and Models with Evidence"], "topics": [
    ["Judging explanations and conflicting viewpoints; conclusions and predictions from new findings", ["viewpoint", "model", "hypothes", "conclusion"]],
    ["Passage formats: Data Representation 26-32%, Research Summaries 50-56%, Conflicting Viewpoints 18-21%", ["data representation", "research summar", "conflicting viewpoints"]]]},
  {"cat": "Writing (optional): one 40-minute essay", "weight": "Writing score 2-12, separate from the Composite", "status": "confirmed (ACT 2026-27 guide)", "bank": [], "topics": [
    ["Analyze an issue and three perspectives; develop your own; four domains (Ideas and Analysis, Development and Support, Organization, Language Use and Conventions)", ["ideas and analysis", "development and support", "perspective"]]]},
 ]}
