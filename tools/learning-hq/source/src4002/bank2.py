# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Fixtures, appliances and fuel gas'
Q = [
('What is the federal maximum flush volume for new toilets?', ['1.6 gallons per flush', '3.5 gallons per flush', '0.8 gallons per flush', '5.0 gallons per flush'], 0, 'Federal law limits new toilets to 1.6 gpf.'),
('What is the WaterSense limit for a toilet?', ['1.28 gallons per flush', '1.6 gallons per flush', '2.0 gallons per flush', '0.5 gallons per flush'], 0, 'WaterSense toilets use 1.28 gpf or less and must pass a flush test.'),
('What is the WaterSense limit for showerheads?', ['2.0 gallons per minute', '2.5 gallons per minute', '3.0 gallons per minute', '1.0 gallons per minute'], 0, 'WaterSense showerheads flow 2.0 gpm or less.'),
('What is the most common toilet rough-in distance?', ['12 inches', '6 inches', '18 inches', '24 inches'], 0, 'Most toilets use a 12-inch rough-in from the finished wall.'),
('Facing a fixture, which side is the hot water supply on?', ['The left side', 'The right side', 'Either side', 'Behind the fixture'], 0, 'Hot is on the left and cold on the right.'),
('Why is a shower pan liner flood-tested before tile?', ['To prove it holds water', 'To clean the drain body', 'To cure the thinset', 'To test the shower valve'], 0, 'The test proves the membrane is watertight before it is covered.'),
('Which fuel gas is heavier than air?', ['Propane', 'Natural gas', 'Methane', 'Hydrogen'], 0, 'Propane sinks and collects in low areas like basements.'),
('What should you never use to look for a gas leak?', ['An open flame', 'A leak detection solution', 'An electronic gas detector', 'A listed bubble spray'], 0, 'A flame can ignite leaking gas.'),
('Which gas sizing method uses the length to the farthest appliance?', ['The longest length method', 'The fixture unit method', 'The drainage unit method', 'The hydraulic jump method'], 0, 'The longest length method sizes every section from that row of the table.'),
('Under the 2010 ADA Standards, what is the maximum height of an accessible lavatory rim?', ['34 inches', '30 inches', '38 inches', '42 inches'], 0, 'Accessible lavatories have a rim or counter no higher than 34 inches.'),
('What is the seat height range for an accessible toilet?', ['17 to 19 inches', '12 to 14 inches', '21 to 23 inches', 'Any height is acceptable'], 0, 'The 2010 ADA Standards set 17 to 19 inches.'),
('Which inspection happens before a slab is poured?', ['The underground inspection', 'The final inspection', 'The trim inspection', 'The insulation inspection'], 0, 'Under-slab piping is tested and inspected before concrete covers it.'),
]
CAT2 = 'Service, repair and troubleshooting'
Q2 = [
('What is the first step when diagnosing a service complaint?', ['Verify the complaint yourself', 'Replace the most likely part', 'Give the customer a price', 'Call the parts supplier'], 0, 'Confirm the problem before testing or replacing anything.'),
('Only one upstairs bathroom has low pressure. Where is the problem most likely?', ["In that bathroom's fixtures or branch", 'At the public water main', 'In the building sewer', 'In the gas meter'], 0, 'If other areas are fine, the cause is local to that bathroom.'),
('When should a customer approve the price?', ['Before work begins', 'After the work is done', 'Only on large jobs', 'Never; just send a bill'], 0, 'Written approval before work prevents disputes.'),
('The meter moves with all water off and still moves with the house main closed. Where is the leak?', ['In the service line before the main', 'In an upstairs toilet tank', 'In the kitchen faucet cartridge', 'In the dishwasher drain line'], 0, 'With the house isolated, the leak must be between the meter and the main.'),
('How do you test a toilet for a silent flapper leak?', ['Dye in the tank, then wait without flushing', 'Pour bleach in the bowl and flush', 'Raise the house water pressure', 'Remove the wax ring and look'], 0, 'Color reaching the bowl shows the flapper leaks.'),
('Within what time does EPA advise drying wet areas to help prevent mold?', ['24 to 48 hours', 'One to two weeks', 'About a month', 'Timing does not matter'], 0, 'Drying within 24 to 48 hours helps prevent mold growth.'),
('Every fixture in a house drains slowly. Where is the clog most likely?', ['The building drain or sewer', 'One lavatory trap', 'The water heater', 'A shower valve cartridge'], 0, 'A whole-house symptom points to the shared main line.'),
('What does a sonde in a sewer camera head let you do?', ['Locate it from above ground', 'Measure water pressure', 'Cut roots automatically', 'Test the gas piping'], 0, "A locator picks up the sonde's signal to mark location and depth."),
('Which practice prevents drain machine injuries?', ['Using the foot switch and leather gloves', 'Wearing loose cloth gloves', 'Forcing the cable when it stalls', 'Standing far from the drain'], 0, "Foot switches and the maker's gloves prevent cable wrap injuries."),
('A toilet refills by itself every few minutes. What is the most common cause?', ['A leaking flapper', 'A clogged roof vent', 'A broken wax ring', 'A high water heater setting'], 0, 'A leaking flapper drains the tank and triggers refills.'),
('What protects a steel water heater tank from corrosion?', ['The anode rod', 'The dip tube', 'The T&P valve', 'The drain valve'], 0, 'The sacrificial anode corrodes instead of the tank.'),
('Why should a torch never be used to thaw a frozen pipe?', ['It can start fires and burst the pipe', 'It thaws the pipe too slowly', 'It is not hot enough for copper', 'It voids the water meter warranty'], 0, 'Open flames ignite framing and can turn trapped water to steam.'),
]
CAT3 = 'Licensing exams, specialties, business and your capstone'
Q3 = [
("Where do you find your exam's references, content and passing score?", ["The board's candidate bulletin", 'A random online forum', 'A fixture catalog', 'The local supply counter'], 0, 'The official bulletin lists everything about the exam.'),
('An exam has 100 questions in 4 hours. About how long do you have per question?', ['About 2.4 minutes', 'About 4 minutes', 'About 1 minute', 'About 10 minutes'], 0, '240 minutes / 100 = 2.4 minutes.'),
('On a timed open-book exam, what should you do first?', ['Answer known items and flag lookups', 'Look up every question in order', 'Read the entire code book first', 'Skip all calculation questions'], 0, 'Answering what you know first saves time for lookups.'),
('Which code governs medical gas systems in health care facilities?', ['NFPA 99', 'NFPA 70', 'NFPA 13', 'The ADA Standards'], 0, 'NFPA 99 is the Health Care Facilities Code.'),
('Who issues backflow tester credentials?', ['Programs your state or utility recognizes', 'The fixture manufacturer', 'Any plumbing supply store', 'McLearn Media'], 0, 'Credentials come from ASSE, ABPA or state and utility programs, depending on local rules.'),
('Which cost is overhead for a plumbing business?', ['Office rent and truck payments', 'Pipe bought for one job', "One job's permit fee", 'Fixtures for one job'], 0, 'Overhead is the cost of running the business, shared across jobs.'),
('A job costs $1,000. What price gives a 20 percent margin?', ['$1,250', '$1,200', '$1,020', '$1,500'], 0, 'Price = cost / (1 − 0.20) = $1,250; $250 is 20 percent of $1,250.'),
("What should you use when a customer changes the job's scope?", ['A written change order', 'A verbal agreement only', 'A higher bill with no notice', 'Nothing; absorb the cost'], 0, 'Change orders record the new scope and price in writing.'),
('A customer asks you to skip the permit. What is the right response?', ['Explain it is required and pull it', 'Skip it to save them money', 'Skip it if they sign a waiver', 'Pull it only if inspected work fails'], 0, 'Permits are required by law and protect safety, insurance and resale.'),
("You discover a mistake you made on yesterday's job. What should you do?", ['Tell the customer and fix it', 'Wait to see if they notice', 'Bill them for a return visit', 'Blame another trade for it'], 0, 'Honesty and prompt repair protect the customer and your reputation.'),
('Why is paying for positive online reviews wrong?', ['It deceives customers and breaks FTC rules', 'Reviews are not allowed for plumbers', 'It costs more than advertising', 'Customers cannot read reviews'], 0, "Fake or bought reviews mislead consumers and can violate the FTC's rule."),
('What should every sizing decision in the capstone include?', ['The math and the code table used', 'Only the final pipe size', "The supplier's part numbers", 'A guess checked later'], 0, 'Showing the math and the code basis makes the plan verifiable.'),
]
