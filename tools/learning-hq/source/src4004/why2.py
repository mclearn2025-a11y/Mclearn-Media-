# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'Which SDS section lists exposure controls and PPE?': {
  'Section 2': 'Section 2 covers hazards.',
  'Section 4': 'Section 4 covers first aid.',
  'Section 16': 'Section 16 covers other information.',
},
'Which signal word indicates a more severe chemical hazard?': {
  'Warning': "'Warning' is for less severe hazards.",
  'Caution': "'Caution' is not a GHS signal word.",
  'Notice': "'Notice' is not a GHS signal word.",
},
"What is OSHA's construction PEL for respirable crystalline silica?": {
  '25 micrograms per cubic meter': 'Twenty-five is the action level.',
  '100 micrograms per cubic meter': 'One hundred is double the PEL.',
  '500 micrograms per cubic meter': 'Five hundred is ten times the PEL.',
},
'What is the best way to control silica dust when cutting concrete?': {
  'Dry sweeping the area afterward': 'Dry sweeping stirs dust up.',
  'Blowing dust away with compressed air': 'Compressed air spreads dust.',
  'Wearing a non-approved paper mask': 'Non-approved masks do not protect.',
},
'Homes built before which year may contain lead-based paint?': {
  '1995': '1995 is after the ban.',
  '2005': '2005 is after the ban.',
  '1940': 'Lead paint was used well after 1940.',
},
"What is OSHA's construction noise PEL?": {
  '70 dBA over 8 hours': 'Seventy dBA is well below the limit.',
  '85 dBA over 1 hour': "Eighty-five dBA is NIOSH's 8-hour recommendation, not a 1-hour limit.",
  '120 dBA over 8 hours': '120 dBA is far above the limit.',
},
'What simple sign suggests noise may be loud enough to damage hearing?': {
  'Hearing birds in the distance': 'Hearing distant sounds means it is quiet.',
  'Hearing a radio across a room': 'A radio across a room does not indicate hazardous noise.',
  'Talking normally with a coworker': 'Normal conversation means noise is likely safe.',
},
'What should you do for suspected heat stroke?': {
  'Give the worker coffee': 'Caffeine does not treat heat stroke.',
  'Have them finish the task first': 'Delay can be fatal.',
  'Wrap them in a blanket': 'Blankets trap heat.',
},
'Why are new workers at higher risk of heat illness?': {
  'They drink too much water': 'Drinking water helps prevent heat illness.',
  'They work fewer hours': 'Fewer hours do not raise risk.',
  'They wear lighter clothing': 'Lighter clothing reduces heat stress.',
},
'What is the acceptable oxygen range for confined space entry?': {
  '10.0% to 15.0%': 'Ten to fifteen percent is dangerously low.',
  '25.0% to 30.0%': 'Twenty-five to thirty percent is enriched and a fire hazard.',
  '15.0% to 18.0%': 'Fifteen to eighteen percent is oxygen-deficient.',
},
'In what order should confined space air be tested?': {
  'Toxics, oxygen, flammables': 'Oxygen must come first because sensors depend on it.',
  'Flammables, toxics, oxygen': 'Flammables are tested second.',
  'Temperature, humidity, oxygen': 'Temperature and humidity are not the required tests.',
},
'What must a confined space attendant not do?': {
  'Monitor the entrant': 'Monitoring is a core attendant duty.',
  'Summon rescue services': 'Summoning rescue is an attendant duty.',
  'Keep unauthorized people out': 'Keeping others out is an attendant duty.',
},
'Where does PPE fall in the hierarchy of controls?': {
  'First': 'Elimination comes first.',
  'Second': 'Substitution is second.',
  'Third': 'Engineering controls are third.',
},
'Safety eyewear should be marked:': {
  'ASTM F2413': 'F2413 is for footwear.',
  'ANSI Z89.1': 'Z89.1 is for hard hats.',
  'UL 94': 'UL 94 is a plastics flammability test.',
},
'How should you choose chemical-resistant gloves?': {
  'Pick the thickest pair available': 'Thickness alone does not ensure chemical resistance.',
  'Use leather gloves for everything': 'Leather absorbs many chemicals.',
  'Use any work glove on hand': 'General work gloves may not resist the chemical.',
},
'Before changing a saw blade, you should:': {
  'Hold the trigger lightly': 'Holding the trigger could start the saw.',
  'Keep the saw plugged in': 'Leaving it plugged in risks accidental start.',
  'Remove the guard permanently': 'Guards must stay in place.',
},
'Which nail gun trigger do NIOSH and OSHA recommend?': {
  'Contact (bump) trigger': 'Contact triggers cause many injuries.',
  'Single actuation bump': 'Bump modes have higher injury risk.',
  'A trigger with the safety removed': 'Removing safety features is dangerous.',
},
'What does PASS stand for when using an extinguisher?': {
  'Point, Activate, Spray, Stop': 'These steps are not PASS.',
  'Push, Aim, Shake, Spray': 'Shaking is not part of PASS.',
  'Pull, Activate, Stand, Spray': 'These steps are not PASS.',
},
'How far apart must stored oxygen and fuel gas cylinders be?': {
  '5 feet, with no barrier needed': 'Five feet without a barrier is too close.',
  '2 feet if both are chained': 'Chaining does not replace separation.',
  'Side by side if both are capped': 'Caps protect valves but do not replace separation.',
},
"How long must a fire watch stay after hot work under OSHA's general rule?": {
  'At least 5 minutes': 'Five minutes is too short.',
  'Until lunch': 'Lunch is not a timing rule.',
  'Not at all after work ends': 'Smoldering fires can start after work ends.',
},
'Which extinguisher class is for flammable liquids?': {
  'Class A': 'Class A is for ordinary combustibles.',
  'Class D': 'Class D is for metals.',
  'Class K': 'Class K is for cooking oils.',
},
'How far from a floor opening must materials be stored inside a building?': {
  'At least 1 foot': 'One foot is too close.',
  'At least 2 feet': 'Two feet is the spoil pile rule for trenches.',
  'At least 3 feet': 'Three feet is too close.',
},
'Debris dropped more than 20 feet outside a building must go through:': {
  'An open window': 'Open drops endanger people below.',
  'A stairwell': 'Stairwells are for people.',
  'The elevator shaft': 'Elevator shafts are not debris chutes.',
},
'What must OSHA-required drinking water on a jobsite include?': {
  'One shared cup for the crew': 'Common drinking cups are prohibited.',
  'Water from any hose': 'Hose water may not be potable.',
  'Bottles workers bring from home': 'The employer must provide water.',
},
'What two things define an OSHA competent person?': {
  'Has a college degree and a state license': 'A degree and license define a qualified person in some cases, not a competent person.',
  'Has worked there longest and is the oldest': 'Seniority alone does not make someone competent.',
  'Holds an OSHA 30 card and owns a truck': 'An OSHA 30 card does not by itself designate a competent person.',
},
'Which employer on a multi-employer site has general supervisory authority?': {
  'Exposing employer': "Exposing employers' workers face the hazard.",
  'Creating employer': 'Creating employers caused the hazard.',
  'Correcting employer': 'Correcting employers fix specific hazards.',
},
'Within how many working days can an employer contest an OSHA citation?': {
  '5': 'Five days is too short.',
  '30': 'Thirty days is the 11(c) complaint window.',
  '90': 'Ninety days is the card issue window.',
},
"Which is OSHA's top inspection priority?": {
  'Follow-up inspections': 'Follow-ups are a lower priority.',
  'Programmed inspections': 'Programmed inspections are lower.',
  'Referrals from the media': 'Referrals are lower.',
},
'When must the OSHA Form 300A summary be posted?': {
  'January 1 to March 31': 'The posting period is not January to March.',
  'All of December': 'December is not the posting period.',
  'July 1 to September 30': 'Summer is not the posting period.',
},
'How long must OSHA injury and illness records be kept?': {
  '1 year': 'One year is too short.',
  '6 months': 'Six months is too short.',
  '30 days': 'Thirty days is too short.',
},
'What is the maximum 2026 penalty for a willful or repeat violation?': {
  '$16,550': '$16,550 is the serious violation maximum.',
  '$1,000': '$1,000 is far below the maximum.',
  '$5,000,000': 'Five million dollars is not the OSHA maximum.',
},
'What is a near miss?': {
  'An injury that needed hospital care': 'Injuries needing care are incidents, not near misses.',
  'A citation that OSHA withdrew later': 'Citations are an OSHA matter.',
  'A toolbox talk the crew missed': 'A missed meeting is not a near miss.',
},
"If an investigation's only fix is 'be more careful,' it likely:": {
  'Found the true root cause': "'Be careful' rarely addresses the system cause.",
  'Should be closed immediately': 'Closing early repeats the risk.',
  'Followed the hierarchy of controls': 'The hierarchy favors eliminating and engineering out hazards.',
},
'Injury rates are an example of:': {
  'A leading indicator': 'Leading indicators measure prevention activities.',
  'A root cause': 'A rate is a measure, not a cause.',
  'A corrective action': 'A rate is not an action.',
},
'What number can a worker call or text in a mental health crisis?': {
  '411': '411 is directory assistance.',
  '311': '311 is city services in some places.',
  '811': '811 is call before you dig.',
},
'A site-specific safety plan differs from a company safety manual because it:': {
  "Covers all of a company's projects": 'The manual covers the whole company.',
  "Replaces OSHA's construction regulations": 'No plan replaces OSHA rules.',
  'Is written after the job has ended': 'Plans are written before work begins.',
},
}
