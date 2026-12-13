UNIT = {
"title": "Electrical theory for the trade",
"summary": "The theory every electrician uses daily: voltage, current, resistance and power with Ohm's law and the power formula; series, parallel and combination circuits; alternating current and the single-phase and three-phase systems found in buildings; magnetism, transformers and motors; and the trade math of voltage drop.",
"lessons": [
{
"title": "Voltage, current, resistance and power",
"objective": "Define voltage, current, resistance and power with their units, and use Ohm's law and the power formula to solve for any unknown in a simple circuit.",
"content": """Every calculation on a licensing exam and every troubleshooting call starts with four quantities. Learn them so well that you can picture them.

The water comparison. Picture water in a hose. Pressure pushes the water; the flow is how much water moves; a narrow nozzle resists the flow; and the work the water does (spinning a wheel, say) depends on both pressure and flow. Electricity is similar:
- Voltage (V), measured in volts, is electrical pressure: the push that drives charge through a circuit. It is always measured between two points.
- Current (I), measured in amperes (amps, A), is the rate of flow of electric charge. One ampere is a lot of charge moving every second.
- Resistance (R), measured in ohms (Ω), is opposition to current. Long, thin or hot conductors have more resistance; heaters and lamps are built to have useful resistance.
- Power (P), measured in watts (W), is the rate at which electrical energy is converted to heat, light or motion.
The comparison has limits (electricity does not "leak" out of an open wire end the way water does), but it helps at the start.

A circuit. Current flows only in a complete loop: from the source, through the conductors and the load, and back to the source. Open the loop anywhere (a switch, a broken wire, a tripped breaker) and current stops everywhere in that loop. A short circuit is an unintended low-resistance path that lets very large current flow.

Ohm's law. In a resistive circuit, current equals voltage divided by resistance:
- I = V / R
- V = I × R
- R = V / I
Know the meaning, not just the letters: more voltage pushes more current; more resistance allows less current.

The power formula. Power equals voltage times current:
- P = V × I
- I = P / V
- V = P / I
Combine it with Ohm's law to get two more useful forms:
- P = I² × R (power lost as heat in a wire or connection grows with the square of the current)
- P = V² / R
Many apprentices learn these as a "PIE" circle (P on top, I and E below, where E is an older symbol for voltage) and an "Ohm's law wheel" with all twelve formulas. A memory device is fine, but practice until you can derive each one from the two basic laws.

Why P = I²R matters on the job. Double the current through a loose connection and it makes four times the heat. That is why a slightly loose terminal on a heavily loaded circuit can scorch, melt and start a fire, and why torque specifications on terminals matter (the NEC requires terminals to be tightened to the manufacturer's torque value where one is given).

Energy and the bill. Power is a rate. Energy is power over time, measured in watt-hours or kilowatt-hours (kWh). A 1,500-watt heater running 4 hours uses 1.5 kW × 4 h = 6 kWh. The utility bills customers by the kWh, so this formula answers the common customer question, "What does it cost to run this?"

Units and prefixes. Electricians move between small and large units constantly:
- milli (m) = one-thousandth: 120 mA = 0.120 A
- kilo (k) = one thousand: 4.5 kW = 4,500 W
- mega (M) = one million: an insulation reading of 200 MΩ = 200,000,000 Ω
Convert to base units before you calculate, then convert the answer back.

Resistance of real things. Copper conductors have low resistance, which is why they carry current with little loss. A heating element has moderate resistance, designed to get hot. Air and good insulation have extremely high resistance. Resistance of a conductor rises with length, falls with larger cross-section, and rises with temperature.

A caution about motors and electronics. Ohm's law in its simple form describes resistive loads such as heaters and incandescent lamps. Motors, transformers and electronic loads behave differently in alternating current circuits (Lesson 3 introduces impedance and power factor), but the basic relationships still guide your thinking and most exam calculations at this level.

Checking your work. After any calculation, ask: does the answer make sense? A 60-watt lamp should not draw 50 amps at 120 volts. Estimate first, calculate second, and compare.""",
"example": """Show me: a portable heater.

A heater nameplate says 1,500 W at 120 V.
Current: I = P / V = 1,500 / 120 = 12.5 A.
Resistance (while hot): R = V² / P = 120 × 120 / 1,500 = 14,400 / 1,500 = 9.6 Ω.
Check with Ohm's law: I = V / R = 120 / 9.6 = 12.5 A. The two methods agree.
Energy: running 4 hours uses 1.5 kW × 4 h = 6 kWh. At an illustrative rate of $0.15 per kWh, that costs about $0.90.

Job meaning: 12.5 A is a large share of a 15-A or 20-A branch circuit. If a customer plugs a second heater into the same circuit, the total of 25 A will trip the breaker, and that is the breaker doing its job.""",
"terms": [
{"t": "Voltage (V)", "d": "Electrical pressure or potential difference between two points, measured in volts."},
{"t": "Current (I)", "d": "The rate of flow of electric charge, measured in amperes."},
{"t": "Resistance (R)", "d": "Opposition to current, measured in ohms."},
{"t": "Power (P)", "d": "The rate of converting electrical energy to another form, measured in watts; P = V × I."},
{"t": "Kilowatt-hour (kWh)", "d": "A unit of energy equal to 1,000 watts used for one hour; the unit on most electric bills."},
],
"apply": "Find nameplates on three appliances at home or at work (for example a microwave, a hair dryer and a refrigerator). For each, record the volts and watts or amps, calculate the missing value with P = V × I, and estimate the energy used in one hour. Save your table to your portfolio.",
"practice": [
{"task": "A 240-volt water heater element is rated 4,500 W. What current does it draw?", "answer": "I = P / V = 4,500 / 240 = 18.75 A."},
{"task": "A circuit has 120 V across a 30-ohm load. Find the current and the power.", "answer": "I = 120 / 30 = 4 A. P = V × I = 120 × 4 = 480 W."},
{"task": "A loose connection has 0.1 ohm of resistance. How much heat (power) does it produce at 10 A and at 20 A?", "answer": "P = I²R. At 10 A: 100 × 0.1 = 10 W. At 20 A: 400 × 0.1 = 40 W. Doubling the current makes four times the heat."},
],
"quiz": [
{"q": "A 60-ohm load is connected to 120 volts. What current flows?", "choices": ["2 A", "0.5 A", "7,200 A", "180 A"], "answer": 0, "explanation": "I = V / R = 120 / 60 = 2 A."},
{"q": "A device draws 10 A at 240 V. What is its power?", "choices": ["2,400 W", "24 W", "250 W", "230 W"], "answer": 0, "explanation": "P = V × I = 240 × 10 = 2,400 W."},
{"q": "If current through a connection doubles, how does the heat produced in that connection change?", "choices": ["It becomes four times as large", "It doubles", "It stays the same", "It is cut in half"], "answer": 0, "explanation": "P = I²R, so doubling I multiplies heat by four."},
],
"sources": [
["U.S. Energy Information Administration: Electricity explained", "https://www.eia.gov/energyexplained/electricity/"],
["U.S. Department of Energy: Estimating appliance and home electronic energy use", "https://www.energy.gov/energysaver/estimating-appliance-and-home-electronic-energy-use"],
["NIST: SI prefixes", "https://www.nist.gov/pml/owm/metric-si-prefixes"],
],
},
{
"title": "Series, parallel and combination circuits",
"objective": "Calculate total resistance, current and voltage drops in series, parallel and simple combination circuits, and explain why building wiring connects loads in parallel.",
"content": """Every circuit you wire is built from two basic arrangements. Once you can solve both, you can solve almost any circuit on an exam and reason through a strange problem in the field.

Series circuits. In a series circuit, loads are connected end to end, so there is only one path for current.
- Current is the same everywhere: I total = I1 = I2 = I3.
- Resistances add: R total = R1 + R2 + R3.
- Voltage divides: each load drops a share in proportion to its resistance, and the drops add up to the source voltage (V = V1 + V2 + V3). This is Kirchhoff's voltage law.
- If one load opens, current stops everywhere. Old holiday light strings worked this way: one bad bulb and the whole string went dark.
Series connections appear on purpose in a few places: a switch is in series with the light it controls, a fuse or breaker is in series with the circuit it protects, and a safety switch is in series with a motor control coil.

Parallel circuits. In a parallel circuit, each load has its own path between the same two points.
- Voltage is the same across every branch: V = V1 = V2 = V3.
- Currents add: I total = I1 + I2 + I3. This is Kirchhoff's current law: current into a junction equals current out.
- Total resistance is less than the smallest branch resistance. For two branches: R total = (R1 × R2) / (R1 + R2). For equal resistors: R total = R / n. For any number: 1/R total = 1/R1 + 1/R2 + 1/R3.
- If one branch opens, the others keep working.

Why buildings are wired in parallel. Every receptacle and light on a branch circuit is connected in parallel across the supply, so each gets the full 120 volts and works independently. That is also why adding loads to a circuit increases the current: each new branch adds its current to the total that flows through the breaker and the home-run wire. Overloads are a parallel-circuit fact of life.

Combination circuits. Many circuits mix the two. Solve them step by step:
1. Find any group of resistors that is purely series or purely parallel and replace it with one equivalent resistor.
2. Repeat until one resistance remains.
3. Find total current from Ohm's law.
4. Work back out, finding voltage drops and branch currents.
Draw the circuit again at each step. Neat drawings prevent most mistakes.

The open and the short. Two faults show up in every kind of circuit:
- An open is a break in the path. Resistance at the break is very high, no current flows, and the full source voltage appears across the open (which is why a meter reads full voltage across an open switch or a blown fuse).
- A short is an unintended low-resistance path. Current rises sharply, and the overcurrent device should trip.
Unit 5 uses these ideas to find faults with a meter.

Voltage drop in the wiring itself. Real conductors have a little resistance. That resistance is in series with the load, so some voltage is dropped along the wire before it reaches the load. Long runs and heavy loads drop more. Lesson 5 shows how to calculate it.

Power in series and parallel. Total power in any circuit equals the sum of the power in each load. In parallel, each load's power is set by its own resistance at full voltage. In series, the loads share the voltage, so each works at less than its rated power, which is why two 120-volt lamps in series on 120 volts both glow dimly.""",
"example": """Show me: one series and one parallel problem.

Series: a 12-V source feeds resistors of 2 Ω, 4 Ω and 6 Ω in series.
R total = 2 + 4 + 6 = 12 Ω. I = 12 V / 12 Ω = 1 A, the same through each resistor.
Drops: 1 × 2 = 2 V; 1 × 4 = 4 V; 1 × 6 = 6 V. Check: 2 + 4 + 6 = 12 V.

Parallel: a 120-V source feeds a 60-Ω load and a 40-Ω load in parallel.
Branch currents: 120 / 60 = 2 A and 120 / 40 = 3 A. Total current = 5 A.
R total = (60 × 40) / (60 + 40) = 2,400 / 100 = 24 Ω. Check: 120 / 24 = 5 A.
Note that 24 Ω is less than the smallest branch (40 Ω), as it must be.""",
"terms": [
{"t": "Series circuit", "d": "A circuit with one path for current; current is the same everywhere and resistances add."},
{"t": "Parallel circuit", "d": "A circuit with more than one path; voltage is the same across each branch and branch currents add."},
{"t": "Kirchhoff's voltage law", "d": "Around any closed loop, the voltage drops add up to the source voltage."},
{"t": "Kirchhoff's current law", "d": "The current flowing into a junction equals the current flowing out."},
{"t": "Open circuit", "d": "A break in the current path; no current flows and full voltage appears across the break."},
],
"apply": "Sketch one real branch circuit you know (for example, a bedroom with four receptacles and a ceiling light on one breaker). Mark which parts are in series (breaker, switch) and which loads are in parallel. Estimate the total current if a 1,200-W hair dryer, a 100-W lamp and a 60-W laptop charger run at once at 120 V. Save it to your portfolio.",
"practice": [
{"task": "Three 30-Ω resistors are in parallel across 90 V. Find the total resistance and total current.", "answer": "R total = 30 / 3 = 10 Ω. I total = 90 / 10 = 9 A (3 A through each branch)."},
{"task": "A 10-Ω resistor is in series with a parallel pair of 20 Ω and 20 Ω, across 120 V. Find the total current.", "answer": "Parallel pair = 20 / 2 = 10 Ω. Total = 10 + 10 = 20 Ω. I = 120 / 20 = 6 A."},
{"task": "A meter reads 120 V across an open switch in a lighting circuit. Why?", "answer": "With the switch open, no current flows, so there is no voltage drop across the lamp. The full source voltage appears across the open switch contacts."},
],
"quiz": [
{"q": "In a parallel circuit, what is the same across every branch?", "choices": ["Voltage", "Current", "Resistance", "Power"], "answer": 0, "explanation": "Each branch connects across the same two points, so each has the same voltage."},
{"q": "Resistors of 5 Ω, 10 Ω and 15 Ω are in series. What is the total resistance?", "choices": ["30 Ω", "2.7 Ω", "15 Ω", "750 Ω"], "answer": 0, "explanation": "Series resistances add: 5 + 10 + 15 = 30 Ω."},
{"q": "Why are receptacles on a branch circuit wired in parallel?", "choices": ["So each gets full voltage and works on its own", "So the current is the same at each receptacle", "So the total resistance increases", "So one failure turns off all of them"], "answer": 0, "explanation": "Parallel wiring gives each load full voltage and independent operation."},
],
"sources": [
["OpenStax College Physics: Resistors in series and parallel", "https://openstax.org/books/college-physics-2e/pages/21-1-resistors-in-series-and-parallel"],
["OpenStax College Physics: Kirchhoff's rules", "https://openstax.org/books/college-physics-2e/pages/21-3-kirchhoffs-rules"],
["U.S. Energy Information Administration: Electricity explained", "https://www.eia.gov/energyexplained/electricity/"],
],
},
{
"title": "Alternating current and the systems in buildings",
"objective": "Explain alternating current, frequency and RMS voltage, identify common single-phase and three-phase building systems, and calculate single-phase and three-phase power including power factor.",
"content": """The power delivered to buildings in the United States is alternating current (AC). Understanding how it behaves explains why panels look the way they do and why the numbers 120, 208, 240, 277 and 480 keep appearing.

Alternating current. In direct current (DC), from a battery for example, current flows one way. In alternating current, the voltage rises, falls, reverses and returns in a smooth wave called a sine wave. One complete wave is a cycle. The number of cycles per second is the frequency, measured in hertz (Hz). U.S. power systems run at 60 Hz. Much of the rest of the world uses 50 Hz.

Why AC? AC voltage is easy to raise and lower with transformers (Lesson 4). Power is sent long distances at high voltage and low current, which keeps losses down, and is then stepped down near the customer.

RMS voltage. Because AC voltage is always changing, we describe it with its root-mean-square (RMS) value: the DC voltage that would produce the same heating effect. When we say "120 volts," we mean 120 V RMS. The peak voltage is higher: peak = RMS × 1.414. So a 120-V circuit actually peaks near 170 V. Most meters read RMS; "true RMS" meters read it accurately even when the waveform is distorted by electronic loads.

Single-phase, three-wire (120/240 V). Most U.S. homes receive split-phase service from a utility transformer with a center-tapped secondary. Two ungrounded ("hot") conductors and one grounded conductor (neutral) arrive:
- Hot to neutral: 120 V, for lights and receptacles.
- Hot to hot: 240 V, for ranges, dryers, water heaters, air conditioners and EV chargers.
In a typical panel, breakers alternate between the two hot bus bars, so a two-pole breaker spans both and supplies 240 V.

Three-phase systems. Commercial and industrial buildings usually get three-phase power: three AC voltages of the same size, each one-third of a cycle (120 degrees) apart. Three-phase delivers power smoothly and runs motors efficiently. Common systems:
- 208Y/120 V, four-wire wye: 120 V from any phase to neutral for lights and receptacles, 208 V between any two phases. Note 208 = 120 × 1.732 (the square root of 3).
- 480Y/277 V, four-wire wye: 277 V phase to neutral, used for commercial fluorescent and LED lighting; 480 V between phases for motors and large equipment. Again 480 ≈ 277 × 1.732.
- Delta systems (three-wire, or four-wire "high-leg" delta) also exist. In a 120/240-V four-wire delta, one phase (the high leg) measures about 208 V to neutral. The NEC requires the high leg to be identified with orange marking, and in panels it has a required position. Never connect a 120-V load to the high leg.

Phase and neutral current. In a balanced split-phase or three-phase wye system, currents on the neutral partly cancel. In split-phase, the neutral carries only the difference between the two hot legs' 120-V loads. This is one reason a lost (open) neutral in a home is dangerous: loads on the two legs end up in series across 240 V, and some devices see much more than 120 V.

Impedance and power factor. Motors, transformers and some electronics do not act like simple resistors in AC circuits. Their total opposition to current is called impedance (Z, in ohms). In many AC loads, current and voltage are not perfectly in step, so the real power (watts) is less than volts times amps. The ratio is power factor (PF), a number from 0 to 1:
- Apparent power (volt-amperes, VA) = V × I
- Real power (watts) = V × I × PF
Heaters and incandescent lamps have a power factor near 1.0; motors are often lower, especially when lightly loaded. Equipment is often rated in VA or kVA because the wiring must carry the full current, whatever the power factor.

Power formulas.
- Single-phase: P = V × I × PF
- Three-phase: P = 1.732 × V(line-to-line) × I × PF
- Three-phase current from a known load: I = P / (1.732 × V × PF)
The 1.732 appears because of the way three phases combine.

Safety reminder. A 277-V lighting circuit is far more dangerous than a 120-V one, and in 480Y/277-V buildings, lighting switches and fixtures that look like household parts can be on 277 V. Always test; never assume.""",
"example": """Show me: three-phase motor load.

A 208-V three-phase load draws 30 A per phase with a power factor of 0.9.
Real power: P = 1.732 × 208 × 30 × 0.9.
1.732 × 208 = 360.3; × 30 = 10,808; × 0.9 = 9,727 W, about 9.7 kW.
Apparent power: 1.732 × 208 × 30 = 10,808 VA, about 10.8 kVA.

Meaning: the wiring and breaker must handle the 30-A current that the 10.8 kVA represents, even though only about 9.7 kW does useful work.

Quick check of the system: measuring this panel, the electrician should see about 120 V from each phase to neutral and about 208 V between any two phases.""",
"terms": [
{"t": "Alternating current (AC)", "d": "Current that reverses direction in a repeating cycle; U.S. power systems use 60 cycles per second (60 Hz)."},
{"t": "RMS value", "d": "The effective value of an AC voltage or current, equal to the DC value that produces the same heating; peak = RMS × 1.414."},
{"t": "Split-phase service", "d": "The common U.S. residential 120/240-V, three-wire system from a center-tapped transformer."},
{"t": "Three-phase wye", "d": "A system of three phases with a common neutral point, such as 208Y/120 V or 480Y/277 V."},
{"t": "Power factor", "d": "The ratio of real power (watts) to apparent power (volt-amperes) in an AC circuit, from 0 to 1."},
],
"apply": "From a panel label, an equipment nameplate or a building drawing you can safely look at (do not open energized panels), identify the system voltage of one building you know: 120/240 V single-phase, 208Y/120 V or 480Y/277 V three-phase. Write which loads use each voltage. Save it to your portfolio.",
"practice": [
{"task": "What is the peak voltage of a 240-V RMS circuit?", "answer": "240 × 1.414 ≈ 339 V."},
{"task": "A 480-V three-phase heater (power factor 1.0) is rated 24 kW. What is the line current?", "answer": "I = P / (1.732 × V × PF) = 24,000 / (1.732 × 480 × 1.0) = 24,000 / 831.4 ≈ 28.9 A."},
{"task": "In a 120/240-V home, leg A carries 30 A of 120-V load and leg B carries 18 A of 120-V load. About how much current is on the neutral?", "answer": "About 12 A, the difference between the two legs (30 − 18)."},
],
"quiz": [
{"q": "What is the standard power frequency in the United States?", "choices": ["60 Hz", "50 Hz", "120 Hz", "240 Hz"], "answer": 0, "explanation": "U.S. power systems operate at 60 cycles per second."},
{"q": "In a 208Y/120-V system, what voltage is measured between any two phase conductors?", "choices": ["208 V", "120 V", "240 V", "277 V"], "answer": 0, "explanation": "Line-to-line voltage is 120 × 1.732 ≈ 208 V."},
{"q": "How is the high leg of a four-wire delta system identified?", "choices": ["Orange marking", "Green marking", "White marking", "Gray marking"], "answer": 0, "explanation": "The NEC requires the high leg to be marked orange (or by another effective means)."},
],
"sources": [
["U.S. Energy Information Administration: How electricity is delivered to consumers", "https://www.eia.gov/energyexplained/electricity/delivery-to-consumers.php"],
["OpenStax College Physics: Alternating current versus direct current", "https://openstax.org/books/college-physics-2e/pages/20-5-alternating-current-versus-direct-current"],
["U.S. Department of Energy: Energy Saver", "https://www.energy.gov/energysaver/energy-saver"],
],
},
{
"title": "Magnetism, transformers and motors",
"objective": "Explain electromagnetic induction, use the transformer turns ratio to find secondary voltage and currents, and describe how an AC induction motor works and why it draws high starting current.",
"content": """Electricity and magnetism are two sides of one force. That link lets us generate power, change voltage and turn shafts. You do not need to design transformers or motors, but you must understand them to install, protect and troubleshoot them.

Magnetism from current. Current through a conductor creates a magnetic field around it. Coil the wire and the fields add up; put an iron core inside and the field becomes much stronger. This is an electromagnet, the principle behind relay coils, contactors, solenoid valves and door chimes.

Induction. A changing magnetic field near a conductor induces a voltage in it. Move a magnet past a coil, or change the current in a nearby coil, and voltage appears. Generators use this by spinning magnets and coils. Transformers use it with no moving parts, because AC current is always changing, so its magnetic field is always changing.

Transformers. A transformer has a primary winding (input) and a secondary winding (output) on a shared iron core. The ratio of turns sets the voltage change:
- Vs / Vp = Ns / Np
- A step-down transformer has fewer secondary turns: lower voltage, higher current.
- A step-up transformer has more secondary turns: higher voltage, lower current.
An ideal transformer delivers about the same power out as in (real ones lose a few percent), so when voltage goes down, current goes up by the same ratio: Vp × Ip ≈ Vs × Is.

Transformers are rated in kVA, not kW, because their heating depends on current, whatever the power factor. To find full-load current:
- Single-phase: I = kVA × 1,000 / V
- Three-phase: I = kVA × 1,000 / (1.732 × V)

Where you meet transformers.
- The utility transformer on a pole or pad that serves a home.
- Dry-type transformers in commercial buildings that step 480 V down to 208Y/120 V for receptacles.
- Small control transformers that power motor control circuits at 120 V or 24 V.
- Class 2 transformers for doorbells, thermostats and low-voltage lighting.
A transformer's secondary is a new source of power, so it needs its own grounding, bonding and overcurrent protection as the NEC requires. Never assume a transformer secondary is safe because the primary breaker is labeled; lock out and test both sides.

AC induction motors. Most motors in buildings are induction motors. In a three-phase motor, the stator windings create a magnetic field that rotates around the motor at a speed set by the frequency and the number of poles. That rotating field induces current in the rotor, the rotor becomes magnetic, and it is dragged around after the field.
- Synchronous speed (rpm) = 120 × frequency / number of poles. A 4-pole motor at 60 Hz: 120 × 60 / 4 = 1,800 rpm.
- The rotor always turns a little slower than the field (this is called slip), so a "1,800-rpm" motor's nameplate might read about 1,750 rpm.
- Reversing any two of the three supply conductors reverses a three-phase motor's direction. Electricians check rotation before coupling a motor to a pump or fan.
Single-phase motors need help to start, so they use start windings, capacitors or shaded poles.

Starting current. At the instant of starting, the rotor is still, so the motor draws much more current than at full speed, often several times its running current. That inrush is why motor circuits use time-delay fuses or inverse-time breakers sized under special NEC rules (Article 430), and why lights may dim briefly when a large motor starts. Overload protection is sized separately from short-circuit protection, as Unit 4 explains.

Nameplates. A motor nameplate lists voltage, full-load amps, horsepower, phase, frequency, rpm, service factor, insulation class and code letter. Note that the NEC generally requires conductor and short-circuit protection sizing for motors to use its full-load current tables rather than the nameplate, while overload protection is based on the nameplate. Learn the difference; it is a favorite exam topic.

Variable-frequency drives (VFDs). A VFD controls motor speed by changing the frequency (and voltage) it supplies. Drives save energy on fans and pumps but introduce harmonics and fast voltage changes, so follow the manufacturer's wiring, grounding and cable instructions closely.""",
"example": """Show me: a dry-type transformer.

A single-phase transformer is rated 10 kVA, 480 V primary, 240 V secondary.
Turns ratio: 480 / 240 = 2 to 1 (step-down).
Primary full-load current: 10,000 / 480 = 20.8 A.
Secondary full-load current: 10,000 / 240 = 41.7 A.
Check: the current doubled because the voltage halved: 20.8 × 2 = 41.6 ≈ 41.7 A.

Job meaning: the secondary conductors must be sized and protected for about 42 A of load, not the 21 A on the primary side. A common mistake is to size secondary conductors from the primary breaker.""",
"terms": [
{"t": "Electromagnetic induction", "d": "The creation of a voltage in a conductor by a changing magnetic field."},
{"t": "Transformer", "d": "A device that transfers AC power between windings by induction, changing voltage and current by the turns ratio."},
{"t": "kVA", "d": "Kilovolt-amperes, apparent power; the usual rating for transformers and generators."},
{"t": "Synchronous speed", "d": "The speed of a motor's rotating magnetic field: 120 × frequency / number of poles."},
{"t": "Inrush (starting) current", "d": "The high current a motor draws while starting, often several times its running current."},
],
"apply": "Find one motor nameplate (a furnace blower, a shop compressor or a pump, with power off and no covers removed). Record horsepower, voltage, phase, full-load amps and rpm. Calculate the motor's number of poles from its rpm (assume 60 Hz and a little slip). Save it to your portfolio.",
"practice": [
{"task": "A transformer has 600 primary turns and 150 secondary turns. With 480 V on the primary, what is the secondary voltage?", "answer": "Vs = 480 × 150 / 600 = 120 V (a 4-to-1 step-down)."},
{"task": "What is the synchronous speed of a 6-pole motor at 60 Hz?", "answer": "120 × 60 / 6 = 1,200 rpm."},
{"task": "A new three-phase pump motor runs backward. What is the standard fix?", "answer": "With the circuit locked out, swap any two of the three supply conductors at the motor or starter, then retest rotation."},
],
"quiz": [
{"q": "A step-down transformer lowers voltage. What happens to the current on the secondary side?", "choices": ["It increases by about the same ratio", "It decreases by the same ratio", "It stays the same", "It drops to zero"], "answer": 0, "explanation": "Power in ≈ power out, so lower voltage means proportionally higher current."},
{"q": "Why are transformers rated in kVA rather than kW?", "choices": ["Their heating depends on current whatever the power factor", "kW is only used for DC equipment", "kVA is required for residential use", "kVA ratings are always smaller"], "answer": 0, "explanation": "Current, not real power alone, heats the windings, so ratings use apparent power."},
{"q": "What is the synchronous speed of a 4-pole motor on 60 Hz?", "choices": ["1,800 rpm", "3,600 rpm", "1,200 rpm", "900 rpm"], "answer": 0, "explanation": "120 × 60 / 4 = 1,800 rpm."},
],
"sources": [
["OpenStax College Physics: Transformers", "https://openstax.org/books/college-physics-2e/pages/23-7-transformers"],
["OpenStax College Physics: Motors, generators and induction", "https://openstax.org/books/college-physics-2e/pages/23-1-induced-emf-and-magnetic-flux"],
["U.S. Department of Energy: Energy Saver", "https://www.energy.gov/energysaver/energy-saver"],
],
},
{
"title": "Trade math: conductor resistance and voltage drop",
"objective": "Calculate voltage drop on single-phase and three-phase circuits with the circular-mil formula, compare the result with common design targets, and choose a larger conductor when the drop is too high.",
"content": """Conductors are not perfect. Every foot of wire has a little resistance, and on a long run with a heavy load, the voltage lost along the wire becomes large enough to matter: motors run hot, LED drivers flicker, chargers slow down and equipment fails early. Voltage drop calculations are everyday work for electricians and a standard exam topic.

Wire sizes. In the U.S., building wire is sized by the American Wire Gauge (AWG). Smaller gauge numbers are larger wires: 10 AWG is larger than 12 AWG, which is larger than 14 AWG. Above 4/0 AWG, sizes are given in thousands of circular mils (kcmil). A circular mil is the area of a circle one mil (one-thousandth of an inch) in diameter. Conductor areas appear in the NEC's Chapter 9 conductor properties table; for example, 14 AWG is about 4,110 circular mils, 12 AWG about 6,530 and 10 AWG about 10,380.

Resistance of a conductor. Resistance grows with length and shrinks with area. A handy constant, K, is the approximate resistance of a one-mil-foot of conductor (one foot long, one circular mil in area): about 12.9 ohms for copper and about 21.2 ohms for aluminum at typical operating temperature. Aluminum's higher K is why aluminum conductors must be larger than copper ones for the same job.

The voltage drop formula (single-phase). Current travels out on one conductor and back on another, so the total length of wire is twice the one-way distance:
- VD = (2 × K × I × L) / CM
where VD is voltage drop in volts, K is 12.9 for copper, I is the load current in amps, L is the one-way length in feet, and CM is the conductor area in circular mils.

Three-phase. For a balanced three-phase circuit, replace the 2 with 1.732:
- VD = (1.732 × K × I × L) / CM

Percent drop. Divide the drop by the system voltage and multiply by 100. A 6-V drop on a 120-V circuit is 5 percent.

How much is too much? Informational notes in the NEC suggest designing for a drop of no more than 3 percent on a branch circuit and no more than 5 percent total for feeder plus branch circuit. Because these are informational notes, they are generally recommendations rather than enforceable rules for ordinary circuits. Some specific equipment does have enforceable limits (for example, certain sensitive electronic equipment and fire pumps), and good practice and many equipment instructions call for staying within these targets. Energy codes may also set limits in some jurisdictions.

Solving for the conductor size. Rearrange the formula to find the circular mils you need for an allowed drop:
- CM = (2 × K × I × L) / VD allowed
Then choose the conductor whose area meets or exceeds that number, and make sure it also meets ampacity and overcurrent protection rules. Voltage drop never allows a smaller wire than ampacity requires; it can only push you to a larger one.

Shortcuts and checks.
- If the length doubles, the drop doubles. If the current doubles, the drop doubles.
- Going up two AWG sizes (for example 12 to 10) increases area by roughly 60 percent, so the drop falls by roughly 40 percent.
- For long low-voltage runs (12-V or 24-V lighting, for example), voltage drop matters even more, because a few volts is a large percentage.

Other trade math you will use. Electricians use fractions and decimals for measurements, percentages for demand factors and loads, simple algebra to rearrange formulas, and right-triangle math for conduit bending (Unit 4). Practice converting inches to decimals of a foot (6 inches = 0.5 ft) and keeping units consistent. Most licensing exams allow a basic calculator; check your candidate handbook for which kinds.""",
"example": """Show me: a detached garage feed.

A 120-V, 20-A load is 100 feet (one way) from the panel. Copper conductors. Target: 3 percent or less (3.6 V).

Try 12 AWG (6,530 CM): VD = (2 × 12.9 × 20 × 100) / 6,530 = 51,600 / 6,530 = 7.9 V. That is 7.9 / 120 = 6.6 percent. Too high.
Try 10 AWG (10,380 CM): VD = 51,600 / 10,380 = 5.0 V, or 4.1 percent. Still above 3 percent.
Try 8 AWG (16,510 CM): VD = 51,600 / 16,510 = 3.1 V, or 2.6 percent. Meets the target.

Solve directly: CM needed = 51,600 / 3.6 = 14,333 CM, so 8 AWG (16,510 CM) is the smallest size that meets the target.
Check: the 20-A overcurrent device stays as the circuit requires; upsizing the conductors for voltage drop does not change the breaker rating for the load. (When conductors are upsized for voltage drop, the NEC also requires the equipment grounding conductor to be increased proportionally; Unit 3 covers grounding.)""",
"terms": [
{"t": "American Wire Gauge (AWG)", "d": "The U.S. system of wire sizes; a smaller gauge number means a larger conductor."},
{"t": "Circular mil (CM)", "d": "A unit of conductor area equal to the area of a circle one-thousandth of an inch in diameter."},
{"t": "K constant", "d": "The approximate resistance of a one-mil-foot of conductor: about 12.9 Ω for copper and 21.2 Ω for aluminum."},
{"t": "Voltage drop", "d": "The voltage lost along conductors because of their resistance, calculated as VD = 2KIL / CM for single-phase circuits."},
{"t": "kcmil", "d": "Thousands of circular mils, used for conductor sizes larger than 4/0 AWG."},
],
"apply": "Pick a real or planned long circuit (a shed, a well pump, a sign or a gate opener). Measure or estimate the one-way length and the load current, and calculate the voltage drop for two conductor sizes. Write which size meets a 3 percent target and why. Save it to your portfolio.",
"practice": [
{"task": "Find the voltage drop for a 240-V, 30-A copper circuit, 150 feet one way, using 10 AWG (10,380 CM). What percent is it?", "answer": "VD = (2 × 12.9 × 30 × 150) / 10,380 = 116,100 / 10,380 ≈ 11.2 V. Percent = 11.2 / 240 ≈ 4.7 percent."},
{"task": "A three-phase 208-V load draws 40 A, 200 feet away, on 4 AWG copper (41,740 CM). Find the voltage drop.", "answer": "VD = (1.732 × 12.9 × 40 × 200) / 41,740 = 178,742 / 41,740 ≈ 4.3 V, about 2.1 percent of 208 V."},
{"task": "Why does an aluminum conductor need to be larger than a copper one for the same voltage drop?", "answer": "Aluminum has higher resistance (K about 21.2 versus 12.9 for copper), so it needs more circular mils to keep the same drop."},
],
"quiz": [
{"q": "In the single-phase voltage drop formula VD = 2KIL / CM, why is there a 2?", "choices": ["Current flows out and back, so the wire length is twice the distance", "The formula always doubles for safety", "There are two breakers in the circuit", "Copper has two electrons per atom"], "answer": 0, "explanation": "The circuit's conductor length is out and back: twice the one-way distance."},
{"q": "Which wire is larger?", "choices": ["10 AWG", "12 AWG", "14 AWG", "18 AWG"], "answer": 0, "explanation": "In AWG, a smaller number means a larger conductor."},
{"q": "What happens to voltage drop if the one-way length of a circuit doubles?", "choices": ["It doubles", "It is cut in half", "It stays the same", "It increases four times"], "answer": 0, "explanation": "Voltage drop is directly proportional to length."},
],
"sources": [
["OpenStax College Physics: Resistance and resistivity", "https://openstax.org/books/college-physics-2e/pages/20-3-resistance-and-resistivity"],
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["U.S. Department of Energy: Energy Saver", "https://www.energy.gov/energysaver/energy-saver"],
],
},
],
}
