UNIT = {
"title": "Electricity, motors and controls",
"summary": "The electrical side of HVAC: power and control circuits, Ohm's law and safe meter use, motors, capacitors, contactors and relays, thermostat wiring and control sequences, reading wiring diagrams, systematic electrical troubleshooting, and modern smart controls, zoning and safety controls.",
"lessons": [
{
"title": "HVAC electrical basics and safe testing",
"objective": "Explain line-voltage and low-voltage control circuits, apply Ohm's law and the power formula to HVAC loads, and measure voltage, current, resistance and continuity safely.",
"content": """Most HVAC service calls end up being electrical: a failed capacitor, a burned contactor, a bad transformer, a tripped safety. Technicians need solid electrical knowledge and safe habits. (HVAC technicians work on equipment electrical systems; building wiring such as new circuits and panels is generally electricians' work and may require an electrical license.)

Two kinds of circuits.
- Line voltage (power) circuits run the big loads: compressors, fan motors, blower motors, heat strips. Residential equipment commonly uses 120 volts (furnaces, air handlers) or 208/230 volts single-phase (condensers, heat pumps, electric heat). Commercial equipment often uses 208, 230 or 460 volts three-phase.
- Low-voltage control circuits, usually 24 volts AC from a step-down transformer, carry signals from the thermostat and safeties to relays, contactors, gas valves and control boards.
A control circuit switches a small current that operates a relay or contactor, which then switches the large current to the load.

Basic laws.
- Ohm's law: volts (E) = amps (I) × ohms (R). For a resistive heater, I = E ÷ R.
- Power: watts = volts × amps for resistive loads. Motors also have a power factor, so measured volts times amps gives apparent power (volt-amps); nameplates list rated load amps (RLA) or full load amps (FLA).
- Series circuits: one path; current is the same everywhere; voltage divides across loads. Safety switches are wired in series so any one opening stops the circuit.
- Parallel circuits: multiple paths; voltage is the same across each branch; currents add. Loads such as motors and lights are wired in parallel.

Meters and measurements.
- Voltage: measured across a component or between conductors, with the circuit energized. Expect line voltage within the equipment's nameplate range (often plus or minus 10 percent).
- Current: measured with a clamp meter around one conductor; compare to nameplate RLA or FLA.
- Resistance and continuity: measured only with power off and the component isolated (at least one lead disconnected), so the meter does not read through other paths. Zero (or near zero) ohms means continuity; "OL" or infinite means open.
- Capacitance: measured in microfarads (µF) with the capacitor discharged and disconnected.
Use a meter with the right category rating (CAT III for most HVAC disconnects and panels), check leads for damage, and verify the meter on a known source.

Safe practice.
- Lock out and tag out before replacing components; verify zero voltage with the live-dead-live method.
- When live testing is necessary, only qualified people do it: one hand where possible, insulated tools, stable footing, no jewelry, and PPE suited to the hazard. NFPA 70E describes electrical safety in the workplace.
- Discharge capacitors before handling.
- Never bypass safeties to "make it run" except briefly as a diagnostic step, under control, and never leave a safety bypassed.

Disconnects and protection. Outdoor units have a disconnecting means within sight. The nameplate lists the minimum circuit ampacity (MCA), used to size the wire, and the maximum overcurrent protection (MOCP, sometimes "max fuse or breaker"), the largest fuse or breaker allowed. Installing a breaker larger than MOCP voids protection and listing. Use the type of protection the nameplate specifies (for example, HACR breakers or time-delay fuses).

Grounding. Equipment must be grounded with an equipment grounding conductor so a fault trips the breaker instead of energizing the cabinet. A shock from a unit's metal cabinet is an emergency: shut off power and find the fault.

Three-phase basics. Commercial motors often run on three-phase power, which is smoother and more efficient for large motors. Swapping any two of the three supply leads reverses a three-phase motor's rotation, which matters for scroll compressors (which can be damaged running backward) and fans. Phase loss (single-phasing) can burn out motors; phase monitors protect equipment.""",
"example": """Show me: checking an outdoor unit that will not run.

1. Safety: verify the meter on a known live source.
2. Line voltage at the disconnect: 238 volts between L1 and L2. Good.
3. Line voltage at the contactor line side: 238 volts. Load side: 0 volts. The contactor is not closed.
4. Control voltage at the contactor coil: 0 volts. So the thermostat call is not reaching the coil.
5. At the indoor control board: 24 volts present at R and C, and at Y with the thermostat calling. So the break is between the board and the outdoor unit: the technician finds a low-voltage wire chewed by a rodent at the line set. Repairing the wire restores the call; the unit runs.
Measuring step by step from the source to the load found the problem without guessing.""",
"terms": [
{"t": "Control circuit", "d": "A low-voltage circuit, usually 24 volts AC, that carries thermostat and safety signals to relays, contactors and controls."},
{"t": "Rated load amps (RLA)", "d": "A compressor's rated current used for design and comparison."},
{"t": "Minimum circuit ampacity (MCA)", "d": "The nameplate value used to size the circuit conductors for equipment."},
{"t": "Maximum overcurrent protection (MOCP)", "d": "The largest fuse or breaker size the equipment's nameplate allows."},
{"t": "Continuity", "d": "A complete electrical path, read as near zero ohms with power off."},
],
"apply": "Read the nameplate of an outdoor HVAC unit you can see (do not open it). Record voltage, phase, MCA, MOCP, compressor RLA and fan FLA. Explain in a few sentences what each value is used for and what you would measure to check the unit is getting proper power. Save it to your portfolio.",
"practice": [
{"task": "A 5 kW heat strip on 240 volts draws about how many amps?", "answer": "I = W ÷ V = 5,000 ÷ 240 ≈ 20.8 amps."},
{"task": "Why are safety switches wired in series in a control circuit?", "answer": "So any single safety opening breaks the circuit and stops the equipment."},
{"task": "Why must resistance be measured with power off?", "answer": "Voltage can damage the meter and give false readings; also the component must be isolated so the meter does not read other paths."},
],
"quiz": [
{"q": "What voltage do most residential HVAC control circuits use?", "choices": ["24 volts AC", "240 volts AC", "12 volts DC", "480 volts AC"], "answer": 0, "explanation": "A transformer supplies 24 VAC for controls."},
{"q": "What does MOCP on a nameplate tell you?", "choices": ["The largest breaker or fuse allowed", "The smallest wire size allowed", "The compressor's starting current", "The refrigerant charge"], "answer": 0, "explanation": "MOCP is the maximum overcurrent protection."},
{"q": "How do you reverse a three-phase motor's rotation?", "choices": ["Swap any two supply leads", "Swap all three supply leads", "Reverse the ground wire", "Change the capacitor size"], "answer": 0, "explanation": "Swapping two leads reverses three-phase rotation."},
],
"sources": [
["OSHA: Electrical safety", "https://www.osha.gov/electrical"],
["NFPA 70E: Standard for electrical safety in the workplace", "https://www.nfpa.org/"],
["OpenStax College Physics: Ohm's law", "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"],
],
},
{
"title": "Motors, capacitors, contactors and relays",
"objective": "Describe the motors used in HVAC equipment, and test and replace capacitors, contactors, relays and motors using the correct ratings and procedures.",
"content": """Motors drive compressors, condenser fans and indoor blowers. Capacitors help them start and run. Contactors and relays switch them on and off. These components cause a large share of HVAC failures, so knowing how to test and replace them is essential.

Single-phase motors. Most residential HVAC motors are single-phase induction motors that need help starting:
- Permanent split capacitor (PSC) motors use a run capacitor connected to a start winding to create the phase shift needed to start and run efficiently. Common in older blowers and condenser fans.
- Compressors use PSC designs, sometimes with a start capacitor and start relay (or a positive temperature coefficient device) for extra starting torque ("hard start kit").
- Shaded-pole motors are small, low-efficiency motors in older small fans.
- Electronically commutated motors (ECMs) are brushless DC motors with built-in electronics. They are much more efficient, can vary speed, and come as constant-torque or constant-airflow (variable-speed) types. They are common in modern furnaces, air handlers and condensers. Their modules can be tested with manufacturer procedures and test tools.

Compressor motor terminals. Single-phase compressors have three terminals: common (C), start (S) and run (R). With power off and wires removed, resistance readings follow a pattern: S to R (the largest) equals C to S plus C to R. Readings to the compressor shell should show no continuity (a grounded compressor is condemned). Many compressors have an internal overload that opens when hot; a hot compressor that reads open between C and the windings may just need to cool before it can be judged.

Capacitors.
- Run capacitors stay in the circuit while the motor runs. They are rated in microfarads (µF), often dual-run capacitors with a fan section and a compressor section (terminals marked C, HERM and FAN), and a voltage rating (370 or 440 volts). Replace with the same µF and an equal or higher voltage rating.
- Start capacitors have high µF values and are in the circuit only for a moment during starting.
- Testing: with power off and the capacitor discharged and disconnected, measure capacitance with a meter; most run capacitors are acceptable within the tolerance on the label (often plus or minus 5 or 6 percent). Bulging tops or leaking oil mean replace.
- A failed run capacitor is one of the most common reasons an outdoor unit hums but does not start, or a fan does not spin.

Contactors. A contactor is a heavy-duty relay that switches line voltage to the compressor and outdoor fan when its 24-volt coil is energized by a call for cooling.
- Inspect contacts for pitting and burning; pitted contacts cause voltage drop, heat and failure.
- Measure voltage across closed contacts while running: more than a small drop means bad contacts.
- Check coil resistance (power off) and that 24 volts arrives at the coil during a call.
- Replace with the same coil voltage, number of poles and amp rating or higher.
- Insects (especially ants) sometimes nest in contactors and prevent contacts from closing.

Relays and sequencers. Relays switch smaller loads, such as blower motors, from control signals. Electric furnaces and air handlers use sequencers or relays to bring heat strips on in stages so they do not all start at once. Time-delay relays control fan off delays.

Replacing a motor.
1. Match voltage, horsepower, speed (RPM), rotation, frame or mounting, shaft size and enclosure type.
2. Use the correct capacitor for the new motor.
3. Note wiring before removal; photograph it.
4. For condenser fans, set the blade height as the original, and check rotation.
5. For blowers, set the speed tap or ECM programming to the airflow the system needs.
Universal replacement motors exist, but follow their wiring instructions exactly.

Bearings and belts. Older and commercial blowers may use belts and pulleys: check belt tension and alignment, and lubricate bearings only if they are designed for it. Noisy, hot or stiff motors suggest bearing failure.""",
"example": """Show me: "the outdoor unit hums but the fan won't spin."

1. Power off and locked out; discharge the dual-run capacitor with a resistor tool.
2. Test the capacitor: label 45/5 µF. Readings: HERM to C 44.1 µF (good), FAN to C 1.2 µF (failed).
3. Spin the fan blade by hand: it turns freely, so the motor bearings are probably fine.
4. Replace with a new 45/5 µF, 440-volt capacitor (equal or higher voltage), wired the same.
5. Power on: fan starts; measured fan amps within nameplate FLA; compressor amps normal.
6. Explain to the customer what failed and why (heat over years) and what to watch for.""",
"terms": [
{"t": "PSC motor", "d": "A permanent split capacitor motor that uses a run capacitor to start and run efficiently."},
{"t": "ECM", "d": "An electronically commutated motor, an efficient brushless DC motor that can vary speed."},
{"t": "Run capacitor", "d": "A capacitor that stays in the motor circuit during operation, rated in microfarads and volts."},
{"t": "Contactor", "d": "A heavy-duty relay that switches line voltage to the compressor and fan when its coil is energized."},
{"t": "Common, start, run", "d": "The three terminals of a single-phase compressor."},
],
"apply": "Make a parts test card for HVAC technicians: for run capacitors, contactors, relays, PSC motors and compressors, list the test, the meter setting, the power condition (on or off) and what a good and bad result look like. Save it to your portfolio.",
"practice": [
{"task": "A compressor reads C to R 1.2 ohms and C to S 3.4 ohms. What should S to R read?", "answer": "About 4.6 ohms, the sum of the other two readings."},
{"task": "What rating must a replacement run capacitor match?", "answer": "The same microfarad (µF) value and an equal or higher voltage rating."},
{"task": "Why might a hot compressor read open between common and the windings?", "answer": "Its internal overload may have opened from heat; let it cool and retest before condemning it."},
],
"quiz": [
{"q": "Which motor type is efficient and variable-speed in modern equipment?", "choices": ["ECM", "Shaded-pole", "PSC", "Universal"], "answer": 0, "explanation": "ECMs are brushless DC motors that vary speed efficiently."},
{"q": "What does a contactor do in an air conditioner?", "choices": ["Switches line voltage to the compressor and fan", "Stores charge to start the motor", "Meters refrigerant into the coil", "Measures the indoor humidity"], "answer": 0, "explanation": "Its 24-volt coil closes contacts that power the outdoor loads."},
{"q": "What is a common reason an outdoor unit hums but will not start?", "choices": ["A failed run capacitor", "A dirty air filter", "A low thermostat battery", "A clogged condensate drain"], "answer": 0, "explanation": "Without a working capacitor, the motor cannot start."},
],
"sources": [
["U.S. Department of Energy: Electric motors", "https://www.energy.gov/eere/amo/electric-motors"],
["OSHA: Electrical safety", "https://www.osha.gov/electrical"],
["U.S. Department of Energy: Maintaining your air conditioner", "https://www.energy.gov/energysaver/maintaining-your-air-conditioner"],
],
},
{
"title": "Thermostats and control sequences",
"objective": "Identify standard thermostat terminals, wire thermostats for conventional and heat pump systems, and explain the sequence of operation for cooling, heating and fan calls.",
"content": """The thermostat is the system's brain from the customer's point of view. It closes low-voltage circuits that tell the equipment what to do. Knowing the standard terminals and sequences lets you install, troubleshoot and upgrade controls confidently.

Standard terminal letters (residential). Manufacturers mostly follow these conventions (always confirm with the equipment's wiring diagram):
- R (or Rh, Rc): 24-volt power from the transformer. Rh and Rc are used when heating and cooling have separate transformers; most systems jumper them.
- C: common, the other side of the transformer. It provides continuous power for smart thermostats.
- W (W1): first-stage heat. W2: second-stage or auxiliary heat.
- Y (Y1): first-stage cooling (compressor). Y2: second-stage compressor.
- G: indoor fan (blower).
- O/B: reversing valve on heat pumps. O energizes the valve in cooling (most brands); B energizes it in heating (some brands).
- E: emergency heat on some heat pump thermostats.
- AUX: auxiliary heat.
- Other terminals may control humidifiers, dehumidification, ventilation and outdoor sensors.
Wire colors usually match letters (red R, white W, yellow Y, green G, blue or black C, orange O), but never trust colors alone; trace them.

Conventional system sequences.
- Cooling call: the thermostat connects R to Y and R to G. Y energizes the outdoor contactor (compressor and condenser fan); G energizes the indoor blower.
- Heating call (gas furnace): R to W. The furnace control board runs its own sequence (covered in Unit 4) and controls the blower itself.
- Fan only: R to G runs the blower.

Heat pump sequences.
- Cooling: R to Y, G and O (for O-type). The reversing valve shifts to cooling.
- Heating: R to Y and G (with B for B-type). The compressor runs in heating mode.
- Auxiliary heat: R to W2/AUX brings on electric strips (or a gas furnace in a dual-fuel system) when the heat pump cannot keep up or during defrost.
- Emergency heat: the customer selects it to run only backup heat when the heat pump has failed.
Setting the thermostat for the wrong O/B type makes a heat pump heat in cooling mode and cool in heating mode, a common installation mistake.

Transformers and fuses. The control transformer steps down line voltage (120 or 240) to 24 volts, rated in volt-amps (VA), often 40 VA in homes. Many control boards protect the circuit with a 3- or 5-amp automotive-style fuse. A blown fuse usually means a short in the low-voltage wiring (often a nicked thermostat wire or a shorted contactor coil); find the short before replacing the fuse.

Installing and replacing thermostats.
1. Turn off power to the equipment.
2. Photograph and label the existing wires.
3. Check compatibility (system type, stages, heat pump, voltage; line-voltage thermostats for baseboard heaters are different and dangerous to confuse).
4. Mount level, away from drafts, sunlight, supply registers and exterior walls.
5. Configure the thermostat's installer settings: system type, O/B, stages, auxiliary heat lockouts, cycle rates and fan settings.
6. Test every mode: heat, cool, fan, auxiliary and emergency heat.
Smart thermostats often need a C wire; if there is none, options include an unused conductor in the cable, a manufacturer's adapter or a new cable. Avoid "power stealing" setups that cause erratic operation on some equipment.

Staging and variable capacity. Two-stage and variable-capacity systems run at low capacity most of the time and higher capacity when needed, improving comfort and moisture removal. Some use communicating controls (proprietary digital communication over a few wires) instead of standard terminals; these must be set up with the manufacturer's thermostat and procedures.

Thermostat anticipation and cycle rates. Older mechanical thermostats had heat anticipators to prevent overshoot; digital thermostats have cycles-per-hour settings. Too many short cycles waste energy and wear equipment.

Mercury thermostats. Old thermostats with glass mercury bulbs must not be thrown in the trash. Many states require recycling; programs such as those run through manufacturers and wholesalers collect them.""",
"example": """Show me: a heat pump that blows cold air in heat mode after a new thermostat.

1. Customer installed a smart thermostat themselves; cooling works fine, heating blows cold.
2. Check wiring: R, C, Y, G, O/B and AUX are connected. Check settings: O/B set to "B" (energize in heat).
3. The heat pump brand uses O (energize in cool). With B selected, the reversing valve is in cooling position during a heat call.
4. Change the setting to O, test heating: warm air in two minutes. Test cooling and auxiliary heat.
5. Explain the setting to the customer and leave a note in the thermostat's installer notes.""",
"terms": [
{"t": "R terminal", "d": "The 24-volt power connection from the transformer to the thermostat."},
{"t": "C terminal", "d": "The common side of the 24-volt transformer, needed for continuous thermostat power."},
{"t": "O/B terminal", "d": "The heat pump reversing valve connection; O energizes in cooling, B in heating."},
{"t": "Auxiliary heat", "d": "Backup heat that runs with a heat pump when it cannot keep up or during defrost."},
{"t": "Emergency heat", "d": "A thermostat mode that runs only backup heat when the heat pump has failed."},
],
"apply": "Draw wiring diagrams for two systems: a gas furnace with a single-stage air conditioner, and a heat pump with electric auxiliary heat. Show every thermostat terminal and where each wire goes at the indoor and outdoor units. Then list the installer settings you would check on a new smart thermostat for each. Save it to your portfolio.",
"practice": [
{"task": "Which terminals close on a cooling call for a conventional system?", "answer": "R to Y (compressor and condenser fan through the contactor) and R to G (indoor blower)."},
{"task": "A low-voltage fuse keeps blowing. What should you do before replacing it again?", "answer": "Find the short: check thermostat wiring for nicks or staples, the contactor coil and other low-voltage loads, by isolating sections of the circuit."},
{"task": "Why should a thermostat not be mounted near a supply register?", "answer": "The blowing air would give false readings, making the system short-cycle or misjudge room temperature."},
],
"quiz": [
{"q": "Which terminal controls the indoor fan?", "choices": ["G", "Y", "W", "O"], "answer": 0, "explanation": "G energizes the blower."},
{"q": "What does Y usually control?", "choices": ["The compressor", "The gas valve", "The reversing valve", "The humidifier"], "answer": 0, "explanation": "Y energizes the outdoor contactor for the compressor."},
{"q": "When is emergency heat used?", "choices": ["When the heat pump has failed", "Every cold morning", "Whenever it is humid", "During cooling season"], "answer": 0, "explanation": "Emergency heat runs only the backup heat source."},
],
"sources": [
["U.S. Department of Energy: Programmable thermostats", "https://www.energy.gov/energysaver/programmable-thermostats"],
["ENERGY STAR: Smart thermostats", "https://www.energystar.gov/products/smart_thermostats"],
["U.S. EPA: Mercury thermostats", "https://www.epa.gov/mercury"],
],
},
{
"title": "Reading wiring diagrams and electrical troubleshooting",
"objective": "Read ladder and pictorial wiring diagrams, follow a sequence of operation through the diagram, and troubleshoot opens, shorts, grounds and failed components with a systematic method.",
"content": """Every piece of HVAC equipment has a wiring diagram, usually glued inside a panel. The ability to read it, and to use it to find a fault, separates technicians who fix things quickly from those who guess.

Types of diagrams.
- Pictorial (connection) diagrams show components roughly where they are in the unit and how wires connect, helpful for locating parts.
- Ladder (schematic) diagrams arrange circuits as rungs between two vertical rails (the power source), showing how each load is controlled. They are best for understanding operation and troubleshooting.
- Legends explain symbols and abbreviations, and notes give factory settings and field wiring.

Reading a ladder diagram.
1. Identify the power source for each section: line voltage rails (L1, L2) and the 24-volt control rails (R and C from the transformer).
2. On each rung, read from left to right: switches and contacts (thermostat, safeties, relay contacts) control a load (a coil, motor or heater) before reaching the other rail.
3. Match coils to their contacts: a relay or contactor coil in the control circuit (for example, "CC" contactor coil) closes contacts with the same label in the power circuit.
4. Note normally open (NO) and normally closed (NC) contacts: "normal" means the device is not energized or not actuated.
5. Follow the sequence of operation: what happens first, second, third on a call.

Common symbols. Switches (pressure, temperature, float), relay contacts (NO, NC), coils, motors (circles with labels), capacitors (two plates, one curved), transformers (two coils), resistors and heaters (zigzags), fuses, grounds and wire connections (dots).

Troubleshooting method.
1. Understand the complaint and the sequence of operation for this unit.
2. Check the basics: power at the disconnect, the breaker, the control transformer's 24 volts, the low-voltage fuse.
3. Determine which load is not operating (the compressor, the outdoor fan, the blower, the igniter).
4. On the ladder diagram, find that load's rung and every switch or contact in series with it.
5. With the circuit energized and the call present, measure voltage across the load: if full voltage is present and it does not run, the load (or its capacitor) is bad. If no voltage, move back through the switches: voltage across a closed switch should be near zero; full voltage across a switch means it is open.
6. Find out why a safety is open before replacing anything: a high-pressure switch opens because of a dirty condenser or failed fan, not usually because the switch is bad.
7. After repair, test the whole sequence.

Opens, shorts and grounds.
- Open: a break in the circuit (burned wire, open switch, failed winding). Nothing runs; voltage appears across the open point.
- Short: an unintended low-resistance path, often between conductors; trips breakers or blows fuses.
- Ground fault: a conductor contacting the grounded metal cabinet or a grounded winding; trips breakers and can shock someone if grounding has failed.
Find shorts and grounds with power off using resistance measurements, isolating sections of the circuit one at a time.

Control boards and fault codes. Modern furnaces, air handlers and outdoor units have control boards with LED fault codes or displays. The code chart (on the panel or in the manual) narrows the search, such as "pressure switch open with inducer running" or "flame sensed with gas valve off." Use the code as a starting point, then verify with measurements. Do not replace a board until you have proven it is receiving the right inputs and not delivering the right outputs.

Loose connections and heat. Many electrical failures are loose or corroded connections that overheat. Look for discolored terminals, melted insulation and burned contactor lugs. Thermal cameras help on commercial equipment.

Documentation. Record readings and what you found. If a part failed because of a cause you corrected (a high-pressure trip from a dirty coil), tell the customer and note it.""",
"example": """Show me: a furnace blower that never runs in cooling.

Complaint: outdoor unit runs, but no air comes out of the vents; the indoor coil is icing.
1. Sequence: on a cooling call, the board should energize the blower on its cooling speed when G and Y are present.
2. At the board: 24 volts between G and C. The board's blower relay output (COOL terminal) shows 120 volts to the neutral. So the board is sending power.
3. At the blower motor plug: 120 volts present. The motor does not run and is hot to the touch.
4. Power off, discharge the blower capacitor and test: 0.4 µF on a 7.5 µF label. Failed.
5. Replace the capacitor, power up: blower runs at proper amps. Turn the outdoor unit off and run the fan until the coil thaws, then retest cooling.""",
"terms": [
{"t": "Ladder diagram", "d": "A schematic that shows circuits as rungs between power rails, used to understand control and troubleshoot."},
{"t": "Normally open (NO)", "d": "Contacts that are open when the device is not energized or not actuated."},
{"t": "Sequence of operation", "d": "The order in which a unit's components are energized on a call."},
{"t": "Short circuit", "d": "An unintended low-resistance path that causes high current and trips protection."},
{"t": "Fault code", "d": "A flashing LED or display code from a control board that points to a problem."},
],
"apply": "Get a wiring diagram for a common furnace or heat pump (many manufacturers publish installation manuals online). Trace and write out the cooling and heating sequences rung by rung. Then write a troubleshooting plan for 'blower runs but no heat,' listing the measurements in order. Save it to your portfolio.",
"practice": [
{"task": "You measure 24 volts across a closed-looking pressure switch during a call. What does that mean?", "answer": "The switch is open; full voltage across a switch means it is not passing current. Next find out why the switch opened."},
{"task": "Full voltage is present at a motor that does not run. What does that tell you?", "answer": "The control circuit and power supply are working; the problem is the motor itself or its capacitor."},
{"task": "Why should you not replace a control board just because of a fault code?", "answer": "The code points to a condition; the fault may be an input such as a pressure switch, sensor or wiring, so verify inputs and outputs before condemning the board."},
],
"quiz": [
{"q": "What does full voltage across a switch indicate?", "choices": ["The switch is open", "The switch is closed", "The load has shorted", "The fuse is good"], "answer": 0, "explanation": "An open switch drops the full source voltage across itself."},
{"q": "Which diagram type is best for understanding control logic?", "choices": ["A ladder diagram", "A pictorial diagram", "An isometric drawing", "A floor plan"], "answer": 0, "explanation": "Ladder schematics show control logic clearly."},
{"q": "What should you do when a high-pressure safety trips?", "choices": ["Find the cause, like a dirty condenser", "Replace the switch every time", "Jumper the switch permanently", "Add more refrigerant"], "answer": 0, "explanation": "Safeties trip for a reason; fix the cause."},
],
"sources": [
["OSHA: Electrical safety", "https://www.osha.gov/electrical"],
["U.S. Department of Energy: Furnaces and boilers", "https://www.energy.gov/energysaver/furnaces-and-boilers"],
["NFPA 70E: Standard for electrical safety in the workplace", "https://www.nfpa.org/"],
],
},
{
"title": "Safety controls, zoning and smart controls",
"objective": "Explain the purpose of HVAC safety controls, describe zoning systems and their components, and set up modern smart, communicating and building automation controls in ways that keep systems safe and efficient.",
"content": """Controls do more than switch equipment on and off. Safety controls protect people and equipment, zoning puts comfort where people are, and smart and building automation controls save energy and report problems. Technicians must understand all three.

Safety controls. These shut equipment down when something unsafe happens. Never permanently bypass one.
- High-pressure switch: opens if discharge pressure climbs too high (dirty condenser, failed fan, overcharge, non-condensables).
- Low-pressure (loss-of-charge) switch: opens if suction pressure falls too low (low charge, frozen coil, restriction), protecting the compressor.
- Compressor internal overload: opens on high temperature or current.
- High-limit switch (furnaces and electric heat): opens if the heat exchanger or air temperature gets too hot, usually because of low airflow.
- Flame rollout switch: opens if flames roll out of the burner area, often from a blocked heat exchanger or vent; usually manual reset. A tripped rollout is a warning to investigate, not just reset.
- Pressure switch (induced draft furnaces): proves the inducer is moving combustion gases before ignition.
- Flame sensor: proves the burner is lit, or the gas valve shuts.
- Condensate overflow switch (float switch): shuts down cooling if the drain pan fills, preventing water damage.
- Freeze stat: protects coils from freezing.
- Refrigerant detection systems on many A2L units: start the blower to dilute a leak and may disable the compressor.
- Smoke detectors in larger ducted systems shut down air handlers to prevent spreading smoke, as codes require.

Zoning. A single system can serve several zones with separate thermostats using motorized dampers in the ducts and a zone control panel.
- Each zone thermostat calls the panel; the panel opens that zone's damper, closes others as needed, and calls the equipment.
- Problem: when a small zone calls alone, the system's airflow has nowhere to go, raising static pressure, noise and the risk of frozen coils or overheated heat exchangers. Solutions include variable-capacity equipment, careful damper design, minimum airflow settings and leaving-air temperature limits; old bypass dampers are discouraged by many designers today.
- Ductless mini-split systems naturally zone, with an indoor head in each area.

Smart and communicating thermostats.
- Smart thermostats learn schedules, use occupancy sensing and offer remote control. ENERGY STAR certifies smart thermostats that meet savings criteria.
- Communicating systems (proprietary digital controls) share detailed data between the thermostat, furnace or air handler, and outdoor unit, enabling variable capacity and detailed diagnostics. Use the manufacturer's matching control.
- Configure lockouts properly: for example, an auxiliary heat lockout temperature so electric strips do not run when the heat pump can handle the load.

Demand response. Some utilities offer programs where they briefly adjust thermostats or cycle equipment during peak demand, with customer consent and incentives. Explain these honestly to customers.

Building automation systems (BAS). Commercial buildings use networked controllers (often on protocols such as BACnet) to run air handlers, rooftop units, chillers, boilers and VAV boxes with schedules, setpoints, economizers and alarms. Technicians read trends, check sensor values and override points carefully, returning them to automatic afterward. Controls technician is a growing specialty.

Economizers. Many commercial rooftop units have economizers that bring in cool outdoor air for free cooling when conditions allow. Broken or stuck economizer dampers waste energy or bring in too much hot humid air; energy codes require them in many climates and set controls requirements.

Cybersecurity and privacy. Connected thermostats and building systems hold customer data and can be hacked. Use strong passwords, update firmware, and respect customer privacy; never access a customer's account or data beyond what the job requires.

Setting up controls right. After any control installation, test each safety you can test safely (for example, by blocking condenser airflow briefly while watching pressures, only as trained), verify fan delays, verify staging and lockouts, and document settings for the next technician.""",
"example": """Show me: a furnace that keeps shutting off on high limit.

The board shows a limit fault code several times a day in winter.
1. Temperature rise: 82°F, above the nameplate range of 35 to 65°F. That means low airflow.
2. Static pressure: 1.1 inches of water column total external, far above the blower's 0.5 rating.
3. Causes found: a dirty high-efficiency filter and two closed zone dampers serving most of the house; the zone panel's damper actuator failed shut.
4. Repairs: new filter, replace the failed actuator, set minimum airflow on the zone panel.
5. Retest: temperature rise 55°F, static 0.6 inches. The limit no longer trips. The technician explains that the limit switch was protecting the heat exchanger and is not the problem.""",
"terms": [
{"t": "High-limit switch", "d": "A safety that shuts off heat when air or heat exchanger temperature gets too high."},
{"t": "Flame rollout switch", "d": "A safety that opens when flames escape the burner area, usually requiring manual reset."},
{"t": "Zone damper", "d": "A motorized damper in a duct that opens or closes to serve a zone."},
{"t": "Economizer", "d": "A control and damper system that uses cool outdoor air for free cooling."},
{"t": "Building automation system (BAS)", "d": "Networked controls that operate and monitor HVAC in commercial buildings."},
],
"apply": "List every safety control on one furnace and one heat pump or air conditioner you can research (from the installation manual). For each, write what it protects, what usually makes it trip, and what you would check before resetting it. Save it to your portfolio.",
"practice": [
{"task": "A rollout switch has tripped. Why is resetting it and leaving dangerous?", "answer": "It tripped because flames escaped the burner area, often from a blocked vent or cracked heat exchanger, which can cause fire or carbon monoxide; the cause must be found first."},
{"task": "What problem can a single small zone calling alone cause?", "answer": "Too little airflow for the equipment, raising static pressure and noise and risking frozen coils or high-limit trips."},
{"task": "What does a condensate float switch prevent?", "answer": "Water damage, by shutting off cooling when the drain pan or line backs up."},
],
"quiz": [
{"q": "What most often makes a furnace high limit trip?", "choices": ["Low airflow", "High gas pressure only", "A new thermostat", "Too much refrigerant"], "answer": 0, "explanation": "Low airflow overheats the heat exchanger and opens the limit."},
{"q": "What does an economizer provide?", "choices": ["Free cooling with outdoor air", "Extra refrigerant capacity", "Backup gas heat", "Higher duct static"], "answer": 0, "explanation": "Economizers use cool outdoor air when conditions allow."},
{"q": "What should you do after overriding a BAS point for testing?", "choices": ["Return it to automatic", "Leave it overridden", "Delete the point", "Disable the alarms"], "answer": 0, "explanation": "Overrides left in place waste energy and hide problems."},
],
"sources": [
["ENERGY STAR: Smart thermostats", "https://www.energystar.gov/products/smart_thermostats"],
["U.S. Department of Energy: Building controls", "https://www.energy.gov/eere/buildings/building-controls"],
["U.S. Department of Energy: Furnaces and boilers", "https://www.energy.gov/energysaver/furnaces-and-boilers"],
],
},
],
}
