# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Safety foundations, OSHA and your rights'
Q = [
("What are OSHA's construction Focus Four hazards?", ['Falls, struck-by, caught-in or between, electrocution', 'Noise, heat, dust, chemical burns and lead', 'Fire, flood, high wind and lightning strikes', 'Cuts, sprains, bruises, blisters and eye strain'], 0, "OSHA's Focus Four are the leading causes of construction deaths."),
('Who issues an official OSHA 10- or 30-hour construction card?', ['An OSHA-authorized outreach trainer', 'Any online safety website', "The worker's own employer", "A state driver's license office"], 0, 'Only OSHA-authorized trainers and online providers can issue DOL outreach cards.'),
('Within how long must an employer report a work-related fatality to OSHA?', ['8 hours', '24 hours', '7 days', '30 days'], 0, 'Fatalities must be reported within 8 hours.'),
('Within how long must an in-patient hospitalization be reported to OSHA?', ['24 hours', '8 hours', '72 hours', '10 working days'], 0, 'Hospitalizations, amputations and eye losses are reported within 24 hours.'),
('How long does a worker generally have to file an 11(c) retaliation complaint with OSHA?', ['30 days', '6 months', '1 year', '5 years'], 0, 'Section 11(c) complaints must be filed within 30 days of the retaliation.'),
('Which control is at the top of the hierarchy of controls?', ['Elimination', 'Personal protective equipment', 'Warning signs', 'Worker training'], 0, 'Removing the hazard entirely is the most effective control.'),
('A guardrail around a floor opening is which type of control?', ['Engineering control', 'Administrative control', 'Personal protective equipment', 'Substitution'], 0, 'Guardrails physically separate workers from the hazard.'),
('Under federal rules, do OSHA 10 and 30 cards expire?', ['No, though some states or employers require refreshers', 'Yes, they expire one year after the class', 'Yes, they must be renewed every two years', 'Yes, a new card is needed for each new job'], 0, 'Federal OSHA outreach cards do not expire.'),
('Who pays for most required PPE on a construction site?', ['The employer', 'The worker', 'OSHA', 'The building owner'], 0, 'Employers must pay for most required PPE.'),
('What is a job hazard analysis (JHA)?', ["A step-by-step review of a task's hazards and controls", "A list of employees' home addresses and phones", 'A weekly payroll report for each crew', 'A record of equipment purchases and repairs'], 0, 'A JHA breaks a task into steps and identifies hazards and controls for each.'),
('What is a toolbox talk?', ["A short safety meeting on a topic tied to the day's work", "A supplier's sales pitch for new power tools", 'A yearly classroom exam for every trade', 'A written OSHA citation posted on site'], 0, 'Toolbox talks are brief, practical safety discussions.'),
("What does OSHA's General Duty Clause require of employers?", ['A workplace free of recognized serious hazards', 'Paid vacation time for workers', 'Union membership on federal jobs', 'A full-time safety manager on large sites'], 0, 'Section 5(a)(1) requires a workplace free from recognized hazards likely to cause death or serious harm.'),
]
CAT2 = 'Falls, ladders and scaffolds'
Q2 = [
('At what height does fall protection generally start in construction?', ['6 feet', '4 feet', '10 feet', '15 feet'], 0, 'Construction fall protection generally starts at 6 feet.'),
('At what height does scaffold fall protection start?', ['10 feet', '6 feet', '4 feet', '20 feet'], 0, 'Scaffold fall protection starts at 10 feet.'),
('What is the required top rail height of a guardrail?', ['42 inches, plus or minus 3', '30 inches, plus or minus 3', '36 inches exactly', '48 inches, plus or minus 6'], 0, 'Top rails must be 42 inches, plus or minus 3 inches.'),
('How much force must a guardrail top rail withstand?', ['200 pounds', '50 pounds', '100 pounds', '5,000 pounds'], 0, 'Top rails must withstand 200 pounds applied outward or downward.'),
('What strength must a personal fall arrest anchor have per worker (unless engineered)?', ['5,000 pounds', '1,800 pounds', '500 pounds', '200 pounds'], 0, 'Anchors must support 5,000 pounds per worker or be designed by a qualified person.'),
('What is the maximum free fall distance for a personal fall arrest system?', ['6 feet', '3.5 feet', '10 feet', '12 feet'], 0, 'Free fall must be limited to 6 feet.'),
('How far must an extension ladder extend above the landing?', ['3 feet', '1 foot', '6 feet', 'Even with the landing'], 0, 'Side rails must extend 3 feet above the upper landing.'),
('What is the safe angle for an extension ladder?', ['1 foot out for every 4 feet up', '1 foot out for every 2 feet up', 'Straight up against the wall', '1 foot out for every 10 feet up'], 0, 'The 4-to-1 rule gives about a 75-degree angle.'),
('What is the duty rating of a Type IA ladder?', ['300 pounds', '200 pounds', '225 pounds', '375 pounds'], 0, 'Type IA is rated for 300 pounds.'),
('Who must inspect a scaffold before each work shift?', ['A competent person', 'Any visitor on site', 'The material supplier', 'The building owner'], 0, 'A competent person inspects scaffolds before each shift and after events that could affect them.'),
('Why must a fall rescue plan be ready before work at height?', ['Suspension can cause serious harm quickly', 'OSHA requires a written apology', 'Harnesses expire during a fall', "Rescue is the fire department's job only"], 0, 'A worker hanging in a harness can suffer suspension trauma; prompt rescue is required.'),
('In an aerial or boom lift, workers should:', ["Tie off to the manufacturer's anchor point", 'Climb on the guardrails for reach', 'Tie off to a nearby pole', 'Ride with the gate open'], 0, 'Boom lift occupants use a fall restraint or arrest system attached to the designated anchor.'),
]
CAT3 = 'Struck-by, caught-in and electrical hazards'
Q3 = [
('At what depth does a trench generally require a protective system?', ['5 feet', '3 feet', '8 feet', '20 feet'], 0, 'Trenches 5 feet or deeper need protection unless in stable rock.'),
('Trenches 20 feet or deeper need a protective system designed by:', ['A registered professional engineer', 'The operator running the excavator', 'The newest laborer on the site', 'The supplier of the pipe material'], 0, "Deep excavations need an engineer's design or approved tabulated data."),
('How far from the trench edge must spoil piles be kept?', ['At least 2 feet', 'At least 6 inches', 'At least 1 inch', 'At least 1 foot'], 0, 'Spoil and materials must be at least 2 feet back.'),
('What should you do before digging on a jobsite?', ['Call 811 to have utilities marked', 'Start digging and watch for pipes', 'Ask a neighbor about the lines', 'Look for wires on the surface only'], 0, 'Call 811 so underground utilities are located before excavation.'),
('What is the last step before working on locked-out equipment?', ['Verify zero energy', 'Remove the guard', "Remove another worker's lock", 'Restore power briefly'], 0, 'Verification proves energy is controlled.'),
('Which device cuts power quickly when current leaks to ground?', ['A GFCI', 'A circuit breaker label', 'A voltage tester', 'An extension cord reel'], 0, 'Ground-fault circuit interrupters sense leakage and cut power.'),
('What minimum distance from overhead lines up to 50 kV does OSHA generally require?', ['10 feet', '3 feet', '5 feet', '1 foot'], 0, 'Keep at least 10 feet from lines up to 50 kV.'),
('If your equipment contacts a power line and there is no fire, you should:', ['Stay inside and warn others away', 'Jump out and run with long steps', 'Climb down holding the frame', 'Touch the line to check it'], 0, 'Staying inside protects you; others must stay away until the line is de-energized.'),
('What does a square inside a square on a power tool mean?', ['The tool is double insulated', 'The tool is waterproof', 'The tool is battery-only', 'The tool has no guard'], 0, 'That symbol marks double insulation.'),
('Which kind of struck-by hazard is a load swinging from a crane?', ['Swinging object', 'Rolling object', 'Flying object', 'Falling object'], 0, 'Crane loads that swing are swinging object hazards.'),
('What should workers wear near traffic and moving equipment?', ['High-visibility apparel', 'Dark clothing', 'Loose clothing', 'Earbuds playing music'], 0, 'High-visibility apparel helps operators and drivers see workers.'),
('Who may give the emergency stop signal during a crane lift?', ['Anyone', 'The signal person alone', 'The crane operator alone', 'The site owner alone'], 0, 'Anyone may signal an emergency stop.'),
]
