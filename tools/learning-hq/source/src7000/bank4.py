# Workplace Observation trainer: written scenarios that stand in for ACT's video scenarios.
# Read each scenario once, as if it will disappear, then answer. Key is the first choice; merge.py shuffles.
# Levels are McLearn tags on the WorkKeys 3-7 scale used across this course (the real Observation test reports levels 1 to 5).
CAT = 'Workplace Observation'
_SETS = [
('wo-01', 'Scenario: Preparing a sandwich order', """You watch a deli worker fill an order.

She washes her hands at the hand sink and puts on gloves. She takes two slices of wheat bread, spreads mayonnaise on one slice, and adds three slices of turkey and two slices of Swiss cheese. She reaches under the counter to grab a new roll of deli paper, then adds lettuce and tomato to the sandwich without changing gloves. She cuts the sandwich diagonally, wraps it, and writes "T/S wheat" on the wrap. The order ticket on the rail reads: turkey and Swiss on wheat, no tomato, mustard instead of mayo.""",
[(4, 'In the sandwich scenario, how many slices of turkey did the worker use?', ['3', '2', '4', '1'], 'She added 3 slices of turkey.'),
 (5, 'Which item on the sandwich did NOT match the order ticket?', ['Tomato and mayonnaise were used; the ticket said no tomato and mustard instead of mayo', 'The bread was white', 'The cheese was cheddar', 'The sandwich was not cut'], 'The ticket said no tomato and mustard instead of mayo, but she used mayonnaise and added tomato.'),
 (6, 'Which food-safety concern did you observe?', ['She touched supplies under the counter and kept the same gloves on to handle food', 'She did not wash her hands at the start', 'She did not wear gloves', 'She used the wrong knife'], 'Reaching under the counter and then handling lettuce and tomato without changing gloves can contaminate the food.'),
 (5, 'What did the worker write on the wrap?', ['T/S wheat', 'Turkey Swiss', 'T/S white', 'No tomato'], 'She wrote "T/S wheat" on the wrap.')]),

('wo-02', 'Scenario: Forklift pre-shift inspection', """You watch an operator do a pre-shift check on Forklift 7. A printed checklist on the seat lists: tires, forks, chains, hydraulic fluid level, horn, lights, brakes, seat belt.

The operator walks around the truck and looks at all four tires. He checks the forks for cracks and looks at the chains. He opens the hood and reads the hydraulic fluid dipstick, which is at the "ADD" mark; he closes the hood. He sits down, fastens the seat belt, and presses the horn. He turns on the lights and pumps the brake pedal twice. He initials every line of the checklist and drives toward the loading dock.""",
[(5, 'Which checklist item showed a problem that the operator did not address?', ['Hydraulic fluid was at the ADD mark', 'The horn did not sound', 'A tire was flat', 'The seat belt was broken'], 'The dipstick read ADD, but he closed the hood and continued without adding fluid or reporting it.'),
 (6, 'What was wrong with how the operator completed the checklist?', ['He initialed every line, including the hydraulic fluid line that needed attention', 'He skipped the horn', 'He did not check the forks', 'He did not sit in the seat'], 'Initialing every line marked the hydraulic fluid as acceptable even though it read ADD.'),
 (4, 'What forklift number was being inspected?', ['7', '1', '4', '17'], 'The scenario names Forklift 7.'),
 (5, 'In what order did the operator check these items?', ['Tires, forks and chains, hydraulic fluid, horn', 'Horn, tires, hydraulic fluid, forks', 'Hydraulic fluid, tires, horn, lights', 'Lights, brakes, tires, forks'], 'He walked around (tires), checked forks and chains, read the dipstick, then sat down and pressed the horn.')]),

('wo-03', 'Scenario: Patient check-in at a clinic', """You watch a front-desk worker check in a patient.

The worker greets the patient and asks for her full name and date of birth. The patient says "Maria Lopez, April 3, 1985." The worker types and finds two records named Maria Lopez; she chooses the one with the date of birth April 3, 1985. She asks for the insurance card, scans the front only, and returns it. She asks the patient to confirm her phone number, which has changed; the worker updates it. She hands the patient a clipboard with a health history form and says, "Please fill this out and bring it back." She does not ask for a photo ID, which the posted sign behind the desk says is required at every visit.""",
[(5, 'How did the worker choose between the two records with the same name?', ['By matching the date of birth', 'By asking for the address', 'By the phone number', 'By the insurance card'], 'She chose the record with the date of birth April 3, 1985.'),
 (6, 'Which step required by the posted sign did the worker skip?', ['Asking for a photo ID', 'Scanning the insurance card', 'Confirming the phone number', 'Giving the health history form'], 'The sign says a photo ID is required at every visit, and she did not ask for one.'),
 (5, 'What information did the worker update?', ['The phone number', 'The date of birth', 'The address', 'The insurance company'], 'The phone number had changed, and the worker updated it.'),
 (6, 'What might cause a problem later with the insurance claim?', ['Only the front of the insurance card was scanned', 'The patient filled out a form', 'The worker greeted the patient', 'The date of birth was checked'], 'Insurance cards often have claim and contact information on the back; scanning only the front is an observable gap.')]),

('wo-04', 'Scenario: Mixing a cleaning solution', """You watch a custodian mix a disinfectant. The label on the jug says: "Mix 1 ounce per quart of cool water. Wear gloves and eye protection. Let stand on surfaces 10 minutes."

The custodian puts on gloves. He fills a spray bottle with 1 quart of hot water from the tap. He pours in 2 ounces of disinfectant using a measuring cup, caps the bottle, and shakes it. He labels the bottle with the product name and the date. He sprays a countertop and wipes it dry right away with a paper towel. He does not wear eye protection.""",
[(5, 'How much disinfectant did the custodian add, and how much did the label call for?', ['He added 2 ounces; the label calls for 1 ounce per quart', 'He added 1 ounce, as the label says', 'He added 4 ounces; the label calls for 2', 'He added 2 ounces, as the label says'], 'He poured 2 ounces into 1 quart, double the label\'s 1 ounce per quart.'),
 (6, 'Which TWO label directions did the custodian not follow, besides the amount?', ['He used hot instead of cool water and wiped the counter right away instead of letting it stand 10 minutes', 'He did not wear gloves and did not label the bottle', 'He used a measuring cup and capped the bottle', 'He used 1 quart and shook the bottle'], 'The label says cool water and a 10-minute contact time; he used hot water and wiped immediately.'),
 (5, 'What protective equipment did the custodian skip?', ['Eye protection', 'Gloves', 'An apron', 'A respirator'], 'He wore gloves but not eye protection, which the label requires.'),
 (4, 'What did the custodian write on the bottle?', ['The product name and the date', 'Only the date', 'His initials', 'The mixing ratio'], 'He labeled it with the product name and the date.')]),

('wo-05', 'Scenario: Receiving a delivery', """You watch a receiving clerk check in a delivery. The purchase order shows: 12 cases of copy paper, 6 boxes of toner, 4 cases of paper towels.

The driver unloads 12 cases of copy paper, 5 boxes of toner and 4 cases of paper towels. The clerk counts the copy paper and paper towels and finds the counts correct. She notices one copy paper case is crushed at the corner; she opens it and finds the reams inside are torn. She signs the driver's delivery receipt without writing any notes and stacks everything in aisle 3. She does not count the toner boxes.""",
[(5, 'Which item was delivered short of the purchase order?', ['Toner: 5 boxes instead of 6', 'Copy paper: 11 instead of 12', 'Paper towels: 3 instead of 4', 'Nothing was short'], 'The driver unloaded 5 boxes of toner; the order was for 6.'),
 (6, 'What should the clerk have done before signing the delivery receipt?', ['Note the toner shortage and the damaged copy paper case on the receipt', 'Count the paper towels again', 'Move everything to aisle 3 first', 'Ask the driver to sign for her'], 'Shortages and damage are normally noted on the delivery receipt before signing; she signed with no notes.'),
 (5, 'What did the clerk find inside the crushed case?', ['Torn reams', 'Wet reams', 'The wrong paper size', 'Missing reams'], 'She opened it and found the reams inside were torn.'),
 (4, 'Where did the clerk stack the delivery?', ['Aisle 3', 'The loading dock', 'Aisle 13', 'The supply closet'], 'She stacked everything in aisle 3.')]),

('wo-06', 'Scenario: Changing a machine blade', """You watch a maintenance technician change a blade on a cutting machine. A laminated job aid on the machine lists: 1) Shut off the machine. 2) Lock out the power at the disconnect and tag it. 3) Try the start button to verify. 4) Wear cut-resistant gloves. 5) Remove the guard. 6) Replace the blade. 7) Replace the guard. 8) Remove lock and tag; restart.

The technician shuts off the machine, goes to the disconnect, and places his lock and tag. He returns, puts on cut-resistant gloves, and removes the guard. He replaces the blade and tightens the bolts with a torque wrench. He puts the guard back, removes his lock and tag, and starts the machine, which runs normally.""",
[(6, 'Which step from the job aid did the technician skip?', ['Trying the start button to verify the lockout', 'Placing the lock and tag', 'Wearing cut-resistant gloves', 'Replacing the guard'], 'He locked and tagged the disconnect but never tried the start button to verify (step 3).'),
 (5, 'What tool did the technician use to tighten the blade bolts?', ['A torque wrench', 'An impact driver', 'Pliers', 'A hammer'], 'He tightened the bolts with a torque wrench.'),
 (5, 'Which step did the technician do right after removing the guard?', ['Replaced the blade', 'Put on gloves', 'Locked out the power', 'Restarted the machine'], 'After removing the guard, he replaced the blade.'),
 (7, 'Why is the skipped step important even though the machine ran normally afterward?', ['It confirms no energy remains before hands are near the blade; a wrong disconnect or second power source would not be caught otherwise', 'It saves time during restart', 'It tests the blade sharpness', 'It is only needed for electrical repairs'], 'Verification is the safeguard that catches a failed lockout before anyone is exposed to the blade.')]),

('wo-07', 'Scenario: Taking a phone order', """You watch a call-center worker take an order.

Caller: "I'd like two of the blue fleece jackets, size large, and one gray beanie." The worker types two blue fleece jackets in size medium and one gray beanie. She reads back: "Two blue fleece jackets, large, and one gray beanie." The caller says, "That's right." The worker asks for the shipping address and types 418 Elm Street. She reads it back as 481 Elm Street; the caller does not notice. She offers standard shipping (5 to 7 days, free) or express (2 days, $14.95); the caller chooses express.""",
[(5, 'What size jackets did the worker type into the order?', ['Medium', 'Large', 'Small', 'Extra large'], 'She typed size medium, even though the caller asked for large.'),
 (6, 'Why did the read-back fail to catch the size error?', ['She read back what the caller asked for (large), not what she had typed (medium)', 'The caller did not answer', 'She skipped the read-back', 'The caller changed the order'], 'A read-back works only if you read what is actually entered.'),
 (6, 'Which detail of the address did the worker read back differently from what she typed?', ['The house number: typed 418, read 481', 'The street name', 'The city', 'The zip code'], 'She typed 418 Elm Street but read back 481 Elm Street.'),
 (4, 'Which shipping option did the caller choose, and what did it cost?', ['Express, $14.95', 'Standard, free', 'Express, free', 'Standard, $14.95'], 'The caller chose express (2 days, $14.95).')]),

('wo-08', 'Scenario: Setting up a training room', """You watch an assistant set up a room for a 9:00 a.m. training for 18 people. The setup sheet says: 18 chairs at 6 tables of 3; projector on and tested; 18 handouts; name tents; extension cord taped down; exit path clear.

At 8:15 she arranges 6 tables and places 3 chairs at each. She turns on the projector and displays the first slide. She places a handout at each seat, but runs out after 15 and sets a note "need 3 more" on the front table. She sets out name tents. She runs an extension cord across the aisle to the projector and leaves it loose on the floor. She stacks the empty handout boxes in front of the rear exit door.""",
[(5, 'How many handouts were placed, and how many were still needed?', ['15 placed, 3 needed', '18 placed, 0 needed', '12 placed, 6 needed', '15 placed, 6 needed'], 'She placed 15 and left a note that 3 more were needed.'),
 (6, 'Which TWO setup-sheet items created safety hazards?', ['The extension cord was not taped down, and the exit path was blocked by boxes', 'The projector was tested and name tents were set out', 'There were 6 tables and 18 chairs', 'The handouts ran out'], 'The sheet says to tape down the cord and keep the exit path clear; she left the cord loose and blocked the rear exit.'),
 (4, 'At what time did the assistant begin setting up?', ['8:15', '9:00', '8:00', '8:45'], 'She started at 8:15.'),
 (5, 'How were the chairs arranged?', ['3 chairs at each of 6 tables', '6 chairs at each of 3 tables', 'In rows facing the projector', '2 chairs at each of 9 tables'], 'She arranged 6 tables with 3 chairs at each.')]),

('wo-09', 'Scenario: Lab sample handling', """You watch a lab technician prepare samples.

She puts on gloves and labels three tubes A, B and C. She pipettes 5 mL of solution into tube A and tube C and 10 mL into tube B. She caps tubes A and B and places all three tubes in the rack. She records the time as 10:42 for all three samples. She then sets the timer for 30 minutes and leaves the bench, with tube C still uncapped.""",
[(4, 'Which tube received a different amount of solution?', ['Tube B, 10 mL', 'Tube A, 10 mL', 'Tube C, 10 mL', 'All received 5 mL'], 'Tubes A and C got 5 mL; tube B got 10 mL.'),
 (5, 'Which tube was left uncapped?', ['Tube C', 'Tube A', 'Tube B', 'None'], 'She capped A and B only.'),
 (5, 'What time did the technician record for the samples?', ['10:42', '10:24', '11:12', '10:30'], 'She recorded 10:42 for all three samples.'),
 (6, 'Which observation suggests a possible problem with the results?', ['Tube C was left uncapped during the 30-minute wait', 'The tubes were labeled', 'She wore gloves', 'She set a timer'], 'An uncapped tube can be contaminated or evaporate, affecting results.')]),

('wo-10', 'Scenario: Closing a retail store', """You watch a closing supervisor close a store. The closing checklist lists: lock front doors at 9:00; count registers; check restrooms and fitting rooms for customers; turn off displays; set the alarm; lock the back door.

At 9:00 she locks the front doors. She counts both registers and places the cash bags in the safe. She turns off the window displays and the music. She walks to the back, sets the alarm, and leaves through the back door, locking it. She did not check the restrooms or fitting rooms. As she drives away, a light is still on in the fitting room area.""",
[(6, 'Which checklist step did the supervisor skip?', ['Checking restrooms and fitting rooms for customers', 'Counting the registers', 'Setting the alarm', 'Locking the back door'], 'She never checked the restrooms or fitting rooms.'),
 (7, 'Why is the skipped step the most serious problem in this scenario?', ['A customer could be locked inside with the alarm set', 'The light wastes electricity', 'The music was turned off early', 'The cash was put in the safe'], 'Skipping the customer check risks locking a person inside; the light in the fitting room area is a warning sign.'),
 (5, 'What did the supervisor do with the cash bags?', ['Placed them in the safe', 'Took them to the bank', 'Left them in the registers', 'Gave them to a manager'], 'She placed the cash bags in the safe.'),
 (5, 'In what order did she do these tasks?', ['Locked front doors, counted registers, turned off displays, set alarm', 'Counted registers, locked front doors, set alarm, turned off displays', 'Set alarm, counted registers, locked doors, turned off displays', 'Turned off displays, locked front doors, set alarm, counted registers'], 'She locked the front doors at 9:00, counted registers, turned off displays and music, then set the alarm.')]),
]

PASSAGES = [{'id': i, 'title': t, 'cat': CAT, 'text': x, 'qs': [(q, ch, 0, why) for lv, q, ch, why in qs]} for i, t, x, qs in _SETS]
# Levels follow ACT's Workplace Observation scale, 1 to 5 (checked 2026-12-10); the scenarios were first tagged 4 to 7.
LEVELS = {q: lv - 2 for i, t, x, qs in _SETS for lv, q, ch, why in qs}
