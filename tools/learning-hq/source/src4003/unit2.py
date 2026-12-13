UNIT = {
"title": "The refrigeration cycle and EPA Section 608",
"summary": "How the refrigeration cycle moves heat, how technicians read superheat and subcooling to charge systems, the federal rules of EPA Section 608 and the AIM Act, refrigerant recovery, recycling and reclaim, leak detection and evacuation, the specific knowledge tested in Types I, II and III, and the industry's move to A2L refrigerants.",
"lessons": [
{
"title": "The vapor-compression refrigeration cycle",
"objective": "Trace refrigerant through the compressor, condenser, metering device and evaporator, describing its pressure, temperature and state at each point and how each component moves heat.",
"content": """Almost every air conditioner, heat pump, refrigerator and freezer uses the same basic process: the vapor-compression refrigeration cycle. Once you understand it, you can understand and diagnose nearly any system.

The four main components.
1. Compressor: the pump of the system. It takes in low-pressure, low-temperature refrigerant vapor from the evaporator and compresses it into high-pressure, high-temperature vapor. Compressors are reciprocating, scroll, rotary or screw types (and centrifugal in large chillers). They are designed to compress vapor only; liquid refrigerant entering a compressor (slugging or floodback) can damage it.
2. Condenser: a heat exchanger (the outdoor coil on a split air conditioner) where hot, high-pressure vapor gives up heat to the outdoor air or water. First the vapor cools to its saturation temperature (desuperheating), then it condenses into liquid while staying at that temperature (latent heat released), then the liquid cools a little below saturation (subcooling).
3. Metering device: controls the flow of refrigerant into the evaporator and creates the pressure drop between the high and low sides. Types include fixed orifices (piston), capillary tubes (in small appliances), thermostatic expansion valves (TXV), which adjust flow to keep superheat steady, and electronic expansion valves (EEV), controlled by a circuit board. As the high-pressure liquid passes through, its pressure drops sharply; some flashes to vapor, cooling the rest to the low saturation temperature.
4. Evaporator: the indoor coil (or the cold plate in a refrigerator). The cold, low-pressure refrigerant boils as it absorbs heat from the air passing over the coil. By the outlet, it should be all vapor, a few degrees superheated, before it returns to the compressor.

The two sides.
- High side: from the compressor discharge through the condenser and liquid line to the metering device. High pressure.
- Low side: from the metering device outlet through the evaporator and suction line back to the compressor. Low pressure.

The lines in a split system.
- Suction line: larger, insulated line carrying cool vapor from the evaporator to the compressor.
- Liquid line: smaller line carrying warm liquid from the condenser to the metering device (often at the indoor coil).
- Discharge line: short line inside the outdoor unit from the compressor to the condenser, very hot.

Other common parts.
- Filter-drier: removes moisture and debris; usually in the liquid line, and replaced whenever the system is opened.
- Accumulator: on the suction side (common on heat pumps), it catches liquid so it does not reach the compressor.
- Receiver: stores liquid refrigerant on some systems with TXVs.
- Reversing valve: on heat pumps, swaps the roles of the indoor and outdoor coils to switch between heating and cooling.
- Service valves and Schrader access ports for connecting gauges.
- Pressure switches (high and low) and other safeties.

Heat in, heat out. The heat rejected at the condenser equals the heat absorbed in the evaporator plus the heat of compression added by the compressor. That is why condenser coils are larger and why outdoor air temperature affects system pressures and capacity: on a hotter day, head (high-side) pressure rises and capacity falls.

Refrigerant oils. Compressors need oil, which travels around the system with the refrigerant. Older CFC and HCFC systems used mineral oil; HFC systems such as R-410A use polyolester (POE) or other synthetic oils, which absorb moisture quickly from the air. Keep systems and oil containers sealed, and use the oil the manufacturer specifies.

Why it matters for diagnosis. Each problem leaves fingerprints on pressures and temperatures: a restriction starves the evaporator, an overcharge raises head pressure and subcooling, a dirty condenser raises head pressure, low airflow indoors drops suction pressure. Knowing what should happen at each point lets you spot what isn't.""",
"example": """Show me: following one pound of refrigerant in a split air conditioner.

1. Leaves the compressor as vapor at about 170°F and high pressure.
2. In the outdoor condenser, it cools to about 105°F (its saturation temperature at that pressure), condenses to liquid while releasing heat to the 90°F outdoor air, and then cools to about 95°F (10°F subcooled).
3. Travels through the liquid line to the indoor TXV, where its pressure drops; part flashes to vapor and the mix chills to about 40°F.
4. In the indoor evaporator, it boils at about 40°F, absorbing heat from 75°F room air, and leaves as vapor at about 50°F (10°F superheat).
5. Returns through the insulated suction line to the compressor, and the cycle repeats.
(Temperatures are typical examples; real values depend on refrigerant, equipment and conditions.)""",
"terms": [
{"t": "Compressor", "d": "The component that compresses low-pressure refrigerant vapor into high-pressure, high-temperature vapor."},
{"t": "Condenser", "d": "The heat exchanger where refrigerant releases heat and condenses from vapor to liquid."},
{"t": "Metering device", "d": "A device such as a piston, capillary tube, TXV or EEV that controls refrigerant flow and drops its pressure."},
{"t": "Evaporator", "d": "The heat exchanger where refrigerant absorbs heat and boils from liquid to vapor."},
{"t": "Thermostatic expansion valve (TXV)", "d": "A metering device that adjusts refrigerant flow to keep evaporator superheat steady."},
],
"apply": "Draw the refrigeration cycle for a split air conditioner or heat pump. Label the four components, the high and low sides, the three lines, the filter-drier and (for a heat pump) the reversing valve and accumulator. At each point, write the refrigerant's state and whether pressure and temperature are high or low. Save it to your portfolio.",
"practice": [
{"task": "Why must refrigerant leave the evaporator as superheated vapor?", "answer": "So no liquid returns to the compressor; compressors are built to compress vapor, and liquid can damage them."},
{"task": "Why does an air conditioner's head pressure rise on a hot day?", "answer": "The condenser must reject heat into hotter outdoor air, so the condensing temperature, and with it the pressure, rises to stay above the outdoor temperature."},
{"task": "What does a TXV do that a fixed orifice does not?", "answer": "It adjusts refrigerant flow to keep evaporator superheat steady as the load changes, while a fixed orifice meters a set flow."},
],
"quiz": [
{"q": "Where does refrigerant absorb heat from the indoor air?", "choices": ["The evaporator", "The condenser", "The compressor", "The liquid line"], "answer": 0, "explanation": "The evaporator's boiling refrigerant absorbs heat."},
{"q": "What does the compressor take in?", "choices": ["Low-pressure vapor", "High-pressure liquid", "Subcooled liquid", "Oil only"], "answer": 0, "explanation": "Compressors draw in low-pressure vapor from the suction line."},
{"q": "Which component reverses the flow in a heat pump?", "choices": ["The reversing valve", "The filter-drier", "The accumulator", "The capacitor"], "answer": 0, "explanation": "The reversing valve switches heating and cooling modes."},
],
"sources": [
["U.S. Department of Energy: How air conditioners work", "https://www.energy.gov/energysaver/air-conditioning"],
["U.S. Department of Energy: Heat pump systems", "https://www.energy.gov/energysaver/heat-pump-systems"],
["U.S. EPA: Section 608 refrigerant management", "https://www.epa.gov/section608"],
],
},
{
"title": "Superheat, subcooling and charging",
"objective": "Measure superheat and subcooling, explain which charging method fits fixed-orifice and TXV systems, and recognize the pressure and temperature patterns of undercharge, overcharge, restrictions and airflow problems.",
"content": """A refrigeration system works best with the right amount of refrigerant, the right airflow and no restrictions. Superheat and subcooling are the tools technicians use to judge all three.

Measuring superheat. Superheat tells you how much the vapor has been heated past its boiling point in the evaporator.
1. Read suction pressure at the service valve near the outdoor unit and convert it to saturated suction temperature using the P/T chart (or let digital gauges do it).
2. Clamp a thermometer to the suction line near the service valve, insulated from ambient air.
3. Superheat = suction line temperature − saturated suction temperature.
High superheat means the evaporator is starved (too little refrigerant feeding it); low superheat means it is flooded (too much liquid, risk to the compressor).

Measuring subcooling. Subcooling tells you how much the liquid has cooled below its condensing temperature, which relates to how much liquid is stored in the condenser.
1. Read liquid (high-side) pressure and convert it to saturated condensing temperature.
2. Clamp a thermometer to the liquid line near the service valve.
3. Subcooling = saturated condensing temperature − liquid line temperature.
High subcooling means liquid is backing up in the condenser (overcharge or a restriction downstream); low subcooling means little liquid (undercharge or a restriction upstream).

Charging methods. Always follow the manufacturer's charging instructions, which are usually printed on the unit or in the installation manual.
- Fixed orifice (piston, capillary tube): charge by superheat. The target superheat depends on indoor wet-bulb and outdoor dry-bulb temperatures, read from the manufacturer's chart.
- TXV and EEV systems: charge by subcooling, to the manufacturer's target (often around 8 to 12°F, but use the label). Superheat on a TXV system is controlled by the valve, so it tells you more about the valve than the charge.
- Weighing in: on new installations and after recovery, weigh in the factory charge plus any adjustment for line set length, then verify with superheat or subcooling.
- Blends such as R-410A and R-454B must be charged as liquid from the cylinder (slowly, metered into the suction side with a device or valve so liquid does not reach the compressor), because their components boil at slightly different temperatures and could separate if charged as vapor.

Before you touch the charge: airflow first. Most "charge problems" are really airflow problems. Before adjusting charge, check:
- A clean filter and clean indoor coil.
- A clean outdoor coil with the fan working.
- Correct blower speed and duct static pressure.
- Indoor load conditions near normal.
Adding refrigerant to a system with a dirty filter can overcharge it once the filter is replaced.

Diagnostic patterns (typical; always confirm).
- Undercharge (leak): low suction pressure, high superheat, low subcooling, low amperage, poor cooling. Find and fix the leak before adding refrigerant.
- Overcharge: high head pressure, high subcooling, low superheat, high amperage.
- Low indoor airflow (dirty filter or coil, slow blower): low suction pressure, low superheat (risk of frozen coil), normal-to-low subcooling.
- Dirty condenser or failed outdoor fan: high head pressure, high condensing temperature, high amperage.
- Restriction in the liquid line or metering device (such as a clogged filter-drier): low suction pressure and high superheat, with high subcooling before the restriction; a temperature drop across a drier is a clue.
- Non-condensables (air in the system): high head pressure not explained by charge, often after poor evacuation.
- Weak compressor (bad valves): high suction pressure, low head pressure, low amperage, poor cooling.

Frozen evaporator coils. Ice on the indoor coil usually means low airflow or low charge. Turn the system off (fan on) to thaw before measuring, or you will be fooled by the readings.

Refrigerant is not a part that "wears out." Systems do not use up refrigerant. If a system is low, it has a leak. Adding refrigerant without finding the leak wastes the customer's money, harms the environment and can violate federal rules for larger equipment. Unit 2's EPA lessons explain the leak repair requirements.""",
"example": """Show me: diagnosing a weak-cooling TXV system.

Readings on an R-410A system: suction 105 psig (saturation ~35°F), suction line 62°F, so superheat 27°F (high). Liquid 300 psig (saturation ~97°F), liquid line 95°F, so subcooling 2°F (low). Amps below nameplate. Filter and coils clean, airflow verified.

Pattern: high superheat, low subcooling, low amps: an undercharge. The technician does not just add refrigerant. With an electronic leak detector and bubbles, the leak is found at a flare nut on the indoor coil. After repair, the system is pressure-tested with nitrogen, evacuated to the manufacturer's micron target, and charged by weight and then fine-tuned to the label's subcooling target of 10°F.""",
"terms": [
{"t": "Saturated suction temperature", "d": "The boiling temperature of the refrigerant at the measured suction pressure."},
{"t": "Charging by superheat", "d": "The method for fixed-orifice systems, using a target superheat from the manufacturer's chart."},
{"t": "Charging by subcooling", "d": "The method for TXV and EEV systems, using the manufacturer's target subcooling."},
{"t": "Non-condensables", "d": "Air or other gases in a system that do not condense and raise head pressure."},
{"t": "Restriction", "d": "A partial blockage, such as a clogged drier or metering device, that limits refrigerant flow."},
],
"apply": "Make a diagnostic chart with columns for suction pressure, head pressure, superheat, subcooling and amperage, and rows for undercharge, overcharge, low indoor airflow, dirty condenser, restriction, non-condensables and weak compressor. Mark each high, low or normal, and add the first thing you would check. Save it to your portfolio.",
"practice": [
{"task": "Liquid line pressure converts to 104°F and the liquid line is 92°F. What is the subcooling?", "answer": "104 − 92 = 12°F of subcooling."},
{"task": "Why check airflow before adjusting refrigerant charge?", "answer": "Airflow problems such as dirty filters or coils change pressures and superheat and look like charge problems; charging before fixing airflow can overcharge the system."},
{"task": "Why must R-410A be charged as liquid?", "answer": "It is a blend; charging vapor could change its composition because its components boil at slightly different temperatures."},
],
"quiz": [
{"q": "Which charging method fits a TXV system?", "choices": ["Subcooling", "Superheat", "Sight glass only", "Amp draw only"], "answer": 0, "explanation": "TXVs control superheat, so charge is judged by subcooling."},
{"q": "High superheat and low subcooling usually mean what?", "choices": ["An undercharge", "An overcharge", "A dirty condenser", "Air in the ducts"], "answer": 0, "explanation": "A starved evaporator and little stored liquid point to low charge."},
{"q": "A system is low on refrigerant. What does that mean?", "choices": ["It has a leak", "The refrigerant wore out", "It needs yearly topping off", "The compressor used it up"], "answer": 0, "explanation": "Refrigerant is not consumed; low charge means a leak."},
],
"sources": [
["U.S. Department of Energy: Maintaining your air conditioner", "https://www.energy.gov/energysaver/maintaining-your-air-conditioner"],
["U.S. EPA: Section 608 refrigerant management", "https://www.epa.gov/section608"],
["ENERGY STAR: Heating and cooling guide", "https://www.energystar.gov/saveathome/heating-cooling"],
],
},
{
"title": "EPA Section 608 core: refrigerants and the law",
"objective": "Explain ozone depletion and global warming potential, the Montreal Protocol, Clean Air Act Section 608 and the AIM Act, the venting prohibition, refrigerant sales and certification rules, and the difference between recovery, recycling and reclaim.",
"content": """The Core section of the EPA Section 608 exam tests the environmental science and the federal rules every technician must know. This lesson covers them. Exam details come from your certifying organization's study materials; rules come from EPA.

Ozone depletion. The stratospheric ozone layer shields Earth from harmful ultraviolet radiation. Chlorine-containing refrigerants released into the air rise into the stratosphere, where UV light breaks them apart and the chlorine destroys ozone; a single chlorine atom can destroy many ozone molecules. Increased UV exposure raises risks of skin cancer, cataracts and crop damage.
- CFCs (chlorofluorocarbons, such as R-12) contain chlorine and have the highest ozone depletion potential (ODP).
- HCFCs (hydrochlorofluorocarbons, such as R-22) contain chlorine but break down more in the lower atmosphere, so their ODP is lower.
- HFCs (hydrofluorocarbons, such as R-134a, R-410A and R-32) contain no chlorine; their ODP is zero.
- HFOs (hydrofluoroolefins, such as R-1234yf) and blends with them have zero ODP and very low global warming potential.

Global warming potential. Many refrigerants are also powerful greenhouse gases. Global warming potential (GWP) compares a gas's warming effect to carbon dioxide (GWP 1). R-410A's GWP is about 2,088, while newer A2L refrigerants such as R-454B (about 466) and R-32 (about 675) are much lower.

The treaties and laws.
- The Montreal Protocol (1987) is the international treaty that phased out ozone-depleting substances. U.S. production of CFCs ended at the end of 1995, and production and import of R-22 ended on January 1, 2020, except for recovered, recycled or reclaimed R-22. Existing R-22 systems can still be serviced with that supply.
- Clean Air Act Section 608 is the U.S. law under which EPA regulates refrigerant handling in stationary equipment (Section 609 covers motor vehicle air conditioning).
- The Kigali Amendment and the U.S. American Innovation and Manufacturing (AIM) Act of 2020 phase down HFC production and consumption by 85 percent by 2036, manage HFCs and promote lower-GWP technology transitions.

The venting prohibition. Since July 1, 1992, it has been illegal to knowingly vent ozone-depleting refrigerants during maintenance, service, repair or disposal of appliances, and since November 15, 1995 the prohibition extends to substitutes such as HFCs. Allowed small releases ("de minimis") are those that happen despite good-faith use of required practices, such as the small amount released when disconnecting hoses. Also allowed: releasing nitrogen used as a holding charge or for leak testing (including a trace of refrigerant used as a leak-test gas in certain cases). Violations can bring large civil penalties per day per violation (adjusted annually for inflation), and EPA pays rewards to people who report illegal venting that leads to penalties.

Who must be certified. Technicians who maintain, service, repair or dispose of appliances in ways that could release refrigerant must hold the appropriate certification:
- Type I: small appliances (factory-made, hermetically sealed, with 5 pounds or less of refrigerant, such as refrigerators, window units and dehumidifiers).
- Type II: high-pressure and very-high-pressure appliances (except small appliances and motor vehicle AC), such as residential split systems and commercial refrigeration.
- Type III: low-pressure appliances, such as many large centrifugal chillers.
- Universal: all three types.
Each requires passing the Core section plus the type section. Certification does not expire. Technicians must keep their certification card and show it when buying refrigerant.

Refrigerant sales. Sale of refrigerants is restricted to certified technicians, with limited exceptions (such as small cans of certain refrigerants for motor vehicle use under specific rules). Sellers must verify certification.

Recover, recycle, reclaim.
- Recover: remove refrigerant from a system and store it in an external container, without necessarily testing or processing it.
- Recycle: clean refrigerant for reuse by separating oil and passing it through filter-driers; typically done on site or at a shop. Recovered refrigerant may be returned to the same system or another system owned by the same person.
- Reclaim: reprocess refrigerant to a purity standard (AHRI Standard 700) and verify by chemical analysis, done by an EPA-certified reclaimer. Reclaimed refrigerant can be sold to other owners.
Recovered refrigerant cannot be sold to a new owner unless it has been reclaimed.

Equipment certification. Recovery and recycling equipment must be certified by an EPA-approved testing organization to meet EPA requirements.

Leak repair. EPA rules require owners of larger appliances to repair leaks that exceed set annual leak rates (with lower thresholds for comfort cooling than for commercial and industrial refrigeration) within set time frames. Under the AIM Act's Emissions Reduction and Reclamation rule finalized in 2024, these requirements were extended to many appliances with 15 pounds or more of HFC refrigerants above a GWP threshold beginning January 1, 2026, with an exemption for residential and light commercial air conditioning and heat pumps; EPA has proposed further changes. Check EPA's current pages and your study material for the thresholds in force.

Recordkeeping and disposal. Technicians and owners keep records of service, refrigerant added and recovered, as the rules require. For disposal of small appliances and room AC units, the final person in the disposal chain (such as a scrap recycler) must ensure refrigerant was recovered and keep documentation.""",
"example": """Show me: a Core-style situation.

A store manager asks a newly hired technician to "just blow out the old R-22 and fill it with something cheaper" on an old walk-in cooler.

The technician explains:
1. Venting R-22 is illegal under Section 608 and harms the ozone layer.
2. Refrigerant must be recovered into a certified recovery cylinder with certified equipment.
3. If the system is converted, the replacement refrigerant must be one EPA's SNAP program lists as acceptable for that use, with the manufacturer's procedures (oil, labels, components).
4. Recovered R-22 can be reused in the same owner's equipment, or sent to an EPA-certified reclaimer.
The manager agrees, and the technician documents the recovered amount.""",
"terms": [
{"t": "Ozone depletion potential (ODP)", "d": "A measure of how much a substance damages the ozone layer compared with CFC-11."},
{"t": "Global warming potential (GWP)", "d": "A measure of a gas's warming effect compared with carbon dioxide."},
{"t": "Venting prohibition", "d": "The Clean Air Act rule making it illegal to knowingly release refrigerant during service, repair or disposal."},
{"t": "Recycle", "d": "Cleaning recovered refrigerant for reuse by removing oil and passing it through filter-driers."},
{"t": "Reclaim", "d": "Reprocessing refrigerant to AHRI 700 purity, verified by analysis, by an EPA-certified reclaimer."},
],
"apply": "Make a one-page EPA 608 Core summary sheet in your own words: ODP versus GWP, refrigerant families with examples, the key dates (1992 venting rule, 1995 substitutes, 2020 R-22 production end), the four certification types, and recover versus recycle versus reclaim. Then check EPA's Section 608 pages for any rule changes since this course was written. Save it to your portfolio.",
"practice": [
{"task": "Which refrigerant family has zero ODP but often high GWP?", "answer": "HFCs, such as R-410A and R-134a."},
{"task": "Can recovered refrigerant be sold to a different owner?", "answer": "Not unless it has been reclaimed to AHRI 700 purity by an EPA-certified reclaimer."},
{"task": "Which certification type covers a residential split air conditioner?", "answer": "Type II (high-pressure appliances), plus the Core section."},
],
"quiz": [
{"q": "Which element in CFCs and HCFCs destroys ozone?", "choices": ["Chlorine", "Fluorine", "Hydrogen", "Carbon"], "answer": 0, "explanation": "Chlorine released in the stratosphere breaks down ozone."},
{"q": "When did production and import of R-22 end in the U.S.?", "choices": ["January 1, 2020", "July 1, 1992", "January 1, 1996", "January 1, 2036"], "answer": 0, "explanation": "Only recovered, recycled or reclaimed R-22 is available since 2020."},
{"q": "Which certification type covers small appliances of 5 pounds or less?", "choices": ["Type I", "Type II", "Type III", "Section 609"], "answer": 0, "explanation": "Type I covers small appliances."},
],
"sources": [
["U.S. EPA: Section 608 technician certification", "https://www.epa.gov/section608/section-608-technician-certification-0"],
["U.S. EPA: Stationary refrigeration prohibition on venting", "https://www.epa.gov/section608"],
["U.S. EPA: Phasedown of HFCs under the AIM Act", "https://www.epa.gov/climate-hfcs-reduction"],
],
},
{
"title": "Recovery, leak testing and evacuation",
"objective": "Perform the steps of refrigerant recovery, pressure and leak testing, and evacuation in the correct order, using recovery cylinders, nitrogen and a micron gauge safely and as EPA and manufacturers require.",
"content": """Opening a refrigeration system correctly takes three skills: getting the refrigerant out without releasing it, proving the system is tight after repairs, and removing air and moisture before recharging. Doing these right protects the environment, the equipment and your customer's wallet.

Recovery. Before opening a system, recover the refrigerant into a recovery cylinder using certified recovery equipment.
- Self-contained (active) recovery machines have their own compressor and can recover from systems with or without working compressors.
- System-dependent (passive) recovery uses the appliance's own compressor or pressure; it is allowed only for appliances with 15 pounds or less of refrigerant, such as small appliances.
- Recover liquid first when possible (it is faster), then vapor. "Push-pull" methods move large amounts of liquid on bigger systems.
- Speed recovery by removing Schrader cores with a core tool, using short, large-diameter hoses, and keeping the recovery cylinder cool (some technicians set it in a bucket of cool water).
- Recover to the vacuum level EPA requires for that type and size of appliance (the required levels are tested on the 608 exam; know them from your study guide), then wait a few minutes to see if pressure rises; a rise means refrigerant is still boiling out of the oil or a frozen spot.

Recovery cylinders.
- Use only cylinders designed for recovery (commonly gray with a yellow top), never disposable cylinders, which must not be refilled.
- Do not fill above 80 percent of capacity by weight (liquid expands with heat and a full cylinder can rupture). Weigh the cylinder during recovery; its water capacity (WC) and tare weight (TW) are stamped on it.
- Cylinders must be within their hydrostatic test date (commonly every 5 years) and in good condition.
- Never mix different refrigerants in one cylinder; mixed refrigerant is very costly to destroy.
- Label each cylinder with the refrigerant it contains.
- Flammable (A2L) refrigerant cylinders have a red band or marking and left-hand-threaded valves; use recovery machines and cylinders rated for A2L.

Pressure and leak testing.
- Pressurize with dry nitrogen through a regulator, to a test pressure no higher than the lowest rated pressure of any component (check the outdoor and indoor unit nameplates and manufacturer instructions). Never use oxygen or compressed air.
- Watch the pressure for a set time, correcting for temperature changes, and use bubble solution on every joint you made.
- To find unknown leaks, electronic detectors (heated diode or infrared) find refrigerant; ultrasonic detectors hear escaping gas; dye injection is sometimes used where the manufacturer permits.
- A trace of refrigerant with nitrogen for electronic leak detection is permitted under EPA rules in some circumstances; the nitrogen may then be released.

Evacuation (dehydration). Air and moisture in a system cause high head pressure, acids, sludge and failed compressors, especially with POE oils, which absorb moisture. Evacuation removes them.
1. Use a properly sized vacuum pump with fresh oil.
2. Remove Schrader cores and use large-diameter, short vacuum hoses to speed evacuation.
3. Connect a micron gauge at the system, not at the pump, so it reads the system's actual vacuum.
4. Pull the vacuum to the manufacturer's target; many specify 500 microns or lower.
5. Perform a decay test: isolate the pump and watch the micron gauge. If it rises quickly and keeps rising to atmospheric, there is a leak. If it rises and levels off at a higher value, moisture is still boiling off; continue evacuating. A system that holds near the target for the specified time (for example, staying below about 1,000 microns over several minutes, or per the manufacturer) is ready.
6. Break the vacuum with refrigerant (weighing it in) or nitrogen, never with air.
Deep vacuum is measured in microns; a compound gauge on a manifold cannot measure it.

Order of work on a repair. Recover, open, repair (braze with nitrogen flowing), replace the filter-drier, pressure-test with nitrogen, release the nitrogen, evacuate and decay-test, then charge by weight and verify with superheat or subcooling.

Low-pressure systems (Type III preview). Chillers that run in a vacuum are leak-tested differently (by raising their pressure with warm water or heating blankets, not exceeding about 10 psig because of the rupture disc), and recovery must protect against freezing the water in the tubes. That is covered in the next lesson.""",
"example": """Show me: replacing a leaking indoor coil on an R-410A system.

1. Recovery: active recovery machine, liquid first then vapor, into a tared recovery cylinder rated for R-410A. 7 lb 4 oz recovered; the cylinder stays below 80 percent. The system is pulled to the required recovery level.
2. Repair: new coil brazed with nitrogen flowing at a low rate; new liquid line filter-drier.
3. Test: nitrogen to the lower of the two units' test pressures, held for 30 minutes with no drop after temperature correction; bubbles on every joint.
4. Evacuation: cores out, large hoses, micron gauge at the service valve. The vacuum reaches 350 microns; in a 10-minute decay test, it rises to 480 and holds.
5. Charge: weigh in the label charge plus the line set adjustment, then fine-tune to the target subcooling.
6. Paperwork: refrigerant recovered and added, recorded on the work order.""",
"terms": [
{"t": "Self-contained recovery", "d": "Recovery using a machine with its own compressor, usable with or without a working system compressor."},
{"t": "System-dependent recovery", "d": "Recovery using the appliance's own compressor or pressure; allowed only for appliances with 15 pounds or less of refrigerant."},
{"t": "80 percent rule", "d": "Recovery cylinders must not be filled above 80 percent of capacity by weight."},
{"t": "Decay test", "d": "Isolating a system after evacuation and watching the micron gauge to detect leaks or remaining moisture."},
{"t": "Hydrostatic test date", "d": "The date a cylinder was last pressure-tested; refillable cylinders need retesting at set intervals."},
],
"apply": "Write a step-by-step procedure card for opening and closing a high-pressure system for repair: recovery (with cylinder checks), repair (brazing with nitrogen), pressure and leak test, evacuation with a decay test, and charging. Add the safety point for each step. Save it to your portfolio.",
"practice": [
{"task": "A recovery cylinder has a water capacity of 47.6 lb. About how much refrigerant can it safely hold?", "answer": "Fill to no more than 80 percent of capacity by weight per the cylinder's rating; following the common rule, about 0.8 × 47.6 ≈ 38 lb, adjusted by the manufacturer's guidance for the specific refrigerant's density."},
{"task": "During a decay test, the micron reading rises steadily to atmospheric. What does that mean?", "answer": "There is a leak; the system must be leak-tested and repaired before evacuating again."},
{"task": "Why is the micron gauge connected at the system rather than at the pump?", "answer": "Hoses and fittings restrict flow, so the pump end shows a deeper vacuum than the system actually has; reading at the system shows the true level."},
],
"quiz": [
{"q": "How full may a recovery cylinder be filled?", "choices": ["80 percent by weight", "100 percent by weight", "95 percent by volume", "50 percent by weight"], "answer": 0, "explanation": "The 80 percent limit leaves room for liquid expansion."},
{"q": "When is system-dependent recovery allowed?", "choices": ["Appliances with 15 lb or less", "Any size appliance", "Only low-pressure chillers", "Only when venting is allowed"], "answer": 0, "explanation": "Passive recovery is limited to appliances holding 15 pounds or less."},
{"q": "What should you break a vacuum with?", "choices": ["Refrigerant or dry nitrogen", "Outdoor air", "Compressed shop air", "Oxygen"], "answer": 0, "explanation": "Air brings moisture and non-condensables back into the system."},
],
"sources": [
["U.S. EPA: Section 608 refrigerant management requirements", "https://www.epa.gov/section608"],
["U.S. EPA: Section 608 technician certification", "https://www.epa.gov/section608/section-608-technician-certification-0"],
["OSHA: Compressed gas safety", "https://www.osha.gov/compressed-gas-equipment"],
],
},
{
"title": "Types I, II and III and the A2L transition",
"objective": "Describe what the EPA 608 Type I, II and III sections cover, including small appliances, high-pressure leak repair and service practices, and low-pressure chiller procedures, and explain the move to A2L refrigerants and how to work with them safely.",
"content": """After the Core section, each certification type tests knowledge specific to its equipment. This lesson summarizes the major ideas of each, then covers the biggest change in the industry: the transition to lower-GWP A2L refrigerants.

Type I: small appliances. Small appliances are manufactured, charged and hermetically sealed in a factory with 5 pounds or less of refrigerant: refrigerators, freezers, window and packaged terminal air conditioners (PTACs), dehumidifiers, water coolers and vending machines.
- Recovery may be self-contained or system-dependent (passive). Passive recovery may use the system's compressor if it runs, or heat and tapping the compressor to help release refrigerant if it does not.
- Required recovery: technicians must recover a set percentage of the charge (90 percent if the compressor works, 80 percent if it does not) or achieve a set vacuum (4 inches of mercury), using equipment that meets EPA standards.
- Access is often made with piercing access valves, which can leak and should be removed after service.
- Some newer small appliances use hydrocarbon refrigerants such as R-600a (isobutane) and R-290 (propane), which are highly flammable; special procedures, tools and ventilation are required.
- Type I can be certified through a non-proctored open-book exam with some organizations, at a higher passing requirement; Types II and III require proctored exams.

Type II: high-pressure appliances. These include residential and commercial air conditioning, heat pumps and most commercial refrigeration using refrigerants such as R-22, R-410A, R-404A and R-454B.
- Leak detection: signs include oil stains, a hissing sound and pressure loss; use electronic, ultrasonic or bubble methods.
- Leak repair requirements apply to larger appliances above set charge sizes and leak rates (Core lesson), with time limits for repair, verification tests and records.
- Recovery requirements are set levels of vacuum that depend on the appliance's charge size and the date the recovery equipment was manufactured; they are on the exam.
- Recover liquid first to save time; on large systems, push-pull recovery.
- Keep the compressor from being run in a deep vacuum, which can damage motor windings.
- Evacuate after repairs as the manufacturer requires.

Type III: low-pressure appliances. Low-pressure chillers (using refrigerants such as R-123 and R-1233zd(E)) have evaporators that operate below atmospheric pressure, so leaks pull air and moisture in rather than letting refrigerant out.
- Purge units remove air and non-condensables; high-efficiency purges minimize refrigerant loss. Frequent purging is a sign of a leak.
- Leak testing is done by raising the system's pressure with warm water through the tubes or heating blankets, never above about 10 psig, because low-pressure chillers have a rupture disc on the evaporator commonly rated at 15 psig.
- During recovery, recover liquid first, then vapor, and keep water circulating through the tubes (or drain them) to prevent freezing and tube damage as pressure drops.
- Recovery cylinders and equipment must be suited to low-pressure refrigerants, and refrigerant recovered under vacuum requires special equipment.

The A2L transition. Under EPA's Technology Transitions rule issued in 2023 under the AIM Act, new residential and light commercial air conditioning and heat pump systems manufactured or imported from January 1, 2025 must use refrigerants with a GWP below 700. Manufacturers moved mostly to R-454B and R-32, both A2L (lower toxicity, mildly flammable). Equipment with R-410A made or imported before 2025 could be installed for a time; EPA first extended the installation deadline to January 1, 2026 for split systems, and in a final rule published May 26, 2026 removed that installation deadline for split-system components made or imported before January 1, 2025. Rules continue to change, so check EPA's Technology Transitions pages.

Working with A2L refrigerants.
- Codes and standards (such as UL 60335-2-40 for equipment, ASHRAE 15 and ASHRAE 34, and the model mechanical codes) set charge limits for occupied spaces, ventilation and refrigerant detection; many A2L systems include a refrigerant detection sensor that turns on the blower to disperse a leak.
- Use tools rated for A2L: recovery machines, vacuum pumps and leak detectors designed to avoid sparks.
- Remove ignition sources from the work area, ventilate, and check for refrigerant with a detector before brazing; recover and purge with nitrogen before applying heat.
- Do not mix refrigerants or retrofit an R-410A system with an A2L refrigerant unless the manufacturer specifically approves it; A2L equipment is designed differently.
- Label systems and cylinders correctly; A2L cylinders have red markings and left-hand threads.
- Many manufacturers and industry groups offer free or low-cost A2L training; take it before working on these systems.""",
"example": """Show me: choosing procedures for three jobs.

1. A dorm refrigerator with R-600a that no longer runs (Type I): use A3-rated equipment, ventilate, no ignition sources, and recover at least 80 percent of the charge (compressor not running) or the required vacuum, following the manufacturer's procedure.
2. A 4-ton R-454B heat pump with a leaking line set (Type II): A2L-rated recovery machine and cylinder, detector check before brazing, nitrogen purge, repair, pressure test, evacuate and weigh in charge; confirm the refrigerant sensor still works.
3. A 400-ton R-123 chiller that purges often (Type III): suspect a leak; raise pressure with warm water to no more than 10 psig and leak-check; plan recovery with water circulating to prevent tube freezing.""",
"terms": [
{"t": "Small appliance", "d": "A factory-sealed appliance with 5 pounds or less of refrigerant, covered by Type I certification."},
{"t": "Low-pressure appliance", "d": "Equipment such as centrifugal chillers whose evaporator runs below atmospheric pressure; covered by Type III."},
{"t": "Purge unit", "d": "A device on low-pressure chillers that removes air and non-condensables that leak in."},
{"t": "Rupture disc", "d": "A pressure relief device on a low-pressure chiller evaporator, commonly rated at 15 psig."},
{"t": "Technology Transitions rule", "d": "EPA's AIM Act rule limiting the GWP of refrigerants in new equipment by sector."},
],
"apply": "Make a three-column comparison chart for Types I, II and III: equipment covered, typical refrigerants, recovery methods and requirements, leak detection or testing methods, and special hazards. Add a fourth column on A2L procedures. Use your certifying organization's study guide to check your chart. Save it to your portfolio.",
"practice": [
{"task": "Why do low-pressure chillers leak air in rather than refrigerant out?", "answer": "Their evaporators run below atmospheric pressure, so outside air is pulled in through leaks; purge units remove it."},
{"task": "Why must water keep circulating during recovery from a low-pressure chiller?", "answer": "As pressure drops, the refrigerant's boiling temperature falls and could freeze the water in the tubes, rupturing them."},
{"task": "Can you put R-454B into an R-410A system to update it?", "answer": "No, not unless the manufacturer specifically approves it; A2L systems are designed and listed differently, and mixing refrigerants is improper."},
],
"quiz": [
{"q": "What is the maximum charge of a small appliance under Type I?", "choices": ["5 pounds", "15 pounds", "50 pounds", "200 pounds"], "answer": 0, "explanation": "Small appliances hold 5 pounds or less."},
{"q": "How high may a low-pressure chiller be pressurized for leak testing?", "choices": ["About 10 psig", "About 150 psig", "About 300 psig", "About 50 psig"], "answer": 0, "explanation": "Stay at or below about 10 psig to protect the 15 psig rupture disc."},
{"q": "Which refrigerants replaced R-410A in most new residential systems?", "choices": ["R-454B and R-32", "R-12 and R-22", "R-123 and R-11", "R-404A and R-502"], "answer": 0, "explanation": "Most manufacturers moved to the A2L refrigerants R-454B and R-32."},
],
"sources": [
["U.S. EPA: Technology Transitions program", "https://www.epa.gov/climate-hfcs-reduction/technology-transitions"],
["U.S. EPA: Section 608 technician certification", "https://www.epa.gov/section608/section-608-technician-certification-0"],
["U.S. EPA: SNAP program", "https://www.epa.gov/snap"],
],
},
],
}
