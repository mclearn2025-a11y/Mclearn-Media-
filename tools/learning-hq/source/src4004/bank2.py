# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Health hazards'
Q = [
('Which SDS section lists exposure controls and PPE?', ['Section 8', 'Section 2', 'Section 4', 'Section 16'], 0, 'Section 8 covers exposure controls and PPE.'),
('Which signal word indicates a more severe chemical hazard?', ['Danger', 'Warning', 'Caution', 'Notice'], 0, "'Danger' is used for more severe hazards."),
("What is OSHA's construction PEL for respirable crystalline silica?", ['50 micrograms per cubic meter', '25 micrograms per cubic meter', '100 micrograms per cubic meter', '500 micrograms per cubic meter'], 0, 'The PEL is 50 µg/m³ as an 8-hour average.'),
('What is the best way to control silica dust when cutting concrete?', ['Water or vacuum dust collection at the source', 'Dry sweeping the area afterward', 'Blowing dust away with compressed air', 'Wearing a non-approved paper mask'], 0, 'Wet methods and vacuums control dust where it is made.'),
('Homes built before which year may contain lead-based paint?', ['1978', '1995', '2005', '1940'], 0, 'Lead-based paint was banned for homes in 1978.'),
("What is OSHA's construction noise PEL?", ['90 dBA over 8 hours', '70 dBA over 8 hours', '85 dBA over 1 hour', '120 dBA over 8 hours'], 0, "OSHA's construction PEL is 90 dBA with a 5-dB exchange rate."),
('What simple sign suggests noise may be loud enough to damage hearing?', ["Shouting to be heard at arm's length", 'Hearing birds in the distance', 'Hearing a radio across a room', 'Talking normally with a coworker'], 0, "Raising your voice at arm's length suggests hazardous noise."),
('What should you do for suspected heat stroke?', ['Call 911 and cool the worker fast', 'Give the worker coffee', 'Have them finish the task first', 'Wrap them in a blanket'], 0, 'Heat stroke is an emergency: call 911 and cool quickly.'),
('Why are new workers at higher risk of heat illness?', ['They are not acclimatized yet', 'They drink too much water', 'They work fewer hours', 'They wear lighter clothing'], 0, 'The body needs about 1 to 2 weeks to adapt to heat.'),
('What is the acceptable oxygen range for confined space entry?', ['19.5% to 23.5%', '10.0% to 15.0%', '25.0% to 30.0%', '15.0% to 18.0%'], 0, 'Oxygen must be between 19.5% and 23.5%.'),
('In what order should confined space air be tested?', ['Oxygen, flammables, toxics', 'Toxics, oxygen, flammables', 'Flammables, toxics, oxygen', 'Temperature, humidity, oxygen'], 0, 'Test oxygen first, then flammable gases, then toxic gases.'),
('What must a confined space attendant not do?', ['Enter the space to attempt rescue', 'Monitor the entrant', 'Summon rescue services', 'Keep unauthorized people out'], 0, 'Attendants stay outside; untrained rescuers often die.'),
]
CAT2 = 'Equipment, fire and everyday jobsite hazards'
Q2 = [
('Where does PPE fall in the hierarchy of controls?', ['Last', 'First', 'Second', 'Third'], 0, 'PPE is the last line of defense.'),
('Safety eyewear should be marked:', ['ANSI Z87.1', 'ASTM F2413', 'ANSI Z89.1', 'UL 94'], 0, 'Z87.1 is the eye and face protection standard.'),
('How should you choose chemical-resistant gloves?', ["Check the SDS and the glove maker's chart", 'Pick the thickest pair available', 'Use leather gloves for everything', 'Use any work glove on hand'], 0, 'Different glove materials resist different chemicals.'),
('Before changing a saw blade, you should:', ['Disconnect the power source', 'Hold the trigger lightly', 'Keep the saw plugged in', 'Remove the guard permanently'], 0, 'Disconnect tools before changing accessories.'),
('Which nail gun trigger do NIOSH and OSHA recommend?', ['Full sequential trigger', 'Contact (bump) trigger', 'Single actuation bump', 'A trigger with the safety removed'], 0, 'Full sequential triggers reduce accidental firing.'),
('What does PASS stand for when using an extinguisher?', ['Pull, Aim, Squeeze, Sweep', 'Point, Activate, Spray, Stop', 'Push, Aim, Shake, Spray', 'Pull, Activate, Stand, Spray'], 0, 'PASS: Pull the pin, Aim at the base, Squeeze, Sweep.'),
('How far apart must stored oxygen and fuel gas cylinders be?', ['20 feet, or a 5-foot fire-rated barrier', '5 feet, with no barrier needed', '2 feet if both are chained', 'Side by side if both are capped'], 0, 'Separate by 20 feet or a noncombustible barrier 5 feet high with a half-hour rating.'),
("How long must a fire watch stay after hot work under OSHA's general rule?", ['At least 30 minutes', 'At least 5 minutes', 'Until lunch', 'Not at all after work ends'], 0, 'A fire watch stays at least 30 minutes after hot work ends.'),
('Which extinguisher class is for flammable liquids?', ['Class B', 'Class A', 'Class D', 'Class K'], 0, 'Class B covers flammable liquids and gases.'),
('How far from a floor opening must materials be stored inside a building?', ['At least 6 feet', 'At least 1 foot', 'At least 2 feet', 'At least 3 feet'], 0, 'Materials must be at least 6 feet from hoistways and floor openings.'),
('Debris dropped more than 20 feet outside a building must go through:', ['An enclosed chute', 'An open window', 'A stairwell', 'The elevator shaft'], 0, 'Enclosed chutes prevent falling debris.'),
('What must OSHA-required drinking water on a jobsite include?', ['Single-use cups or a fountain', 'One shared cup for the crew', 'Water from any hose', 'Bottles workers bring from home'], 0, 'Potable water with single-use cups or fountains is required; common cups are prohibited.'),
]
CAT3 = 'Supervising safety and your capstone'
Q3 = [
('What two things define an OSHA competent person?', ['Can identify hazards and has authority to fix them', 'Has a college degree and a state license', 'Has worked there longest and is the oldest', 'Holds an OSHA 30 card and owns a truck'], 0, 'A competent person has the knowledge and the authority to correct hazards promptly.'),
('Which employer on a multi-employer site has general supervisory authority?', ['Controlling employer', 'Exposing employer', 'Creating employer', 'Correcting employer'], 0, 'The controlling employer, often the general contractor, has site-wide authority.'),
('Within how many working days can an employer contest an OSHA citation?', ['15', '5', '30', '90'], 0, 'A notice of contest must be filed within 15 working days.'),
("Which is OSHA's top inspection priority?", ['Imminent danger', 'Follow-up inspections', 'Programmed inspections', 'Referrals from the media'], 0, 'Imminent danger situations come first.'),
('When must the OSHA Form 300A summary be posted?', ['February 1 to April 30', 'January 1 to March 31', 'All of December', 'July 1 to September 30'], 0, 'Post the 300A from February 1 to April 30.'),
('How long must OSHA injury and illness records be kept?', ['5 years', '1 year', '6 months', '30 days'], 0, 'Part 1904 records are kept for five years.'),
('What is the maximum 2026 penalty for a willful or repeat violation?', ['$165,514', '$16,550', '$1,000', '$5,000,000'], 0, 'OSHA kept 2026 maximums at the 2025 level of $165,514.'),
('What is a near miss?', ['A close call where nobody was hurt', 'An injury that needed hospital care', 'A citation that OSHA withdrew later', 'A toolbox talk the crew missed'], 0, 'Near misses are warnings worth investigating.'),
("If an investigation's only fix is 'be more careful,' it likely:", ['Stopped before finding the root cause', 'Found the true root cause', 'Should be closed immediately', 'Followed the hierarchy of controls'], 0, 'Root causes are usually system problems, not just worker error.'),
('Injury rates are an example of:', ['A lagging indicator', 'A leading indicator', 'A root cause', 'A corrective action'], 0, 'They measure harm after it happens.'),
('What number can a worker call or text in a mental health crisis?', ['988', '411', '311', '811'], 0, '988 is the Suicide and Crisis Lifeline.'),
('A site-specific safety plan differs from a company safety manual because it:', ["Applies policies to one project's hazards and people", "Covers all of a company's projects", "Replaces OSHA's construction regulations", 'Is written after the job has ended'], 0, 'Site-specific plans focus on one project.'),
]
