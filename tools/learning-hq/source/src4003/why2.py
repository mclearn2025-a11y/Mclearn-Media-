# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'What proves the burner flame is lit in a furnace?': {
  'The limit switch': 'The limit protects against overheating.',
  'The blower relay': 'The blower relay runs the fan.',
  'The gas meter': 'The meter measures gas use.',
},
'What does the furnace pressure switch prove?': {
  'The gas pressure is right': 'Gas pressure is checked with a manometer.',
  'The filter is clean': 'Filter condition is not sensed by it.',
  'The thermostat is calling': 'Thermostat calls come through W.',
},
'What does AFUE measure?': {
  'Seasonal cooling efficiency': 'Cooling uses SEER2.',
  'Blower airflow': 'Airflow is measured in CFM.',
  'Gas pressure at the meter': 'Gas pressure is measured in inches of water column.',
},
'Why do condensing furnaces need a condensate drain?': {
  'They leak refrigerant': 'Furnaces do not contain refrigerant.',
  'The blower makes water': 'Blowers do not make water.',
  'Gas contains liquid water': 'Natural gas is delivered dry.',
},
'What does a good natural gas flame look like?': {
  'Tall and bright yellow': 'Yellow flames suggest incomplete combustion.',
  'Orange and smoky': 'Smoky orange flames mean poor combustion.',
  'Floating and lazy': 'Floating flames suggest air or venting problems.',
},
'What can depressurize a house and cause backdrafting?': {
  'A new air filter': 'Filters do not depressurize houses.',
  'A thermostat schedule': 'Schedules do not change pressure.',
  'Sealed duct joints': 'Sealed ducts reduce pressure problems.',
},
'Why can a condensing furnace upgrade create a water heater hazard?': {
  'The new furnace uses more gas': 'Condensing furnaces use less gas.',
  'The thermostat gets confused': 'Thermostats are unaffected.',
  'The gas meter is too small': 'Meter size is a separate question.',
},
"In heating mode, what does a heat pump's outdoor coil act as?": {
  'The condenser': 'The indoor coil is the condenser in heating.',
  'The compressor': 'The compressor is a separate component.',
  'The metering device': 'The metering device controls flow.',
},
"What is a heat pump's balance point?": {
  'Where defrost ends': 'Defrost has its own termination settings.',
  'The thermostat setpoint': 'Setpoint is the desired room temperature.',
  'The gas price break-even': 'Price break-even is the economic balance point.',
},
'Why does a heat pump use auxiliary heat during defrost?': {
  'To melt snow on the roof': 'Aux heat warms indoor air, not the roof.',
  'To heat the water heater': 'It does not heat domestic water.',
  'To test the safety switches': 'Defrost is not a safety test.',
},
'What is a common relief valve setting on residential hot water boilers?': {
  '150 psi': '150 psi is a common water heater T&P rating.',
  '5 psi': 'Five psi would open in normal operation.',
  '300 psi': '300 psi is far too high.',
},
"The inducer runs but the pressure switch won't close. What is likely?": {
  'A dirty flame sensor': 'Flame sensing comes later in the sequence.',
  'A failed blower capacitor': 'The blower runs after ignition.',
  'A low thermostat setpoint': 'A low setpoint would stop the call entirely.',
},
'Which ACCA manual calculates residential heating and cooling loads?': {
  'Manual D': 'Manual D designs ducts.',
  'Manual T': 'Manual T selects registers and grilles.',
  'Manual S': 'Manual S selects equipment.',
},
'What is a main problem of an oversized air conditioner?': {
  'Longer, steadier cycles': 'Oversizing causes shorter cycles.',
  'Lower installed cost': 'Bigger equipment usually costs more.',
  'Quieter ductwork': 'Oversized blowers often make ducts noisier.',
},
'Return reads −0.30 and supply +0.40 in. w.c. What is the TESP?': {
  '0.10 in. w.c.': 'That subtracts instead of adding.',
  '0.40 in. w.c.': 'That is the supply reading alone.',
  '1.20 in. w.c.': 'That overstates the total.',
},
'What does a higher MERV rating mean?': {
  'Always allows more airflow': 'Higher MERV often adds resistance.',
  'Never needs changing': 'All filters need changing.',
  'Kills viruses by itself': 'Filters capture particles; claims of killing viruses need evidence.',
},
'Which ACCA manual covers residential duct design?': {
  'Manual J': 'Manual J calculates loads.',
  'Manual N': 'Manual N covers commercial loads.',
  'Manual S': 'Manual S selects equipment.',
},
'Which indoor air quality strategy is usually most effective?': {
  'Ozone generators': 'EPA warns against ozone generators.',
  'Scented fresheners': 'Fragrances add pollutants.',
  'Closing registers': 'Closing registers harms airflow.',
},
'How is radon addressed in a home?': {
  'A higher MERV filter': 'Filters do not remove radon gas.',
  'An ozone purifier': 'Ozone generators do not address radon.',
  'A bigger air conditioner': 'Cooling equipment does not reduce radon.',
},
'What is the 2023 federal minimum for new split heat pumps?': {
  '10 SEER and 6.8 HSPF': 'Those are old, pre-2015 values.',
  '20 SEER2 and 10 HSPF2': 'Those are high-efficiency, not minimum, levels.',
  '13 SEER only': '13 SEER is the older metric for air conditioners.',
},
"Why can't SEER be compared directly with SEER2?": {
  'SEER2 is for gas furnaces': 'SEER2 is for cooling, not furnaces.',
  'SEER measures heating only': 'SEER measures cooling.',
  'They are always identical': 'They differ for the same equipment.',
},
'What should you do before quoting a rebate or tax credit?': {
  "Assume last year's credit": 'Old credits may have ended.',
  'Promise the maximum': "Promises you can't keep mislead customers.",
  'Leave it off paperwork': 'Clear paperwork protects everyone.',
},
'What comes right after a passed nitrogen pressure test?': {
  'Open valves to the house': 'Charging comes after evacuation.',
  'Charge by superheat': 'Charging by superheat is later and only for fixed orifices.',
  'Remove the old unit': 'Removal happens before installation.',
},
'Why is nitrogen flowed through tubing while brazing?': {
  'To cool the joint faster': 'Cooling is not the purpose.',
  'To test for leaks': 'Leak testing is a separate step.',
  'To dry the insulation': 'Insulation is not involved.',
},
'What is a common cause of a tripped condensate float switch?': {
  'A low thermostat battery': 'Batteries affect the thermostat display.',
  'A dirty outdoor coil': 'Outdoor coils do not fill the drain pan.',
  'Too much refrigerant': 'Charge does not trip the float switch.',
},
'Low suction, low superheat and normal subcooling suggest what?': {
  'An undercharge': 'Undercharge raises superheat.',
  'A dirty condenser': 'A dirty condenser raises head pressure.',
  'A weak compressor': 'A weak compressor raises suction pressure.',
},
'What should you never do with refrigerants in one system?': {
  'Recover before opening': 'Recovery is required.',
  'Weigh in the charge': 'Weighing in is good practice.',
  'Record amounts added': 'Records are required and helpful.',
},
'What does a chiller produce?': {
  'Hot water': 'Boilers make hot water.',
  'Compressed air': 'Air compressors make compressed air.',
  'Natural gas': 'Gas comes from the utility.',
},
'Which health hazard is linked to cooling towers?': {
  'Radon gas': 'Radon comes from soil.',
  'Lead solder': 'Lead solder is a plumbing issue.',
  'Ozone from filters': 'Filters do not create ozone.',
},
'At what temperature should cold-held food be kept under FDA Food Code guidance?': {
  '50°F or below': '50°F is too warm.',
  '60°F or below': '60°F is far too warm.',
  '32°F exactly': 'Cold holding is not required to be exactly freezing.',
},
'Which EPA 608 section must every candidate pass?': {
  'Type I': 'Type I is needed only for small appliances.',
  'Type III': 'Type III is only for low-pressure equipment.',
  'Universal': 'Universal is a result, not a separate section.',
},
'What does Universal EPA 608 certification require?': {
  'Passing Core only': 'Core alone certifies no type.',
  'One year of experience': 'Experience is not required by EPA.',
  'A NATE certificate': 'NATE is separate and voluntary.',
},
'Which code commonly governs HVAC installations?': {
  'The National Electrical Code only': 'The NEC covers electrical wiring.',
  'The International Plumbing Code': 'The IPC covers plumbing.',
  'The ADA Standards': 'ADA Standards cover accessibility.',
},
'What does the FTC Cooling-Off Rule provide?': {
  'Free annual maintenance': 'It does not provide maintenance.',
  'A heat pump tax credit': 'It is not a tax provision.',
  'A contractor license': 'It does not license anyone.',
},
'What should HVAC repair recommendations be based on?': {
  'Monthly sales targets': 'Sales targets should not drive diagnoses.',
  "The customer's age": 'Age is not a basis for repairs.',
  "The equipment's color": 'Color says nothing about condition.',
},
'In the capstone, what should come before choosing equipment?': {
  'The final invoice': 'Invoices come at the end.',
  'The thermostat color': 'Thermostat color is irrelevant.',
  'Warranty registration': 'Registration happens after installation.',
},
}
