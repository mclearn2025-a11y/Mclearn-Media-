UNIT = {
"title": "Airflow, indoor air quality and installation",
"summary": "Sizing systems with load calculations, designing and testing duct systems and airflow, indoor air quality and ventilation, efficiency ratings and energy codes, and installing and commissioning a split system from permit to startup.",
"lessons": [
{
"title": "Load calculations and equipment sizing",
"objective": "Explain how a room-by-room heat loss and heat gain calculation (ACCA Manual J) is done, why equipment is selected from manufacturer data (Manual S), and the problems caused by oversizing and undersizing.",
"content": """The most common mistake in residential HVAC is choosing equipment by rule of thumb ("one ton per 500 square feet") or by replacing the old unit with the same size. Proper sizing begins with a load calculation. Many codes, including the International Residential Code and the International Energy Conservation Code, require heating and cooling equipment to be sized using ACCA Manual J (loads) and Manual S (equipment selection), or an equivalent method.

What a load calculation does. Manual J estimates how much heat the house loses on a design winter day and gains on a design summer day, room by room, based on:
- Local design temperatures (not the coldest or hottest temperature ever recorded, but standard design conditions for the location).
- Building envelope: wall, ceiling and floor areas and insulation levels; window sizes, types and orientation (sun on west windows is a big cooling load); doors.
- Air infiltration (leakage) and mechanical ventilation.
- Duct location and leakage (ducts in a hot attic add a lot of load).
- Internal gains: people and appliances.
- Latent load: moisture from people, cooking, infiltration and ventilation.
The result is a heating load and sensible and latent cooling loads in BTU/h, for each room and the whole house.

Gathering data. Measure rooms and windows, note insulation (look in the attic), window types, orientation, and the house's tightness (a blower door test gives the best data). ACCA-approved software makes the calculations; garbage in gives garbage out, so careful field data matters.

Manual S: selecting equipment. Rated tonnage is measured at standard test conditions, not your local design conditions. Manual S uses manufacturer expanded performance data to choose equipment whose actual sensible and latent capacity, at the design conditions and airflow, matches the loads within set limits. For heat pumps, heating capacity at the local design temperature and the need for backup heat are considered.

Problems with oversizing.
- Short cycling: the system satisfies the thermostat quickly and shuts off, so it never runs long enough to remove moisture; homes feel clammy.
- More wear from frequent starts, lower efficiency and larger temperature swings.
- Higher installation cost and often noisier ducts if they are undersized for the big blower.
- Bigger furnaces can overheat if ducts cannot carry their airflow.

Problems with undersizing.
- The system cannot hold setpoint on design days.
- Heat pumps rely heavily on auxiliary heat in winter.
Proper sizing gives long, steady cycles, better humidity control and lower bills. Variable-capacity equipment is more forgiving because it can run at low capacity most of the time.

Why old systems are often oversized. Many older systems were oversized when installed, and houses have since received better windows, insulation and air sealing. A load calculation often shows the replacement can be smaller.

Room loads and airflow. Room-by-room loads tell you how much airflow each room needs (CFM per room), which drives duct design (Manual D) and register selection (Manual T). A bedroom over a garage or a sunny west room may need more airflow than its size suggests.

When the customer says, "the old one was 4 tons." Explain the load calculation result in plain terms, show the comfort problems of oversizing, and document the calculation. Many utilities and rebate programs require a load calculation. Do not oversize "to be safe"; that is the least safe choice for comfort.

Commercial loads. Commercial buildings use more detailed load methods (ACCA Manual N or ASHRAE methods) because of people, lighting, equipment and ventilation loads that change through the day. Designers and engineers usually handle these, but technicians who understand them can spot problems such as a conference room that overheats only when it is full.""",
"example": """Show me: right-sizing a replacement.

A 2,100-square-foot, two-story house has a 4-ton air conditioner and a 100,000 BTU/h furnace, installed in 1998. Since then, the owners added attic insulation and replaced windows.

Manual J (local design: 94°F summer, 18°F winter): cooling load 29,400 BTU/h sensible plus 4,100 latent (about 2.8 tons total), heating load 48,000 BTU/h.

Manual S: a 3-ton two-stage air conditioner whose expanded data shows 29,800 sensible and 6,200 latent BTU/h at the design conditions and 1,050 CFM. A 60,000 BTU/h input, 96 percent AFUE furnace with a variable-speed blower (output about 57,600 BTU/h) covers the heating load.
The homeowners are told the smaller system will run longer, quieter cycles and remove more humidity.""",
"terms": [
{"t": "ACCA Manual J", "d": "The industry standard method for calculating residential heating and cooling loads."},
{"t": "ACCA Manual S", "d": "The standard for selecting equipment that matches calculated loads using manufacturer data."},
{"t": "Design temperature", "d": "A standard outdoor temperature for a location used in load calculations."},
{"t": "Short cycling", "d": "Equipment turning on and off frequently, often from oversizing, reducing comfort and efficiency."},
{"t": "Latent load", "d": "The moisture-removal part of the cooling load."},
],
"apply": "Use a free load calculation tool or ACCA's method on one room or a small home you can measure: record dimensions, windows with orientation, insulation and design temperatures for your area. Report the heating and cooling loads, compare them with a 'square feet per ton' rule of thumb and explain the difference. Save it to your portfolio.",
"practice": [
{"task": "Why does an oversized air conditioner leave a house clammy?", "answer": "It cools the air quickly and shuts off before running long enough to remove moisture from the coil, so humidity stays high."},
{"task": "Why use manufacturer expanded data instead of the rated tonnage?", "answer": "Rated capacity is at standard test conditions; actual sensible and latent capacity differ at local design conditions and airflow."},
{"task": "A house has new windows and insulation since the old system was installed. What does that usually mean for sizing?", "answer": "The loads have likely dropped, so the correctly sized replacement may be smaller than the old system."},
],
"quiz": [
{"q": "Which ACCA manual calculates residential loads?", "choices": ["Manual J", "Manual D", "Manual T", "Manual N"], "answer": 0, "explanation": "Manual J is the residential load calculation."},
{"q": "What is a main problem of an oversized air conditioner?", "choices": ["Poor humidity removal", "Too much moisture removal", "Longer cycles", "Lower purchase price"], "answer": 0, "explanation": "Short cycles leave moisture in the air."},
{"q": "What does Manual S help you do?", "choices": ["Select equipment to match loads", "Design duct sizes", "Choose registers", "Calculate gas pipe sizes"], "answer": 0, "explanation": "Manual S matches equipment capacity to Manual J loads."},
],
"sources": [
["ACCA: Manual J residential load calculation", "https://www.acca.org/standards/technical-manuals/manual-j"],
["U.S. Department of Energy: Sizing heating and cooling systems", "https://www.energy.gov/energysaver/heating-and-cooling"],
["ENERGY STAR: Heating and cooling guide", "https://www.energystar.gov/saveathome/heating-cooling"],
],
},
{
"title": "Ducts, airflow and static pressure",
"objective": "Measure total external static pressure and airflow, explain how duct design, leakage and filters affect performance, and correct common airflow problems.",
"content": """A perfect furnace or heat pump performs poorly if the ducts cannot deliver its air. Airflow problems cause frozen coils, high-limit trips, noisy registers, hot and cold rooms and wasted energy. Studies by DOE and utilities have long found that many homes have duct systems that leak or restrict airflow.

How air moves. The blower creates pressure that pushes air through the supply ducts and pulls it back through return ducts. Everything in the air path (filter, coil, ducts, fittings, registers and grilles) resists flow. The sum of resistances outside the equipment cabinet is the total external static pressure (TESP), measured in inches of water column (in. w.c.).

Measuring static pressure.
1. Drill or use test ports in the return just before the equipment (after the filter if the filter is external) and the supply just after the equipment (before the coil if the coil is separate, as the manufacturer directs).
2. Use a manometer with static pressure tips.
3. Add the return reading (negative) and supply reading (positive) as absolute values: for example, −0.30 and +0.40 give 0.70 in. w.c. TESP.
4. Compare to the equipment's rating: many residential air handlers and furnaces are rated for about 0.5 in. w.c. Higher readings mean restricted ducts or components and reduced airflow.
5. Use the manufacturer's blower table to estimate airflow at the measured static and blower speed; also measure pressure drops across the filter and coil.

Common causes of high static pressure.
- Undersized ducts, especially returns. Many homes have one small central return.
- Restrictive filters (thick high-MERV filters in undersized filter slots), or dirty filters.
- Dirty evaporator coils.
- Crushed, kinked or long flex duct runs, with tight bends and sagging.
- Closed or blocked registers.
Fixes may include adding returns, larger filter grilles or media cabinets, cleaning coils, replacing kinked flex duct properly supported and pulled tight, and correcting blower settings.

Duct design. ACCA Manual D sizes duct systems using room airflow needs, the blower's available static pressure and the equivalent lengths of fittings. Good designs keep supply and return balanced, use smooth fittings, place ducts in conditioned space when possible, and choose registers (Manual T) that throw air well without noise.

Duct leakage. Leaky supply ducts in attics and crawl spaces blow conditioned air outside the living space; leaky returns pull in hot, dusty or humid air and can depressurize combustion appliance zones. Energy codes require many new duct systems to be tested for leakage and sealed with mastic or listed tapes (not ordinary cloth duct tape). Duct leakage testers (a fan with a manometer) measure leakage at a test pressure. Sealing and insulating ducts outside the conditioned space is one of the most cost-effective improvements in many homes.

Measuring airflow. Methods include: the blower table and static pressure; temperature rise with electric heat (Unit 1); flow hoods at registers; anemometers in ducts; and some equipment that reports airflow on its display (variable-speed ECMs). Target airflow comes from the design (often roughly 350 to 450 CFM per ton for cooling, per the manufacturer and climate).

Balancing. Once airflow is right at the equipment, adjust balancing dampers so each room gets its designed CFM. Measure with a flow hood, adjust and record. Teach customers not to close many registers to "save energy"; it raises static pressure and can harm equipment.

Filters. MERV (minimum efficiency reporting value) ratings from ASHRAE Standard 52.2 describe how well filters capture particles. MERV 8 to 13 filters are common in homes; higher MERV catches finer particles but can restrict airflow if the filter area is too small. Deep media filters (4 to 5 inches) give high efficiency with low resistance. The right filter balances air cleaning with airflow, and must be changed on schedule.""",
"example": """Show me: fixing an icing coil.

A 3-ton system's indoor coil keeps freezing.
1. Static: return −0.48, supply +0.42, TESP 0.90 in. w.c. (rated 0.5).
2. Filter drop: 0.30 in. w.c. across a 1-inch MERV 13 filter in a 16 by 25 slot, too small for 1,200 CFM.
3. Return duct: a single 14-inch flex return feeding the whole house.
4. Repairs: add a second return with a 20 by 25 filter grille, install a 4-inch media filter cabinet at the equipment, clean the coil.
5. Retest: TESP 0.52 in. w.c.; blower table airflow about 1,150 CFM; coil no longer ices; supply temperature and superheat normal.""",
"terms": [
{"t": "Total external static pressure (TESP)", "d": "The total resistance to airflow outside the equipment, measured in inches of water column."},
{"t": "Flex duct", "d": "Flexible round duct that must be pulled tight and supported to avoid restrictions."},
{"t": "Duct leakage test", "d": "A test that measures how much air ducts leak at a set pressure."},
{"t": "MERV", "d": "Minimum efficiency reporting value, a filter rating for capturing particles."},
{"t": "Balancing", "d": "Adjusting dampers so each room receives its designed airflow."},
],
"apply": "On a system you can access with permission, look at (or ask a technician to show you) the filter size and MERV rating, the return and supply duct sizes at the unit, and any test ports. Calculate the filter face velocity for the system's design CFM (CFM ÷ filter area in square feet) and explain whether the filter is likely restrictive. Save it to your portfolio.",
"practice": [
{"task": "Return reads −0.35 and supply +0.45 in. w.c. What is the TESP?", "answer": "0.35 + 0.45 = 0.80 inches of water column."},
{"task": "Why is closing many registers a bad way to save energy?", "answer": "It raises static pressure and reduces airflow across the coil or heat exchanger, which can freeze coils, trip limits and increase duct leakage, without saving much."},
{"task": "What should be used to seal duct joints instead of cloth duct tape?", "answer": "Mastic or listed foil tapes designed for duct sealing."},
],
"quiz": [
{"q": "Many residential blowers are rated for about what TESP?", "choices": ["0.5 in. w.c.", "5.0 in. w.c.", "50 psi", "0.05 psi"], "answer": 0, "explanation": "About 0.5 in. w.c. is a common rating."},
{"q": "What does a higher MERV rating mean?", "choices": ["Captures finer particles", "Allows more airflow always", "Lasts longer without change", "Kills viruses by itself"], "answer": 0, "explanation": "Higher MERV filters capture smaller particles but may restrict airflow."},
{"q": "Which ACCA manual covers duct design?", "choices": ["Manual D", "Manual J", "Manual S", "Manual H"], "answer": 0, "explanation": "Manual D sizes residential duct systems."},
],
"sources": [
["U.S. Department of Energy: Minimizing energy losses in ducts", "https://www.energy.gov/energysaver/minimizing-energy-losses-ducts"],
["ENERGY STAR: Duct sealing", "https://www.energystar.gov/saveathome/seal_insulate/duct_sealing"],
["U.S. EPA: Guide to air cleaners and filters in the home", "https://www.epa.gov/indoor-air-quality-iaq/guide-air-cleaners-home"],
],
},
{
"title": "Indoor air quality and ventilation",
"objective": "Identify common indoor air pollutants and moisture problems, and recommend ventilation, filtration, humidity control and air cleaning that are effective, code-compliant and honestly described.",
"content": """People spend about 90 percent of their time indoors, according to EPA, and indoor levels of some pollutants can be higher than outdoors. HVAC systems can improve indoor air quality (IAQ), or make it worse. Customers increasingly ask about air quality, and technicians must give accurate, honest advice.

EPA's three strategies. EPA describes three basic ways to improve indoor air, in this order:
1. Source control: remove or reduce pollutant sources (fix moisture leaks, vent combustion appliances properly, choose low-emitting products, keep the garage door to the house closed, no smoking indoors). Usually the most effective.
2. Ventilation: bring in outdoor air and exhaust stale air.
3. Air cleaning: filters and air cleaners, which help but are not a substitute for the first two.

Common pollutants and problems.
- Moisture and mold: high humidity, leaks, condensation on cold ducts and poorly drained condensate pans grow mold. Keep humidity below 60 percent, ideally 30 to 50 percent.
- Particles: dust, pollen, pet dander, smoke (including wildfire smoke).
- Combustion gases: carbon monoxide and nitrogen dioxide from appliances and attached garages.
- Volatile organic compounds (VOCs): from paints, cleaners, furniture and building materials.
- Radon: a radioactive gas from soil, the second leading cause of lung cancer in the U.S. according to EPA. It is addressed by testing and radon mitigation systems (a specialty, with state licensing in some places), not by HVAC filters.
- Carbon dioxide: a marker of how well a space is ventilated relative to occupancy.

Ventilation. Modern tight houses need intentional ventilation. ASHRAE Standard 62.2 sets residential ventilation rates, and codes increasingly require mechanical ventilation in new homes.
- Exhaust ventilation: bath and kitchen fans; kitchen range hoods vented outdoors are especially important for gas cooking.
- Supply ventilation: bringing outdoor air into the return of the air handler with a damper and control.
- Balanced ventilation: heat recovery ventilators (HRVs) and energy recovery ventilators (ERVs) exhaust stale air and bring in fresh air through a core that transfers heat (and, in ERVs, some moisture) between the streams.
Ventilation brings in outdoor humidity and pollutants too, so it must be controlled and, in humid climates, paired with dehumidification.

Humidity control.
- Dehumidification: right-sized air conditioners with proper airflow, variable-speed equipment, and whole-house dehumidifiers in humid climates or for basements and crawl spaces.
- Humidification: in cold, dry climates, humidifiers (bypass, fan-powered or steam) add moisture; too much causes window condensation and mold, so control set points with outdoor temperature.

Filtration and air cleaners.
- Filters rated MERV 13 or higher capture a large share of fine particles, when the system can handle them and the fan runs enough.
- Portable air cleaners with HEPA filters can help individual rooms (EPA and CDC recommend them in some situations, such as wildfire smoke).
- UV lights can help keep coils clean and reduce mold growth on surfaces they illuminate.
- Be very careful with ozone-generating "air purifiers": EPA warns that ozone is a lung irritant, and California limits ozone emissions from air cleaners. Some electronic air cleaners and ionizers produce ozone or byproducts.
- Never promise that a product eliminates viruses or allergies; make only claims supported by independent testing and the product's certifications. Exaggerated health claims are unethical and can be unlawful.

IAQ testing. Simple monitors measure particles, CO2, humidity and VOCs and can guide recommendations, but cheap sensors vary in accuracy. For mold, look for moisture sources first. For radon, refer to certified radon testing.

HVAC hygiene. Keep condensate pans draining, coils clean, filters changed, and ducts sealed; repair leaky return ducts in attics, garages and crawl spaces that pull in dust, insulation fibers or car exhaust. Duct cleaning has a role when ducts are contaminated with mold, vermin or debris, but EPA notes it has not been shown to prevent health problems in typical homes; recommend it only when there is a real need.""",
"example": """Show me: a family with allergy complaints and a musty smell.

1. Readings: indoor humidity 64 percent in summer; a musty smell near the air handler closet.
2. Inspection: the condensate pan is partly clogged and has standing water with growth; the return plenum has gaps pulling air from a damp crawl space; the 1-inch filter is a basic fiberglass type.
3. Source control: clear and treat the drain, fix the pan, seal the return leaks with mastic, and refer crawl space moisture to a qualified contractor.
4. Humidity: check airflow and the fan setting (it was on "fan on," re-evaporating moisture); set it to "auto"; humidity drops to 52 percent a week later.
5. Filtration: a properly sized MERV 13 media filter cabinet.
6. Honest note: the technician explains these steps should reduce dust and moisture but cannot promise to cure allergies, and suggests the family talk with their doctor.""",
"terms": [
{"t": "Source control", "d": "Reducing indoor pollutants at their source; EPA's first strategy for better indoor air."},
{"t": "ASHRAE Standard 62.2", "d": "The standard for ventilation and acceptable indoor air quality in residential buildings."},
{"t": "Energy recovery ventilator (ERV)", "d": "A balanced ventilator that exchanges heat and some moisture between incoming and outgoing air."},
{"t": "HEPA filter", "d": "A high-efficiency particulate air filter that captures very small particles."},
{"t": "Radon", "d": "A radioactive soil gas and a leading cause of lung cancer; addressed by testing and mitigation."},
],
"apply": "Do an indoor air quality walk-through of a home: humidity readings in three rooms, filter type and condition, kitchen and bath exhaust (do they vent outside?), signs of moisture or mold, combustion appliances and CO alarms, and whether radon has been tested. Write recommendations in EPA's order (source control, ventilation, air cleaning), without exaggerated claims. Save it to your portfolio.",
"practice": [
{"task": "What are EPA's three strategies for improving indoor air, in order?", "answer": "Source control, ventilation and air cleaning."},
{"task": "Why should technicians be careful about ozone-generating air purifiers?", "answer": "Ozone is a lung irritant; EPA warns against ozone generators, and some electronic cleaners produce ozone or byproducts."},
{"task": "How can leaving the fan in 'on' mode raise humidity in summer?", "answer": "After the compressor stops, the fan blows over the wet coil and re-evaporates moisture back into the house."},
],
"quiz": [
{"q": "Which IAQ strategy is usually most effective?", "choices": ["Source control", "Ozone generators", "Scented air fresheners", "Closing registers"], "answer": 0, "explanation": "Removing the source is usually the most effective step."},
{"q": "What does an ERV do?", "choices": ["Exchanges heat and moisture between air streams", "Generates ozone to clean air", "Heats water for the house", "Measures radon in the basement"], "answer": 0, "explanation": "ERVs provide balanced ventilation with energy recovery."},
{"q": "How is radon addressed?", "choices": ["Testing and mitigation systems", "A higher MERV filter", "An ozone air purifier", "A bigger air conditioner"], "answer": 0, "explanation": "Radon requires testing and mitigation, not filtration."},
],
"sources": [
["U.S. EPA: Introduction to indoor air quality", "https://www.epa.gov/indoor-air-quality-iaq/introduction-indoor-air-quality"],
["U.S. EPA: Ozone generators that are sold as air cleaners", "https://www.epa.gov/indoor-air-quality-iaq/ozone-generators-are-sold-air-cleaners"],
["U.S. EPA: Radon", "https://www.epa.gov/radon"],
],
},
{
"title": "Efficiency ratings, energy codes and incentives",
"objective": "Interpret SEER2, EER2, HSPF2 and AFUE ratings, explain federal minimum standards and regional rules, and give customers accurate comparisons of operating cost and available incentives.",
"content": """Customers ask, "Which system is more efficient, and is it worth it?" Answering well requires understanding the ratings, the rules and the math, and being honest about what affects real-world savings.

Cooling and heat pump ratings (DOE's 2023 test procedure, the "2" metrics).
- SEER2 (seasonal energy efficiency ratio): cooling output over a typical season divided by electricity used. Higher is better.
- EER2 (energy efficiency ratio): cooling efficiency at a hot, fixed condition; important in hot, dry climates.
- HSPF2 (heating seasonal performance factor): seasonal heat pump heating efficiency.
The 2023 test procedure uses higher external static pressure, closer to real installations, so SEER2 numbers are lower than the older SEER numbers for the same equipment; do not compare SEER and SEER2 directly.

Federal minimum standards. Since January 1, 2023, DOE's minimums for new residential central systems are set by region:
- North: air conditioners at least 13.4 SEER2.
- Southeast and Southwest: split air conditioners at least 14.3 SEER2 for systems under 45,000 BTU/h and 13.8 SEER2 for larger systems, with additional EER2 requirements in the Southwest.
- Heat pumps nationwide: at least 14.3 SEER2 and 7.5 HSPF2 for split systems.
Air conditioners installed in the Southeast and Southwest must meet the regional standard at installation, so installers must know which region they work in. Check DOE for current details and any changes.

Furnace ratings. AFUE (Unit 4) measures fuel-burning efficiency. Most non-weatherized gas furnaces must meet at least 80 percent AFUE; DOE adopted a 95 percent standard in 2023 scheduled for late 2028, so check its current status. Electric resistance furnaces are nearly 100 percent efficient at the unit, but electricity costs and heat pumps' much higher COP make them expensive to run.

Matched systems and ratings. Ratings apply to specific matched combinations of outdoor unit, indoor coil or air handler and sometimes furnace. The AHRI Directory of Certified Product Performance lists certified combinations; rebates and many standards depend on the AHRI-rated match. Mixing unmatched components can reduce efficiency and void ratings.

Real-world performance. Ratings assume correct installation. Field studies have found that installation problems (wrong charge, low airflow, leaky ducts, oversizing) commonly reduce efficiency significantly. A well-installed mid-efficiency system can outperform a poorly installed high-efficiency one.

Estimating operating cost. To compare options:
- Cooling cost ≈ (annual cooling load in BTU) ÷ (SEER2 × 1,000) × electricity price per kWh.
- Heat pump heating cost ≈ (annual heating load in BTU) ÷ (HSPF2 × 1,000) × price per kWh.
- Gas heating cost ≈ (annual heating load in BTU) ÷ (AFUE × 100,000 BTU per therm) × price per therm.
Use local prices from the customer's bills and realistic loads. Present a range, not a promise.

Energy codes. State and local energy codes (often based on the International Energy Conservation Code) set requirements for new construction and sometimes replacements: equipment sizing by Manual J and S, duct sealing and testing, duct insulation, programmable controls, and ventilation. Some places require permits and inspections for equipment replacement, and some require duct testing when equipment is changed. Check the local code.

ENERGY STAR. ENERGY STAR labels equipment that exceeds federal minimums, including cold-climate heat pumps and smart thermostats. Utilities often tie rebates to ENERGY STAR or specific efficiency levels.

Incentives change often. Federal tax credits for heat pumps, central air and furnaces under Internal Revenue Code section 25C applied to equipment placed in service through December 31, 2025, and ended under a 2025 law. State programs, utility rebates and other federal programs may still be available. Always check current official sources (DSIRE, your state energy office and the utility) before quoting incentives, and never promise a customer an incentive you have not confirmed.

Talking with customers. Explain the trade-offs: higher efficiency costs more up front, saves more in hot or cold climates and with high energy prices, and often adds comfort features (two-stage or variable speed). Show payback honestly, including uncertainty. Let customers choose.""",
"example": """Show me: comparing two air conditioners for a customer.

Annual cooling load estimate: 18 million BTU (from load and local climate data). Electricity: $0.16 per kWh.
- 14.3 SEER2: 18,000,000 ÷ (14.3 × 1,000) ≈ 1,259 kWh ≈ $201 a year.
- 17.0 SEER2: 18,000,000 ÷ (17.0 × 1,000) ≈ 1,059 kWh ≈ $169 a year.
Savings ≈ $32 a year. The 17 SEER2 two-stage system costs $1,600 more installed. Simple payback ≈ 50 years from energy alone, so the technician says plainly that the energy savings alone don't justify it here, while noting the two-stage system's quieter operation and better humidity control, and checks for a utility rebate. The customer chooses with clear information.""",
"terms": [
{"t": "SEER2", "d": "Seasonal energy efficiency ratio under DOE's 2023 test method for cooling."},
{"t": "EER2", "d": "Cooling efficiency at a hot fixed condition, under the 2023 test method."},
{"t": "AHRI Directory", "d": "A directory of certified performance ratings for matched HVAC equipment combinations."},
{"t": "Regional standard", "d": "DOE minimum efficiency requirements that differ by region of the U.S."},
{"t": "Simple payback", "d": "Extra cost divided by yearly savings, a rough measure of how long an upgrade takes to pay for itself."},
],
"apply": "Using a customer's (or your own) utility prices and an estimated annual load, compare the annual operating cost of two systems (for example 14.3 vs 16 SEER2, or a 96 percent furnace vs a heat pump). Look up one current state or utility incentive from an official source. Write a short, honest recommendation. Save it to your portfolio.",
"practice": [
{"task": "Why can't you compare a SEER rating directly with a SEER2 rating?", "answer": "SEER2 uses DOE's 2023 test procedure with higher static pressure, so SEER2 values are lower than SEER values for the same equipment."},
{"task": "What is the minimum SEER2 for a new split heat pump nationwide under the 2023 standards?", "answer": "14.3 SEER2 (with 7.5 HSPF2)."},
{"task": "Why should you check the AHRI Directory before quoting a rebate?", "answer": "Rebates and ratings usually depend on a certified matched combination of outdoor and indoor equipment; an unmatched system may not qualify."},
],
"quiz": [
{"q": "What does HSPF2 rate?", "choices": ["Heat pump seasonal heating efficiency", "Furnace fuel efficiency", "Cooling at peak heat", "Filter efficiency"], "answer": 0, "explanation": "HSPF2 is the seasonal heating efficiency of heat pumps."},
{"q": "What often makes real-world efficiency lower than the rating?", "choices": ["Installation problems", "Using matched equipment", "Correct refrigerant charge", "Proper duct sealing"], "answer": 0, "explanation": "Wrong charge, low airflow and leaky ducts reduce performance."},
{"q": "What should you do before quoting an incentive?", "choices": ["Confirm it from official sources", "Assume last year's credit applies", "Promise the maximum amount", "Leave it out of the paperwork"], "answer": 0, "explanation": "Incentives change; confirm current official details."},
],
"sources": [
["U.S. Department of Energy: Central air conditioners and heat pumps standards", "https://www.energy.gov/eere/buildings/appliance-and-equipment-standards-program"],
["AHRI Directory of Certified Product Performance", "https://www.ahridirectory.org/"],
["DSIRE: Database of State Incentives for Renewables and Efficiency", "https://www.dsireusa.org/"],
],
},
{
"title": "Installing and commissioning a split system",
"objective": "Sequence a split system installation from permit and load calculation through line set, brazing, pressure testing, evacuation, startup and commissioning, and document the results.",
"content": """A careful installation is where efficiency, comfort and equipment life are won or lost. This lesson walks through a typical replacement of a split air conditioner or heat pump. Always follow the manufacturer's installation instructions, which take priority on details.

1. Before the job.
- Load calculation and equipment selection (Manual J and S) with an AHRI-matched system.
- Permit as required by the local authority; many jurisdictions require permits and inspections for equipment replacements.
- Check electrical supply against the new unit's MCA and MOCP; coordinate with an electrician if the circuit must change.
- Check duct static pressure and condition, since ducts often need work.
- Plan refrigerant: recovery of the old charge; whether the existing line set can be reused (size, condition and compatibility; many manufacturers require new line sets or specific flushing when changing refrigerants, and A2L systems have their own requirements).

2. Removal.
- Lock out power; recover refrigerant into a recovery cylinder (never vent); remove old equipment and dispose of it properly (records as required).

3. Setting equipment.
- Outdoor unit on a level pad or brackets, with manufacturer clearances for airflow and service, above expected snow for heat pumps, and away from bedroom windows if noise matters.
- Indoor coil or air handler level (or pitched toward the drain as specified), with an airtight connection to the plenum; seal cabinet openings.
- Condensate: primary drain with a trap where the manufacturer requires, sloped to an approved location; secondary pan or float switch where an overflow would cause damage (attics and above finished spaces).

4. Line set.
- Size per the manufacturer's tables for length and lift. Use refrigeration-grade copper, cut cleanly, deburr, keep ends capped to keep moisture out.
- Insulate the suction line fully; protect insulation outdoors from UV.
- Support and protect lines; avoid kinks.

5. Brazing.
- Flow low-pressure nitrogen through the tubing while brazing to prevent oxidation.
- Wrap service valves and the TXV with wet rags or heat paste as instructed to protect them.
- Use the correct brazing alloy (often a silver-bearing phosphor-copper alloy for copper to copper) and clean, properly fitted joints. Flare connections on ductless systems must be made with the correct flaring tool and torqued to specification.

6. Pressure test.
- Pressurize with dry nitrogen to the manufacturer's test pressure (no higher than the lowest component rating), hold for a set time, correct for temperature, and check all joints with bubble solution. Release nitrogen.

7. Evacuation.
- Remove cores, use large hoses, place the micron gauge at the system, evacuate to the manufacturer's target (often 500 microns or lower), and pass a decay test.

8. Charge.
- Open the service valves to release the factory charge in the outdoor unit; weigh in additional refrigerant for line length as the label requires.
- Electrical connections: line voltage, low-voltage thermostat wiring, and the disconnect. Verify voltage.

9. Startup and commissioning.
- Set blower airflow for the system (dip switches or ECM settings), measure static pressure and temperature split or rise.
- Run the system for 15 minutes or more, then verify superheat or subcooling against the manufacturer's targets and adjust charge if needed.
- Measure amperage against the nameplate, test safeties, test heating mode and defrost on heat pumps, auxiliary heat and thermostat settings.
- Check condensate drainage by pouring water in the pan.
- On gas furnaces: gas pressure, temperature rise, combustion and venting.
- On A2L systems: verify the refrigerant detection system works as the manufacturer instructs.

10. Closeout.
- Clean up; label disconnects and the refrigerant type; register the warranty for the customer; schedule inspection.
- Record a commissioning sheet: model and serial numbers, refrigerant weights, micron level, static pressure, airflow, superheat or subcooling, amperages, gas readings. This proves quality and helps future service.
- Teach the customer: thermostat operation, filter changes, keeping the outdoor unit clear, and what is normal (heat pump defrost, longer run times).""",
"example": """Show me: a commissioning record for a 3-ton heat pump.

- Model and serial numbers recorded; AHRI certificate attached.
- Line set: 35 ft, reused after verifying size and condition per the manufacturer; new filter-drier.
- Nitrogen test: 450 psig for 30 minutes, no drop after temperature correction.
- Evacuation: 280 microns; decay test held at 420 microns for 10 minutes.
- Charge: factory charge for 15 ft plus 0.6 oz/ft × 20 ft = 12 oz added by scale.
- Startup cooling: TESP 0.55 in. w.c.; airflow ~1,150 CFM; subcooling 10°F (target 10°F); compressor amps 11.2 (RLA 14.1).
- Heating mode and defrost tested; auxiliary heat lockout set at 30°F; condensate tested.
- Customer walkthrough completed; warranty registered.""",
"terms": [
{"t": "Line set", "d": "The insulated suction line and liquid line connecting the outdoor and indoor units of a split system."},
{"t": "Commissioning", "d": "Testing and adjusting a new system so it operates as designed, with results recorded."},
{"t": "Secondary drain pan", "d": "A pan under equipment that catches overflow if the primary drain fails."},
{"t": "Flare connection", "d": "A mechanical refrigerant joint made with a flared tube and nut, common on ductless systems."},
{"t": "Factory charge", "d": "The refrigerant shipped in the outdoor unit for a stated line length."},
],
"apply": "Using a real installation manual for a split heat pump or air conditioner, write an installation checklist in the order of work, with the manufacturer's specific numbers: clearances, line set limits, test pressure, evacuation target, charge adjustment per foot and charging method. Add a blank commissioning record. Save it to your portfolio.",
"practice": [
{"task": "Why is nitrogen flowed through the lines while brazing?", "answer": "To displace oxygen inside the tubing and prevent copper oxide scale, which can break loose and clog metering devices and filters."},
{"task": "A line set is 45 ft and the factory charge covers 15 ft at 0.6 oz/ft extra. How much refrigerant do you add?", "answer": "(45 − 15) × 0.6 = 18 ounces, weighed in."},
{"task": "Why record a commissioning sheet?", "answer": "It proves the system was installed correctly, gives baselines for future service and supports warranties and rebates."},
],
"quiz": [
{"q": "What comes right after the nitrogen pressure test?", "choices": ["Releasing nitrogen and evacuating", "Opening valves to the house", "Charging by superheat", "Removing the old unit"], "answer": 0, "explanation": "After a passed test, release nitrogen and evacuate."},
{"q": "Where is a secondary drain pan most needed?", "choices": ["Above finished spaces and in attics", "Only on outdoor units", "Only in basements with drains", "Never in homes"], "answer": 0, "explanation": "Overflow above ceilings causes major damage."},
{"q": "Whose instructions take priority on installation details?", "choices": ["The equipment manufacturer's", "A coworker's habits", "The customer's preference", "The supply house counter"], "answer": 0, "explanation": "Listing and warranty depend on manufacturer instructions, within the code."},
],
"sources": [
["ENERGY STAR: Verified HVAC installation", "https://www.energystar.gov/saveathome/heating-cooling"],
["U.S. Department of Energy: Central air conditioning", "https://www.energy.gov/energysaver/central-air-conditioning"],
["U.S. EPA: Section 608 refrigerant management", "https://www.epa.gov/section608"],
],
},
],
}
