# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'The HVAC trade, safety and the science of comfort'
Q = [
('Who issues EPA Section 608 certification?', ['EPA-approved certifying groups', 'Any HVAC supply house', 'Equipment manufacturers', 'Any online course'], 0, 'Only EPA-approved certifying organizations give the proctored exams and certify technicians.'),
('Which HVAC credential is voluntary rather than required by law?', ['NATE certification', 'EPA Section 608', 'A required state license', 'A city mechanical permit'], 0, 'NATE is a voluntary industry certification.'),
('What should be used to pressure-test a refrigerant system?', ['Dry nitrogen with a regulator', 'Pure oxygen from a cylinder', 'Compressed shop air', 'Propane from a tank'], 0, 'Dry nitrogen through a regulator is safe and adds no moisture.'),
('How are A2L refrigerants such as R-454B classified?', ['Mildly flammable', 'Highly toxic', 'Completely inert', 'Highly explosive'], 0, 'A2L means lower toxicity and lower (mild) flammability.'),
('Why must a capacitor be discharged after power is off?', ['It can store a dangerous charge', 'It speeds up the compressor', 'It resets the thermostat', 'It drains the refrigerant'], 0, 'Capacitors hold charge after power is removed and can shock you.'),
('How many BTU per hour equal one ton of cooling?', ['12,000', '1,000', '3,412', '100,000'], 0, 'One ton is 12,000 BTU/h.'),
('Which kind of heat changes state without changing temperature?', ['Latent heat', 'Sensible heat', 'Radiant heat', 'Superheat'], 0, 'Latent heat boils, condenses, melts or freezes a substance at constant temperature.'),
("What happens to a refrigerant's boiling temperature when pressure drops?", ['It goes down', 'It goes up', 'It stays the same', 'It doubles exactly'], 0, 'Lower pressure means a lower saturation (boiling) temperature.'),
('What is the sensible heat formula for standard air?', ['1.08 × CFM × ΔT', '4.5 × psi × ΔT', '0.433 × CFM × feet', '12,000 × CFM × tons'], 0, 'Sensible BTU/h = 1.08 × CFM × temperature change.'),
('What indoor humidity does EPA suggest for homes?', ['Below 60%, ideally 30-50%', 'Above 70% at all times', 'Exactly 10% all year', 'Humidity does not matter'], 0, 'EPA recommends below 60 percent, ideally 30 to 50 percent.'),
('Which instrument measures deep vacuum during evacuation?', ['A micron gauge', 'A clamp meter', 'A compound gauge', 'An anemometer'], 0, 'Only a micron gauge reads deep vacuum accurately.'),
('How is superheat calculated?', ['Suction line temp minus saturated suction', 'Saturated condensing minus liquid line', 'Supply air minus return air temperature', 'High pressure minus low pressure'], 0, 'Superheat is how far the vapor is above its saturation temperature.'),
]
CAT2 = 'The refrigeration cycle and EPA Section 608'
Q2 = [
('Where does refrigerant absorb heat from indoor air in cooling mode?', ['The evaporator', 'The condenser', 'The compressor', 'The liquid line'], 0, 'Boiling refrigerant in the evaporator absorbs heat.'),
('What enters the compressor in a working system?', ['Low-pressure vapor', 'High-pressure liquid', 'Subcooled liquid', 'Oil only'], 0, 'Compressors take in low-pressure superheated vapor.'),
('Which charging method fits a TXV system?', ['Subcooling', 'Superheat', 'Amp draw only', 'Sight glass only'], 0, 'TXVs control superheat, so charge is judged by subcooling.'),
('High superheat with low subcooling usually means what?', ['An undercharge', 'An overcharge', 'A dirty condenser', 'Too much airflow'], 0, 'A starved evaporator and little stored liquid point to low charge.'),
('Why must blends like R-410A be charged as liquid?', ['Their components could separate', 'Liquid charges faster only', 'Vapor would freeze the coil', 'The law requires it for all'], 0, 'Blends can change composition if charged as vapor.'),
('Which element in CFCs and HCFCs destroys ozone?', ['Chlorine', 'Fluorine', 'Hydrogen', 'Carbon'], 0, 'Chlorine released in the stratosphere breaks down ozone.'),
('When did U.S. production and import of R-22 end?', ['January 1, 2020', 'July 1, 1992', 'January 1, 1996', 'January 1, 2036'], 0, 'Since 2020, only recovered, recycled or reclaimed R-22 is available.'),
('What is reclaimed refrigerant?', ['Reprocessed to AHRI 700 purity', 'Removed and stored only', 'Filtered on site for reuse', 'Vented under supervision'], 0, 'Reclaim means reprocessing and analysis to purity by a certified reclaimer.'),
('How full may a recovery cylinder be filled?', ['80 percent by weight', '100 percent by weight', '95 percent by volume', '50 percent by weight'], 0, 'The 80 percent limit leaves room for liquid expansion.'),
('When is system-dependent (passive) recovery allowed?', ['Appliances with 15 lb or less', 'Any size of appliance', 'Low-pressure chillers', 'Large rooftop units'], 0, 'Passive recovery is limited to appliances holding 15 pounds or less.'),
('What is the maximum charge of a Type I small appliance?', ['5 pounds', '15 pounds', '50 pounds', '200 pounds'], 0, 'Small appliances hold 5 pounds or less of refrigerant.'),
('How high may a low-pressure chiller be pressurized for a leak test?', ['About 10 psig', 'About 150 psig', 'About 300 psig', 'About 50 psig'], 0, 'Stay at about 10 psig or less to protect the 15 psig rupture disc.'),
]
CAT3 = 'Electricity, motors and controls'
Q3 = [
('What voltage do most residential HVAC control circuits use?', ['24 volts AC', '240 volts AC', '12 volts DC', '480 volts AC'], 0, 'A step-down transformer supplies 24 VAC for controls.'),
('What does MOCP on a nameplate tell you?', ['The largest breaker or fuse allowed', 'The smallest wire size allowed', 'The compressor starting current', 'The refrigerant charge weight'], 0, 'MOCP is maximum overcurrent protection.'),
("How do you reverse a three-phase motor's rotation?", ['Swap any two supply leads', 'Swap all three leads', 'Reverse the ground wire', 'Change the capacitor'], 0, 'Swapping two leads reverses rotation.'),
('What rating must a replacement run capacitor match?', ['Same µF, equal or higher volts', 'Any µF, same volts', 'Higher µF, lower volts', 'Same color and size'], 0, 'Match microfarads and use an equal or higher voltage rating.'),
('What does a contactor do in an air conditioner?', ['Switches power to compressor and fan', 'Stores charge to start motors', 'Meters refrigerant to the coil', 'Measures the indoor humidity'], 0, 'Its 24-volt coil closes contacts that power the outdoor loads.'),
('A compressor reads C-R 1.5 and C-S 3.0 ohms. What should S-R read?', ['About 4.5 ohms', 'About 1.5 ohms', 'About 3.0 ohms', 'About 0 ohms'], 0, 'S to R equals the sum of C to S and C to R.'),
('Which thermostat terminal controls the indoor blower?', ['G', 'Y', 'W', 'O'], 0, 'G energizes the fan.'),
('What does the O terminal do on most heat pumps?', ['Energizes the reversing valve in cooling', 'Calls for auxiliary heat', 'Runs the blower only', 'Powers the thermostat'], 0, 'O-type valves are energized in cooling.'),
('You read full voltage across a switch during a call. What does that mean?', ['The switch is open', 'The switch is closed', 'The load is shorted', 'The fuse is good'], 0, 'An open switch drops the source voltage across itself.'),
('Which diagram type best shows control logic?', ['A ladder diagram', 'A pictorial diagram', 'A floor plan', 'An isometric drawing'], 0, 'Ladder schematics show how each load is controlled.'),
('What most often makes a furnace high limit trip?', ['Low airflow', 'A new thermostat', 'Too much refrigerant', 'Low outdoor humidity'], 0, 'Low airflow overheats the heat exchanger.'),
('What should you do after overriding a building automation point?', ['Return it to automatic', 'Leave it overridden', 'Delete the point', 'Disable the alarms'], 0, 'Overrides left in place waste energy and hide problems.'),
]
