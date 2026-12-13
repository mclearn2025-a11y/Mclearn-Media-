# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'How many 20-A small-appliance branch circuits must a dwelling kitchen area have at minimum?': {
  'One': 'One is below the minimum.',
  'Three': 'Three may be installed but is not the minimum.',
  'Four': 'Four may be installed but is not the minimum.',
},
'Which screw on a duplex receptacle receives the ungrounded (hot) conductor?': {
  'The silver screw': 'Silver screws are for the grounded (neutral) conductor.',
  'The green screw': 'The green screw is for the equipment ground.',
  'Either side screw': 'Polarity matters; reversing it can energize lamp shells.',
},
'A 12/3 cable supplies two kitchen circuits sharing one neutral. How must the two hots be connected at the panel?': {
  'Same leg, with two separate single-pole breakers': 'On the same leg, the shared neutral can carry the sum and overheat.',
  'Same leg, with one breaker for both hots': 'Both hots on one breaker on the same leg overloads the neutral.',
  'Opposite legs, with breakers in different panels': 'The hots must be disconnected together from one location.',
},
'In a three-way switch circuit with power at the first switch, where does the incoming hot connect?': {
  'A traveler terminal of the first switch': 'Landing the hot on a traveler is the classic three-way mistake.',
  'The common terminal of the second switch': "The second switch's common goes to the light.",
  "The light fixture's neutral lead": 'The hot never connects to the neutral.',
},
'How many four-way switches are needed to control a light from four locations?': {
  'One': 'One four-way gives three locations.',
  'Three': 'Three four-ways give five locations.',
  'Four': 'Four four-ways give six locations.',
},
'A recessed light will be buried in attic insulation. What rating must it have?': {
  'Wet-location only': 'A wet rating does not address insulation contact.',
  'Non-IC': 'Non-IC fixtures need clearance from insulation.',
  'Damp-location only': 'A damp rating does not address insulation contact.',
},
'When should the rough-in inspection take place?': {
  'After devices and plates are installed': 'Device installation happens at trim, after rough approval.',
  'After the customer moves in': 'Inspection must come before concealment and occupancy.',
  'Only if the inspector asks for it': 'Rough-in inspections are a standard permit step.',
},
'For a 12-inch stub in ½-inch EMT with a 5-inch take-up, where is the bend mark?': {
  '17 inches from the end': '17 inches adds the take-up instead of subtracting.',
  '12 inches from the end': '12 inches ignores the take-up.',
  '5 inches from the end': '5 inches uses the take-up alone.',
},
'What is the distance between bends for a 6-inch offset at 30 degrees?': {
  '6 inches': '6 inches uses a multiplier of 1.',
  '8.4 inches': '8.4 inches uses the 45-degree multiplier (1.4).',
  '15.6 inches': '15.6 inches uses the 22½-degree multiplier (2.6).',
},
'An air conditioner nameplate shows MCA 22 A and MOCP 35 A. What may the breaker be?': {
  'At least 22 A of any type': 'MCA is for conductors; the breaker limit is the MOCP and type.',
  'Exactly 22 A to match the MCA': 'The breaker is not set equal to the MCA.',
  'Any size up to the conductor rating': 'HVAC breakers are limited by the nameplate MOCP.',
},
'Under the NEC, what does in sight from mean for a motor disconnect?': {
  'Anywhere in the same building': 'Same building does not ensure visibility or distance.',
  'Within 100 feet by cable length': '100 feet exceeds the 50-foot limit.',
  'In the same room only': 'Same room is not the definition; distance and visibility are.',
},
'How must a new electric range circuit be installed?': {
  'Three-wire with the neutral bonding the frame': 'Three-wire frame bonding is allowed only for existing circuits.',
  'Two-wire with a grounded frame': 'Two wires cannot supply a 120/240-V range.',
  'Three-wire with the ground as neutral': 'Grounding conductors may not carry neutral current.',
},
'Which measurement category is needed to test at a utility meter base?': {
  'CAT II': 'CAT II is for receptacle circuits and plug-in loads.',
  'CAT I': 'CAT I is for protected electronics.',
  'CAT III only': 'CAT III is for building distribution, not the service origin.',
},
'How must a multimeter be connected to measure voltage?': {
  'In series after opening the circuit': 'Series connection is how a meter measures current.',
  'Around one conductor like a clamp': 'A clamp senses current, not voltage.',
  'Only after removing all power': 'Voltage measurement needs the circuit energized.',
},
'A dead receptacle reads 118 V hot-to-ground, 0 V hot-to-neutral and 118 V neutral-to-ground. What is the likely cause?': {
  'A shorted hot conductor': 'A short would trip the breaker and leave no voltage.',
  'A tripped GFCI downstream': 'A tripped GFCI removes the hot, so hot-to-ground would read zero.',
  'Correct, normal wiring': 'Normal wiring reads about 120 V hot-to-neutral.',
},
'A disconnected wire reads 38 V on a high-impedance meter but drops to 0 V in LoZ mode. What was the 38 V likely to be?': {
  'A real 38-V power source': 'A real source would hold its voltage under the LoZ load.',
  'A failed meter battery': 'A low battery does not create a voltage reading.',
  'A short circuit to ground': 'A short would draw current and trip protection, not float.',
},
'Receptacles 1 to 4 work and 5 to 8 are dead on the same circuit. Where do you look first?': {
  'At receptacle 8': 'The end of the run is past the fault location.',
  "At the panel's main breaker": 'The main breaker would affect every circuit.',
  'At receptacle 1': 'Receptacle 1 is working and upstream of the fault.',
},
'A circuit reads 121 V with no load and 103 V with a space heater running. What does this point to?': {
  'A perfectly normal circuit': 'A 15 percent drop is well beyond normal.',
  'An overcurrent device that is too small': 'Breaker size does not cause voltage drop.',
  'A tester that needs calibration': 'Both readings were consistent; the circuit is the issue.',
},
'A new AFCI breaker trips repeatedly. What is a common wiring cause to check?': {
  'The breaker is a newer model': 'Model age is not a wiring cause.',
  'The circuit has too few receptacles': 'Fewer receptacles do not cause arc-fault trips.',
  'The panel cover was left off': 'The cover does not affect AFCI sensing.',
},
'May a Class 2 thermostat cable share a box with 120-V receptacle wiring without a barrier?': {
  'Yes, if the box is metal': 'A metal box does not separate the conductors.',
  'Yes, if the cable is taped': 'Tape is not a listed barrier.',
  'Yes, under 30 V': 'Low voltage is the reason separation is needed.',
},
'In a new two-story home, where must hardwired smoke alarms go under typical codes?': {
  'Only in the kitchen and garage': 'Kitchens and garages are poor places for smoke alarms.',
  'One per floor near the stairs only': 'Bedrooms and sleeping areas also need alarms.',
  'Only outside the main bedroom': 'Every bedroom and level is required.',
},
'An EV charger will be set to deliver 32 A. What is the minimum branch circuit rating?': {
  '32 A': '32 A ignores the 125 percent rule.',
  '30 A': '30 A is below the load itself.',
  '64 A': '64 A doubles the load and is not the minimum.',
},
'A 200-A busbar has a 200-A main breaker. Using the 120 percent rule, what is the largest solar backfeed breaker?': {
  '20 A': '20 A uses 110 percent instead of 120 percent.',
  '60 A': '60 A exceeds the 240-A total.',
  '100 A': '100 A greatly exceeds the busbar limit.',
},
'Why is plugging a generator into a dryer receptacle with a double male cord so dangerous?': {
  'It makes the generator run out of fuel': 'Fuel use is not the hazard.',
  "It voids the dryer's warranty only": 'The danger is death, not a warranty issue.',
  "It lowers the generator's voltage": 'The hazard is energized lines and prongs, not low voltage.',
},
"What document tells you your licensing exam's format, allowed references and NEC edition?": {
  "The NEC's own index": "The NEC does not describe any state's exam.",
  'A supply house flyer': 'Supply house materials are not official exam rules.',
  'The OSHA 10 card': 'OSHA outreach cards do not cover licensing exams.',
},
'An exam allows 240 minutes for 80 questions. What is the average time per question?': {
  '2 minutes': '2 minutes would be 160 minutes total.',
  '4 minutes': '4 minutes would be 320 minutes total.',
  '6 minutes': '6 minutes would be 480 minutes total.',
},
'Using the 2020/2023 dwelling demand factors, what is the demand load for a 9,000-VA lighting and appliance-circuit subtotal?': {
  '9,000 VA': '9,000 VA applies no demand factor.',
  '3,150 VA': '3,150 VA applies 35 percent to the whole subtotal.',
  '3,000 VA': '3,000 VA counts only the first part.',
},
'In a standard dwelling load calculation, how are heating and air conditioning handled?': {
  'Both are added at full value': 'Adding both overstates the load.',
  'Both are omitted from the total': 'One of them must be included.',
  'Each is counted at 50 percent': 'There is no 50 percent rule for these loads.',
},
"A dwelling's calculated load is 33,600 VA on a 120/240-V service. What is the minimum service size before rounding up?": {
  '280 A': '280 A divides by 120 V instead of 240 V.',
  '70 A': '70 A divides by 480 V.',
  '100 A': '100 A is the code minimum, but the load needs more.',
},
'A household dryer nameplate reads 4,500 W. What value is used in the standard load calculation?': {
  '4,500 W': 'The 5,000-W minimum is larger than this nameplate.',
  '3,000 W': '3,000 W is below the required minimum.',
  '2,250 W': '2,250 W halves the nameplate with no basis.',
},
'A job costs $1,200. What is the price with a 25 percent markup?': {
  '$1,600': '$1,600 treats 25 percent as a margin on price.',
  '$1,250': '$1,250 adds a flat $50.',
  '$1,225': '$1,225 adds only $25.',
},
'Hidden aluminum branch wiring is found mid-job and the customer wants it replaced. What should happen before extra work starts?': {
  'Do the work and bill it later': 'Unapproved extra work is the main cause of disputes.',
  'Finish the original job only': 'The customer asked for the work; it should be priced and approved.',
  'Ask the inspector to set a price': 'Inspectors do not set contractor prices.',
},
"Which cost belongs in overhead rather than a specific job's direct cost?": {
  'Breakers installed on the job': 'Installed material is a direct job cost.',
  "That job's permit fee": "A job's permit fee is a direct cost of that job.",
  'Labor hours spent on that job': 'Labor on the job is a direct cost.',
},
'A customer offers cash to skip the permit on a service change. What is the professional response?': {
  'Agree, since cash saves both of you money': 'Skipping permits violates license rules and puts the customer at risk.',
  'Skip it if the work is done quickly': 'Speed does not change permit requirements.',
  'Let the customer pull it in their name': "A contractor's work must be permitted under the contractor's license.",
},
'A detached workshop is fed from a house. What does the NEC require at the workshop?': {
  'A second utility meter and service': 'A feeder does not require a second utility service.',
  'A neutral-to-ground bond in its panel': 'Neutrals and grounds stay separate downstream of the service.',
  'Nothing beyond the house panel': 'Specific disconnect and grounding rules apply.',
},
'If feeder conductors are upsized for voltage drop, what else must be increased?': {
  "The neutral's insulation rating": 'Insulation rating is not tied to voltage-drop upsizing.',
  'The main breaker in the house': 'The house main breaker is sized from the load calculation.',
  'The number of ground rods': 'Electrode count is unrelated to upsizing conductors.',
},
}
