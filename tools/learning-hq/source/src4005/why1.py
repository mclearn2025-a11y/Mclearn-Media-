# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'What was the BLS median annual wage for carpenters in May 2025?': {
  'About $28,000': 'That is far below the carpenter median.',
  'About $140,000': 'That is well above what BLS reports for carpenters.',
  'About $95,500': 'That is above the carpenter median.',
},
'How does a registered apprenticeship usually train carpenters?': {
  'Online videos alone, with no work on any job site': 'Apprenticeships include supervised work, not just videos.',
  'A single weekend class that ends with a state license': 'No weekend class grants a license.',
  'Unpaid labor for several years before any classes start': 'Registered apprentices are paid and take classes during the program.',
},
"Does finishing McLearn's carpentry course give you NCCER credentials?": {
  'Yes; McLearn issues NCCER wallet cards to finishers': 'McLearn does not issue NCCER cards.',
  'Yes, but only if you pass the McLearn final test': "Passing McLearn's test does not create NCCER credentials.",
  'Yes; the McLearn record replaces NCCER testing': 'A McLearn record does not replace NCCER assessments.',
},
'What PPE protects against flying chips when cutting wood?': {
  'Regular prescription eyeglasses or sunglasses': 'Ordinary glasses are not impact-rated unless marked.',
  'A baseball cap pulled low over the forehead': 'A cap does not protect the eyes.',
  'Leather work gloves with no eye protection': 'Gloves protect hands, not eyes.',
},
'What is kickback on a circular or table saw?': {
  'A rebate a supplier pays for buying many saw blades': 'That is a financial term, not a saw hazard.',
  'The normal vibration felt during any straight cut': 'Vibration is normal; kickback is a sudden dangerous reaction.',
  'A tool that has been returned to the rental store': 'Returning a tool has nothing to do with kickback.',
},
'Why are GFCIs or an assured grounding program used with portable power tools on job sites?': {
  'To make the tools run faster on long cords': 'GFCIs do not change tool speed.',
  'To lower the price of the electric bill': 'Their purpose is shock protection, not saving energy.',
  'To keep the saw blades from getting dull': 'Ground-fault protection does not affect blade sharpness.',
},
'Which tool is best for checking that a wall is plumb?': {
  'A speed square laid flat on the top plate': 'A speed square checks angles, not vertical.',
  'A chalk line snapped along the subfloor': 'A chalk line marks straight lines on a surface.',
  'A tape measure hooked on the bottom plate': 'A tape measures length, not plumb.',
},
"When should a power tool's guard be removed to speed up work?": {
  'When the carpenter is very experienced': 'Experience does not make an unguarded blade safe.',
  'When cutting short pieces of lumber': 'Short pieces are especially risky without guards.',
  'Whenever the job is behind schedule': 'Schedule pressure never justifies removing guards.',
},
'What does the grade stamp on a piece of lumber tell you?': {
  'The exact price it sold for at the lumber yard': 'Prices are not stamped on lumber.',
  'The name of the carpenter who will install it': 'Stamps identify the mill, not the installer.',
  'The date the board must be used before it spoils': 'Lumber does not carry a use-by date.',
},
'Nominal 2x4 lumber actually measures about:': {
  '2 by 4 inches exactly': 'Nominal sizes are not actual sizes.',
  '1 3/4 by 3 3/4 inches': 'That is not the standard dressed size.',
  '2 1/2 by 4 1/2 inches': 'Dressed lumber is smaller, not larger, than nominal.',
},
'Why is pressure-treated lumber used for sill plates on concrete?': {
  'It is lighter and easier to carry than other lumber': 'Treated lumber is often heavier when wet.',
  'It needs no fasteners because it bonds to concrete': 'It still needs anchor bolts or straps.',
  'It is the cheapest lumber in every store across the country': 'Cost is not the reason; decay resistance is.',
},
'What fasteners should be used with modern pressure-treated lumber?': {
  'Plain uncoated steel nails meant for indoor use': 'Plain steel corrodes in treated wood.',
  'Any fastener left over from earlier projects': 'Leftovers may not be rated for treated wood.',
  'Aluminum nails because they never corrode': 'Aluminum can corrode in contact with copper-based treatments.',
},
'What is 3/8 + 5/16?': {
  '8/24': 'You cannot add numerators and denominators separately.',
  '1/2': '1/2 = 8/16, which is too small.',
  '15/16': '15/16 is too large.',
},
'Which measurements form a right angle using the 3-4-5 method?': {
  '6, 8 and 12 feet': '12 is not the right diagonal for 6 and 8.',
  '3, 5 and 7 feet': '3-5-7 does not make a right triangle.',
  '4, 4 and 6 feet': '4-4-6 does not make a right triangle.',
},
'How many board feet are in one 2x6 that is 12 feet long?': {
  '6 board feet': 'That divides by 12 twice.',
  '24 board feet': 'That forgets to divide by 12 correctly.',
  '144 board feet': '144 is the numerator before dividing by 12.',
},
'How many cubic yards of concrete fill a slab 10 ft by 10 ft by 4 in thick (before waste)?': {
  'About 33 cubic yards': '33 is cubic feet, not yards.',
  'About 3.7 cubic yards': 'That forgets to convert 4 inches to feet correctly.',
  'About 0.4 cubic yards': 'That is too small for 33 cubic feet.',
},
'How do you check that a rectangular layout is square?': {
  'Measure one side and assume the rest match': 'One side tells you nothing about the angles.',
  'Look at it from a distance and judge by eye': 'Eyeballing misses small errors.',
  'Check that two adjacent sides are the same': 'Adjacent sides of a rectangle can differ and still be square.',
},
'On a floor plan drawn at 1/4 inch = 1 foot, a wall measuring 3 inches on paper is how long?': {
  '3 feet': 'That ignores the scale.',
  '4 feet': 'That uses the wrong ratio.',
  '48 feet': 'That multiplies by 16 instead of 4.',
},
'What does a detail marker like 3/A-501 mean?': {
  'Three copies of sheet A-501 are needed': 'It is not a copy count.',
  'The wall is 3 feet 5 inches tall': 'It is a reference, not a dimension.',
  'The 501st revision of drawing number 3': 'It does not indicate a revision.',
},
'Who decides which edition of the building code applies to your job?': {
  'The carpenter who is framing the walls': 'Carpenters follow the adopted code but do not choose it.',
  'The lumber yard that supplies materials': 'Suppliers do not set code editions.',
  'The homeowner, who can pick any edition': 'Owners must follow the adopted code.',
},
'Why do inspections happen before walls are closed in?': {
  'So the drywall crew can rest while they wait': 'Rest is not the purpose.',
  'So the owner can choose paint colors for each room': 'Paint selection is unrelated.',
  'So the builder can skip a final inspection later on': 'Final inspections are still required.',
},
'What is an RFI on a construction project?': {
  'A receipt for installing a new window unit': 'It is not a receipt.',
  'A required fire inspection on every floor': 'It is not a fire inspection.',
  'A reduced-fee invoice from the supplier': 'It is not an invoice.',
},
'What are batter boards used for?': {
  'Mixing small batches of mortar or grout by hand on site': 'Mortar is mixed in a tub or mixer.',
  'Protecting finished hardwood floors during a remodel job': 'Floor protection is different material.',
  'Supporting the wooden forms for a poured concrete stair': 'Stair forms are built separately.',
},
"What does a builder's level or laser level help establish?": {
  'The moisture content inside framing lumber': 'Moisture meters measure moisture.',
  'The exact weight of a load being lifted': 'Load weight comes from charts or scales.',
  'The voltage on a temporary power circuit': 'A voltage tester measures voltage.',
},
'Why must footings extend below the frost line in cold climates?': {
  'To keep the concrete from drying out too fast': 'Curing is controlled differently.',
  'To make the building look taller from the street': 'Footing depth is not about appearance.',
  'To save concrete compared with shallow footings': 'Deeper footings usually use more concrete.',
},
'About how long does typical concrete take to reach its design strength?': {
  'About 28 minutes': 'Concrete is barely set after minutes.',
  'About 2 hours': 'Two hours is far too short.',
  'About 2 years': 'Design strength is reached long before two years.',
},
'Why keep new concrete moist while it cures?': {
  'Moisture makes the surface easier to paint': 'Painting is not the reason.',
  'Wet concrete weighs less and is easier to lift': 'Lifting has nothing to do with curing.',
  'Water keeps insects from nesting in the slab': 'Insects are not the concern.',
},
'What does rebar do in concrete?': {
  'Makes concrete set faster in cold weather': 'Accelerators affect set time, not rebar.',
  'Keeps moisture from reaching the forms': 'Rebar does not block moisture.',
  'Replaces the need for footings entirely': 'Reinforced slabs and walls still need footings where required.',
},
'What should you do if wet concrete gets on your skin?': {
  'Leave it until the end of the shift': 'Waiting allows burns to develop.',
  'Wipe it on your clothes and keep working': 'Wiping on clothes spreads it.',
  'Cover it with a bandage and ignore it': 'Covering traps it against the skin.',
},
'What connects a sill plate to the foundation in typical construction?': {
  'Construction adhesive and nothing else': 'Adhesive alone is not code anchorage.',
  'A few finish nails driven into the concrete': 'Finish nails cannot anchor a sill.',
  'The weight of the house holding it down': 'Weight alone does not resist wind or seismic forces.',
},
'Why install a sill gasket or capillary break under the sill plate?': {
  'To raise the house for a better street view': 'It is too thin to change height meaningfully.',
  'To make the anchor bolts easier to tighten': 'It does not affect bolt tightening.',
  'To replace the need for treated lumber': 'Treated or decay-resistant wood is still required.',
},
'Which way should the crown of a floor joist face?': {
  'Down, so it rests flat on the beam': 'Crown down makes floors sag more.',
  'Sideways, toward the nearest wall': 'Sideways is not standard.',
  'It does not matter in any situation': 'Crown direction affects how flat the floor stays.',
},
'What is the main job of joist hangers?': {
  'To hang tools from the ceiling while working': 'They are structural connectors, not tool hooks.',
  'To keep the subfloor from squeaking under foot': 'Squeaks are addressed by adhesive and fastening.',
  'To hold insulation between the floor joists': 'Insulation supports are different products.',
},
'What helps prevent squeaky subfloors?': {
  'Fewer fasteners so the panels can move freely': 'Fewer fasteners increase movement.',
  'Wetting the panels before installing them': 'Wet panels can swell and buckle.',
  'Installing panels with no gaps between them': 'Panels need small expansion gaps.',
},
'When rigging a load, who should give crane signals?': {
  'Anyone near the load who sees a problem only': 'Anyone may give an emergency stop, but normal signals come from the signal person.',
  "The operator's supervisor from the office": 'The signal person must be able to see the load and operator.',
  'Each worker on the crew, taking turns': 'Multiple signalers cause confusion.',
},
'What is a tag line used for when lifting materials?': {
  'Labeling materials for delivery to the site': 'Labels are different from tag lines.',
  'Measuring the weight of the load being lifted': 'Weight comes from charts or load indicators.',
  "Tying the load directly to the worker's harness": 'Never tie a load to your harness.',
},
}
