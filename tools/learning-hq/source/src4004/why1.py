# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
"What are OSHA's construction Focus Four hazards?": {
  'Noise, heat, dust, chemical burns and lead': 'These are real hazards but not the Focus Four.',
  'Fire, flood, high wind and lightning strikes': 'Weather and fire are covered elsewhere, not as the Focus Four.',
  'Cuts, sprains, bruises, blisters and eye strain': 'These are common injuries but not the four leading killers.',
},
'Who issues an official OSHA 10- or 30-hour construction card?': {
  'Any online safety website': 'Unauthorized sites cannot issue real cards.',
  "The worker's own employer": 'Employers can train workers but cannot issue DOL cards unless they are authorized trainers.',
  "A state driver's license office": 'License offices have nothing to do with OSHA cards.',
},
'Within how long must an employer report a work-related fatality to OSHA?': {
  '24 hours': '24 hours is for hospitalization, amputation or eye loss.',
  '7 days': 'Seven days is far too late.',
  '30 days': 'Thirty days is the deadline for a retaliation complaint, not a fatality report.',
},
'Within how long must an in-patient hospitalization be reported to OSHA?': {
  '8 hours': 'Eight hours applies to fatalities.',
  '72 hours': 'Seventy-two hours is longer than the rule allows.',
  '10 working days': 'Ten working days is not the reporting rule.',
},
'How long does a worker generally have to file an 11(c) retaliation complaint with OSHA?': {
  '6 months': 'Six months is longer than the 11(c) deadline.',
  '1 year': 'One year is far longer than allowed.',
  '5 years': 'Five years is the recordkeeping period, not this deadline.',
},
'Which control is at the top of the hierarchy of controls?': {
  'Personal protective equipment': 'PPE is the last line of defense.',
  'Warning signs': 'Signs are administrative controls lower in the hierarchy.',
  'Worker training': 'Training is an administrative control.',
},
'A guardrail around a floor opening is which type of control?': {
  'Administrative control': 'Administrative controls change how people work, such as schedules or procedures.',
  'Personal protective equipment': 'PPE is worn by the worker.',
  'Substitution': 'Substitution replaces a hazardous material or process.',
},
'Under federal rules, do OSHA 10 and 30 cards expire?': {
  'Yes, they expire one year after the class': 'There is no one-year federal expiry.',
  'Yes, they must be renewed every two years': 'There is no two-year federal expiry.',
  'Yes, a new card is needed for each new job': 'Cards are not tied to a single job.',
},
'Who pays for most required PPE on a construction site?': {
  'The worker': 'Workers pay only for limited exceptions, such as everyday clothing.',
  'OSHA': 'OSHA does not supply PPE.',
  'The building owner': "Owners are not generally responsible for a contractor's PPE.",
},
'What is a job hazard analysis (JHA)?': {
  "A list of employees' home addresses and phones": 'Addresses are personnel records.',
  'A weekly payroll report for each crew': 'Payroll has nothing to do with hazards.',
  'A record of equipment purchases and repairs': 'Purchasing records do not analyze hazards.',
},
'What is a toolbox talk?': {
  "A supplier's sales pitch for new power tools": 'Sales pitches are not safety meetings.',
  'A yearly classroom exam for every trade': 'Toolbox talks are short and frequent, not yearly exams.',
  'A written OSHA citation posted on site': 'Citations come from OSHA inspections.',
},
"What does OSHA's General Duty Clause require of employers?": {
  'Paid vacation time for workers': 'Vacation is not an OSH Act requirement.',
  'Union membership on federal jobs': 'The OSH Act does not require union membership.',
  'A full-time safety manager on large sites': 'The clause does not require a safety manager on every site.',
},
'At what height does fall protection generally start in construction?': {
  '4 feet': 'Four feet is the general industry trigger, not construction.',
  '10 feet': 'Ten feet applies to scaffolds.',
  '15 feet': 'Fifteen feet is not the construction trigger.',
},
'At what height does scaffold fall protection start?': {
  '6 feet': 'Six feet is the general construction trigger.',
  '4 feet': 'Four feet is the general industry trigger.',
  '20 feet': 'Twenty feet is too high.',
},
'What is the required top rail height of a guardrail?': {
  '30 inches, plus or minus 3': 'Thirty inches is too low.',
  '36 inches exactly': 'Thirty-six inches is below the range.',
  '48 inches, plus or minus 6': 'Forty-eight inches is not the standard.',
},
'How much force must a guardrail top rail withstand?': {
  '50 pounds': 'Fifty pounds is far too little.',
  '100 pounds': 'One hundred pounds is too little.',
  '5,000 pounds': 'Five thousand pounds is the PFAS anchor strength.',
},
'What strength must a personal fall arrest anchor have per worker (unless engineered)?': {
  '1,800 pounds': '1,800 pounds is the maximum arresting force.',
  '500 pounds': 'Five hundred pounds is far too low.',
  '200 pounds': 'Two hundred pounds is the guardrail load.',
},
'What is the maximum free fall distance for a personal fall arrest system?': {
  '3.5 feet': '3.5 feet is the maximum deceleration distance.',
  '10 feet': 'Ten feet is too far.',
  '12 feet': 'Twelve feet is too far.',
},
'How far must an extension ladder extend above the landing?': {
  '1 foot': 'One foot is too short to step off safely.',
  '6 feet': 'Six feet is more than required.',
  'Even with the landing': 'Even with the landing gives nothing to hold.',
},
'What is the safe angle for an extension ladder?': {
  '1 foot out for every 2 feet up': 'One out per two up is too shallow and can slide.',
  'Straight up against the wall': 'Vertical ladders can tip backward.',
  '1 foot out for every 10 feet up': 'One out per ten up is too steep.',
},
'What is the duty rating of a Type IA ladder?': {
  '200 pounds': 'Two hundred pounds is Type III.',
  '225 pounds': '225 pounds is Type II.',
  '375 pounds': '375 pounds is Type IAA.',
},
'Who must inspect a scaffold before each work shift?': {
  'Any visitor on site': 'Visitors are not trained to inspect.',
  'The material supplier': 'Suppliers deliver materials but do not inspect the scaffold.',
  'The building owner': 'Owners are not the designated competent person.',
},
'Why must a fall rescue plan be ready before work at height?': {
  'OSHA requires a written apology': 'No apology is involved.',
  'Harnesses expire during a fall': 'Harnesses do not expire during a fall.',
  "Rescue is the fire department's job only": 'Employers must provide for prompt rescue, not rely solely on others.',
},
'In an aerial or boom lift, workers should:': {
  'Climb on the guardrails for reach': 'Climbing the rails defeats the guardrail.',
  'Tie off to a nearby pole': 'Tying off to a nearby structure can pull the worker out if the lift moves.',
  'Ride with the gate open': 'The gate must be closed.',
},
'At what depth does a trench generally require a protective system?': {
  '3 feet': 'Three feet is below the general trigger, though a competent person may still require protection.',
  '8 feet': 'Eight feet is deeper than the trigger.',
  '20 feet': 'Twenty feet is when engineering is required.',
},
'Trenches 20 feet or deeper need a protective system designed by:': {
  'The operator running the excavator': 'Operators are not engineers.',
  'The newest laborer on the site': 'Laborers cannot design protective systems.',
  'The supplier of the pipe material': 'Suppliers do not design site systems.',
},
'How far from the trench edge must spoil piles be kept?': {
  'At least 6 inches': 'Six inches is too close.',
  'At least 1 inch': 'One inch is too close.',
  'At least 1 foot': 'One foot is too close.',
},
'What should you do before digging on a jobsite?': {
  'Start digging and watch for pipes': 'Digging first risks striking buried lines.',
  'Ask a neighbor about the lines': 'Neighbors do not know where utilities run.',
  'Look for wires on the surface only': 'Most utilities are buried out of sight.',
},
'What is the last step before working on locked-out equipment?': {
  'Remove the guard': 'Guards are removed only after lockout and verification.',
  "Remove another worker's lock": 'Only the worker who applied a lock removes it.',
  'Restore power briefly': 'Restoring power defeats the lockout.',
},
'Which device cuts power quickly when current leaks to ground?': {
  'A circuit breaker label': 'A label does not interrupt current.',
  'A voltage tester': 'A tester measures but does not protect.',
  'An extension cord reel': 'A reel just stores cord.',
},
'What minimum distance from overhead lines up to 50 kV does OSHA generally require?': {
  '3 feet': 'Three feet is too close.',
  '5 feet': 'Five feet is too close.',
  '1 foot': 'One foot is far too close.',
},
'If your equipment contacts a power line and there is no fire, you should:': {
  'Jump out and run with long steps': 'Long strides increase step potential.',
  'Climb down holding the frame': 'Touching the frame and ground together can kill.',
  'Touch the line to check it': 'Never touch a power line.',
},
'What does a square inside a square on a power tool mean?': {
  'The tool is waterproof': 'It is not a waterproof rating.',
  'The tool is battery-only': 'It does not mean battery-only.',
  'The tool has no guard': 'It says nothing about the guard.',
},
'Which kind of struck-by hazard is a load swinging from a crane?': {
  'Rolling object': 'Rolling objects are vehicles and equipment.',
  'Flying object': 'Flying objects are ejected particles.',
  'Falling object': 'Falling objects drop from above.',
},
'What should workers wear near traffic and moving equipment?': {
  'Dark clothing': 'Dark clothing is hard to see.',
  'Loose clothing': 'Loose clothing can be caught in equipment.',
  'Earbuds playing music': 'Earbuds block warnings.',
},
'Who may give the emergency stop signal during a crane lift?': {
  'The signal person alone': 'Normal signals come from one signal person, but anyone can stop a lift.',
  'The crane operator alone': 'The operator receives signals.',
  'The site owner alone': 'The owner has no special signal role.',
},
}
