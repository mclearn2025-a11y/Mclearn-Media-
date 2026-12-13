# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'The plumbing trade, safety and the codes'
Q = [
('Who issues the license that lets a plumber work for the public?', ['A state or local licensing authority', 'The plumbing supply house', 'A fixture manufacturer', 'Any completed online course'], 0, 'Licenses come from state boards or local agencies after required experience and an exam.'),
('An apprentice wants to know how many hours the journeyman exam requires. Where should they look?', ["Their state or local board's official rules", "A coworker's memory of the rules", 'A national average from a blog', 'The label on a water heater'], 0, "Requirements differ by jurisdiction, so the board's own rules are the source."),
('At what depth does OSHA generally require a protective system in a trench?', ['5 feet or deeper', '2 feet or deeper', '12 feet or deeper', 'Only past 25 feet'], 0, 'Trenches 5 feet deep or more need sloping, benching, shoring or a shield unless in stable rock.'),
('How far back from a trench edge must spoil piles be kept?', ['At least 2 feet', 'At least 6 inches', 'Right at the edge', 'At least 50 feet'], 0, 'OSHA requires spoil and equipment at least 2 feet from the edge.'),
('Why is relying on smell to detect hydrogen sulfide dangerous?', ['High levels deaden the sense of smell', 'It has no odor at any level', 'It smells like fresh flowers', 'It only exists above ground'], 0, 'Hydrogen sulfide smells of rotten eggs at low levels but can paralyze smell at higher levels.'),
('Which organization publishes the International Plumbing Code?', ['The International Code Council', 'IAPMO', 'The EPA', 'The National Fire Protection Association'], 0, 'The ICC publishes the IPC along with the IRC and IFGC.'),
('Who interprets and enforces the plumbing code on a job?', ['The authority having jurisdiction', 'The fixture manufacturer', 'The homeowner', "The plumber's supplier"], 0, 'The AHJ, usually the plumbing inspector, enforces and interprets the adopted code.'),
('Which standard covers health effects of products that contact drinking water?', ['NSF/ANSI/CAN 61', 'NFPA 70', 'ASTM A36', 'ANSI Z358.1'], 0, 'NSF/ANSI/CAN 61 addresses health effects of drinking water system components.'),
('How is PVC drain pipe normally joined?', ['Primer and solvent cement', 'Lead and oakum joints', 'Soldering with a torch', 'Threaded joints with tape'], 0, 'PVC DWV joints are primed and solvent-cemented.'),
('What does a dielectric fitting prevent where copper meets steel?', ['Galvanic corrosion', 'Water hammer', 'Trap seal loss', 'Freezing'], 0, 'Separating dissimilar metals prevents galvanic corrosion.'),
('A 32-foot drain runs at ¼ inch per foot. What is the total fall?', ['8 inches', '4 inches', '16 inches', '32 inches'], 0, '32 × 0.25 = 8 inches.'),
('A 12-inch offset uses two 45-degree fittings. What is the travel?', ['About 16.97 inches', 'About 12.00 inches', 'About 31.36 inches', 'About 5.20 inches'], 0, 'Travel = 12 × 1.414 ≈ 16.97 inches.'),
]
CAT2 = 'Water supply and distribution'
Q2 = [
('Above what static pressure do codes commonly require a pressure-reducing valve?', ['80 psi', '40 psi', '120 psi', '20 psi'], 0, 'A PRV is commonly required when static pressure exceeds 80 psi.'),
('Why does a private well system need a pressure tank?', ['So the pump does not start at every faucet use', 'To heat the water before use', 'To remove lead from the water', 'To block sewer gas from fixtures'], 0, 'The tank stores water under pressure and prevents short cycling of the pump.'),
('About how much pressure is lost for each foot water rises?', ['0.433 psi', '2.31 psi', '1.414 psi', '7.48 psi'], 0, 'Each foot of elevation costs about 0.433 psi.'),
('What device absorbs heated water expansion in a closed system?', ['A thermal expansion tank', 'A water hammer arrestor', 'A sediment trap', 'A trap primer'], 0, 'An expansion tank with an air charge takes up the extra volume.'),
('A washing machine causes a bang when it stops filling. What is the likely fix?', ['Listed water hammer arrestors', 'A larger drain standpipe', 'A new T&P relief valve', 'A deeper trap seal'], 0, 'Quick-closing solenoid valves cause water hammer; arrestors absorb the surge.'),
('What do residential T&P relief valves commonly open at?', ['150 psi or 210°F', '50 psi or 120°F', '80 psi or 140°F', '300 psi or 250°F'], 0, 'Common residential ratings are 150 psi and 210°F.'),
('What must never be installed in a T&P discharge pipe?', ['A valve or a cap', "Pipe the valve's size", 'A downhill slope', 'A visible end point'], 0, 'Nothing may block the relief path; valves and caps defeat the safety device.'),
('What water heater setting do DOE and CPSC suggest for homes?', ['About 120°F', 'About 160°F', 'About 90°F', 'About 200°F'], 0, 'About 120°F balances scald safety and energy use.'),
('Which backflow protection is the most reliable?', ['An air gap', 'A single check valve', 'A dual check valve', 'A hose vacuum breaker'], 0, 'A physical air gap cannot be bridged by backflow.'),
('Which device protects against backpressure and backsiphonage for high hazards?', ['A reduced pressure zone assembly', 'An atmospheric vacuum breaker', 'A pressure vacuum breaker', 'A hose bibb vacuum breaker'], 0, 'RPZ assemblies protect against both types of backflow for high hazards.'),
('What has been the federal lead limit for wetted surfaces since January 2014?', ['0.25 percent weighted average', '8 percent', '2 percent', '0.5 percent'], 0, 'The Reduction of Lead in Drinking Water Act set 0.25 percent weighted average.'),
('In what range does Legionella grow best, according to CDC?', ['About 77°F to 113°F', 'About 32°F to 50°F', 'About 140°F to 160°F', 'Only above 200°F'], 0, 'Warm water between about 77 and 113°F favors Legionella.'),
]
CAT3 = 'Drainage, waste and vent systems'
Q3 = [
('What is the main job of a trap?', ['Hold a water seal that blocks sewer gas', 'Filter solids out of wastewater', 'Raise pressure inside the drain', 'Measure flow to the sewer'], 0, "The trap's water seal stops sewer gas while letting waste pass."),
('What trap seal depth do codes commonly require?', ['At least 2 and at most 4 inches', 'At least 6 and at most 8 inches', 'Exactly ½ inch', 'Any depth the plumber likes'], 0, 'A 2- to 4-inch seal is the common code requirement.'),
('Why are S-traps prohibited?', ['They siphon their own seal', 'They cost more than P-traps', 'They are too hard to install', 'They make sinks drain too slowly'], 0, 'The downward outlet lets the trap self-siphon.'),
('What do drainage fixture units represent?', ["A fixture's load on the drainage system", "A fixture's water supply pressure", "The trap arm's total length", "The sewer's depth below grade"], 0, 'DFUs measure drainage load and are used to size drains.'),
('What is the rule on drain size in the direction of flow?', ['It must not be reduced', 'It must reduce at each fitting', 'It may reduce after a toilet', 'It must double every 10 feet'], 0, 'Drains may not get smaller downstream.'),
('In the IPC example table, what minimum slope applies to drains 2½ inches and smaller?', ['¼ inch per foot', '1/16 inch per foot', '1 inch per foot', 'No slope required'], 0, 'Small drains need ¼ inch per foot in the IPC example table.'),
('Where must a horizontal dry vent connect to a horizontal drain?', ["Above the drain's center line", "Below the drain's center line", 'At the very bottom of the pipe', 'Anywhere around the pipe'], 0, 'Taking off above the center line keeps waste out of the vent.'),
('What can an air admittance valve not do?', ['Relieve positive pressure', 'Admit air under suction', 'Close to hold in sewer gas', 'Protect trap seals from siphoning'], 0, 'AAVs only open inward; an open vent is still needed for positive pressure.'),
('A toilet bubbles when the tub drains. What should you suspect first?', ['A blocked or inadequate vent', 'A water heater set too hot', 'A failed pressure-reducing valve', 'A clogged faucet aerator'], 0, 'Pressure changes pulling air through traps point to venting problems.'),
('Where are cleanouts commonly required?', ['At stack bases and direction changes', 'Only at the kitchen sink', 'Only on the roof vents', 'Nowhere in modern homes'], 0, 'Codes require cleanouts at stack bases, major direction changes and intervals.'),
('How often does EPA advise having a septic system inspected?', ['At least every three years', 'Every month', 'Only after a backup', 'Every 25 years'], 0, 'EPA advises inspection at least every three years and pumping typically every three to five.'),
('Where should a sump pump handling groundwater usually discharge?', ['Outdoors or to storm drainage', 'Into the sanitary sewer', 'Into the water heater drain', 'Into a kitchen sink trap'], 0, 'Clear water overloads sanitary sewers, so most cities require outdoor or storm discharge.'),
]
