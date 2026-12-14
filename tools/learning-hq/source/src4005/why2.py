# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'For an 8-foot wall with a single bottom plate and double top plate, how long are the studs?': {
  '96 inches': 'That ignores the plates.',
  '93 1/2 inches': 'That subtracts only two plates.',
  '89 1/2 inches': 'That subtracts too much.',
},
'Which member supports the ends of a header?': {
  'Cripple studs': 'Cripples sit above headers and below sills.',
  'Top plates': 'Top plates run along the wall top.',
  'Rough sills': 'Rough sills are at the bottom of window openings.',
},
'How long is blocking between studs spaced 16 inches on center?': {
  '16 inches': 'That ignores stud thickness.',
  '15 1/2 inches': 'That subtracts too little.',
  '13 1/2 inches': 'That subtracts too much.',
},
'What is the birdsmouth on a rafter?': {
  'The angled cut at the top where it meets the ridge': 'That is the plumb cut at the ridge.',
  'The decorative cut at the end of the overhang': 'That is the tail cut.',
  'The hole drilled for wiring through the rafter': 'Holes for wiring are not the birdsmouth.',
},
'What does a 6:12 roof pitch mean?': {
  '6 feet of rise across a 12-foot building': 'That confuses pitch with total rise and span.',
  'The roof is 6 feet wide and 12 feet long': 'Pitch is not a roof dimension.',
  'The rafters are 6 inches apart and 12 long': 'Pitch does not describe spacing.',
},
'Can you cut or notch a manufactured roof truss on site?': {
  'Yes, any member may be cut where needed': 'Cutting can make a truss fail.',
  'Yes, as long as only one web is removed': 'Removing even one web can fail the truss.',
  'Yes, if the cut is made with a sharp saw': 'Saw sharpness does not matter.',
},
'What is a typical IRC example maximum riser height for stairs (confirm your adopted edition)?': {
  '9 1/2 inches': 'That is too tall for code stairs.',
  '5 inches': 'That is a minimum-type value, not the maximum.',
  '12 inches': 'That is far too tall.',
},
'Under IRC examples, a guard is generally required where a walking surface is more than how high above the floor or grade below?': {
  '6 inches': 'Six inches is far too low.',
  '60 inches': '60 inches is too high.',
  '10 feet': 'Ten feet is too high.',
},
'How should weather barrier and flashing laps run?': {
  'Lower layers over upper layers to seal tight': 'Reverse laps direct water behind the barrier.',
  'Side by side with no overlap at any seam': 'Seams need overlap.',
  'It does not matter if tape is used everywhere': 'Lap direction still matters with tape.',
},
'At a window head, how does the weather barrier relate to the head flashing?': {
  'The head flashing laps over the WRB above': 'That sends water behind the flashing.',
  'The head flashing goes behind the frame': 'Flashing goes over the flange, under the WRB.',
  'No head flashing is needed at windows': 'Head flashing is part of the sequence.',
},
'What is a common cause of deck collapses?': {
  'Too many screws in the deck boards': 'Extra screws do not cause collapse.',
  'Wide decking boards on the surface': 'Board width is not the issue.',
  'Painted or stained railings and posts': 'Finishes do not cause collapse.',
},
'When installing an exterior door, where should shims go?': {
  'Only at the four corners of the frame': 'Corner-only shimming lets the jamb sag.',
  'Only at the very top of the head jamb': 'Top-only shimming does not support hinges.',
  'Shims should be avoided on doors': 'Shims are standard for setting doors.',
},
'Why install a starter strip at the eaves when shingling?': {
  'To make the roof look darker from the street': 'Appearance is not the purpose.',
  'To replace the need for underlayment there': 'Underlayment is still required.',
  'To hold the gutters onto the fascia board': 'Gutters attach with hangers.',
},
'Where should roofing nails be placed in architectural shingles?': {
  'Anywhere that is easy to reach': 'Placement matters for wind resistance.',
  'Only along the very top edge': 'Nails too high miss the lower layer.',
  'Through the exposed part of each tab': 'Exposed nails leak.',
},
'What does R-value measure?': {
  'Resistance to water': 'That is water resistance.',
  'Sound blocking': 'That is STC for sound.',
  'Fire rating': 'Fire ratings are separate.',
},
'Why does air sealing matter along with insulation?': {
  'Air sealing makes insulation cost less money': 'Cost is not the reason.',
  'Insulation works best with lots of air movement': 'Air movement reduces insulation performance.',
  'Air sealing replaces the need for any insulation': 'Both are needed.',
},
'Why should drywall joints be staggered between rows?': {
  'To use up more drywall on each job': 'Staggering does not waste board.',
  'To make taping go faster on the walls': 'It is about durability, not speed.',
  'Because the code bans any straight seams': 'It is a best practice, not a ban.',
},
'Which drywall finish level is commonly used in most living spaces?': {
  'Level 0': 'Level 0 is no finishing.',
  'Level 1': 'Level 1 is fire-taping only.',
  'Level 9': 'There is no Level 9.',
},
'How do you join inside corners of baseboard for a tight fit?': {
  'Leave a gap and fill it with caulk': 'Gaps look poor and crack.',
  'Butt both pieces square into the corner': 'Square butts show gaps on profiled trim.',
  'Nail both pieces from the back side': 'Fastening method does not fix the joint.',
},
'What should you do first when installing base cabinets?': {
  'Fasten the first cabinet at the lowest point': 'Starting low forces shims that raise others.',
  'Install the countertop before the cabinets': 'Counters go on after cabinets.',
  'Set the cabinets and level them afterward': 'Level layout comes first.',
},
'Before disturbing painted surfaces in a home built before 1978, a firm must:': {
  'Sand quickly to finish before dust spreads': 'Dry sanding spreads lead dust.',
  'Only open a window for some ventilation': 'Ventilation alone is not enough.',
  'Wait until the family is home to watch': 'Containment and lead-safe practices are required.',
},
'Why check for asbestos before demolishing older materials?': {
  'Asbestos makes demolition go faster': 'It does not speed work.',
  'Asbestos is found only in new homes': 'It is found in older materials.',
  'It is required only for painting jobs': 'It applies to demolition and renovation.',
},
'What publication is a widely used guide for deck construction?': {
  "A cabinet maker's stain and finishing product catalog": 'Cabinet catalogs cover finishes.',
  "An electrician's wire color and gauge reference chart": 'Wire charts cover electrical work.',
  'The installation label printed on a shingle wrapper': 'Wrappers cover shingle installation.',
},
'In remodeling, why is a contingency added to the budget?': {
  "To pay for the crew's lunches each day": 'Contingency is not for lunches.',
  'Because codes require exactly 50 percent extra': 'No code sets a contingency percentage.',
  'To cover the cost of the final inspection fee': 'Permit fees are a separate line.',
},
'What should you do if you will be late to work?': {
  'Arrive late and explain at lunch': 'Late explanations damage trust.',
  'Skip the day and come in tomorrow': 'Missing work without notice is worse.',
  'Text a coworker to pass it along later': 'Supervisors need direct notice.',
},
'Why repeat back measurements you are given?': {
  'To show off your memory to the crew': 'It is about accuracy, not showing off.',
  'Because codes require spoken measurements': 'Codes do not require it.',
  'To slow down the crew so they can rest': 'It saves time overall.',
},
'A 25 percent markup on $10,000 of cost gives what margin?': {
  '25 percent': 'Markup and margin differ.',
  '30 percent': 'That is too high.',
  '15 percent': 'That is too low.',
},
'Which pricing method puts the risk of overruns on the contractor?': {
  'Time and materials': 'The client pays actual costs.',
  'Cost-plus with a fee': 'The client pays actual costs plus a fee.',
  'Unit price, paid per square foot measured': 'Unit price shares quantity risk.',
},
'How long does the FTC Cooling-Off Rule give buyers to cancel certain sales made at their home?': {
  'Thirty calendar days': 'Thirty days is not the federal rule.',
  'One full year': 'One year is far too long.',
  'One hour after signing': 'One hour is far too short.',
},
'Who sets contractor licensing requirements in the United States?': {
  'One federal agency for the whole country': 'There is no single federal contractor license.',
  'The national lumber dealers association': 'Trade groups do not license contractors.',
  'Each customer when they sign a contract': 'Customers cannot set licensing rules.',
},
"What does workers' compensation insurance cover?": {
  "Damage your work causes to a neighbor's house": 'That is general liability.',
  'Theft of tools from your truck at night': 'That is tool or inland marine coverage.',
  "The owner's own vacation pay each year": "Workers' comp does not pay vacation.",
},
'Misclassifying employees as independent contractors can lead to:': {
  'Lower insurance premiums': 'It can raise exposure, not lower premiums.',
  'Free building permits': 'Permits are unrelated.',
  'Faster license approval': 'Licensing boards may penalize it.',
},
"Where should you get an exam's passing score, fees and allowed references?": {
  'A social media post about the test': 'Posts may be outdated or wrong.',
  "A coworker's memory of the test": 'Memories may be outdated.',
  'A practice test from any website': 'Unofficial sites may be wrong.',
},
'On an open-book exam, a good strategy is to:': {
  'Look up every question before answering it': 'Looking up everything wastes time.',
  'Bring loose notes tucked inside the books': 'Loose notes are usually not allowed.',
  'Skip learning the index of each reference': 'Knowing the index saves time.',
},
'What is usually the first step in planning a backyard shed?': {
  'Order the shingles, siding and trim boards': 'Materials come after design.',
  'Cut all the rafters and studs to length': 'Cutting comes after planning.',
  'Paint the trim boards and the door': 'Finishing comes last.',
},
"What does finishing McLearn's carpentry course earn you?": {
  'A state contractor license': 'Licenses come from states or localities.',
  'Apprenticeship hours on record': 'Apprenticeship hours come from registered programs.',
  'An NCCER journey-level credential': 'NCCER credentials come through accredited sponsors.',
},
}
