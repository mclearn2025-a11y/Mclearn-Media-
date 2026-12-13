# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'What is the federal maximum flush volume for new toilets?': {
  '3.5 gallons per flush': '3.5 gpf toilets predate the 1992 law.',
  '0.8 gallons per flush': '0.8 gpf is an ultra-high-efficiency product, not the limit.',
  '5.0 gallons per flush': '5 gpf is an old pre-1980s figure.',
},
'What is the WaterSense limit for a toilet?': {
  '1.6 gallons per flush': '1.6 gpf is the federal maximum, not WaterSense.',
  '2.0 gallons per flush': '2.0 gpf exceeds the federal limit.',
  '0.5 gallons per flush': '0.5 gpf is the WaterSense urinal limit.',
},
'What is the WaterSense limit for showerheads?': {
  '2.5 gallons per minute': '2.5 gpm is the federal maximum.',
  '3.0 gallons per minute': '3.0 gpm exceeds the federal limit.',
  '1.0 gallons per minute': '1.0 gpm is not the WaterSense criterion.',
},
'What is the most common toilet rough-in distance?': {
  '6 inches': 'Six inches is too close for a standard bowl.',
  '18 inches': 'Eighteen inches is not a standard rough-in.',
  '24 inches': 'Twenty-four inches is not a standard rough-in.',
},
'Facing a fixture, which side is the hot water supply on?': {
  'The right side': 'Right is the cold side.',
  'Either side': 'Codes and convention set hot on the left.',
  'Behind the fixture': 'Side placement still follows the left-hot rule.',
},
'Why is a shower pan liner flood-tested before tile?': {
  'To clean the drain body': 'Cleaning is not the purpose of a flood test.',
  'To cure the thinset': 'Thinset curing is unrelated to the liner test.',
  'To test the shower valve': 'The valve is tested separately.',
},
'Which fuel gas is heavier than air?': {
  'Natural gas': 'Natural gas is lighter than air and rises.',
  'Methane': 'Methane is the main part of natural gas and is lighter than air.',
  'Hydrogen': 'Hydrogen is far lighter than air and is not a common building fuel.',
},
'What should you never use to look for a gas leak?': {
  'A leak detection solution': 'Approved solutions are the standard method.',
  'An electronic gas detector': 'Electronic detectors are an accepted tool.',
  'A listed bubble spray': 'Listed bubble sprays are approved leak tests.',
},
'Which gas sizing method uses the length to the farthest appliance?': {
  'The fixture unit method': 'Fixture units size water piping.',
  'The drainage unit method': 'Drainage units size drains.',
  'The hydraulic jump method': 'Hydraulic jump describes drain flow behavior.',
},
'Under the 2010 ADA Standards, what is the maximum height of an accessible lavatory rim?': {
  '30 inches': 'Thirty inches is lower than required but is not the rule.',
  '38 inches': 'Thirty-eight inches is too high for wheelchair users.',
  '42 inches': 'Forty-two inches is bar height and far too high.',
},
'What is the seat height range for an accessible toilet?': {
  '12 to 14 inches': 'Twelve to fourteen inches is too low for transfers.',
  '21 to 23 inches': 'Twenty-one inches and up is too high.',
  'Any height is acceptable': 'Accessible fixtures have specific required heights.',
},
'Which inspection happens before a slab is poured?': {
  'The final inspection': 'Final comes after fixtures are set.',
  'The trim inspection': 'Trim is after finishes.',
  'The insulation inspection': 'Insulation inspection is a building trade step, not under-slab plumbing.',
},
'What is the first step when diagnosing a service complaint?': {
  'Replace the most likely part': 'Replacing parts first is guessing.',
  'Give the customer a price': 'You cannot price what you have not diagnosed.',
  'Call the parts supplier': 'Parts come after a diagnosis.',
},
'Only one upstairs bathroom has low pressure. Where is the problem most likely?': {
  'At the public water main': 'A main problem would affect the whole house.',
  'In the building sewer': 'Sewers do not affect supply pressure.',
  'In the gas meter': 'Gas meters are unrelated to water pressure.',
},
'When should a customer approve the price?': {
  'After the work is done': 'Pricing afterward leads to disputes.',
  'Only on large jobs': 'Every job should be priced up front.',
  'Never; just send a bill': 'Billing without agreement is unfair to customers.',
},
'The meter moves with all water off and still moves with the house main closed. Where is the leak?': {
  'In an upstairs toilet tank': 'Closing the main isolates toilets, so the meter would stop.',
  'In the kitchen faucet cartridge': 'Faucets are isolated by closing the main.',
  'In the dishwasher drain line': 'Drain leaks do not register on the water meter.',
},
'How do you test a toilet for a silent flapper leak?': {
  'Pour bleach in the bowl and flush': 'Bleach does not reveal leaks.',
  'Raise the house water pressure': 'Higher pressure does not test the flapper.',
  'Remove the wax ring and look': 'The wax ring is unrelated to flapper leaks.',
},
'Within what time does EPA advise drying wet areas to help prevent mold?': {
  'One to two weeks': 'Waiting a week lets mold grow.',
  'About a month': 'A month guarantees mold problems.',
  'Timing does not matter': 'Speed is the key factor in mold prevention.',
},
'Every fixture in a house drains slowly. Where is the clog most likely?': {
  'One lavatory trap': 'One trap affects only one fixture.',
  'The water heater': 'Water heaters are on the supply side.',
  'A shower valve cartridge': 'Valves are on the supply side.',
},
'What does a sonde in a sewer camera head let you do?': {
  'Measure water pressure': 'Gauges, not sondes, measure pressure.',
  'Cut roots automatically': 'Cutting heads cut roots.',
  'Test the gas piping': 'Gas testing uses gauges and detectors.',
},
'Which practice prevents drain machine injuries?': {
  'Wearing loose cloth gloves': 'Cloth gloves can catch and pull a hand into the cable.',
  'Forcing the cable when it stalls': 'Forcing a stalled cable makes it kink and whip.',
  'Standing far from the drain': 'Distance from the opening lets the cable whip.',
},
'A toilet refills by itself every few minutes. What is the most common cause?': {
  'A clogged roof vent': 'Vents affect drainage, not tank refills.',
  'A broken wax ring': 'Wax rings leak at the floor, not into the bowl.',
  'A high water heater setting': 'Water heaters do not supply toilet tanks.',
},
'What protects a steel water heater tank from corrosion?': {
  'The dip tube': 'The dip tube directs cold water to the bottom.',
  'The T&P valve': 'The T&P valve relieves temperature and pressure.',
  'The drain valve': 'The drain valve is for flushing.',
},
'Why should a torch never be used to thaw a frozen pipe?': {
  'It thaws the pipe too slowly': 'Speed is not the problem; safety is.',
  'It is not hot enough for copper': 'Torches are plenty hot; that is part of the danger.',
  'It voids the water meter warranty': 'Meters are not the concern.',
},
"Where do you find your exam's references, content and passing score?": {
  'A random online forum': 'Forums may be wrong or outdated.',
  'A fixture catalog': 'Catalogs do not describe exams.',
  'The local supply counter': 'Supply counters do not set exam rules.',
},
'An exam has 100 questions in 4 hours. About how long do you have per question?': {
  'About 4 minutes': 'Four minutes per question would need 400 minutes.',
  'About 1 minute': 'One minute each would be 100 minutes.',
  'About 10 minutes': 'Ten minutes each would need over 16 hours.',
},
'On a timed open-book exam, what should you do first?': {
  'Look up every question in order': 'Looking up everything runs out the clock.',
  'Read the entire code book first': 'There is no time to read the whole book.',
  'Skip all calculation questions': 'Calculations are often a large share of points.',
},
'Which code governs medical gas systems in health care facilities?': {
  'NFPA 70': 'NFPA 70 is the electrical code.',
  'NFPA 13': 'NFPA 13 covers fire sprinklers.',
  'The ADA Standards': 'ADA Standards cover accessibility.',
},
'Who issues backflow tester credentials?': {
  'The fixture manufacturer': 'Manufacturers do not certify testers.',
  'Any plumbing supply store': 'Stores do not issue credentials.',
  'McLearn Media': 'McLearn offers preparation only, not credentials.',
},
'Which cost is overhead for a plumbing business?': {
  'Pipe bought for one job': 'Job materials are direct costs.',
  "One job's permit fee": "A job's permit is a direct cost.",
  'Fixtures for one job': 'Job fixtures are direct costs.',
},
'A job costs $1,000. What price gives a 20 percent margin?': {
  '$1,200': '$1,200 is a 20 percent markup, only about a 16.7 percent margin.',
  '$1,020': '$1,020 is a 2 percent markup.',
  '$1,500': '$1,500 is a 33 percent margin.',
},
"What should you use when a customer changes the job's scope?": {
  'A verbal agreement only': 'Verbal changes lead to disputes.',
  'A higher bill with no notice': 'Surprise charges break trust and may break the law.',
  'Nothing; absorb the cost': 'Absorbing every change hurts the business.',
},
'A customer asks you to skip the permit. What is the right response?': {
  'Skip it to save them money': 'Skipping permits can be illegal and unsafe.',
  'Skip it if they sign a waiver': 'A waiver does not make unpermitted work legal.',
  'Pull it only if inspected work fails': 'Permits come before work, not after a failure.',
},
"You discover a mistake you made on yesterday's job. What should you do?": {
  'Wait to see if they notice': 'Hiding mistakes is unethical and makes damage worse.',
  'Bill them for a return visit': 'Charging for your own mistake is unfair.',
  'Blame another trade for it': 'Blaming others is dishonest.',
},
'Why is paying for positive online reviews wrong?': {
  'Reviews are not allowed for plumbers': 'Plumbers can and should collect honest reviews.',
  'It costs more than advertising': 'Cost is not the ethical issue.',
  'Customers cannot read reviews': 'Customers rely on reviews, which is why fakes are harmful.',
},
'What should every sizing decision in the capstone include?': {
  'Only the final pipe size': 'A bare size cannot be checked.',
  "The supplier's part numbers": 'Part numbers do not show code compliance.',
  'A guess checked later': 'Guessing defeats the purpose of the plan.',
},
}
