UNIT = {
"title": "Testing, troubleshooting and modern systems",
"summary": "How to measure safely with the right instrument and category rating, a step-by-step method for finding faults, low-voltage, data and smart-home wiring with smoke and CO alarms, the basics of solar, batteries and EV charging, and generators and backup power without dangerous backfeed.",
"lessons": [
{
"title": "Meters and test instruments",
"objective": "Choose the right test instrument and measurement category for a task, measure voltage, current, resistance and continuity correctly, and recognize the limits and false readings of common testers.",
"content": """A meter is an electrician's eyes. Used well, it tells you exactly what a circuit is doing. Used badly, or with the wrong meter, it can give false comfort or explode in your hand.

The digital multimeter (DMM). A multimeter measures:
- AC and DC voltage: connect the leads across (in parallel with) the points you want to compare. The meter has very high resistance, so it barely affects the circuit.
- Resistance and continuity: only on de-energized circuits. The meter supplies its own small current. Continuity mode beeps when resistance is very low, which is useful for checking fuses, switches and conductors.
- Current: with the leads, current is measured in series, which means opening the circuit and passing the current through the meter. Most meters' current inputs are fused and limited (often 10 A). For building circuits, electricians usually measure current with a clamp meter instead.

Clamp meters. A clamp meter measures current by sensing the magnetic field around a conductor, without breaking the circuit. Clamp around one conductor only: clamping a whole cable (hot and neutral together) reads near zero, because the two currents cancel. That cancellation is itself useful: a clamp around both conductors of a circuit that reads a few amperes means current is leaking somewhere else, which is a ground-fault clue.

Measurement categories (CAT ratings). Meters are rated under the international standard IEC 61010 for the voltage surges (transients) they can survive at different places in an electrical system. The closer you are to the utility supply, the larger the possible transient:
- CAT IV: the origin of the installation: the utility service, meter base, service drop and overhead lines.
- CAT III: distribution in the building: panelboards, feeders, bus duct, fixed equipment such as motors and hard-wired equipment.
- CAT II: receptacle circuits and plug-in loads.
- CAT I: protected electronic circuits.
Each category is paired with a voltage (for example, CAT III 600 V or CAT IV 600 V). A meter rated CAT III 1000 V / CAT IV 600 V is common for electricians. Using a CAT II meter in a service panel risks an internal arc during a surge. Check the rating on both the meter and the test leads, and use leads with finger guards and shrouded tips.

Other instruments.
- Non-contact voltage tester (NCV): a quick screen for the presence of AC voltage. Not proof of absence of voltage (Unit 1).
- Two-pole voltage tester (solenoid or electronic): rugged, simple, and good for quick go/no-go checks.
- Plug-in receptacle tester: shows common wiring faults with lights, but it can miss some (for example, a bootleg ground, where neutral and ground are jumpered at the receptacle, can show as "correct"). Confirm suspicious receptacles with a meter.
- GFCI tester: creates a small leakage current to confirm a GFCI trips. Use the device's own test button too.
- Insulation resistance tester (megohmmeter, often called a megger after one brand): applies a high DC test voltage (for example 500 or 1,000 V) to measure insulation resistance in megohms. Used on motors, feeders and new installations. Disconnect sensitive electronics first, and discharge the circuit after testing.
- Thermal imaging camera: shows hot spots from overloaded conductors and loose connections in energized equipment, from a safe distance, without opening anything beyond what the procedure allows.
- Circuit tracer (breaker finder): a transmitter and receiver that help identify which breaker feeds an outlet.

Ghost voltage. Modern high-impedance digital meters can read "phantom" or "ghost" voltage on a disconnected conductor that runs next to energized conductors, through capacitive coupling. A dead wire might read 30 or 60 volts. Many meters offer a low-impedance (LoZ) mode that loads the circuit slightly and makes ghost voltage disappear while real voltage remains. Never assume a reading is ghost voltage: treat it as live until you prove otherwise.

Safe measuring habits.
- Inspect leads for cracks and exposed metal before use.
- Set the meter's function before connecting the leads. Measuring voltage while the meter is set to current or resistance can blow its fuse or worse.
- Connect the ground or neutral lead first and remove it last.
- Keep one hand away from the work when possible and stand to the side of panels.
- Use the live-dead-live method every time you verify absence of voltage.
- Replace blown meter fuses only with the exact high-energy fuse type the manufacturer specifies.

Recording readings. Write down what you measured, where and when. A measurement log turns troubleshooting from guesswork into evidence, and it protects you if a dispute arises.""",
"example": """Show me: three readings at a "dead" receptacle.

A customer says a receptacle stopped working. With a CAT III meter, the electrician measures at the receptacle:
- Hot to neutral: 0 V.
- Hot to ground: 118 V.
- Neutral to ground: 118 V. (Wait. That is odd: neutral to ground should be near zero.)

Interpretation: the hot conductor is live (hot to ground reads 118 V). The neutral reads 118 V to ground too, which means the neutral is open somewhere upstream and is connected back through a load to the hot side, so it "floats" up to the hot voltage. Because hot and neutral are at the same voltage, hot to neutral reads zero.

Conclusion: an open neutral between this receptacle and the panel, likely a loose splice or a failed push-in connection at an upstream receptacle. The next step is to lock out the circuit and check connections in the upstream boxes, starting with the receptacle nearest this one.""",
"terms": [
{"t": "Measurement category (CAT rating)", "d": "An IEC 61010 rating for the transient voltages a meter can withstand at a location: CAT IV at the service origin down to CAT I for protected electronics."},
{"t": "Clamp meter", "d": "A meter that measures current by sensing the magnetic field around a conductor without breaking the circuit."},
{"t": "Insulation resistance tester", "d": "An instrument (megohmmeter) that applies high DC voltage to measure insulation resistance in megohms."},
{"t": "Ghost voltage", "d": "A false voltage reading on a disconnected conductor caused by coupling from nearby energized conductors."},
{"t": "Bootleg ground", "d": "An illegal jumper between neutral and ground at a receptacle that fools simple plug-in testers."},
],
"apply": "Check the CAT ratings on a meter and its leads (yours, a school's or a store display). Write where on a building's electrical system the meter may be used and where it may not. Then write a one-page safe-measuring checklist to keep in your meter case. Save both to your portfolio.",
"practice": [
{"task": "A clamp meter around a single 120-V hot conductor reads 9 A. Around both the hot and neutral of the same circuit it reads 0.4 A. What does the 0.4 A suggest?", "answer": "About 0.4 A is returning by a path other than the neutral, such as the equipment ground, a bonded water pipe or a mixed neutral from another circuit. It is a leakage or wiring fault clue to investigate."},
{"task": "Which measurement category is needed to measure at a utility meter base?", "answer": "CAT IV, rated for the voltage present."},
{"task": "A disconnected conductor reads 42 V on a high-impedance meter. What should you do?", "answer": "Treat it as possibly live. Switch to a low-impedance (LoZ) mode or use a solenoid-type tester; if the reading collapses it was likely ghost voltage. Confirm with live-dead-live before touching."},
],
"quiz": [
{"q": "How do you connect a meter to measure voltage?", "choices": ["Across the two points, in parallel", "In series by opening the circuit", "Around one conductor with a clamp", "Only after the circuit is disconnected"], "answer": 0, "explanation": "Voltage is a difference between two points, measured in parallel."},
{"q": "Where is a CAT III meter appropriate?", "choices": ["Panelboards, feeders and fixed equipment in a building", "Only battery-powered toys", "Overhead utility lines", "Only inside laptops"], "answer": 0, "explanation": "CAT III covers distribution-level circuits inside buildings."},
{"q": "Why does a clamp meter read near zero when clamped around both conductors of a cable?", "choices": ["The equal and opposite currents cancel their fields", "The meter cannot read AC current", "The cable has no current flowing", "The insulation blocks the magnetic field"], "answer": 0, "explanation": "Outgoing and returning currents produce opposing fields that cancel."},
],
"sources": [
["OSHA: Electrical safety topics", "https://www.osha.gov/electrical"],
["NFPA 70E: Standard for Electrical Safety in the Workplace", "https://www.nfpa.org/codes-and-standards/nfpa-70e-standard-development/70e"],
["NIOSH (CDC)", "https://www.cdc.gov/niosh/index.html"],
],
},
{
"title": "A troubleshooting method that works",
"objective": "Apply a systematic troubleshooting process to open circuits, short circuits, ground faults and high-resistance connections, using half-splitting and evidence from measurements.",
"content": """Troubleshooting is the skill that separates a good electrician from a great one. The great ones are not lucky. They follow a method, and they let measurements, not hunches, tell them where to look.

A six-step method.
1. Gather information. Ask the customer what happened, when, and what changed. "It worked until the painters came" points to a nicked cable or a backstabbed receptacle that was pushed back too hard. Look at the panel, the directory and any tripped devices.
2. Confirm the symptom. See it yourself. Is the breaker tripped, the GFCI tripped, or is the circuit live but the device not working?
3. Think about possible causes. Use what you know about circuits: an open, a short, a ground fault, a high-resistance connection, an overload, a failed device or a design problem.
4. Test to narrow it down. Measure, and use half-splitting (below) to cut the search area in half with each test.
5. Repair the cause, not just the symptom. A melted receptacle is a symptom; the loose connection or overload that melted it is the cause.
6. Verify and document. Test the whole circuit after the repair, explain the cause to the customer, and record what you found.

The four classic faults.
- Open circuit: a break in the path. Symptoms: outlets dead beyond a certain point, lights that do not work although the breaker is on. Common causes: a loose splice, a failed push-in connection, a broken conductor, a failed switch. An open neutral can make outlets read hot-to-ground but not hot-to-neutral (the example in Lesson 1).
- Short circuit: hot touching neutral or another hot. Symptom: the breaker trips immediately, often with a pop. Common causes: a pinched cable, a screw through a cable, a failed appliance, conductors touching in a crowded box.
- Ground fault: hot touching a grounded metal part or the EGC. Symptom: the breaker trips (or a GFCI trips at low levels). Common causes: insulation damaged against a metal box edge, water in an outdoor box, a failing appliance heating element.
- High-resistance connection: a loose or corroded connection that still carries current but heats up. Symptoms: flickering lights, warm or discolored devices, a burning smell, voltage that sags under load. A thermal camera or a voltage-drop test under load finds these.

Half-splitting. On a circuit with eight receptacles in a row, the third one is dead and so are those after it. Rather than opening every box, the electrician reasons: the fault is between receptacle two (working) and receptacle three (dead). That is where the first box to open is. On a long run with no clues, test at a point near the middle; whichever half shows the fault becomes the new search area. Each test halves the problem.

Finding a short or ground fault safely. With the circuit locked out:
- Disconnect loads (unplug appliances, remove lamps or open switches) and test again; if the fault clears, a load was the problem.
- Use an ohmmeter (de-energized only) to measure hot to neutral and hot to ground. A near-zero reading means a short or fault still exists in the wiring.
- Divide the circuit at a box in the middle (separating the downstream conductors) and test each half.
- An insulation resistance tester can find faults that an ordinary ohmmeter misses, because it tests at a higher voltage. Disconnect devices and electronics first.

Nuisance tripping of GFCIs and AFCIs.
- GFCIs: moisture in outdoor or basement boxes, appliances with small leakage (some older refrigerators and freezers, heating elements), long cable runs and shared neutrals between circuits.
- AFCIs: shared neutrals or neutrals from one circuit landed with another, neutral-to-ground contact downstream, damaged cords, loose connections and, occasionally, interference from certain equipment. Many AFCI breakers show a trip-cause code with a light pattern; check the manufacturer's guide.
Do not "fix" nuisance trips by replacing the protection with a standard breaker. The trip is usually telling you something true.

Voltage drop under load. A circuit can read 120 V with nothing running and 102 V with a heater on. That loss under load points to a high-resistance connection or an undersized run. Measure at the panel and at the outlet with the load running and compare. The difference is the drop in the wiring and its connections.

Documentation and communication. Write down each test and result. Explain to the customer in plain words what failed, why, what you did and anything else you noticed (for example, "Other receptacles in this house use the same push-in connections; we recommend we check them"). Clear explanation builds trust and repeat business.""",
"example": """Show me: lights flicker in one room.

1. Information: the flicker started a month ago and is worse when the microwave runs. The microwave is on a different circuit, in the same kitchen.
2. Symptom confirmed: flicker appears when the microwave starts.
3. Possible causes: a shared neutral problem, a loose connection in a common neutral path, a loose service neutral (affects the whole house), or simply normal dimming from a large load.
4. Tests: voltage at a receptacle in the flickering room: 121 V with the microwave off, 109 V with it on. At the same time, voltage on a receptacle on the opposite leg rises from 121 V to 129 V. One leg dropping while the other rises points to a neutral problem shared by both legs: likely the service or main neutral connection. The electrician tightens nothing yet, because service neutral problems involve the utility's side too.
5. Repair: the electrician finds a loose, heat-discolored neutral lug in the main panel (after following the utility and lockout procedure). The lug is repaired and torqued to specification; the utility checks its connection at the transformer and service drop.
6. Verify: the voltages stay steady with the microwave on. The customer receives an explanation that this was a serious fire and equipment risk, now fixed.""",
"terms": [
{"t": "Half-splitting", "d": "A troubleshooting method that tests near the middle of a system so each test cuts the search area in half."},
{"t": "High-resistance connection", "d": "A loose or corroded connection that carries current but produces heat and voltage drop."},
{"t": "Open neutral", "d": "A break in the grounded conductor; in a split-phase system it can cause voltages to swing high and low on different circuits."},
{"t": "Nuisance tripping", "d": "Repeated tripping of a protective device; usually a sign of a real wiring or equipment problem that must be found."},
{"t": "Voltage drop test under load", "d": "Comparing voltage at the source and the load while the load runs to find resistance in the wiring or connections."},
],
"apply": "Write a troubleshooting case study from your own experience or a realistic scenario: the symptom, the questions you would ask, the tests you would run in order (with expected readings), the likely cause and the repair. Use the six-step method. Save it to your portfolio.",
"practice": [
{"task": "A string of six receptacles: numbers 1 to 3 work, 4 to 6 are dead, the breaker is on. Where do you look first, and why?", "answer": "In the box of receptacle 3 and then receptacle 4, because the open is between the last working outlet and the first dead one; the feed to receptacle 4 most likely passes through receptacle 3's connections."},
{"task": "A breaker trips immediately when reset, even with everything unplugged. What test do you do next, with the circuit locked out?", "answer": "Measure resistance from hot to neutral and from hot to ground with an ohmmeter; then split the circuit at a middle box and test each half to locate the short or ground fault."},
{"task": "Why should a nuisance-tripping AFCI not be replaced with a standard breaker?", "answer": "The AFCI is required protection and usually trips for a real reason (shared neutral, neutral-ground contact, arcing). Replacing it removes required fire protection and leaves the problem in place."},
],
"quiz": [
{"q": "What is the first step in the troubleshooting method?", "choices": ["Gather information about what happened", "Replace the breaker", "Open every box on the circuit", "Reset the breaker several times"], "answer": 0, "explanation": "Information about what happened and what changed guides every test that follows."},
{"q": "A circuit reads 120 V with no load and 101 V with a heater running. What does this suggest?", "choices": ["A high-resistance connection or undersized wiring", "A perfectly healthy circuit", "A failed meter", "An overcurrent device rated too small"], "answer": 0, "explanation": "Large voltage loss under load points to resistance in the wiring or connections."},
{"q": "When can you measure resistance on a circuit?", "choices": ["Only when it is de-energized", "Only when it is fully loaded", "Any time, live or dead", "Only on 240-V circuits"], "answer": 0, "explanation": "Ohmmeters supply their own current and must be used on de-energized circuits."},
],
"sources": [
["OSHA: Electrical safety topics", "https://www.osha.gov/electrical"],
["U.S. Fire Administration (FEMA)", "https://www.usfa.fema.gov/"],
["Electrical Safety Foundation (ESFi)", "https://www.esfi.org/"],
],
},
{
"title": "Low-voltage, data, smart homes and alarms",
"objective": "Distinguish power-limited (Class 2) and communications wiring from power wiring, apply separation rules, and describe correct installation of interconnected smoke and carbon monoxide alarms and common smart-home devices.",
"content": """More of every building's wiring is now low voltage: data networks, security cameras, thermostats, doorbells, speakers, lighting controls and alarms. Electricians increasingly install it, and they must know how it differs from power wiring.

Power-limited circuits. The NEC treats circuits supplied by listed power-limited sources differently from ordinary power circuits. The most common are Class 2 circuits: their power source (a listed Class 2 transformer or power supply) limits voltage and current so the circuit presents little fire or shock risk. Examples: doorbells, thermostats (often 24 V AC), many LED tape-light drivers, and control wiring for HVAC. Because the energy is limited, Class 2 wiring has relaxed rules on wiring methods, but it has strict rules about staying apart from power wiring. Class 3 circuits allow more power, with more restrictions. The NEC reorganized its articles on these circuits in the 2023 edition, so check your edition's numbering.

Separation. The main danger is a power conductor faulting into low-voltage wiring and carrying line voltage into a thermostat, a doorbell button or a network jack. So, in general:
- Class 2 and communications conductors may not share a raceway, box or enclosure with power conductors unless a listed barrier separates them or a specific exception applies (for example, some devices are listed to combine them).
- In open spaces, keep them apart, and use separate openings into boxes.
- Low-voltage cable must not be strapped to or supported by power raceways or cables, with limited exceptions.
- Abandoned low-voltage and communications cable that is accessible must be removed in many cases, to reduce fuel load and clutter.

Communications cabling. Chapter 8 of the NEC covers communications circuits (telephone, data), radio and TV, and network-powered broadband. Data networks use twisted-pair cable (Category 5e, 6 and 6A) and fiber. Cable ratings for fire behavior matter: plenum-rated cable (CMP) is required in air-handling spaces that are plenums; riser cable (CMR) in vertical shafts; general-purpose (CM) elsewhere where permitted. Communications installers also follow TIA cabling standards for performance (pulling tension, bend radius, maximum run length of about 100 meters for a twisted-pair channel).

Power over Ethernet (PoE). PoE sends DC power and data over the same twisted-pair cable to cameras, wireless access points and even lights. Higher-power PoE heats bundled cables, and the NEC includes rules that limit bundle sizes or require cables rated for the current. Follow the manufacturer's and the code's limits.

Smoke alarms. Fire safety codes adopted in most places (the International Residential Code and NFPA 72) require smoke alarms in new dwellings:
- In each sleeping room, outside each sleeping area in the immediate vicinity of the bedrooms, and on each level including basements.
- Powered from the building wiring with battery backup in new construction.
- Interconnected, so when one sounds, all sound (by a wire or a listed wireless system).
Electricians often install the circuit and the interconnect wire (a three-wire cable with a separate interconnect conductor). Do not put smoke alarms on circuits that can be switched off by a wall switch, and follow the AHJ's rules about AFCI and GFCI protection on those circuits. Smoke alarms wear out: manufacturers and NFPA say to replace them about every 10 years.

Carbon monoxide (CO) alarms. Codes require CO alarms in dwellings with fuel-burning appliances or attached garages, typically outside sleeping areas and on levels as the code specifies. Combination smoke and CO alarms are common. Placement must follow the manufacturer's instructions and the local code.

Smart-home devices.
- Smart switches and dimmers usually need a neutral at the switch box (Unit 4), and some need specific load types.
- Video doorbells often need a transformer with a higher VA rating than an old chime transformer.
- Smart thermostats often need a "C" (common) wire from the HVAC control transformer.
- Wireless devices still connect to power and must be listed and installed according to their instructions.
- Network gear (hubs, switches, routers) needs reliable power and, often, dedicated receptacles in a structured media panel.

Planning for the future. Many electricians now run spare conduit or extra low-voltage cable to likely future locations (a TV wall, a garage for an EV charger's network connection, an attic for a future solar monitoring device). A few dollars of conduit during rough-in saves much more later.

Fire alarm systems. Commercial fire alarm systems are life-safety systems governed by NFPA 72 and local fire codes. In many states they require separate licensing or certifications (for example, through specialty licenses or national certifications). Electricians often install the conduit and power while fire alarm technicians design, connect and program the system.""",
"example": """Show me: adding a video doorbell and smart thermostat.

Doorbell: the existing chime transformer is marked 16 V, 10 VA. The video doorbell's instructions require 16 to 24 V AC and at least 30 VA. The electrician replaces the transformer with a listed Class 2 transformer rated 24 V, 40 VA, mounted on a junction box with the 120-V connections inside the box and the low-voltage terminals outside, as the transformer is designed. The low-voltage wires stay outside the power box.

Thermostat: the smart thermostat needs a C wire. The existing thermostat cable has five conductors but only four are used. At the furnace control board, the electrician (with power off) connects the spare conductor to the C terminal of the 24-V control transformer and to the thermostat's C terminal.

Separation: the doorbell's low-voltage cable crosses near a receptacle box in the hallway; it is routed through its own hole in the stud and not run through the receptacle box.""",
"terms": [
{"t": "Class 2 circuit", "d": "A power-limited circuit supplied by a listed source that limits voltage and current, such as doorbell and thermostat wiring."},
{"t": "Plenum-rated cable (CMP)", "d": "Communications cable listed for use in air-handling spaces because of its low smoke and flame spread."},
{"t": "Power over Ethernet (PoE)", "d": "Sending DC power and data over the same twisted-pair cable to devices like cameras and access points."},
{"t": "Interconnected smoke alarms", "d": "Smoke alarms linked so that when one detects smoke, all sound."},
{"t": "C wire", "d": "The common conductor from an HVAC system's 24-V control transformer, used to power smart thermostats."},
],
"apply": "Survey the low-voltage systems in a home or building you know: doorbell, thermostat, network, cameras, smoke and CO alarms. For each, note its power source, where its wiring runs, and whether it is properly separated from power wiring. Check the date on one smoke alarm (back side) and whether it is due for replacement. Save it to your portfolio.",
"practice": [
{"task": "May a Class 2 thermostat cable be run through the same box as a 120-V receptacle with no barrier?", "answer": "No. Class 2 conductors generally must be separated from power conductors and may not share a box or raceway with them unless a listed barrier or specific exception applies."},
{"task": "Where are smoke alarms required in a new two-story home with three upstairs bedrooms and a basement?", "answer": "In each of the three bedrooms, outside the sleeping area (in the upstairs hall near the bedrooms), on each level (main floor and basement), all hardwired with battery backup and interconnected, following the local code."},
{"task": "What type of communications cable is required in a ceiling space used as an air plenum?", "answer": "Plenum-rated cable (CMP), or cable in a raceway or wiring method permitted in that space."},
],
"quiz": [
{"q": "Why must Class 2 wiring be kept separate from power wiring?", "choices": ["A power fault could put line voltage on low-voltage parts", "Class 2 wiring carries more current", "Power wiring needs the extra space for heat", "Separation is optional good practice only"], "answer": 0, "explanation": "Separation prevents a power fault from energizing low-voltage devices people touch."},
{"q": "What does interconnection of smoke alarms do?", "choices": ["Makes all alarms sound when one detects smoke", "Lets alarms share a battery", "Turns off alarms during cooking", "Sends a text to the fire department automatically"], "answer": 0, "explanation": "Interconnected alarms all sound together, alerting everyone in the home."},
{"q": "A smart thermostat stays dead after installation. What is a common cause?", "choices": ["No C (common) wire for 24-V power", "The furnace is too large", "The Wi-Fi password", "The thermostat is mounted too high"], "answer": 0, "explanation": "Many smart thermostats need a common wire from the control transformer."},
],
"sources": [
["U.S. Fire Administration (FEMA)", "https://www.usfa.fema.gov/"],
["National Fire Protection Association (NFPA)", "https://www.nfpa.org/"],
["CDC: Carbon monoxide poisoning", "https://www.cdc.gov/carbon-monoxide/"],
],
},
{
"title": "Solar, batteries and EV charging",
"objective": "Describe how solar PV systems, energy storage and EV charging connect to building wiring, apply the continuous-load rule to EV chargers, and explain rapid shutdown and the busbar limit for solar connections.",
"content": """Electrification is changing the trade. Solar panels, home batteries, heat pumps and electric vehicle chargers are now ordinary jobs, and they bring their own code articles, hazards and calculations.

EV charging basics.
- Level 1: a cord set plugged into a 120-V receptacle. Slow, but enough for some drivers.
- Level 2: 208-V or 240-V equipment (EVSE, electric vehicle supply equipment), hard-wired or plugged into a 240-V receptacle. The common home installation.
- DC fast charging: high-power commercial equipment that converts to DC and charges much faster; supplied from three-phase services.
The NEC's Article 625 covers EV charging equipment.

The continuous-load rule for EVSE. EV charging is treated as a continuous load, so the branch circuit and overcurrent device must be rated at least 125 percent of the EVSE's maximum load. A charger set to deliver 48 A needs at least a 60-A circuit (48 × 1.25 = 60). A charger set to 32 A needs at least a 40-A circuit. Many Level 2 chargers can be set to a lower current to fit an existing service.

Other EV points. Receptacles installed for EV charging need GFCI protection under recent editions. Outdoor equipment must be listed for outdoor use. Read the instructions: they specify circuit size, conductor type and whether a neutral is needed. Before adding an EV charger, check the existing service with a load calculation (Unit 6), because a 40-A or 60-A continuous load can push an older service over its limit. Load management systems (energy management or power control systems) can limit charging when other loads are high, avoiding a service upgrade. The 2026 NEC added rules allowing some load calculations to use the setpoint of a listed power control system.

Solar photovoltaic (PV) systems.
- PV modules (panels) produce DC electricity whenever light falls on them. You cannot switch off the sun, so PV conductors can be energized even when every breaker is off. Covering modules or following the system's shutdown procedure is part of safe work.
- An inverter converts DC to AC that matches the utility. Systems use string inverters, microinverters at each module, or DC optimizers.
- Article 690 of the NEC covers PV systems; Article 705 covers connecting power sources (interconnection) to the building and the grid.
- Rapid shutdown: PV systems on buildings must have a rapid shutdown function so firefighters can reduce the voltage of conductors on and near the roof quickly. An initiation device (often a labeled switch near the service) starts it.
- Labels: PV systems need specific warning labels and a directory showing where all power sources and disconnects are.

The busbar limit (a common exam calculation). When a PV inverter's output is connected through a breaker in an existing panel (a load-side connection), the panel's busbar can be fed from two directions: the main breaker and the solar breaker. One common NEC method, often called the 120 percent rule, allows the sum of 125 percent of the inverter's output current and the main breaker rating to be up to 120 percent of the busbar rating, when the solar breaker is at the opposite end of the busbar from the main. For a 200-A busbar with a 200-A main: 200 × 1.2 = 240 A, leaving 40 A for the solar breaker. Other permitted methods exist, such as supply-side connections or a smaller main breaker, and the details depend on your edition.

Energy storage systems (ESS). Home batteries store energy from solar or the grid and can power selected loads during outages. Article 706 covers ESS; Article 480 covers stationary batteries in general. Batteries are always energized and can deliver very high fault currents, and lithium-ion systems have specific fire safety requirements for location, spacing and ventilation from the fire and building codes. Install only listed systems, exactly as their instructions require.

Utility interconnection. Connecting a PV system or battery to the grid requires the utility's interconnection approval (an application and agreement) as well as the local permit and inspection. The utility may require specific disconnects, meters or labels.

Who does this work. In many states, PV and battery installation requires an electrical license, or a specific solar license, for the electrical connections. Voluntary professional certifications exist, such as those offered by the North American Board of Certified Energy Practitioners (NABCEP). Check your state board's rules.

A word on incentives. Federal, state and utility incentives for solar, batteries and chargers change often, and some federal credits for homeowners have ended. Do not promise a customer an incentive: point them to the official program page and their tax professional.""",
"example": """Show me: adding solar to a 200-A panel.

A home has a 200-A main breaker on a 200-A busbar. The planned inverter's maximum continuous output is 32 A at 240 V.

Solar breaker: 32 × 1.25 = 40 A, so a 40-A, two-pole breaker.
120 percent rule check: 200 × 1.2 = 240 A allowed. Main breaker + solar breaker = 200 + 40 = 240 A. The sum equals the limit, so the connection is permitted if the solar breaker is at the opposite end of the busbar from the main and the panel is labeled as required.

If the inverter were 40 A (needing a 50-A breaker): 200 + 50 = 250 A, over the 240-A limit. Options: a supply-side connection, replacing the main with a 190-A or smaller breaker if the load calculation allows, or a panel with a larger busbar. Each option is checked against the edition in force and the utility's requirements.""",
"terms": [
{"t": "EVSE", "d": "Electric vehicle supply equipment: the charger hardware and its connection to the vehicle."},
{"t": "Inverter", "d": "Equipment that converts DC from PV modules or batteries into AC that matches the utility supply."},
{"t": "Rapid shutdown", "d": "A required PV function that quickly reduces voltage on conductors on and near a roof for firefighter safety."},
{"t": "120 percent rule", "d": "A common method for load-side PV connections allowing the main breaker plus 125 percent of inverter current to reach 120 percent of the busbar rating."},
{"t": "Energy storage system (ESS)", "d": "A listed battery system that stores energy for later use, covered by NEC Article 706 and fire code rules."},
],
"apply": "Plan an EV charger installation for a home you know. Record the service size and panel spaces, choose a charger current setting, calculate the circuit size with the 125 percent rule, describe the route, and note whether a load calculation suggests the service can carry it (or whether load management is needed). Save it to your portfolio.",
"practice": [
{"task": "A Level 2 charger will be set to 40 A. What is the minimum circuit rating?", "answer": "40 × 1.25 = 50 A."},
{"task": "A 225-A busbar has a 200-A main breaker. Using the 120 percent rule, what is the largest solar breaker allowed?", "answer": "225 × 1.2 = 270 A; 270 − 200 = 70 A, so a solar breaker up to 70 A (placed at the opposite end of the busbar)."},
{"task": "Why can PV conductors be energized when the main breaker and inverter are off?", "answer": "PV modules produce DC voltage whenever light hits them, so the DC conductors from the modules can be live regardless of AC breakers, until rapid shutdown or other controls reduce it."},
],
"quiz": [
{"q": "How is EV charging treated for circuit sizing?", "choices": ["As a continuous load at 125 percent", "As a noncontinuous load at 100 percent", "As a motor load at 250 percent", "It is exempt from sizing rules"], "answer": 0, "explanation": "EVSE loads are continuous, so circuits are sized at 125 percent."},
{"q": "What is the purpose of PV rapid shutdown?", "choices": ["To reduce voltage on rooftop conductors for firefighter safety", "To speed up solar production", "To disconnect the utility meter", "To charge batteries faster"], "answer": 0, "explanation": "Rapid shutdown lowers conductor voltage on and near the roof so firefighters can work more safely."},
{"q": "Which NEC article covers EV charging equipment?", "choices": ["Article 625", "Article 690", "Article 250", "Article 430"], "answer": 0, "explanation": "Article 625 covers electric vehicle power transfer systems."},
],
"sources": [
["U.S. Department of Energy, Alternative Fuels Data Center: Charging electric vehicles at home", "https://afdc.energy.gov/fuels/electricity-charging-home"],
["U.S. Department of Energy: Homeowner's guide to going solar", "https://www.energy.gov/eere/solar/homeowners-guide-going-solar"],
["NABCEP: North American Board of Certified Energy Practitioners", "https://www.nabcep.org/"],
],
},
{
"title": "Generators, standby power and backfeed",
"objective": "Explain why backfeed is deadly, choose a legal connection method (transfer switch or listed interlock) for a generator, and apply carbon monoxide and generator sizing basics.",
"content": """After storms, generator work fills electricians' schedules. It is also where some of the most dangerous do-it-yourself mistakes happen. An electrician's job is to provide backup power that cannot hurt the customer, the neighbors or the lineworkers fixing the grid.

Backfeed: the deadly mistake. When a generator is connected to a home's wiring without isolating it from the utility, its power can flow out through the service, back into the utility's transformer and up to high voltage on the lines. A 240-V generator feeding a utility transformer can put thousands of volts on lines that lineworkers believe are dead. People have been killed this way. A common illegal method is a "double male" cord plugged from the generator into a dryer or other receptacle, sometimes called a suicide cord. It can also energize exposed prongs and start fires. Never install, recommend or tolerate it.

Legal connection methods.
- Transfer switch: a switch that connects the home's loads either to the utility or to the generator, never both. Manual transfer switches are common for portable generators; automatic transfer switches (ATS) sense a utility outage, start a standby generator and transfer the load.
- Listed interlock kit: a mechanical device for a specific panel that makes it impossible to turn on the generator breaker unless the main breaker is off. It must be listed for that panel model.
- Cord-and-plug connection: running separate extension cords from the generator's receptacles to individual appliances avoids connecting to the house wiring at all; cords must be rated for the load and outdoor use.
All connections to premises wiring require a permit in most places, and the generator's inlet, transfer equipment and labels must meet the NEC (Article 702 covers optional standby systems; Article 445 covers generators).

Carbon monoxide kills. Portable generators produce carbon monoxide (CO), a colorless, odorless gas. The U.S. Consumer Product Safety Commission (CPSC) and CDC warn:
- Never run a generator inside a home, garage, basement, crawl space or shed, even with doors or windows open.
- Place it outdoors, at least 20 feet from the house, with the exhaust directed away from windows, doors and vents.
- Install battery-operated or battery-backup CO alarms in the home.
Electricians should install the generator inlet in a location that makes safe placement natural and should explain these rules to every customer.

Sizing a generator. Customers usually ask, "What size do I need?" The answer depends on what must run.
- List the loads to run during an outage: refrigerator, freezer, sump pump, furnace blower, well pump, some lights, medical equipment, perhaps an air conditioner.
- Running watts: the power each load uses while running.
- Starting (surge) watts: motors draw several times their running power for a moment when starting. The generator must handle the largest starting load plus everything else running.
- Add a margin and consider which loads can be staggered (start the well pump, then the refrigerator).
For whole-house standby generators, the electrician and supplier use a load calculation and the manufacturer's sizing tools. Some systems use load-shedding modules that turn off large loads (such as an air conditioner) when the generator is near capacity.

Standby generator installations. Permanently installed generators (usually natural gas or propane) involve:
- A concrete or composite pad, placed as the manufacturer and local codes require for distance from openings and property lines.
- Fuel piping by a licensed gas fitter or plumber, sized for the generator.
- An automatic transfer switch, either whole-house (service-rated) or for selected circuits.
- Grounding and bonding consistent with whether the transfer switch switches the neutral (a separately derived system) or not.
- Labels and, for service-rated equipment, the emergency disconnect requirements of recent editions.
- Startup, testing and maintenance instructions for the customer, including the generator's exercise schedule.

Medical and critical needs. Some customers rely on power for medical devices (oxygen concentrators, CPAP, home dialysis). Encourage them to register with their utility's medical or critical-care program if one exists, plan backup power, and talk with their health care provider. Never tell a customer that a generator installation guarantees uninterrupted power.

Other backup sources. Battery systems with an automatic transfer function and EVs with bidirectional charging can provide backup power too. They raise the same backfeed and interconnection issues, solved by listed equipment that isolates the home from the grid during an outage.""",
"example": """Show me: a portable generator inlet for a family.

The family has a 7,500-running-watt, 240-V portable generator and wants to power the refrigerator, freezer, furnace blower, sump pump, some lights and the well pump.

1. Connection: a listed interlock kit for their panel model, a 30-A, 240-V generator inlet box outside, and a 30-A two-pole breaker in the panel for the generator feed. Permit pulled.
2. Location: the inlet is mounted on the back wall, so the generator can sit at least 20 feet from the house on a level pad, exhaust pointing toward the yard, away from windows.
3. Sizing check: running loads total about 4,800 W; the largest starting load (the well pump) needs about 4,000 W extra for a moment, so the electrician advises starting the well pump first, then the other loads.
4. Safety: the family receives a laminated card: main breaker off first, then generator breaker on; generator outdoors only; CO alarms tested; refuel only when the generator is off and cool.
5. Test: with the main off and the interlock in place, the generator powers the selected circuits. The electrician demonstrates that the generator breaker cannot be turned on while the main is on.""",
"terms": [
{"t": "Backfeed", "d": "Power flowing from a generator or other source back into the utility system, which can energize lines and kill lineworkers."},
{"t": "Transfer switch", "d": "Equipment that connects loads to either the utility or a generator, never both at once."},
{"t": "Interlock kit", "d": "A listed mechanical device that prevents the generator breaker and main breaker from being on at the same time."},
{"t": "Starting (surge) watts", "d": "The brief extra power a motor needs to start, often several times its running power."},
{"t": "Optional standby system", "d": "A backup power system for loads that are not legally required to have backup, covered by NEC Article 702."},
],
"apply": "Make a generator plan for a household you know: list the critical loads, estimate running and starting watts from nameplates or manufacturer data, choose a legal connection method, and write a one-page safety card for the family (connection steps, placement, CO alarms, refueling). Save it to your portfolio.",
"practice": [
{"task": "A neighbor plans to plug a portable generator into the dryer receptacle with a double male cord. What do you tell them?", "answer": "Don't. It is illegal and deadly: it can backfeed the utility lines and kill lineworkers, energize the exposed prongs, and start fires. Use a transfer switch or listed interlock with an inlet installed under permit, or run cords directly to appliances."},
{"task": "How far from the house does the CPSC recommend placing a portable generator?", "answer": "At least 20 feet away, outdoors, with the exhaust directed away from windows, doors and vents."},
{"task": "Why must a generator handle more than the sum of running watts?", "answer": "Motors need extra starting (surge) power for a moment. The generator must supply the largest starting load on top of everything else that is running."},
],
"quiz": [
{"q": "What prevents a generator from backfeeding the utility through a house panel?", "choices": ["A transfer switch or listed interlock", "A larger generator", "A GFCI on the generator", "Turning off half the breakers"], "answer": 0, "explanation": "Transfer equipment isolates the house from the utility while the generator runs."},
{"q": "Where may a portable generator run during an outage?", "choices": ["Outdoors, at least 20 feet from the house", "In an attached garage with the door open", "In a basement with a window open", "In a shed next to the bedroom window"], "answer": 0, "explanation": "CPSC and CDC warn against running generators indoors or near openings because of CO."},
{"q": "Which NEC article covers optional standby systems?", "choices": ["Article 702", "Article 625", "Article 310", "Article 404"], "answer": 0, "explanation": "Article 702 covers optional standby systems."},
],
"sources": [
["U.S. Consumer Product Safety Commission", "https://www.cpsc.gov/"],
["CDC: Carbon monoxide poisoning", "https://www.cdc.gov/carbon-monoxide/"],
["Ready.gov: Power outages", "https://www.ready.gov/power-outages"],
],
},
],
}
