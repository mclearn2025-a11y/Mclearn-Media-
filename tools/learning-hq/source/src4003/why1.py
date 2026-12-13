# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'Who issues EPA Section 608 certification?': {
  'Any HVAC supply house': 'Supply houses check certification but do not issue it.',
  'Equipment manufacturers': 'Manufacturers train on products but do not issue 608 certification.',
  'Any online course': 'Courses prepare you; they cannot certify you.',
},
'Which HVAC credential is voluntary rather than required by law?': {
  'EPA Section 608': 'Section 608 is federally required for refrigerant work.',
  'A required state license': 'Required licenses are mandatory where they apply.',
  'A city mechanical permit': 'Permits are legally required where the code calls for them.',
},
'What should be used to pressure-test a refrigerant system?': {
  'Pure oxygen from a cylinder': 'Oxygen can explode in contact with compressor oil.',
  'Compressed shop air': 'Shop air adds moisture and is not accepted practice.',
  'Propane from a tank': 'Propane is flammable and is not a test gas.',
},
'How are A2L refrigerants such as R-454B classified?': {
  'Highly toxic': 'A2L refrigerants are classed as lower toxicity.',
  'Completely inert': 'They are mildly flammable, not inert.',
  'Highly explosive': 'Highly flammable refrigerants are class A3, not A2L.',
},
'Why must a capacitor be discharged after power is off?': {
  'It speeds up the compressor': 'Discharging has nothing to do with compressor speed.',
  'It resets the thermostat': 'It does not affect the thermostat.',
  'It drains the refrigerant': 'Capacitors are electrical parts and hold no refrigerant.',
},
'How many BTU per hour equal one ton of cooling?': {
  '1,000': '1,000 BTU/h is far less than a ton.',
  '3,412': '3,412 BTU/h equals one kilowatt.',
  '100,000': '100,000 BTU/h is more than eight tons.',
},
'Which kind of heat changes state without changing temperature?': {
  'Sensible heat': 'Sensible heat changes temperature.',
  'Radiant heat': 'Radiant heat is a way heat travels, not a state change.',
  'Superheat': 'Superheat is heat added above saturation temperature.',
},
"What happens to a refrigerant's boiling temperature when pressure drops?": {
  'It goes up': 'Higher pressure, not lower, raises boiling temperature.',
  'It stays the same': 'Pressure and saturation temperature are linked.',
  'It doubles exactly': 'The relationship is not a simple doubling.',
},
'What is the sensible heat formula for standard air?': {
  '4.5 × psi × ΔT': '4.5 is the total heat factor used with enthalpy, not psi.',
  '0.433 × CFM × feet': '0.433 is psi per foot of water.',
  '12,000 × CFM × tons': '12,000 converts tons, not airflow.',
},
'What indoor humidity does EPA suggest for homes?': {
  'Above 70% at all times': 'Above 70 percent invites mold and dust mites.',
  'Exactly 10% all year': 'Ten percent is uncomfortably dry.',
  'Humidity does not matter': 'Humidity strongly affects comfort and mold.',
},
'Which instrument measures deep vacuum during evacuation?': {
  'A clamp meter': 'Clamp meters measure current.',
  'A compound gauge': 'Compound gauges cannot read microns.',
  'An anemometer': 'Anemometers measure air speed.',
},
'How is superheat calculated?': {
  'Saturated condensing minus liquid line': 'That calculation gives subcooling.',
  'Supply air minus return air temperature': 'That is the air temperature split.',
  'High pressure minus low pressure': 'A pressure difference is not superheat.',
},
'Where does refrigerant absorb heat from indoor air in cooling mode?': {
  'The condenser': 'The condenser releases heat outdoors.',
  'The compressor': 'The compressor raises pressure; it does not absorb room heat.',
  'The liquid line': 'The liquid line carries warm liquid.',
},
'What enters the compressor in a working system?': {
  'High-pressure liquid': 'High-pressure liquid is in the liquid line.',
  'Subcooled liquid': 'Liquid entering a compressor can damage it.',
  'Oil only': 'Oil circulates with refrigerant; it is not the main input.',
},
'Which charging method fits a TXV system?': {
  'Superheat': 'Superheat is used for fixed-orifice systems.',
  'Amp draw only': 'Amperage alone cannot set a charge.',
  'Sight glass only': 'Residential split systems rarely have sight glasses for charging.',
},
'High superheat with low subcooling usually means what?': {
  'An overcharge': 'Overcharge raises subcooling.',
  'A dirty condenser': 'A dirty condenser raises head pressure and subcooling.',
  'Too much airflow': 'High airflow does not lower subcooling this way.',
},
'Why must blends like R-410A be charged as liquid?': {
  'Liquid charges faster only': 'Speed is not the reason.',
  'Vapor would freeze the coil': 'Vapor charging does not freeze the coil.',
  'The law requires it for all': 'Single-component refrigerants can be charged as vapor.',
},
'Which element in CFCs and HCFCs destroys ozone?': {
  'Fluorine': 'Fluorine is not the ozone-destroying element here.',
  'Hydrogen': 'Hydrogen helps HCFCs break down lower in the atmosphere.',
  'Carbon': 'Carbon is not the cause of ozone depletion.',
},
'When did U.S. production and import of R-22 end?': {
  'July 1, 1992': '1992 is when the venting prohibition began.',
  'January 1, 1996': '1996 is when CFC production had ended.',
  'January 1, 2036': "2036 is the AIM Act's HFC phasedown target year.",
},
'What is reclaimed refrigerant?': {
  'Removed and stored only': 'That describes recovery.',
  'Filtered on site for reuse': 'That describes recycling.',
  'Vented under supervision': 'Venting is prohibited.',
},
'How full may a recovery cylinder be filled?': {
  '100 percent by weight': 'A full cylinder can rupture when liquid expands.',
  '95 percent by volume': 'The rule is 80 percent by weight.',
  '50 percent by weight': 'Fifty percent is safe but not the rule.',
},
'When is system-dependent (passive) recovery allowed?': {
  'Any size of appliance': 'Larger appliances need self-contained recovery.',
  'Low-pressure chillers': 'Chillers hold far more than 15 pounds.',
  'Large rooftop units': 'Rooftop units usually exceed the limit.',
},
'What is the maximum charge of a Type I small appliance?': {
  '15 pounds': 'Fifteen pounds is the passive recovery limit.',
  '50 pounds': 'Fifty pounds is far above the small appliance limit.',
  '200 pounds': 'Two hundred pounds is a Type II recovery threshold, not Type I.',
},
'How high may a low-pressure chiller be pressurized for a leak test?': {
  'About 150 psig': '150 psig would burst the rupture disc.',
  'About 300 psig': '300 psig is high-pressure equipment territory.',
  'About 50 psig': '50 psig exceeds the rupture disc rating.',
},
'What voltage do most residential HVAC control circuits use?': {
  '240 volts AC': '240 volts is line voltage for outdoor units.',
  '12 volts DC': '12 VDC is not the standard control voltage.',
  '480 volts AC': '480 volts is commercial line voltage.',
},
'What does MOCP on a nameplate tell you?': {
  'The smallest wire size allowed': 'Wire sizing uses MCA.',
  'The compressor starting current': 'Starting current is LRA.',
  'The refrigerant charge weight': 'Charge is listed separately.',
},
"How do you reverse a three-phase motor's rotation?": {
  'Swap all three leads': 'Rotating all three keeps the same direction.',
  'Reverse the ground wire': 'The ground does not set rotation.',
  'Change the capacitor': 'Three-phase motors do not use run capacitors for direction.',
},
'What rating must a replacement run capacitor match?': {
  'Any µF, same volts': 'Wrong µF changes motor performance.',
  'Higher µF, lower volts': 'A lower voltage rating can fail.',
  'Same color and size': 'Appearance does not matter.',
},
'What does a contactor do in an air conditioner?': {
  'Stores charge to start motors': 'Capacitors store charge.',
  'Meters refrigerant to the coil': 'Metering devices control refrigerant.',
  'Measures the indoor humidity': 'Sensors measure humidity.',
},
'A compressor reads C-R 1.5 and C-S 3.0 ohms. What should S-R read?': {
  'About 1.5 ohms': 'That is the run winding alone.',
  'About 3.0 ohms': 'That is the start winding alone.',
  'About 0 ohms': 'Zero ohms would indicate a short.',
},
'Which thermostat terminal controls the indoor blower?': {
  'Y': 'Y calls the compressor.',
  'W': 'W calls heat.',
  'O': 'O controls the reversing valve.',
},
'What does the O terminal do on most heat pumps?': {
  'Calls for auxiliary heat': 'Auxiliary heat uses W2 or AUX.',
  'Runs the blower only': 'G runs the blower.',
  'Powers the thermostat': 'R and C power the thermostat.',
},
'You read full voltage across a switch during a call. What does that mean?': {
  'The switch is closed': 'A closed switch shows near zero volts.',
  'The load is shorted': 'A short would trip protection.',
  'The fuse is good': 'This reading says nothing about the fuse.',
},
'Which diagram type best shows control logic?': {
  'A pictorial diagram': 'Pictorial diagrams show physical layout.',
  'A floor plan': 'Floor plans show rooms.',
  'An isometric drawing': 'Isometrics show piping in 3D.',
},
'What most often makes a furnace high limit trip?': {
  'A new thermostat': 'Thermostats do not cause limit trips.',
  'Too much refrigerant': 'Refrigerant is unrelated to the furnace limit.',
  'Low outdoor humidity': 'Outdoor humidity does not trip limits.',
},
'What should you do after overriding a building automation point?': {
  'Leave it overridden': 'Leaving overrides causes problems later.',
  'Delete the point': 'Deleting points breaks the system.',
  'Disable the alarms': 'Alarms protect the building.',
},
}
