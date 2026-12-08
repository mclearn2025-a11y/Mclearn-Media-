import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('wk_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L

UNIT = {
"title": "Workplace Documents II: Levels 6 and 7",
"summary": "Applying policies to new situations, reading legal, regulatory and technical documents, inferring reasons and unstated details, and choosing the best action when documents are complex or conflict.",
"lessons": [

L("Applying policies to new situations (level 6)",
  "Use the purpose and wording of a policy to decide cases the policy does not describe directly.",
  """
The level 6 challenge. At level 6 the documents are longer and denser, and the question describes a situation the document does not mention directly. You must apply the rule's wording and purpose to the new case.

# Sample policy: Company vehicles

Company vehicles are to be used only for company business. Employees may make brief personal stops (for example, a meal break) while on a business trip, provided the stop is on or near the business route. Family members and other non-employees may not ride in company vehicles except in an emergency. Employees must report any accident, however minor, to Fleet Services within 24 hours using Form FS-2, and to police where required by law. Fuel must be purchased with the company fuel card; personal reimbursement for fuel is allowed only when the card is declined or unavailable, with a receipt. Vehicles must be returned with at least a quarter tank of fuel.

Applying the purpose. The policy limits personal use and passengers (purpose: cost, liability and safety). Consider these cases:
- A driver on a delivery route stops at a pharmacy on the route for 10 minutes to pick up a prescription. Brief, on the route: allowed, like the meal-break example.
- A driver detours 20 miles to drop a friend at the airport. Not on the route and a non-employee passenger: not allowed.
- A driver backs into a post, scuffing the bumper, with no other vehicle involved. "However minor" means it must still be reported to Fleet Services within 24 hours on Form FS-2.
- The fuel card is declined at a station. The driver may pay and request reimbursement with a receipt.

Strategy for level 6.
1. Find the rule most closely related to the situation.
2. Read its exact wording, including words like "only," "except," "however," "provided."
3. Ask what the rule is for (its purpose), and whether the situation fits that purpose.
4. Pick the answer that follows both the wording and the purpose. Wrong answers often follow one but not the other, or add a rule the document does not contain.
""",
  """
Situation: A coworker's car breaks down, and she asks for a ride back to the office in a company vehicle after a client visit. She is an employee, so the passenger rule (non-employees) does not forbid it, and returning from a business visit is company business. The ride is allowed.
""",
  [("Purpose (of a rule)", "The reason a rule exists, which helps decide unclear cases."),
   ("Qualifier", "A word such as only, except, unless or provided that limits a rule."),
   ("Liability", "Legal responsibility for harm or loss.")],
  "Choose a policy you must follow (school, work, lease). Invent three situations it does not mention directly and decide each using the policy's wording and purpose.",
  [("A driver stops for lunch at a restaurant just off the business route. Under the vehicle policy, is this allowed?",
    ["No, personal use is never allowed", "Yes, brief personal stops on or near the route are allowed", "Only with a manager's approval", "Only if paid with the fuel card"], 1,
    "The policy allows brief personal stops such as meal breaks on or near the business route."),
   ("A driver lightly taps a parked car, with no visible damage. What does the policy require?",
    ["Nothing, since there was no damage", "Report to Fleet Services within 24 hours on Form FS-2", "Report only to police", "Report at the next annual review"], 1,
    "Any accident, however minor, must be reported to Fleet Services within 24 hours using Form FS-2."),
   ("Which situation would the policy allow a non-employee to ride in a company vehicle?",
    ["A client who needs a ride to lunch", "A family member on a long trip", "An injured stranger being driven to a hospital in an emergency", "A friend going the same way"], 2,
    "Non-employees may not ride except in an emergency.")],
  """
How lawyers and HR staff read policies. They ask about text (the words), purpose (why it was written) and consistency (how it has been applied before). Level 6 questions use the first two. A good answer never contradicts the text and fits the purpose.

Ejusdem generis. A legal reading rule says that when a list of examples ends with a general word, the general word covers things like the examples. "Brief personal stops (for example, a meal break)" suggests stops like a meal break: short and routine, not a two-hour shopping trip.

When the document is silent. If neither the wording nor the purpose settles a case, the best answer is usually to ask the person or office the document names. Choices that invent rules ("the employee will be fired") are wrong unless the document says so.
""",
  [("A driver uses personal cash for fuel because the fuel card was left at the office. Can the driver be reimbursed?", "Yes, if there is a receipt: personal reimbursement is allowed when the card is unavailable."),
   ("A vehicle is returned with an eighth of a tank. Which rule was broken?", "Vehicles must be returned with at least a quarter tank of fuel."),
   ("Explain the purpose of the passenger rule in one sentence.", "It limits the company's liability and safety risks by keeping non-employees out of company vehicles except in emergencies.")],
  [_h.PLAIN, ["USA.gov: understanding legal documents and plain language", "https://www.usa.gov/"]]),

L("Legal, regulatory and technical documents (levels 6 and 7)",
  "Read contracts, regulations, warranties and technical bulletins, and find obligations, conditions, definitions and deadlines.",
  """
These documents are long, formal and precise. They define terms, cross-reference sections and include conditions and exceptions. Level 6 and 7 questions ask you to find obligations, apply definitions and spot conditions.

Signal words to watch.
- Obligations: shall, must, is required to, is responsible for.
- Permissions: may, is permitted to.
- Prohibitions: shall not, may not, is prohibited from.
- Conditions: if, unless, provided that, in the event that, subject to.
- Time limits: within 30 days of, no later than, prior to, upon receipt.

Definitions sections. Contracts often begin with definitions. When a term is defined, use the document's definition, not the everyday meaning. If "Business Day" is defined as Monday through Friday excluding federal holidays, "within 5 Business Days" from a Thursday excludes the weekend.

Cross-references. "Subject to Section 4.2" means Section 4.2 can limit the rule. Read the referenced section before answering.

# Sample warranty excerpt

1. Coverage. Seller warrants the Product against defects in materials and workmanship for 12 months from the date of delivery.
2. Exclusions. This warranty does not cover damage caused by misuse, unauthorized repair, or failure to perform the maintenance in Section 5.
3. Claims. To make a claim, Buyer must notify Seller in writing within 30 days after discovering the defect and must include proof of purchase.
5. Maintenance. Buyer shall replace the filter every 90 days and keep a maintenance log.

Applying it: a unit delivered January 10 fails on November 1 from a defect; the owner has replaced filters every 90 days and kept a log. It is within 12 months (coverage), maintenance was done (no exclusion), and the owner must notify the seller in writing within 30 days of discovering the defect, with proof of purchase.

Regulations. Safety rules (such as OSHA standards) use numbered sections and precise thresholds: "Employers shall provide eye protection when employees are exposed to flying particles." A question might ask whether a given task triggers a requirement. Find the threshold and compare.
""",
  """
A defect is discovered on March 3. Under the warranty, the written notice must arrive within 30 days after discovery: by April 2. A phone call alone does not satisfy "notify Seller in writing."
""",
  [("Obligation", "Something a party must do under a document, usually signaled by shall or must."),
   ("Exclusion", "A situation a warranty or policy specifically does not cover."),
   ("Cross-reference", "A pointer to another section that affects the meaning of the current one.")],
  "Find the terms of service or warranty for something you own. List three obligations you have, one exclusion, and one deadline.",
  [("Under the warranty excerpt, which situation is NOT covered?",
    ["A defect in workmanship at month 8", "Damage after the owner had the unit repaired by an unauthorized shop", "A materials defect found at month 11", "A defect reported in writing within 30 days"], 1,
    "Section 2 excludes damage caused by unauthorized repair."),
   ("A contract says payment is due \"within 10 Business Days,\" defined as Monday to Friday excluding federal holidays. What does this mean?",
    ["Ten calendar days", "Ten weekdays that are not federal holidays", "Two weeks exactly", "Any ten days the buyer chooses"], 1,
    "When a term is defined, use the document's definition: weekdays excluding federal holidays."),
   ("What does \"Buyer shall replace the filter every 90 days\" create?",
    ["A permission", "An obligation", "An exclusion", "A suggestion"], 1, "\"Shall\" creates a requirement (an obligation).")],
  """
Why legal language is repetitive. Legal drafters repeat defined terms ("the Product," "Buyer") instead of using pronouns so there is never doubt about who or what is meant. It reads awkwardly but prevents disputes.

The plain language movement. The Plain Writing Act of 2010 requires U.S. federal agencies to write documents the public can understand. Many companies follow plain language guidelines too. When you write workplace documents, use the clearest wording that still says exactly what you mean.

Technical bulletins. Manufacturers issue service bulletins that update procedures. A level 7 question might give an original procedure and a bulletin that changes one step; the newer, more specific document usually controls, as the next lesson explains.
""",
  [("A unit delivered June 1 fails on June 20 of the next year. Is it covered by the 12-month warranty?", "No. 12 months from June 1 ends around June 1 of the next year, so June 20 is outside the coverage period."),
   ("What two things must a warranty claim include, according to Section 3?", "Written notice within 30 days after discovering the defect, and proof of purchase."),
   ("Classify each: \"may request an extension\"; \"shall not sublet\"; \"must notify within 5 days.\"", "Permission; prohibition; obligation with a time limit.")],
  [_h.PLAIN, _h.OSHA, ["Federal Trade Commission: businessperson's guide to federal warranty law", "https://www.ftc.gov/business-guidance"]]),

L("Inferences, reasons and unstated details (levels 6 and 7)",
  "Infer the reasons behind rules, draw conclusions a document supports but does not state, and recognize when a conclusion goes too far.",
  """
An inference is a conclusion that the document supports even though it does not say it directly. At levels 6 and 7 you may be asked:
- Why does this rule exist? (the rationale)
- What is the most likely reason for this change?
- What can be concluded about a situation from the details given?
- What would happen if a step were skipped?

A good inference is necessary or highly likely from the text. A bad inference adds assumptions.

# Sample notice: Change to the cold-storage procedure

Effective immediately, the cold-storage room door must remain closed except while items are being moved in or out, and the temperature must be checked and logged every two hours instead of every four. Last month, two loads of dairy products were discarded after the room's temperature rose above 41°F overnight. The door alarm will now sound if the door is open for more than 60 seconds.

Reasonable inferences:
- Keeping food below 41°F is important to food safety here (products were discarded when it rose above 41°F).
- The door being left open probably contributed to the temperature rise (the new rules target the door).
- More frequent checks are meant to catch problems sooner.

Not supported:
- "An employee was fired for leaving the door open." (Not stated or implied.)
- "The cooling unit is broken." (The notice points to the door, not the equipment.)
- "Dairy products cannot be stored there anymore." (Nothing says so.)

Unstated but required details. Documents often assume knowledge. If a procedure says "log the temperature," you can infer there is a log to use. If a policy says to notify the supervisor "immediately," you can infer that waiting until the end of a shift would violate it.
""",
  """
Question: "What is the most likely reason the door alarm was added?" Best answer: to keep the door from being left open long enough to let the temperature rise. Weaker answers mention theft or energy costs, which the notice does not mention.
""",
  [("Inference", "A conclusion supported by evidence in the text but not stated directly."),
   ("Rationale", "The reason behind a rule or decision."),
   ("Overreach", "A conclusion that goes beyond what the evidence supports.")],
  "Read a recent announcement from your school, workplace or city. Write one inference it supports, the evidence for it, and one tempting conclusion that it does not support.",
  [("What is the best inference about why log checks changed from every 4 hours to every 2 hours?",
    ["To catch temperature problems sooner", "Because the logbook was full", "To give staff more breaks", "Because the dairy supplier asked"], 0,
    "The notice follows a temperature failure, so more frequent checks are meant to catch problems earlier."),
   ("Which conclusion goes beyond the notice?",
    ["The door being open is a concern", "The cooling equipment must be replaced", "41°F is an important temperature limit", "Food was lost last month"], 1,
    "Nothing in the notice says the equipment is faulty; it focuses on the door."),
   ("An employee props the door open to move 30 cases, which takes 4 minutes. What will most likely happen?",
    ["Nothing; moving items is allowed", "The door alarm will sound after 60 seconds", "The temperature log will reset", "The dairy will be discarded"], 1,
    "The door may be open while items are moved, but the alarm sounds after 60 seconds open.")],
  """
Inference in professional reading. Nurses infer from a chart that a patient's condition changed; technicians infer from a service bulletin that a part fails under certain conditions. Employers value readers who see what a document implies and act on it, but who do not invent facts.

The "must be true" test. For each answer, ask: must this be true, or likely be true, given only the document? If you need an extra assumption to make it work, it is probably wrong.

Food safety background. U.S. food safety guidance keeps cold foods at 41°F or below (the FDA Food Code standard) to slow bacterial growth. You do not need this knowledge for the test, but it shows why the notice treats 41°F as the limit.
""",
  [("From the notice, what can you infer happened the night the dairy was lost?", "The cold-storage temperature rose above 41°F, likely in part because the door was left open; the products were then discarded."),
   ("Is this inference supported: \"Temperatures were not being checked often enough to catch the problem\"? Explain.", "Reasonably supported: the change from every 4 hours to every 2 hours suggests the old interval allowed the rise to go unnoticed, though the notice does not say so directly."),
   ("Name the test for checking whether an inference is valid.", "Ask whether it must be true, or is highly likely, based only on the document, without adding assumptions.")],
  [["FDA Food Code", "https://www.fda.gov/food/retail-food-protection/fda-food-code"], _h.PLAIN]),

L("Level 7: complex and conflicting documents",
  "Decide the best course of action when several documents apply, information is ambiguous, or documents conflict.",
  """
What level 7 asks. The hardest Workplace Documents questions combine long, technical documents with situations that are unusual or ambiguous. You may have two documents that seem to disagree, a general rule and a specific exception, or a situation none of the documents fully covers. You must choose the BEST action.

Principles for resolving conflicts (common in workplaces and law):
- Specific over general: a rule written for this exact situation usually controls a general rule.
- Newer over older: an updated bulletin or revised policy replaces the older version, especially if it says so.
- Higher authority over lower: a law or regulation outranks a company policy; a company policy outranks a team's informal practice.
- Safety first: when documents leave doubt and safety is involved, choose the action that prevents harm and then report or ask.

# Two documents

Equipment manual (2021): Before cleaning the mixer, turn the power switch off and wait until the bowl stops turning.

Safety bulletin (2025): Effective immediately, all mixer cleaning must follow lockout/tagout (LOTO): unplug the mixer or switch off its breaker, attach your lock and tag, and test that it will not start before cleaning. Turning off the power switch alone is not sufficient.

Which procedure do you follow? The 2025 safety bulletin: it is newer, more specific about the hazard, and stricter for safety. Switching off the machine is not enough.

Ambiguity. Sometimes the document does not settle the question. The best answer is often the one that (1) follows every clear rule, (2) protects safety and the company, and (3) gets clarification from the right person. An answer that acts on a guess, ignores a rule, or skips the proper channel is wrong.

Eliminate first. At level 7, two answers often sound good. Eliminate any choice that violates a document, then pick the one that follows the most specific and current guidance.
""",
  """
A store's general return policy allows returns within 30 days. A posted holiday policy says items bought from November 15 to December 24 may be returned until January 31. A customer bought a coat on December 10 and returns it January 20, 41 days later. The specific holiday policy controls: the return is allowed.
""",
  [("Specific over general", "When two rules apply, the one written for the specific situation usually controls."),
   ("Lockout/tagout (LOTO)", "A safety procedure that isolates a machine's energy and marks it so it cannot be started during service."),
   ("Best course of action", "The choice that follows every clear rule, protects safety and uses the right channels.")],
  "Find two documents that cover the same topic at your school or workplace (an old and new policy, a handbook and a notice). Identify any differences and decide which controls and why.",
  [("The 2021 manual and the 2025 bulletin disagree about cleaning the mixer. Which should be followed?",
    ["The manual, because it came with the machine", "The bulletin, because it is newer, more specific to the hazard and stricter", "Either one", "Neither; ask a coworker"], 1,
    "The newer, more specific safety bulletin replaces the old step and is stricter for safety."),
   ("A company policy allows a 30-minute lunch after 6 hours of work, but a state law requires a meal break after 5 hours. Which controls?",
    ["The company policy", "The state law", "Whichever the employee prefers", "Neither"], 1,
    "A law outranks a company policy. The company must meet the legal requirement."),
   ("A procedure does not say what to do when a chemical label is unreadable. What is the best action?",
    ["Guess from the container's color", "Use it if it smells familiar", "Do not use it; check the Safety Data Sheet or ask a supervisor", "Throw it in the trash"], 2,
    "When documents leave doubt and safety is involved, avoid harm and get the right information from the SDS or a supervisor.")],
  """
How the hierarchy works in real organizations. U.S. federal and state laws set minimums; company policies must comply and may be stricter; department procedures implement policies. When a conflict appears, report it so the documents can be fixed. Good employees do not quietly pick the easier rule.

Lockout/tagout. OSHA's standard on the control of hazardous energy (29 CFR 1910.147) requires procedures to isolate energy before service work. Many serious injuries occur when machines start unexpectedly during cleaning. The bulletin in this lesson reflects that standard.

Ambiguity tolerance. Level 7 rewards readers who notice what a document does not say and respond responsibly. In practice: follow what is clear, protect people, and ask the person with authority to decide what is unclear.
""",
  [("A general policy says employees must give two weeks' notice for vacation. A newer memo says requests for the week of July 4 must be submitted by May 1. An employee requests July 4 week off on June 10. What applies?", "The newer, more specific memo: the request is late because it was due by May 1."),
   ("List the four conflict principles from this lesson.", "Specific over general; newer over older; higher authority over lower; safety first when in doubt."),
   ("Why is \"turn the switch off\" not enough under the bulletin?", "Because the bulletin requires lockout/tagout: disconnecting energy, applying a lock and tag, and testing that it will not start. A switch can be turned back on.")],
  [["OSHA: Control of hazardous energy (lockout/tagout)", "https://www.osha.gov/control-hazardous-energy"], _h.OSHA, _h.PLAIN]),

]}
