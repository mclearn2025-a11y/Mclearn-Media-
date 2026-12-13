# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Heating systems'
Q = [
('What proves the burner flame is lit in a furnace?', ['The flame sensor', 'The limit switch', 'The blower relay', 'The gas meter'], 0, 'The flame sensor proves flame or the gas valve closes.'),
('What does the furnace pressure switch prove?', ['The inducer is creating draft', 'The gas pressure is right', 'The filter is clean', 'The thermostat is calling'], 0, 'It closes when the inducer establishes proper draft.'),
('What does AFUE measure?', ['Seasonal fuel-to-heat efficiency', 'Seasonal cooling efficiency', 'Blower airflow', 'Gas pressure at the meter'], 0, 'AFUE is seasonal heating efficiency for fuel-burning equipment.'),
('Why do condensing furnaces need a condensate drain?', ['Flue gas water vapor condenses', 'They leak refrigerant', 'The blower makes water', 'Gas contains liquid water'], 0, 'Condensing furnaces cool flue gases enough to condense water, which is acidic.'),
('What does a good natural gas flame look like?', ['Mostly blue and steady', 'Tall and bright yellow', 'Orange and smoky', 'Floating and lazy'], 0, 'Blue, steady flames show good combustion.'),
('What can depressurize a house and cause backdrafting?', ['Exhaust fans and dryers running', 'A new air filter', 'A thermostat schedule', 'Sealed duct joints'], 0, 'Exhaust equipment pulls air out and can reverse chimney draft.'),
('Why can a condensing furnace upgrade create a water heater hazard?', ['The water heater is orphaned on the chimney', 'The new furnace uses more gas', 'The thermostat gets confused', 'The gas meter is too small'], 0, 'An oversized chimney for one water heater may not draft properly.'),
("In heating mode, what does a heat pump's outdoor coil act as?", ['The evaporator', 'The condenser', 'The compressor', 'The metering device'], 0, 'It absorbs heat from outdoor air as the evaporator.'),
("What is a heat pump's balance point?", ['Where its output equals heat loss', 'Where defrost ends', 'The thermostat setpoint', 'The gas price break-even'], 0, 'Below the balance point, backup heat is needed.'),
('Why does a heat pump use auxiliary heat during defrost?', ['So cold air is not blown indoors', 'To melt snow on the roof', 'To heat the water heater', 'To test the safety switches'], 0, 'During defrost the system runs in cooling, so auxiliary heat warms the air.'),
('What is a common relief valve setting on residential hot water boilers?', ['30 psi', '150 psi', '5 psi', '300 psi'], 0, 'Residential hot water boilers commonly use 30 psi relief valves.'),
("The inducer runs but the pressure switch won't close. What is likely?", ['A blocked vent or condensate drain', 'A dirty flame sensor', 'A failed blower capacitor', 'A low thermostat setpoint'], 0, 'Blocked venting or drains keep the switch from proving draft.'),
]
CAT2 = 'Airflow, indoor air quality and installation'
Q2 = [
('Which ACCA manual calculates residential heating and cooling loads?', ['Manual J', 'Manual D', 'Manual T', 'Manual S'], 0, 'Manual J is the residential load calculation.'),
('What is a main problem of an oversized air conditioner?', ['Poor humidity removal', 'Longer, steadier cycles', 'Lower installed cost', 'Quieter ductwork'], 0, 'Short cycles leave moisture in the air.'),
('Return reads −0.30 and supply +0.40 in. w.c. What is the TESP?', ['0.70 in. w.c.', '0.10 in. w.c.', '0.40 in. w.c.', '1.20 in. w.c.'], 0, 'Add the absolute values: 0.30 + 0.40 = 0.70.'),
('What does a higher MERV rating mean?', ['Captures finer particles', 'Always allows more airflow', 'Never needs changing', 'Kills viruses by itself'], 0, 'Higher MERV filters capture smaller particles but may restrict airflow.'),
('Which ACCA manual covers residential duct design?', ['Manual D', 'Manual J', 'Manual N', 'Manual S'], 0, 'Manual D sizes duct systems.'),
('Which indoor air quality strategy is usually most effective?', ['Source control', 'Ozone generators', 'Scented fresheners', 'Closing registers'], 0, 'Removing pollutant sources is usually most effective.'),
('How is radon addressed in a home?', ['Testing and mitigation systems', 'A higher MERV filter', 'An ozone purifier', 'A bigger air conditioner'], 0, 'Radon is a soil gas handled by testing and mitigation.'),
('What is the 2023 federal minimum for new split heat pumps?', ['14.3 SEER2 and 7.5 HSPF2', '10 SEER and 6.8 HSPF', '20 SEER2 and 10 HSPF2', '13 SEER only'], 0, "DOE's 2023 standard is 14.3 SEER2 and 7.5 HSPF2 for split heat pumps nationwide."),
("Why can't SEER be compared directly with SEER2?", ['SEER2 tests at higher static', 'SEER2 is for gas furnaces', 'SEER measures heating only', 'They are always identical'], 0, 'The 2023 procedure uses higher external static pressure, giving lower numbers.'),
('What should you do before quoting a rebate or tax credit?', ['Confirm it from official sources', "Assume last year's credit", 'Promise the maximum', 'Leave it off paperwork'], 0, 'Incentives change; the 25C credit ended after 2025.'),
('What comes right after a passed nitrogen pressure test?', ['Release nitrogen and evacuate', 'Open valves to the house', 'Charge by superheat', 'Remove the old unit'], 0, 'After testing, release nitrogen and evacuate before charging.'),
('Why is nitrogen flowed through tubing while brazing?', ['To prevent internal oxide scale', 'To cool the joint faster', 'To test for leaks', 'To dry the insulation'], 0, 'Nitrogen displaces oxygen inside the tube, preventing scale.'),
]
CAT3 = 'Service, commercial systems, licensing and your capstone'
Q3 = [
('What is a common cause of a tripped condensate float switch?', ['A clogged condensate drain', 'A low thermostat battery', 'A dirty outdoor coil', 'Too much refrigerant'], 0, 'Backed-up condensate lifts the float and stops cooling.'),
('Low suction, low superheat and normal subcooling suggest what?', ['Low indoor airflow', 'An undercharge', 'A dirty condenser', 'A weak compressor'], 0, 'Starved airflow lowers suction and superheat.'),
('What should you never do with refrigerants in one system?', ['Mix different refrigerants', 'Recover before opening', 'Weigh in the charge', 'Record amounts added'], 0, 'Mixing refrigerants is improper and costly to dispose of.'),
('What does a chiller produce?', ['Chilled water', 'Hot water', 'Compressed air', 'Natural gas'], 0, 'Chillers make chilled water for air handlers and fan coils.'),
('Which health hazard is linked to cooling towers?', ['Legionella bacteria', 'Radon gas', 'Lead solder', 'Ozone from filters'], 0, 'Poorly maintained cooling towers can spread Legionella.'),
('At what temperature should cold-held food be kept under FDA Food Code guidance?', ['41°F or below', '50°F or below', '60°F or below', '32°F exactly'], 0, 'Cold holding at 41°F or below limits bacterial growth.'),
('Which EPA 608 section must every candidate pass?', ['Core', 'Type I', 'Type III', 'Universal'], 0, 'Core plus at least one type section is required.'),
('What does Universal EPA 608 certification require?', ['Passing Core and all three types', 'Passing Core only', 'One year of experience', 'A NATE certificate'], 0, 'Universal means certified for Types I, II and III.'),
('Which code commonly governs HVAC installations?', ['The International Mechanical Code', 'The National Electrical Code only', 'The International Plumbing Code', 'The ADA Standards'], 0, 'The IMC (or a state or Uniform Mechanical Code) covers HVAC.'),
('What does the FTC Cooling-Off Rule provide?', ['Three days to cancel some home sales', 'Free annual maintenance', 'A heat pump tax credit', 'A contractor license'], 0, "It allows cancellation of certain sales made at the buyer's home within three days."),
('What should HVAC repair recommendations be based on?', ['Measurements and evidence', 'Monthly sales targets', "The customer's age", "The equipment's color"], 0, 'Evidence-based advice is honest and defensible.'),
('In the capstone, what should come before choosing equipment?', ['The load calculation', 'The final invoice', 'The thermostat color', 'Warranty registration'], 0, 'Equipment is selected to match calculated loads.'),
]
