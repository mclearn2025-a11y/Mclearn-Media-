# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'Who issues the license that lets a plumber work for the public?': {
  'The plumbing supply house': 'Supply houses sell materials; they cannot license anyone.',
  'A fixture manufacturer': 'Manufacturers certify products, not plumbers.',
  'Any completed online course': 'Courses prepare you; they do not license you.',
},
'An apprentice wants to know how many hours the journeyman exam requires. Where should they look?': {
  "A coworker's memory of the rules": 'Memories are often outdated or from another state.',
  'A national average from a blog': "National averages do not set your state's requirement.",
  'The label on a water heater': 'Product labels say nothing about licensing.',
},
'At what depth does OSHA generally require a protective system in a trench?': {
  '2 feet or deeper': 'Two feet is too shallow for the general rule, though a competent person may still require protection.',
  '12 feet or deeper': 'Waiting until 12 feet leaves workers unprotected in deadly trenches.',
  'Only past 25 feet': 'Twenty feet is where an engineer must design the system, not where protection starts.',
},
'How far back from a trench edge must spoil piles be kept?': {
  'At least 6 inches': 'Six inches lets soil roll back in and overload the wall.',
  'Right at the edge': 'Piling at the edge adds weight that can collapse the trench.',
  'At least 50 feet': 'Fifty feet is far beyond the rule and impractical.',
},
'Why is relying on smell to detect hydrogen sulfide dangerous?': {
  'It has no odor at any level': 'It does have a rotten egg odor at low levels.',
  'It smells like fresh flowers': 'Its odor is rotten eggs, not flowers.',
  'It only exists above ground': 'It collects in sewers, manholes and pits below ground.',
},
'Which organization publishes the International Plumbing Code?': {
  'IAPMO': 'IAPMO publishes the Uniform Plumbing Code.',
  'The EPA': 'EPA writes federal regulations, not model plumbing codes.',
  'The National Fire Protection Association': 'NFPA publishes codes such as NFPA 54 and NFPA 70.',
},
'Who interprets and enforces the plumbing code on a job?': {
  'The fixture manufacturer': 'Manufacturers write installation instructions but do not enforce code.',
  'The homeowner': 'Homeowners cannot waive or interpret code requirements.',
  "The plumber's supplier": 'Suppliers have no code authority.',
},
'Which standard covers health effects of products that contact drinking water?': {
  'NFPA 70': 'NFPA 70 is the National Electrical Code.',
  'ASTM A36': 'ASTM A36 is a structural steel specification.',
  'ANSI Z358.1': 'ANSI Z358.1 covers emergency eyewash and shower equipment.',
},
'How is PVC drain pipe normally joined?': {
  'Lead and oakum joints': 'Lead and oakum joined old hub-and-spigot cast iron.',
  'Soldering with a torch': 'Soldering is for copper, not plastic.',
  'Threaded joints with tape': 'DWV PVC is solvent-welded, not threaded with tape.',
},
'What does a dielectric fitting prevent where copper meets steel?': {
  'Water hammer': 'Water hammer is controlled by arrestors and velocity.',
  'Trap seal loss': 'Trap seals are a drainage issue.',
  'Freezing': 'Freezing is prevented with insulation and routing.',
},
'A 32-foot drain runs at ¼ inch per foot. What is the total fall?': {
  '4 inches': 'Four inches would be ⅛ inch per foot.',
  '16 inches': 'Sixteen inches would be ½ inch per foot.',
  '32 inches': 'Thirty-two inches would be 1 inch per foot.',
},
'A 12-inch offset uses two 45-degree fittings. What is the travel?': {
  'About 12.00 inches': 'That is the offset itself, not the diagonal travel.',
  'About 31.36 inches': 'That uses the 22½-degree constant, 2.613.',
  'About 5.20 inches': 'That is the offset times 0.433, the head constant.',
},
'Above what static pressure do codes commonly require a pressure-reducing valve?': {
  '40 psi': 'Forty psi is a normal, comfortable pressure.',
  '120 psi': 'Waiting until 120 psi would stress fixtures and heaters.',
  '20 psi': 'Twenty psi is low, not high, pressure.',
},
'Why does a private well system need a pressure tank?': {
  'To heat the water before use': 'Water heaters, not pressure tanks, heat water.',
  'To remove lead from the water': 'Pressure tanks do not treat water.',
  'To block sewer gas from fixtures': 'Traps, not pressure tanks, block sewer gas.',
},
'About how much pressure is lost for each foot water rises?': {
  '2.31 psi': '2.31 is feet of head per psi, the inverse.',
  '1.414 psi': '1.414 is the 45-degree offset constant.',
  '7.48 psi': '7.48 is gallons per cubic foot.',
},
'What device absorbs heated water expansion in a closed system?': {
  'A water hammer arrestor': 'Arrestors absorb surges from quick-closing valves.',
  'A sediment trap': 'Sediment traps catch debris in gas lines.',
  'A trap primer': 'Trap primers refill drain traps.',
},
'A washing machine causes a bang when it stops filling. What is the likely fix?': {
  'A larger drain standpipe': 'Drain size does not affect supply-side hammer.',
  'A new T&P relief valve': 'The T&P valve protects the water heater, not against hammer.',
  'A deeper trap seal': 'Trap depth is a drainage issue.',
},
'What do residential T&P relief valves commonly open at?': {
  '50 psi or 120°F': 'Those values are normal operating conditions.',
  '80 psi or 140°F': 'Those values are below common relief settings.',
  '300 psi or 250°F': 'Those values exceed common residential ratings.',
},
'What must never be installed in a T&P discharge pipe?': {
  "Pipe the valve's size": 'The pipe must be the full size of the valve outlet.',
  'A downhill slope': 'The pipe must slope to drain.',
  'A visible end point': 'Discharge must be visible so problems are noticed.',
},
'What water heater setting do DOE and CPSC suggest for homes?': {
  'About 160°F': '160°F can scald in about a second.',
  'About 90°F': '90°F is in the range where Legionella grows.',
  'About 200°F': '200°F is near the relief valve setting and extremely dangerous.',
},
'Which backflow protection is the most reliable?': {
  'A single check valve': 'A single check can fail and is not health-hazard protection.',
  'A dual check valve': 'Dual checks are low-hazard residential devices.',
  'A hose vacuum breaker': 'Hose vacuum breakers protect only against backsiphonage at hoses.',
},
'Which device protects against backpressure and backsiphonage for high hazards?': {
  'An atmospheric vacuum breaker': 'AVBs protect against backsiphonage only.',
  'A pressure vacuum breaker': 'PVBs protect against backsiphonage only.',
  'A hose bibb vacuum breaker': 'Hose vacuum breakers protect hoses against backsiphonage only.',
},
'What has been the federal lead limit for wetted surfaces since January 2014?': {
  '8 percent': 'Eight percent was the older limit for pipes and fittings.',
  '2 percent': 'Two percent was never the federal limit.',
  '0.5 percent': 'One-half percent is not the federal definition.',
},
'In what range does Legionella grow best, according to CDC?': {
  'About 32°F to 50°F': 'Cold water slows its growth.',
  'About 140°F to 160°F': 'Hot water at 140°F and up helps control it.',
  'Only above 200°F': 'It does not grow in near-boiling water.',
},
'What is the main job of a trap?': {
  'Filter solids out of wastewater': 'Traps do not filter waste.',
  'Raise pressure inside the drain': 'Drains run at atmospheric pressure, not raised pressure.',
  'Measure flow to the sewer': 'Traps do not measure anything.',
},
'What trap seal depth do codes commonly require?': {
  'At least 6 and at most 8 inches': 'Seals that deep hold debris and are not standard.',
  'Exactly ½ inch': 'Half an inch would evaporate or siphon quickly.',
  'Any depth the plumber likes': 'Codes set seal depth; it is not a matter of taste.',
},
'Why are S-traps prohibited?': {
  'They cost more than P-traps': "Price is not the code's reason.",
  'They are too hard to install': 'Ease of installation is not the reason.',
  'They make sinks drain too slowly': 'The problem is seal loss, not slow drainage.',
},
'What do drainage fixture units represent?': {
  "A fixture's water supply pressure": 'Supply demand uses water supply fixture units.',
  "The trap arm's total length": 'Trap arm length has its own table.',
  "The sewer's depth below grade": 'Depth is set by slope and elevation, not DFUs.',
},
'What is the rule on drain size in the direction of flow?': {
  'It must reduce at each fitting': 'Reducing at fittings would create clogs.',
  'It may reduce after a toilet': 'No such exception exists for toilets.',
  'It must double every 10 feet': 'No code requires doubling sizes.',
},
'In the IPC example table, what minimum slope applies to drains 2½ inches and smaller?': {
  '1/16 inch per foot': '1/16 inch per foot applies to 8-inch and larger pipe.',
  '1 inch per foot': 'One inch per foot is far steeper than the minimum.',
  'No slope required': 'Drains must slope so waste flows.',
},
'Where must a horizontal dry vent connect to a horizontal drain?': {
  "Below the drain's center line": 'A low connection fills the vent with waste.',
  'At the very bottom of the pipe': 'A bottom connection would act as a drain, not a vent.',
  'Anywhere around the pipe': 'Codes restrict where vents connect.',
},
'What can an air admittance valve not do?': {
  'Admit air under suction': 'Admitting air is exactly what an AAV does.',
  'Close to hold in sewer gas': 'AAVs close to keep gas in.',
  'Protect trap seals from siphoning': 'They do protect seals from siphonage.',
},
'A toilet bubbles when the tub drains. What should you suspect first?': {
  'A water heater set too hot': 'Water heater temperature does not affect drain air pressure.',
  'A failed pressure-reducing valve': 'A PRV is on the supply side.',
  'A clogged faucet aerator': 'Aerators affect faucet flow, not drains.',
},
'Where are cleanouts commonly required?': {
  'Only at the kitchen sink': 'One location is not enough for rodding the system.',
  'Only on the roof vents': 'Roof vents are not cleanouts under the code.',
  'Nowhere in modern homes': 'Modern codes still require cleanouts.',
},
'How often does EPA advise having a septic system inspected?': {
  'Every month': 'Monthly inspections are unnecessary.',
  'Only after a backup': 'Waiting for a backup risks failure and contamination.',
  'Every 25 years': 'Twenty-five years is far too long.',
},
'Where should a sump pump handling groundwater usually discharge?': {
  'Into the sanitary sewer': 'Many cities prohibit sump connections to sanitary sewers.',
  'Into the water heater drain': 'Water heater drains are not receptors for pumps.',
  'Into a kitchen sink trap': 'A kitchen trap is not an approved receptor for sump discharge.',
},
}
