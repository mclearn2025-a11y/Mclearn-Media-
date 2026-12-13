UNIT = {
"title": "Heating systems",
"summary": "How gas furnaces work and are serviced, combustion, venting and carbon monoxide safety, heat pumps including cold-climate and dual-fuel systems, electric, hydronic and oil heat, and a systematic approach to no-heat calls.",
"lessons": [
{
"title": "Gas furnaces and the sequence of operation",
"objective": "Describe the parts of a modern gas furnace, trace its sequence of operation from a call for heat to shutdown, and explain AFUE efficiency ratings and the difference between 80 percent and condensing furnaces.",
"content": """Gas furnaces heat a large share of American homes. A furnace burns natural gas or propane, transfers the heat through a heat exchanger to the house air, and sends combustion gases outside. Modern furnaces are controlled by circuit boards that run a precise sequence of safety checks.

Main parts.
- Gas valve: controls gas flow to the burners and regulates manifold pressure (set to the manufacturer's value for natural gas or propane).
- Burners and orifices: sized for the fuel; propane conversions require the manufacturer's kit.
- Igniter: a hot surface igniter (HSI, made of silicon carbide or silicon nitride, fragile) or intermittent spark ignition. Older furnaces used standing pilots.
- Flame sensor (flame rod): proves the flame by flame rectification, a small DC current in microamps through the flame.
- Heat exchanger: separates combustion gases from house air. Condensing furnaces have a secondary heat exchanger.
- Inducer (draft inducer) motor: pulls combustion gases through the heat exchanger and pushes them out the vent.
- Pressure switch: proves the inducer is creating the right draft before ignition.
- Limit switch and rollout switches: safeties for overheating and flame rollout.
- Blower: moves house air across the heat exchanger and through the ducts.
- Control board: runs the sequence, timings and fault codes.
- Filter rack and cabinet.

Sequence of operation (typical induced-draft furnace; check the specific model).
1. Thermostat calls for heat (R to W).
2. Board checks that safeties are closed and the pressure switch is open (proving it is not stuck closed).
3. Inducer starts; the pressure switch closes when draft is proven.
4. Pre-purge: the inducer runs for a few seconds to clear the heat exchanger.
5. Igniter heats (HSI warm-up) or sparks.
6. Gas valve opens; burners light.
7. Flame sensor must prove flame within a few seconds, or the gas valve closes; the board retries a set number of times, then locks out.
8. Blower-on delay: after the heat exchanger warms (often 30 to 60 seconds), the blower starts on heating speed.
9. Thermostat satisfied: gas valve closes; inducer runs a post-purge.
10. Blower-off delay: the blower keeps running to remove remaining heat, then stops.

80 percent versus condensing furnaces.
- Annual fuel utilization efficiency (AFUE) is the percentage of fuel energy delivered as useful heat over a season.
- Non-condensing furnaces (about 80 percent AFUE) send hot flue gases (several hundred degrees) up a metal vent, often a Category I vent shared with a water heater.
- Condensing furnaces (about 90 to 98 percent AFUE) extract so much heat that water vapor in the flue gases condenses, releasing latent heat. Flue gases are cool enough to vent through plastic pipe (as the manufacturer lists), and the acidic condensate must be drained, sometimes through a neutralizer, and protected from freezing.
DOE sets the minimum AFUE for new furnaces; it has long been 80 percent for most gas furnaces in the U.S. DOE adopted a higher (95 percent) standard in 2023 that was scheduled to begin in late 2028; check DOE's current rule before advising customers.

Single-stage, two-stage and modulating. Single-stage furnaces run at full fire. Two-stage furnaces run at a low fire most of the time and high fire on cold days. Modulating furnaces vary the flame in small steps. Lower stages give steadier temperatures and quieter operation.

Gas pressure. Technicians measure inlet (supply) pressure and manifold pressure with a manometer, in inches of water column, and set manifold pressure to the manufacturer's specification. Typical natural gas values are around 3.5 inches w.c. manifold for many furnaces, and propane is higher (often around 10 inches), but always use the rating plate and manual. Wrong pressure causes poor combustion, carbon monoxide, overheating or sooting.

Temperature rise. The nameplate lists an allowed temperature rise range. Measure supply minus return temperature after the furnace has run for several minutes; outside the range means airflow (or firing rate) must be corrected.

Annual maintenance. Inspect burners and flame appearance, clean the flame sensor if dirty (with a light abrasive pad, not sandpaper that leaves residue), check the igniter, inspect the heat exchanger, check vent and condensate drains, measure gas pressures, temperature rise and combustion, replace filters and check safeties.""",
"example": """Show me: a furnace that lights, then shuts off after a few seconds, three times, then stops.

1. Fault code: "flame sense failure" (lockout after three tries).
2. Watching: inducer starts, igniter glows, burners light for about 4 seconds, then the gas valve closes.
3. Measure flame current: 0.3 microamps, below the manufacturer's minimum.
4. Inspect the flame sensor: coated with a white oxide film. Clean it gently with a fine abrasive pad; check its ground path and the burner assembly ground.
5. Retest: 3.1 microamps; burners stay lit; the blower comes on after the delay.
6. Complete a full maintenance check and record readings.""",
"terms": [
{"t": "Hot surface igniter (HSI)", "d": "A fragile ceramic igniter that glows hot enough to light the gas."},
{"t": "Flame rectification", "d": "How a flame sensor proves flame by passing a tiny DC current through it."},
{"t": "Inducer motor", "d": "A fan that draws combustion gases through the heat exchanger and out the vent."},
{"t": "AFUE", "d": "Annual fuel utilization efficiency, the percentage of fuel energy delivered as useful heat over a season."},
{"t": "Condensing furnace", "d": "A high-efficiency furnace that condenses water vapor from flue gases to capture extra heat."},
],
"apply": "Find the installation manual for a common gas furnace model. Write its sequence of operation step by step, list its safety controls, and record its temperature rise range and manifold pressure specification. Then explain what an 80 percent and a 96 percent AFUE furnace would each mean for a customer's gas bill. Save it to your portfolio.",
"practice": [
{"task": "What must happen before the igniter is energized?", "answer": "The inducer must run and the pressure switch must prove draft, followed by a pre-purge."},
{"task": "Why do condensing furnaces need a condensate drain?", "answer": "They cool flue gases enough to condense water vapor, which is acidic and must be drained away, sometimes through a neutralizer."},
{"task": "What does a temperature rise above the nameplate range indicate?", "answer": "Too little airflow (or overfiring), which can overheat the heat exchanger and trip the limit."},
],
"quiz": [
{"q": "What proves that the burner flame is lit?", "choices": ["The flame sensor", "The limit switch", "The blower relay", "The gas meter"], "answer": 0, "explanation": "The flame sensor proves flame or the gas valve shuts."},
{"q": "What does the pressure switch prove?", "choices": ["The inducer is creating draft", "The gas pressure is correct", "The filter is clean", "The thermostat is calling"], "answer": 0, "explanation": "It closes when the inducer establishes proper draft."},
{"q": "What does AFUE measure?", "choices": ["Seasonal fuel-to-heat efficiency", "Cooling efficiency", "Blower airflow", "Gas pressure at the meter"], "answer": 0, "explanation": "AFUE is the seasonal heating efficiency of fuel-burning equipment."},
],
"sources": [
["U.S. Department of Energy: Furnaces and boilers", "https://www.energy.gov/energysaver/furnaces-and-boilers"],
["U.S. Department of Energy: Appliance and equipment standards", "https://www.energy.gov/eere/buildings/appliance-and-equipment-standards-program"],
["CDC: Carbon monoxide poisoning", "https://www.cdc.gov/carbon-monoxide/"],
],
},
{
"title": "Combustion, venting and carbon monoxide safety",
"objective": "Explain complete and incomplete combustion, test combustion and draft, apply venting categories and combustion air requirements, and respond correctly to carbon monoxide hazards.",
"content": """Every fuel-burning appliance can produce carbon monoxide (CO), a colorless, odorless gas that kills hundreds of Americans each year and sends thousands to emergency rooms, according to CDC. HVAC technicians are often the only professionals who check combustion safety in homes. This is one of the most important lessons in the course.

Combustion basics. Natural gas (mostly methane) burns with oxygen to make carbon dioxide, water vapor and heat. Complete combustion needs the right amount of fuel, enough air, and proper mixing and temperature. Incomplete combustion, from too little air, too much fuel, flame impingement on cool surfaces, or poor mixing, produces carbon monoxide and soot.
- A good gas flame is mostly blue with clear inner cones and steady shape.
- Yellow, lazy or floating flames, soot and flames touching the heat exchanger are warning signs.
- Excess air is supplied on purpose to ensure complete combustion, but too much lowers efficiency.

Combustion testing. A combustion analyzer samples flue gas in the vent (at the point the manufacturer specifies, before any draft hood dilution) and reports oxygen, carbon monoxide, flue temperature and calculated efficiency. Technicians compare results to manufacturer specifications. CO in the flue reported "air-free" corrects for dilution so readings can be compared. Ambient CO in the living space should be measured too; any detectable CO indoors from appliances must be investigated.

Venting categories. Fuel gas codes and manufacturers classify appliance venting by pressure and condensation:
- Category I: negative-pressure, non-condensing (most 80 percent furnaces and atmospheric water heaters); vented through Type B metal vent or lined chimneys sized by code tables.
- Category IV: positive-pressure, condensing (most 90 percent plus furnaces); vented through materials the manufacturer lists, commonly plastic pipe, with sealed joints.
- Categories II and III are less common.
Never mix vent types or common-vent appliances in ways the manufacturer and code do not allow. Vent rules include rise, slope, clearances to combustibles, termination distances from windows, doors and air intakes, and protection from snow.

Orphaned water heaters. When an 80 percent furnace is replaced with a condensing furnace vented through plastic, the old chimney may be left serving only a water heater. The chimney or vent is now oversized, which can cause poor draft, condensation and backdrafting. Codes and manufacturers require the vent be checked and resized or relined.

Draft and backdrafting. Category I appliances rely on hot gases rising. Draft can fail because of blocked vents (birds, debris, collapsed liners), downdrafts, or depressurized houses (powerful exhaust fans, clothes dryers and leaky return ducts pulling air out). Test draft with the house in its worst-case condition (exhaust fans on, doors set as the test procedure says) using a manometer or smoke at the draft hood. Spillage longer than a short start-up period is a hazard.

Combustion air. Appliances need air to burn. Fuel gas codes require enough indoor air (based on room volume and the building's tightness) or openings or ducts to outdoor air, sized by formula. Furnaces in small closets or tight houses often need outdoor combustion air. Direct-vent (sealed combustion) appliances bring their own outdoor air through a pipe, avoiding this issue.

Cracked heat exchangers. Heat exchangers crack over years of heating and cooling, or from overheating caused by low airflow. A cracked heat exchanger can let combustion gases into the house air and can disturb the flame. Inspect with cameras and mirrors, watch the flame when the blower starts, and use combustion readings. Follow your company's and the manufacturer's procedures and local rules for red-tagging. Never exaggerate or invent a crack to sell a furnace; it is dishonest and, in many places, illegal.

When you find CO or an unsafe appliance.
- If people have symptoms (headache, dizziness, nausea, confusion) or CO levels are high, get everyone out, call 911, and ventilate.
- Shut off the appliance and the gas to it, and tag it out of service following your company's red-tag procedure and local rules; explain the hazard clearly to the occupant in writing.
- Recommend CO alarms on every level and near sleeping areas, as many state laws and codes require.
- Notify the gas utility where required.""",
"example": """Show me: worst-case draft test after a furnace replacement.

A condensing furnace replaced an old 80 percent furnace, leaving the gas water heater alone on a masonry chimney.
1. Set up worst case: close exterior doors and windows, turn on the kitchen exhaust fan, bath fans and dryer, close the furnace room door (as the test procedure directs).
2. Fire the water heater: smoke at the draft hood spills out for more than a minute; the draft reading is positive (outward).
3. Ambient CO near the water heater rises from 0 to 12 ppm.
4. Action: shut off the water heater, explain the hazard, and quote a properly sized liner (or a power-vent water heater) as the code and manufacturer require.
5. Recommend CO alarms; document everything.""",
"terms": [
{"t": "Carbon monoxide (CO)", "d": "A colorless, odorless, poisonous gas produced by incomplete combustion."},
{"t": "Combustion analyzer", "d": "An instrument that samples flue gas to measure oxygen, CO, temperature and efficiency."},
{"t": "Category I venting", "d": "Negative-pressure, non-condensing appliance venting, such as most 80 percent furnaces."},
{"t": "Orphaned water heater", "d": "A water heater left alone on a chimney sized for more appliances, which may not draft properly."},
{"t": "Direct vent", "d": "Sealed combustion that brings outdoor air in and sends exhaust out through dedicated pipes."},
],
"apply": "Write a combustion safety checklist for every fuel-burning appliance visit: flame appearance, vent inspection, draft test (worst case), combustion analysis, ambient CO, combustion air, CO alarms and what to do if any check fails. Then write a short, clear script for explaining a CO hazard to a frightened customer. Save both to your portfolio.",
"practice": [
{"task": "Name three causes of incomplete combustion.", "answer": "Not enough combustion air, too much gas (overfiring or wrong orifice or pressure), flame impingement on cool surfaces, poor fuel-air mixing, or a blocked vent."},
{"task": "Why can replacing a furnace with a condensing model create a water heater hazard?", "answer": "The chimney may become oversized for the water heater alone, causing poor draft, condensation and backdrafting of CO unless it is resized or relined."},
{"task": "A family has headaches and the CO detector is sounding. What do you do?", "answer": "Get everyone outside, call 911, ventilate, shut off the appliance and gas if safe, and tag it out until repaired."},
],
"quiz": [
{"q": "What does a good natural gas flame look like?", "choices": ["Mostly blue and steady", "Tall and bright yellow", "Orange and smoky", "Floating and lazy"], "answer": 0, "explanation": "Blue, steady flames indicate good combustion."},
{"q": "What can depressurize a house and cause backdrafting?", "choices": ["Exhaust fans and dryers running", "A new air filter", "A thermostat schedule", "Insulated ducts"], "answer": 0, "explanation": "Exhaust equipment pulls air out and can reverse chimney draft."},
{"q": "What should you never do about a heat exchanger?", "choices": ["Invent a crack to sell a furnace", "Inspect it with a camera", "Check combustion readings", "Explain findings in writing"], "answer": 0, "explanation": "Fabricating a hazard is dishonest and can be illegal."},
],
"sources": [
["CDC: Carbon monoxide poisoning", "https://www.cdc.gov/carbon-monoxide/"],
["U.S. CPSC: Carbon monoxide information center", "https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center"],
["NFPA 54: National Fuel Gas Code", "https://www.nfpa.org/"],
],
},
{
"title": "Heat pumps, cold-climate and dual-fuel systems",
"objective": "Explain how heat pumps heat and cool, describe defrost, auxiliary heat and balance points, and compare ducted, ductless, cold-climate, geothermal and dual-fuel heat pump systems.",
"content": """Heat pumps are the fastest-growing heating technology in the United States. They move heat instead of making it, which lets them deliver more heat energy than the electricity they use. Technicians who understand heat pumps will have steady work for decades.

How a heat pump heats. A heat pump is an air conditioner that can run in reverse. In heating mode, the reversing valve swaps the coils' roles: the outdoor coil becomes the evaporator, absorbing heat from outdoor air (even cold air contains heat), and the indoor coil becomes the condenser, releasing heat into the house. Because it moves heat, a heat pump can deliver two to four units of heat for each unit of electricity under many conditions.

Efficiency terms.
- Coefficient of performance (COP): heat delivered divided by energy used at a given condition. A COP of 3 means three units of heat per unit of electricity.
- HSPF2: heating seasonal performance factor (the 2023 testing method), a seasonal heating efficiency rating.
- SEER2: seasonal cooling efficiency.
Since January 1, 2023, DOE's minimum efficiency standards for new residential central air conditioners and heat pumps use the SEER2 and HSPF2 metrics, with regional differences for air conditioners.
COP falls as the outdoor temperature drops, because the heat pump has to lift heat across a bigger temperature difference.

Defrost. In heating mode, the outdoor coil runs below freezing in cool, damp weather, so frost forms. The heat pump periodically defrosts by switching briefly to cooling mode (heating the outdoor coil with hot gas), turning off the outdoor fan, and often turning on auxiliary heat so cold air is not blown indoors. Defrost controls use timers, temperature sensors or demand logic. Steam from the outdoor unit during defrost is normal; a solid block of ice is not.

Balance point and auxiliary heat. As outdoor temperature falls, the house needs more heat while the heat pump produces less. The balance point is the outdoor temperature where heat pump output equals the house's heat loss; below it, auxiliary heat (electric strips or a furnace) makes up the difference. A well-designed system and properly set thermostat lockouts keep expensive auxiliary heat from running when it isn't needed.

Cold-climate heat pumps. Modern variable-speed (inverter) heat pumps designed for cold climates maintain much of their capacity at low outdoor temperatures. ENERGY STAR has a cold-climate designation with performance requirements at 5°F. In many cold regions, they can heat homes most or all of the winter, with backup for the coldest days.

Types of heat pumps.
- Ducted split systems: outdoor unit and indoor air handler with ducts.
- Ductless mini-splits: an outdoor unit serving one or more wall, ceiling or floor heads; good for additions, homes without ducts and zoning. Line sets, condensate and communication wiring connect them.
- Packaged heat pumps: everything in one outdoor cabinet.
- Geothermal (ground-source) heat pumps: exchange heat with the ground or a water source through buried loops; very efficient because ground temperature is steady; installation requires drilling or trenching and specialized design.
- Dual-fuel systems: a heat pump paired with a gas furnace; the system switches to the furnace below a set outdoor temperature (an economic or comfort balance point).
- Heat pump water heaters (covered in plumbing) use the same principle.

Installation points that matter.
- Size by load calculation (Unit 5), not by the old system's size.
- Mount outdoor units above expected snow levels with clearance for airflow and defrost drainage; ice from defrost must not freeze on walkways.
- Ductless line sets and condensate lines must be properly sloped, insulated and protected.
- Set thermostats or controls for the correct O/B, auxiliary heat lockouts and defrost settings.

Customer expectations. Heat pump supply air feels cooler than furnace air (often 90 to 100°F instead of 120 to 140°F) while still heating the house, and heat pumps run longer cycles. Explaining this prevents "it's blowing cold air" calls. Incentives change: the federal 25C tax credit for heat pumps ended for equipment placed in service after December 31, 2025, but some states and utilities still offer rebates; check current programs before quoting them.""",
"example": """Show me: setting up a dual-fuel system.

A home in a cold region has a 3-ton variable-speed heat pump and a 60,000 BTU/h 96 percent AFUE gas furnace.
1. The technician uses the heat load calculation and the heat pump's capacity data to find the thermal balance point: about 20°F.
2. Using local electric and gas prices, the economic balance point is about 30°F: below that, gas heat costs less per unit of heat delivered.
3. The thermostat is set to lock out the heat pump below 25°F (a compromise the customer chose for comfort and cost) and to run the furnace instead.
4. Defrost settings are left at the manufacturer's defaults. The customer gets a one-page explanation of how the system decides which heat to use.""",
"terms": [
{"t": "Coefficient of performance (COP)", "d": "Heat delivered divided by energy used at a given condition."},
{"t": "HSPF2", "d": "Heating seasonal performance factor under DOE's 2023 test method, a seasonal heat pump efficiency rating."},
{"t": "Defrost cycle", "d": "A period when a heat pump melts frost from its outdoor coil, often by briefly switching to cooling."},
{"t": "Balance point", "d": "The outdoor temperature at which a heat pump's output equals the building's heat loss."},
{"t": "Dual-fuel system", "d": "A heat pump paired with a fossil-fuel furnace that takes over below a set outdoor temperature."},
],
"apply": "For a home in your area, research the coldest typical winter temperature (your area's design temperature) and two heat pumps' capacity at 47°F, 17°F and 5°F from manufacturer data. Explain which would work better and whether auxiliary or dual-fuel backup is needed. Check one current state or utility rebate. Save it to your portfolio.",
"practice": [
{"task": "Why can a heat pump deliver more heat than the electricity it uses?", "answer": "It moves existing heat from outdoors to indoors rather than creating heat from electricity, so it can deliver several units of heat per unit of electricity."},
{"task": "Why does a heat pump turn on auxiliary heat during defrost?", "answer": "During defrost it runs in cooling mode, so auxiliary heat warms the air so the house is not blown with cold air."},
{"task": "A customer says their new heat pump 'blows cool air.' What do you check and explain?", "answer": "Verify it is heating properly (supply temperature, operation, O/B setting), then explain heat pump air is warm but cooler than furnace air and runs longer cycles."},
],
"quiz": [
{"q": "In heating mode, what does the outdoor coil act as?", "choices": ["The evaporator", "The condenser", "The compressor", "The metering device"], "answer": 0, "explanation": "It absorbs heat from outdoor air as the evaporator."},
{"q": "What is the balance point?", "choices": ["Where heat pump output equals heat loss", "Where the defrost cycle ends", "The thermostat's setpoint", "The gas price break-even"], "answer": 0, "explanation": "Below the balance point, backup heat is needed."},
{"q": "Which heat pump exchanges heat with the ground?", "choices": ["Geothermal", "Ductless mini-split", "Packaged unit", "Dual-fuel"], "answer": 0, "explanation": "Geothermal heat pumps use buried or water loops."},
],
"sources": [
["U.S. Department of Energy: Heat pump systems", "https://www.energy.gov/energysaver/heat-pump-systems"],
["ENERGY STAR: Air-source heat pumps (cold climate)", "https://www.energystar.gov/products/air_source_heat_pumps"],
["U.S. Department of Energy: Geothermal heat pumps", "https://www.energy.gov/energysaver/geothermal-heat-pumps"],
],
},
{
"title": "Electric, hydronic and oil heat",
"objective": "Describe how electric furnaces and baseboards, hot water and steam boilers, and oil burners work, and identify their key safety controls and maintenance tasks.",
"content": """Not every building uses a gas furnace or heat pump. Technicians meet electric heat, boilers and oil systems regularly, especially in older homes, the Northeast, rural areas and commercial buildings.

Electric resistance heat. Electric furnaces and air handler heat strips pass current through resistance elements, turning electricity directly into heat (a COP of 1: one unit of heat for each unit of electricity). Simple and reliable, but expensive to run where electricity is costly.
- Controls: sequencers or relays bring elements on in stages; each element has a limit switch and often a fusible link.
- Airflow is essential: elements overheat without it, so electric heat is interlocked with the blower.
- Baseboard heaters and wall heaters often use line-voltage thermostats (120 or 240 volts) that can shock someone who mistakes them for low-voltage thermostats.
- Check amperage of each element, element continuity (power off), limits and airflow.

Hydronic (hot water) heating. A boiler heats water, and pumps (circulators) move it through pipes to baseboard convectors, radiators, fan coils or radiant floor tubing.
- Expansion tank: absorbs the water's expansion when heated.
- Pressure relief valve: required on every boiler, commonly set at 30 psi on residential hot water boilers, piped to a safe drain location.
- Fill valve (pressure-reducing) with backflow prevention keeps the system at its fill pressure (often around 12 to 15 psi in a two-story home, by design).
- Air separators and vents remove air, which causes noise and blocks circulation.
- Aquastat or control: sets water temperature limits; outdoor reset controls lower water temperature in mild weather to save energy, especially with condensing boilers.
- Low-water cutoff: shuts off the burner if water level is low (required on steam boilers and many hot water boilers).
- Zones are controlled with zone valves or separate circulators.
Condensing boilers, like condensing furnaces, need low return water temperatures to condense and an acid-resistant venting and condensate system.

Steam heating. Older buildings may have steam boilers that boil water and send steam through pipes to radiators, where it condenses and returns as water.
- Operating pressure in residential steam systems is very low, often under 2 psi.
- Safety controls include a pressuretrol, a low-water cutoff that must be tested (and in some cases flushed) as the manufacturer specifies, a sight glass and a safety valve.
- Problems include water hammer from trapped condensate, uneven heating from failed air vents, and high water use from leaks.
Steam work is a specialty; many states require boiler licenses or inspections for larger systems.

Oil heat. Oil furnaces and boilers burn heating oil (No. 2 fuel oil) with a pressure gun burner:
- Fuel pump raises oil pressure; a nozzle atomizes the oil into a fine spray.
- Ignition transformer or igniter creates a spark to light the spray.
- Primary control with a cad cell (a light-sensitive resistor) proves flame; if no flame is seen, it shuts down.
- Annual service: replace the nozzle and oil filter, clean the combustion chamber and heat exchanger, check electrodes, adjust the air band and test combustion with a smoke test and analyzer.
Soot buildup from poor combustion lowers efficiency and can block flues. Some states license oil heat technicians, and the National Oilheat Research Alliance offers training.

Boiler and hydronic safety. Never close a valve between a boiler and its relief valve. Never add water to a hot, dry boiler (it can crack violently); let it cool. Check that relief valve discharge piping is safe. Watch for carbon monoxide on any fuel-burning boiler.

Matching technology to the customer. In each case, consider the fuel prices, the building, comfort and the efficiency of new options such as condensing boilers, air-to-water heat pumps and ductless heat pumps. Give honest comparisons.""",
"example": """Show me: a hot water boiler whose relief valve keeps dripping.

1. Pressure gauge: 29 psi with the boiler hot, near the 30 psi relief valve setting.
2. Cold pressure: 22 psi, higher than the design 12 psi.
3. Causes checked: the expansion tank's air charge is zero (waterlogged), and the fill valve is passing water continuously.
4. Repair: isolate and drain the expansion tank, replace it (precharged to the system fill pressure), repair the fill valve, set the system to 12 psi cold.
5. Retest: hot pressure 20 psi; the relief valve stays closed. The technician explains that the relief valve was protecting the boiler and was not the problem.""",
"terms": [
{"t": "Sequencer", "d": "A control that brings electric heat elements on in stages."},
{"t": "Circulator", "d": "A pump that moves hot water through a hydronic heating system."},
{"t": "Low-water cutoff", "d": "A safety that shuts off a boiler's burner when the water level is too low."},
{"t": "Outdoor reset", "d": "A control that lowers boiler water temperature as outdoor temperature rises."},
{"t": "Cad cell", "d": "A light-sensitive device in an oil burner control that proves the flame."},
],
"apply": "Pick one heating type from this lesson that exists in a building you can see (electric baseboard, a boiler or an oil furnace), or research a model online. List its main parts, its safety controls, the annual maintenance tasks, and two common problems with their likely causes. Save it to your portfolio.",
"practice": [
{"task": "Why is electric resistance heat expensive to operate compared with a heat pump?", "answer": "It turns electricity into heat one-for-one (COP 1), while a heat pump moves heat and can deliver two to four times as much heat per unit of electricity."},
{"task": "What should you never do to a hot boiler that is low on water?", "answer": "Never add cold water to a hot, dry boiler; let it cool first, because sudden cooling can crack it violently."},
{"task": "What does an oil burner's cad cell do?", "answer": "It senses light from the flame and tells the primary control the burner is lit; if no flame is seen, the control shuts the burner down."},
],
"quiz": [
{"q": "What is a common relief valve setting on residential hot water boilers?", "choices": ["30 psi", "150 psi", "5 psi", "300 psi"], "answer": 0, "explanation": "Residential hot water boilers commonly use 30 psi relief valves."},
{"q": "What does a hydronic expansion tank do?", "choices": ["Absorbs water expansion when heated", "Stores fuel oil for the burner", "Adds air to the radiators", "Raises water temperature"], "answer": 0, "explanation": "It absorbs the expansion of heated water."},
{"q": "What should you suspect when a line-voltage thermostat is on a baseboard heater?", "choices": ["It carries 120 or 240 volts", "It runs on 24 volts only", "It needs no power at all", "It controls a gas valve"], "answer": 0, "explanation": "Line-voltage thermostats carry full voltage and can shock."},
],
"sources": [
["U.S. Department of Energy: Furnaces and boilers", "https://www.energy.gov/energysaver/furnaces-and-boilers"],
["U.S. Department of Energy: Electric resistance heating", "https://www.energy.gov/energysaver/electric-resistance-heating"],
["National Oilheat Research Alliance", "https://noraweb.org/"],
],
},
{
"title": "Troubleshooting no-heat calls",
"objective": "Diagnose common no-heat and poor-heat problems on gas furnaces, heat pumps and electric heat using the sequence of operation, fault codes and measurements, and make safe, honest repairs.",
"content": """On the first cold night of the year, phones ring with no-heat calls. Families with babies, older adults and people with medical needs may be at real risk. A calm, systematic approach gets heat back fast and safely.

Start with the basics (and the customer).
- Ask: what is happening, when did it start, any noises, smells or recent work? Has anyone reset or changed anything?
- Check the thermostat: mode, setpoint, batteries, display, and whether it is calling (24 volts R to W, or Y and O/B and AUX on heat pumps).
- Check power: switch at the furnace (often looks like a light switch), breaker, disconnect, door switch (blower door safety switch must be closed).
- Check fuel: gas valve on, other gas appliances working; for propane, is the tank empty? For oil, is there oil in the tank?
- Check the filter: severely clogged filters cause limit trips.
- Read the control board's fault codes before cycling power (resetting power can clear the code history).

Gas furnace: follow the sequence. Watch each step on a call for heat and find where it stops.
1. Inducer does not start: no call reaching the board, a failed board relay, a failed inducer motor (or capacitor on some models).
2. Inducer runs but pressure switch does not close: blocked vent or intake (snow, nests), blocked condensate trap or drain on a condensing furnace (water backs up into the inducer housing), cracked or disconnected pressure switch hose, failed switch or weak inducer. Measure the pressure with a manometer and compare to the switch rating.
3. Pressure switch closes but no ignition: failed hot surface igniter (check resistance and voltage), no voltage to igniter from the board, or spark problems.
4. Igniter glows but no gas: no voltage to the gas valve (safety open, board), gas supply off or low pressure, or a failed gas valve (24 volts present at the valve but no gas).
5. Burners light then go out: flame sense problem (dirty sensor, poor ground, wrong polarity on some boards), or low gas pressure.
6. Burners light and stay lit but shut off later: limit trips (airflow), rollout trips (dangerous: blocked heat exchanger or vent), or pressure switch dropping out.
7. Heat runs but the blower does not: failed blower motor or capacitor, failed board relay, or a door switch.

Heat pump no-heat or poor heat.
- Outdoor unit not running: power, contactor, capacitor, compressor, thermostat call, or a lockout from a pressure switch.
- Running but blowing cool: reversing valve stuck or wrong O/B configuration, low refrigerant charge, outdoor coil iced up (defrost failure), or very cold weather beyond capacity with auxiliary heat not working.
- Iced outdoor coil: defrost sensor or board failure, low charge, poor outdoor airflow, or water dripping on the unit from gutters.
- Auxiliary heat not working: tripped heat strip breakers, failed sequencers, relays or limits, or thermostat settings.

Electric furnace.
- Measure amps on each element to see which are working. Check sequencers, limits, fusible links, breakers and blower operation.

Safety first, always.
- If you smell gas: stop, ventilate, find and fix the leak or shut the gas off and tag the appliance.
- If a rollout switch tripped or the heat exchanger looks compromised: do not just reset and leave. Investigate and follow red-tag procedures.
- Check CO in the living space when you arrive and before you leave.
- Never jumper a safety to restore heat and walk away.

Communicating with the customer. Explain what failed, why, the repair options and costs before work, and whether the furnace or heat pump is safe to run. If a part must be ordered and the house is cold, help with safe temporary options (never suggest using an oven or unvented heater; portable electric heaters must be used per their instructions, away from anything that can burn, plugged directly into the wall). Know your company's policy for vulnerable customers.

Common failures by season. First cold days: dirty flame sensors, failed igniters, clogged condensate traps, stuck relays on boards that sat idle, dead thermostat batteries, and pilot problems on older equipment. Deep cold: heat pumps at their limits, frozen condensate lines, vents blocked by snow and ice.""",
"example": """Show me: a condensing furnace with no heat on a snowy morning.

1. Fault code: "pressure switch failed to close."
2. Observation: inducer runs, igniter never energizes.
3. Manometer on the pressure switch hose: well below the switch's rated setting.
4. Outside: the plastic intake and exhaust terminations are buried in a snowdrift.
5. Clear the terminations; the pressure switch closes, the furnace lights and runs normally.
6. Advice: keep terminations clear after snowstorms; the technician quotes raising the terminations above the expected snow line as the manufacturer allows, and checks CO before leaving.""",
"terms": [
{"t": "Door switch", "d": "A safety switch that cuts power when the furnace blower door is removed."},
{"t": "Condensate trap", "d": "A trap on a condensing furnace that drains condensate while keeping flue gases in; a clog can stop the furnace."},
{"t": "Red tag", "d": "A procedure for tagging an unsafe appliance out of service and notifying the occupant."},
{"t": "Lockout (control)", "d": "A control board state that stops retries after repeated failures until it resets."},
{"t": "Auxiliary heat strips", "d": "Electric heating elements in a heat pump air handler that add heat when needed."},
],
"apply": "Make a no-heat troubleshooting flowchart for a gas furnace: start at the thermostat call and follow each step of the sequence of operation, with the measurement to make and the likely causes when the sequence stops. Add a short box for heat pumps. Save it to your portfolio.",
"practice": [
{"task": "The igniter glows but the burners never light, and 24 volts is present at the gas valve. What is likely?", "answer": "A failed gas valve or no gas supply; check inlet gas pressure, and if gas supply is good with 24 volts at the valve, the valve has likely failed."},
{"task": "Why should you read the fault code before cycling power?", "answer": "Cycling power may clear the stored code history that points to the cause."},
{"task": "A customer wants to heat the house with the gas oven overnight. What do you say?", "answer": "Never use an oven or unvented device for heat; it can cause carbon monoxide poisoning and fires. Suggest safe options such as properly used electric space heaters and getting the repair done quickly."},
],
"quiz": [
{"q": "The inducer runs but the pressure switch will not close. What is a likely cause?", "choices": ["A blocked vent or condensate drain", "A dirty flame sensor", "A failed blower capacitor", "A low thermostat setpoint"], "answer": 0, "explanation": "Blocked venting or drains keep the switch from proving draft."},
{"q": "Burners light and then go out in a few seconds. What is a common cause?", "choices": ["A dirty flame sensor", "A clogged air filter", "A stuck zone damper", "A bad outdoor fan"], "answer": 0, "explanation": "If flame is not proven, the board closes the gas valve."},
{"q": "What should you never do on a no-heat call?", "choices": ["Jumper a safety and leave it", "Check for carbon monoxide", "Read the fault code first", "Explain the repair options"], "answer": 0, "explanation": "Bypassing safeties can kill."},
],
"sources": [
["U.S. Department of Energy: Furnaces and boilers", "https://www.energy.gov/energysaver/furnaces-and-boilers"],
["CDC: Carbon monoxide poisoning", "https://www.cdc.gov/carbon-monoxide/"],
["U.S. CPSC: Portable heater safety", "https://www.cpsc.gov/"],
],
},
],
}
