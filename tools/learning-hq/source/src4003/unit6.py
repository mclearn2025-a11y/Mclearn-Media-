UNIT = {
"title": "Service, commercial systems, licensing and your capstone",
"summary": "Running no-cool service calls with a method, an introduction to commercial HVAC and refrigeration, preparing for the EPA Section 608 exam, NATE and state or local licensing exams, running an honest HVAC business with maintenance agreements, and a capstone that plans a complete heat pump replacement on paper.",
"lessons": [
{
"title": "The service call: diagnosing no-cool and poor-cooling problems",
"objective": "Run an air conditioning service call from arrival to invoice with a systematic diagnosis that checks airflow, electrical and refrigerant circuits in the right order, and communicates options honestly.",
"content": """Summer no-cool calls are the core of residential HVAC service. A steady method gets the right answer fast, avoids unnecessary refrigerant and parts, and earns customer trust.

Before and on arrival. Call ahead, arrive in uniform, use shoe covers and drop cloths. Ask open questions: what is happening, since when, any noises, ice or water, any recent work or storms? Check the thermostat settings and whether it is calling.

A diagnostic order that works.
1. Thermostat and controls: mode, setpoint, wiring, 24 volts R to Y and G during a call.
2. Indoor unit: blower running? Filter condition, coil (ice, dirt), condensate (overflow switch tripped?), static pressure.
3. Outdoor unit: running? Compressor and fan? Coil dirty? Disconnect and breaker. Contactor pulled in?
4. Electrical: voltage at the contactor, amperage of compressor and fan, capacitor values. Many no-cools are a failed capacitor or contactor.
5. Airflow measurements: temperature split, static pressure.
6. Refrigerant circuit, only after airflow and electrical are verified: pressures, superheat, subcooling compared with the manufacturer's targets.
7. Root cause: why did it fail? Heat, age, dirty coils, voltage problems, lightning, pests, a leak.

Common no-cool and poor-cooling causes.
- Thermostat: dead batteries, wrong mode, failed thermostat or wiring.
- Tripped condensate float switch: clogged drain line (common in humid climates); clear it, check the trap and recommend regular treatment.
- Failed run capacitor: outdoor unit hums or fan does not spin.
- Contactor: pitted contacts or ants; or a failed coil.
- Dirty outdoor coil: high head pressure, poor capacity, high amps.
- Dirty filter or indoor coil: low airflow, frozen coil.
- Refrigerant leak: low charge pattern; find the leak with electronic, ultrasonic or bubble methods. Common leak points include evaporator coils (formicary corrosion in copper coils), flare fittings, Schrader cores and rub-outs where lines vibrate against metal.
- Compressor failures: locked rotor (high amps, won't start), open windings, grounded compressor (breaker trips), or internal mechanical failure. Before condemning a compressor, verify voltage, capacitor and contactor, and let an overheated compressor cool.
- Undersized or failed ductwork: disconnected ducts in attics blowing cool air into the attic.

Leak repair decisions. When you find a leak, present options: repair the leak (if accessible and the system is in good condition), replace the failed component (such as an evaporator coil, often under parts warranty), or replace the system if it is old or uses R-22 that is now expensive. Never add refrigerant over and over without telling the customer there is a leak; recommend repair. Document refrigerant added and recovered.

Talking about R-22 systems. Since 2020, R-22 is available only from recovered, recycled or reclaimed supply, and prices are high. Explain options honestly: repair if reasonable, or plan replacement. Do not mix in "drop-in" refrigerants unless they are acceptable under EPA's SNAP program for that use and the procedures (labels, oil, components) are followed; never mix refrigerants in one system.

Communicating and pricing. Explain what you found, show photos or the failed part, give options with prices before working, and get approval. Flat-rate pricing is common in HVAC service. Never use fear tactics, exaggerate, or condemn equipment that can be reasonably repaired. Consumer protection laws and licensing boards address deceptive practices.

Finishing the call. After repair, run the system and verify proper operation with measurements: temperature split, amps, pressures, superheat or subcooling, and condensate drainage. Clean up. Record readings and what you did. Recommend maintenance where it genuinely helps (coil cleaning, drain treatment, filter schedule) and explain why.

Heat emergencies. In heat waves, prioritize vulnerable customers (older adults, infants, medical conditions) as company policy allows, and share heat safety advice: cooling centers, fans with care, hydration. Extreme heat is deadly; CDC and local health departments publish guidance.""",
"example": """Show me: "AC running but house is 82 and rising."

1. Thermostat calling; indoor blower running; air from vents cool but weak.
2. Indoor: filter packed with dust; coil face matted; static pressure 0.95 in. w.c.
3. Outdoor: running; coil fairly clean; amps normal.
4. Readings: low suction pressure and low superheat, normal subcooling: a low-airflow pattern, not a charge problem.
5. Repair: replace the filter; clean the coil per the manufacturer's method (with approval); recheck: static 0.52 in. w.c., temperature split 19°F, superheat on target.
6. The technician explains no refrigerant was needed, and sets up a filter schedule. The customer trusts the advice because nothing was oversold.""",
"terms": [
{"t": "Float switch", "d": "A safety that shuts off cooling when condensate backs up in the pan or drain line."},
{"t": "Locked rotor amps (LRA)", "d": "The high current a motor draws at start or when it cannot turn."},
{"t": "Formicary corrosion", "d": "A type of corrosion that causes tiny leaks in copper evaporator coils."},
{"t": "Rub-out", "d": "A refrigerant leak where tubing has worn against metal from vibration."},
{"t": "Drop-in refrigerant", "d": "A replacement refrigerant marketed for older systems; must be SNAP-acceptable and installed with proper procedures, never mixed."},
],
"apply": "Write a no-cool service checklist in diagnostic order (thermostat, indoor, outdoor, electrical, airflow, refrigerant, root cause), with the measurement and normal range for each step. Then write how you would explain a leak to a customer with an R-22 system, giving honest options. Save both to your portfolio.",
"practice": [
{"task": "Why check airflow and electrical before refrigerant pressures?", "answer": "Airflow and electrical problems change pressures and can look like charge problems; checking them first avoids wrongly adding or removing refrigerant."},
{"task": "The outdoor unit is silent but there is 24 volts at the contactor coil and the contactor is pulled in. What next?", "answer": "Measure line voltage through the contactor to the compressor and fan; check the capacitor and the compressor's overload and windings."},
{"task": "Why is adding refrigerant every summer without repair a problem?", "answer": "It means there is an unrepaired leak; it harms the environment, wastes the customer's money and may violate rules for larger equipment; the leak should be found and fixed."},
],
"quiz": [
{"q": "What is a common cause of a tripped float switch?", "choices": ["A clogged condensate drain", "A low thermostat battery", "A dirty outdoor coil", "Too much refrigerant"], "answer": 0, "explanation": "Backed-up condensate lifts the float and stops cooling."},
{"q": "Low suction, low superheat, normal subcooling suggests what?", "choices": ["Low indoor airflow", "An undercharge", "A dirty condenser", "A weak compressor"], "answer": 0, "explanation": "Starved airflow lowers suction and superheat without changing stored liquid much."},
{"q": "What should you never do with refrigerants in one system?", "choices": ["Mix different refrigerants", "Recover before opening", "Weigh in the charge", "Record amounts added"], "answer": 0, "explanation": "Mixing refrigerants is improper and makes them very costly to dispose of."},
],
"sources": [
["U.S. EPA: Phaseout of HCFC-22 (R-22) information for homeowners", "https://www.epa.gov/ods-phaseout/homeowners-and-consumers"],
["CDC: Extreme heat", "https://www.cdc.gov/extreme-heat/"],
["U.S. Department of Energy: Maintaining your air conditioner", "https://www.energy.gov/energysaver/maintaining-your-air-conditioner"],
],
},
{
"title": "Commercial HVAC and refrigeration basics",
"objective": "Describe rooftop units, VRF systems, chillers and cooling towers, and commercial refrigeration equipment such as walk-ins, reach-ins and ice machines, including their main controls and service hazards.",
"content": """Commercial work offers steady careers with larger, more complex equipment. This lesson introduces what you will meet beyond houses.

Packaged rooftop units (RTUs). Many stores, offices and schools use RTUs: self-contained units on the roof with compressors, coils, gas heat or heat pump heat, economizers and supply fans, connected to ducts below.
- Three-phase power (208, 230 or 460 volts) is common.
- Economizers, outdoor air dampers and demand-controlled ventilation affect comfort and energy use.
- Belts, pulleys and bearings on supply fans need regular inspection.
- Roof safety: fall protection near edges, skylight guards, safe access ladders and hatches; never walk on fragile roofing; lift heavy parts with proper rigging.
- Building automation (Unit 3) often controls RTUs; check schedules and setpoints.

Variable refrigerant flow (VRF). VRF systems connect one outdoor unit (or group) to many indoor units through refrigerant piping, with variable-speed compressors and electronic expansion valves. Heat recovery VRF can heat some zones while cooling others. They hold large refrigerant charges in long piping, so codes (and ASHRAE Standard 15) limit refrigerant concentration in small occupied rooms and may require leak detection. Service requires manufacturer training and software tools.

Chillers and cooling towers. Large buildings often cool with chillers that make chilled water (commonly around 42 to 45°F supply), pumped to air handlers and fan coils.
- Air-cooled chillers reject heat to outdoor air; water-cooled chillers reject it to condenser water cooled by cooling towers.
- Compressor types: scroll, screw and centrifugal; low-pressure centrifugal chillers are Type III equipment (Unit 2).
- Cooling towers evaporate water to reject heat. They need water treatment to control scale, corrosion and bacteria. Cooling towers have been linked to Legionnaires' disease outbreaks; building water management programs (ASHRAE Standard 188) and CDC toolkits guide their maintenance.
- Hydronic systems use pumps, valves, balancing and controls; water treatment matters for both chilled and heating water loops.
Chiller work is a specialty often requiring manufacturer and union training.

Commercial refrigeration. Restaurants, groceries and convenience stores depend on refrigeration to keep food safe. FDA's Food Code guidance calls for cold-held foods to be kept at 41°F or below, and frozen foods frozen; failures cost businesses inventory and can harm public health.
- Reach-in coolers and freezers: self-contained units.
- Walk-in coolers and freezers: insulated boxes with evaporators inside and condensing units outside or on the roof; often have defrost timers or controllers, electric or hot-gas defrost on freezers, door heaters and drain line heaters.
- Display cases: open and closed cases with air curtains; rack systems in supermarkets with multiple compressors serving many cases, large refrigerant charges and leak repair requirements.
- Ice machines: harvest cycles, water distribution and sanitation; scale buildup and dirty condensers are common problems. Ice is food; clean and sanitize per the manufacturer and health rules.
- Refrigerants: R-404A and R-507 (high GWP, being phased down), R-448A, R-449A, CO2 (R-744, transcritical systems at very high pressures) and hydrocarbons (R-290) in self-contained units. Each needs specific training and tools.

Refrigeration controls and components. Low-pressure controls cycling compressors (pump-down systems with a liquid line solenoid), defrost timers and termination controls, evaporator pressure regulators, head pressure controls for cold weather, receivers, sight glasses, and crankcase heaters.

Common commercial service issues.
- Iced evaporators from defrost failures, door gaskets, or doors left open.
- Dirty condensers in kitchens full of grease.
- Drain lines freezing in walk-in freezers (heat tape failures).
- Temperature alarms after hours; emergency calls are common.
- Leaks in large systems with leak repair rules and recordkeeping.

The commercial customer. Facility managers care about uptime, documentation, energy use and safety. Clear service reports, preventive maintenance and reliable response build long contracts.""",
"example": """Show me: a restaurant walk-in freezer at 20°F instead of 0°F.

1. Box: evaporator coil heavily iced; fans running.
2. Defrost: the defrost timer is set for two defrosts a day; the electric defrost heater has an open element (no current draw during a forced defrost).
3. Door: the gasket is torn, letting moist kitchen air in, which adds frost quickly.
4. Repairs (with approval): manual defrost to clear ice (food moved to another freezer as the manager directs), replace the heater element, replace the gasket, verify drain line heater and drain flow.
5. Retest: box pulls down to 0°F; forced defrost terminates properly. The manager gets a written report with temperatures and parts.""",
"terms": [
{"t": "Rooftop unit (RTU)", "d": "A packaged heating and cooling unit installed on a commercial roof."},
{"t": "Variable refrigerant flow (VRF)", "d": "A system connecting many indoor units to outdoor units with variable refrigerant flow and electronic controls."},
{"t": "Chiller", "d": "A machine that makes chilled water for cooling large buildings."},
{"t": "Cooling tower", "d": "Equipment that rejects heat from condenser water by evaporation; needs water treatment and Legionella control."},
{"t": "Walk-in cooler", "d": "An insulated room cooled by a refrigeration system to store food."},
],
"apply": "Visit (from public areas) or research a commercial building or restaurant. Identify the types of HVAC and refrigeration equipment it likely uses (RTUs, VRF, chiller, walk-ins, reach-ins, ice machines). For two of them, list the main service hazards, maintenance tasks and one common failure. Save it to your portfolio.",
"practice": [
{"task": "Why are cooling towers a public health concern?", "answer": "Warm water and mist can spread Legionella bacteria, causing Legionnaires' disease, so water treatment and management programs are required."},
{"task": "What temperature should cold-held food be kept at under FDA Food Code guidance?", "answer": "41°F or below."},
{"task": "Why does a torn walk-in freezer door gasket cause icing?", "answer": "Warm, moist air leaks in and its moisture freezes on the evaporator coil faster than defrost can remove it."},
],
"quiz": [
{"q": "What does a chiller produce for cooling?", "choices": ["Chilled water", "Hot water", "Compressed air", "Natural gas"], "answer": 0, "explanation": "Chillers make chilled water pumped to air handlers."},
{"q": "Which hazard is linked to cooling towers?", "choices": ["Legionella bacteria", "Radon gas", "Lead solder", "Ozone from filters"], "answer": 0, "explanation": "Cooling towers can spread Legionella if not maintained."},
{"q": "What does a walk-in freezer need to remove frost from the coil?", "choices": ["A working defrost system", "A bigger door gasket only", "More refrigerant", "A higher thermostat"], "answer": 0, "explanation": "Defrost heaters or hot gas melt frost periodically."},
],
"sources": [
["CDC: Legionella control toolkit", "https://www.cdc.gov/control-legionella/"],
["U.S. FDA: Food Code", "https://www.fda.gov/food/retail-food-protection/fda-food-code"],
["U.S. EPA: GreenChill partnership for supermarkets", "https://www.epa.gov/greenchill"],
],
},
{
"title": "Preparing for EPA 608, NATE and licensing exams",
"objective": "Describe the format of the EPA Section 608 exam and how to take it with an approved certifying organization, compare NATE and other industry exams with state and local licensing exams, and build a study plan.",
"content": """HVAC careers involve several exams. Knowing what each one is, who gives it and how to prepare saves time and money.

EPA Section 608 exam.
- Given only by EPA-approved certifying organizations (EPA lists them on its website). Many community colleges, supply houses and trade schools host proctored exams. McLearn Media is not a certifying organization; this course is preparation only.
- Four sections: Core, Type I, Type II and Type III. Each section commonly has 25 multiple-choice questions. You must pass Core plus a type section to be certified for that type; passing all four gives Universal certification.
- Sections are graded separately, so you can pass some and retake others. Passing scores are set by the certifying organization (commonly about 70 percent per section on proctored exams); check your organization's rules.
- Type I may be offered as an open-book, non-proctored test by some organizations, with a higher passing requirement. Types II and III and Universal require a proctored, closed-book exam.
- Bring ID; follow the proctor's rules. Your certification card does not expire; keep a photo of it and the certifying organization's contact for replacements.
- Study from your certifying organization's manual and EPA's Section 608 pages. Focus areas: Core (ozone, GWP, Clean Air Act and AIM Act rules, venting prohibition, recovery, recycling, reclaim, safety, cylinders, evacuation, dehydration), Type I (small appliances, recovery requirements, hydrocarbons), Type II (leak detection and repair, recovery levels, charging, safety) and Type III (low-pressure chillers, purge units, rupture discs, water circulation during recovery).

Industry certifications.
- NATE (North American Technician Excellence) offers a ready-to-work entry test, an HVAC support technician certificate, and core plus specialty exams (air conditioning, heat pumps, gas heating, hydronics, commercial refrigeration and others) for experienced technicians, with recertification requirements.
- HVAC Excellence and other organizations offer employment-ready and professional-level certifications.
- Manufacturer training and certifications (including A2L refrigerant training) are often required for warranty work.
These are voluntary and are not licenses, but they show competence to employers and customers.

State and local licenses. Many states license HVAC or mechanical contractors, and some license individual technicians. Exams are often given by testing companies such as PSI or Prometric and may include:
- Trade knowledge: refrigeration, heating, venting, ductwork, controls, load calculation and safety.
- Code books: the International Mechanical Code, International Fuel Gas Code, International Residential Code, the Uniform Mechanical Code or state codes, in specific editions, often open book.
- Business and law exams for contractors: contracts, liens, insurance, taxes, employment law and safety rules.
Read your board's candidate information bulletin for eligibility (often documented years of experience), references allowed, number of questions, time and passing score.

Study plan.
1. Get the official outline and references. Tab the code books as allowed.
2. Study by weight: spend the most time on the biggest areas.
3. Practice calculations: heat loss and gain basics, airflow (1.08 formula), duct sizing concepts, gas pipe sizing, superheat and subcooling, electrical (Ohm's law, power, wire sizing basics from MCA).
4. Take timed practice tests from reputable sources; review every miss in the official reference.
5. Learn the code book's organization: definitions, appliance installation, venting, combustion air, duct construction, refrigeration chapter, and fuel gas sizing tables.
6. In the final week, take full timed practice exams and rest.

Test-taking strategy. Answer what you know first, flag lookups, read "shall" and "minimum" carefully, use the index, and manage time. If you fail a section, use your score report to focus and retake as the rules allow.

Continuing education. Many licenses require continuing education for renewal, especially on code changes. Refrigerant rules and technologies (A2L, low-GWP) change; keep learning even when not required.""",
"example": """Show me: Malik's eight-week EPA 608 plan.

Week 1-2: Core: ozone and GWP, laws and dates, venting rules, recover/recycle/reclaim, cylinders and the 80 percent rule, safety.
Week 3: Type I: small appliances, recovery percentages and vacuum levels, passive recovery, hydrocarbons.
Week 4-5: Type II: leak detection, leak repair rules, recovery levels by charge and equipment date, evacuation and dehydration, charging blends as liquid.
Week 6: Type III: low-pressure chillers, purge units, rupture disc, leak testing with warm water, recovery with water circulating.
Week 7: timed practice tests for each section; review every miss in the certifying organization's manual.
Week 8: schedule a proctored Universal exam at the local community college; pass all four sections.""",
"terms": [
{"t": "Certifying organization", "d": "An EPA-approved organization that gives Section 608 exams and issues certification."},
{"t": "Universal certification", "d": "EPA 608 certification for Types I, II and III, earned by passing Core and all three type sections."},
{"t": "Proctored exam", "d": "An exam supervised by an approved proctor, required for Types II, III and Universal."},
{"t": "International Mechanical Code", "d": "A model code from the ICC that governs HVAC installations in many jurisdictions."},
{"t": "Candidate information bulletin", "d": "The official guide to a licensing exam's eligibility, content, references and scoring."},
],
"apply": "Find two EPA-approved certifying organizations near you (EPA lists them) and one local testing site. Record the exam cost, format and passing requirements. Then download your state or city's HVAC or mechanical license bulletin and write an eight-week study plan for the exam you need first. Save it to your portfolio.",
"practice": [
{"task": "How many sections does the EPA 608 exam have, and what does Universal require?", "answer": "Four: Core, Type I, Type II and Type III; Universal requires passing all four."},
{"task": "Is NATE certification a license?", "answer": "No. It is a voluntary industry certification; licenses come from state or local governments."},
{"task": "Why read the candidate information bulletin before studying for a state license?", "answer": "It lists the exact references, editions, content areas, time and passing score, so study time matches what is tested."},
],
"quiz": [
{"q": "Which section must every EPA 608 candidate pass?", "choices": ["Core", "Type I", "Type III", "Universal"], "answer": 0, "explanation": "Core plus at least one type section is required."},
{"q": "Who can give the EPA 608 exam?", "choices": ["EPA-approved certifying organizations", "Any HVAC contractor", "Equipment manufacturers", "This course"], "answer": 0, "explanation": "Only approved certifying organizations give the exams."},
{"q": "Which code commonly governs HVAC installations?", "choices": ["International Mechanical Code", "National Electrical Code only", "International Plumbing Code only", "The ADA Standards"], "answer": 0, "explanation": "The IMC (or a state or Uniform Mechanical Code) covers HVAC."},
],
"sources": [
["U.S. EPA: Section 608 technician certification", "https://www.epa.gov/section608/section-608-technician-certification-0"],
["NATE: North American Technician Excellence", "https://www.natex.org/"],
["CareerOneStop: License finder", "https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx"],
],
},
{
"title": "Running an honest HVAC business",
"objective": "Estimate HVAC jobs with materials, labor, overhead and profit, describe maintenance agreements, warranties, insurance and licensing a contractor needs, and apply ethical sales practices.",
"content": """HVAC contracting can be a strong small business, but it is competitive and seasonal, and the industry has a reputation problem with some high-pressure sales tactics. Contractors who price correctly and deal honestly build lasting companies. McLearn's Entrepreneurship and Money for Small Business courses go deeper on business basics.

Pricing and estimating.
- Direct costs: equipment, materials (line sets, pads, drain parts, duct transitions, thermostats), refrigerant, permits, disposal and crane rental for rooftop work.
- Labor: hours by task times a burdened labor rate (wages plus payroll taxes, workers' compensation, benefits).
- Overhead: trucks, fuel, tools, shop, office staff, software, insurance, licenses, training, marketing.
- Profit: needed for growth, slow seasons and warranty costs.
- Price = direct costs + overhead + profit. Remember: markup on cost is not the same as margin on price.
Service departments often use flat-rate price books. Replacement jobs are usually quoted as packages with clear options (good, better, best) based on a load calculation and the customer's priorities.

Seasonality and cash flow. Spring and fall are slow, summer and winter are busy. Maintenance agreements and planned replacements smooth the workload; a cash reserve covers slow months.

Maintenance agreements. Many companies sell yearly agreements: scheduled tune-ups (cooling in spring, heating in fall), priority service and discounts. Done well, they help customers (cleaner coils, early detection of problems, safe combustion) and steady the business. Done badly, they become sales visits. Perform the full maintenance you promise, record measurements, and recommend repairs only when readings support them.

Warranties.
- Manufacturer warranties: parts warranties (often longer with online registration within a deadline), sometimes compressor or heat exchanger warranties; labor is usually not covered unless an extended labor warranty is purchased. Requirements may include professional installation, permits, matched systems and maintenance records.
- Workmanship warranty: your company's promise on the installation, stated clearly in writing.
Register equipment for customers and give them copies.

Licenses, insurance and compliance.
- State or local contractor license as required, often with a qualifying individual, insurance and a bond.
- General liability, commercial auto, workers' compensation (required for employees in nearly all states), and tool coverage.
- EPA 608 certification for every technician who handles refrigerant, refrigerant recordkeeping, and proper disposal of old equipment.
- OSHA safety programs: training, hazard communication, ladders, fall protection, respirators, heat illness prevention.
- Permits for installations as required locally.

Ethical sales. Common problems in the industry include condemning safe equipment, inventing cracked heat exchangers, recommending oversized systems, and pressuring older customers. Commit to:
- Recommend only what the measurements support; show the customer the evidence.
- Give options and let the customer decide without pressure; honor cancellation rights for in-home sales under federal and state rules (the FTC's Cooling-Off Rule gives three days to cancel certain sales made at the home).
- Never misstate efficiency savings, rebates or health benefits.
- Price fairly and consistently.
- Treat every customer with respect, and take extra care with vulnerable customers.
Licensing boards, attorneys general and the FTC act against deceptive practices; reviews spread quickly.

Reviews and marketing. Ask satisfied customers for honest reviews; never post fake reviews or pay for positive ones (the FTC's 2024 rule bans fake reviews and testimonials). Advertise real credentials only (EPA 608, NATE, license numbers), and never imply a certification you do not hold.

Growing a team. Hire for attitude and teach skills; pair new technicians with mentors; provide training paths (EPA 608 in the first months, NATE later); measure callbacks and customer satisfaction, not just sales. Safety culture protects people and the business.

Know your numbers. Track gross margin by job type, average service ticket, callback rate, maintenance agreement renewals and customer reviews each month. If installs are busy but the bank account is empty, pricing or overhead is wrong. Free counseling is available through SCORE and Small Business Development Centers.""",
"example": """Show me: a replacement proposal with options.

After a Manual J, a family's 20-year-old 3.5-ton R-22 system is to be replaced; the load calculation supports 3 tons.
- Option A: 3-ton 14.3 SEER2 single-stage heat pump with air handler, new line set, pad, disconnect whip, thermostat, permit, haul-away, 10-year parts (registered), 2-year workmanship.
- Option B: 3-ton variable-speed cold-climate heat pump with a communicating thermostat, same scope, plus static pressure fix (new return), 10-year parts and labor.
Each option lists price, estimated operating cost range, comfort features and what is excluded (electrical panel upgrades, drywall repair). The proposal notes that incentives depend on current utility programs, with the link. The customer has a written three-day cancellation notice.""",
"terms": [
{"t": "Maintenance agreement", "d": "A yearly service contract for scheduled tune-ups, priority service and discounts."},
{"t": "Parts warranty registration", "d": "Registering equipment with the manufacturer, often within a deadline, to receive the full parts warranty."},
{"t": "Cooling-Off Rule", "d": "An FTC rule giving buyers three days to cancel certain sales made at their home."},
{"t": "Good-better-best options", "d": "A proposal format that offers several equipment levels so customers can choose."},
{"t": "Callback", "d": "A return visit to fix a problem with work already done."},
],
"apply": "Write a replacement proposal for a system you know: two options with equipment, scope, exclusions, warranties, an honest operating cost estimate and the incentive status from an official source. Add your one-paragraph code of ethics for HVAC sales. Save both to your portfolio.",
"practice": [
{"task": "What is the difference between a manufacturer warranty and a workmanship warranty?", "answer": "The manufacturer warranty covers equipment parts (with conditions); the workmanship warranty is the contractor's promise on the installation."},
{"task": "Why should maintenance visits include recorded measurements?", "answer": "Measurements show the system's real condition, support honest repair recommendations and track changes over time."},
{"task": "Name two unethical HVAC sales practices to avoid.", "answer": "Inventing or exaggerating problems such as cracked heat exchangers, oversizing systems, pressuring vulnerable customers, or misstating savings and rebates."},
],
"quiz": [
{"q": "What does the FTC Cooling-Off Rule provide?", "choices": ["Three days to cancel certain home sales", "Free annual maintenance", "A tax credit for heat pumps", "A license to sell equipment"], "answer": 0, "explanation": "It allows cancellation of certain sales made at the buyer's home within three days."},
{"q": "What should every technician handling refrigerant hold?", "choices": ["EPA 608 certification", "A NATE certificate", "A business license", "A manufacturer card"], "answer": 0, "explanation": "Federal law requires Section 608 certification."},
{"q": "What should repair recommendations be based on?", "choices": ["Measurements and evidence", "Monthly sales targets", "The customer's age", "The equipment's color"], "answer": 0, "explanation": "Evidence-based advice is honest and defensible."},
],
"sources": [
["Federal Trade Commission: Buyer's remorse and the Cooling-Off Rule", "https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help"],
["U.S. Small Business Administration: Plan your business", "https://www.sba.gov/business-guide/plan-your-business"],
["Federal Trade Commission: Fake reviews and testimonials rule", "https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials"],
],
},
{
"title": "Capstone: planning a complete heat pump replacement",
"objective": "Plan, on paper, the replacement of an aging furnace and air conditioner with a properly sized heat pump system, including safety, code basis, load calculation, equipment selection, airflow, refrigerant handling, installation and commissioning steps, and an honest proposal.",
"content": """Your capstone brings the whole course together. You will plan, on paper, the replacement of a 20-year-old gas furnace and R-22 air conditioner with a heat pump system for a real or realistic home. This is a planning exercise only: refrigerant, gas and electrical work must be done by certified and licensed people, under permits.

The scenario. A two-story, 1,900-square-foot house built in 1995. Current equipment: 100,000 BTU/h 80 percent AFUE gas furnace in the basement and a 4-ton R-22 air conditioner with a leak. The homeowners want lower bills, better upstairs comfort and to keep gas as a backup if it makes sense. The basement also has a gas water heater on the same chimney. Use your own area's climate data, utility prices and codes.

What your plan must include.
1. Safety plan: refrigerant recovery, electrical lockout, brazing with nitrogen and fire prevention, lifting, attic or basement hazards, and combustion safety for remaining gas appliances.
2. Code and permit basis: the mechanical, fuel gas and energy codes in force (name editions), permit and inspection requirements, and refrigerant rules (EPA 608, A2L requirements if your equipment uses one).
3. Load calculation: a Manual J (or equivalent) with your design temperatures, showing heating and cooling loads and room airflow needs, especially upstairs.
4. Equipment selection: a heat pump (and furnace if dual-fuel) chosen with Manual S using expanded data at your design conditions; state the AHRI-matched combination, capacity at your winter design temperature, and backup heat plan (strips or dual-fuel with a balance point).
5. Airflow and ducts: measured or estimated static pressure, needed duct changes (returns upstairs, sealing), filter choice and balancing plan.
6. Venting and combustion: what happens to the chimney and the orphaned water heater if the furnace goes away or becomes condensing; the worst-case draft test.
7. Refrigerant plan: recovery of the R-22 (and how it is handled), line set reuse or replacement per the manufacturer, pressure test, evacuation target and decay test, charging method.
8. Electrical plan: circuit for the new outdoor unit and air handler (MCA and MOCP), disconnects, thermostat wiring and settings (O/B, staging, auxiliary heat lockouts).
9. Commissioning checklist: every measurement you will record at startup in cooling and heating, including defrost and safeties.
10. Operating cost comparison: estimated annual costs of the old system and your new system using local prices, with honest uncertainty, and current incentives from official sources.
11. Customer proposal: scope, options, exclusions, warranties, schedule and the customer's right to cancel.

How it is scored. Use the course rubric: safety, load and selection, code and refrigerant compliance, airflow and installation quality, documentation and commissioning, and proposal and honesty. Score it yourself first, then ask an instructor or a licensed HVAC professional to review it.

Tips.
- Do the load calculation before choosing equipment.
- Check heat pump capacity at your coldest design temperature, not just the rated tonnage.
- Remember the water heater on the shared chimney.
- Show your math; cite the code section or manufacturer document for each requirement.
- Keep the proposal plain-language and honest about savings.

After the capstone. Add the plan to your portfolio. It demonstrates that you understand how heating, cooling, airflow, safety and customer service fit together. Then take your next real step: an EPA 608 exam date, a training program application or a helper job with a licensed contractor.

Common capstone mistakes to avoid. Choosing equipment by the old system's size; ignoring capacity at the winter design temperature; forgetting the orphaned water heater; skipping static pressure and return duct problems; leaving out the evacuation target and decay test; quoting incentives that have ended; and promising savings without showing your assumptions. Check your plan against this list before scoring it.""",
"example": """Show me: a strong capstone excerpt (equipment selection).

"Design: 9°F winter, 93°F summer (from our county's design data). Manual J: heating 41,500 BTU/h; cooling 27,800 sensible and 4,600 latent BTU/h.
Selected: AHRI-matched 3-ton variable-speed heat pump and 60,000 BTU/h 96% AFUE two-stage furnace (dual-fuel). Expanded data: 29,600 sensible / 6,100 latent at 93°F and 1,050 CFM; heating 31,000 BTU/h at 17°F and 24,500 at 5°F.
Thermal balance point ≈ 15°F; economic balance point at $0.15/kWh and $1.40/therm ≈ 28°F; thermostat set to switch to the furnace below 25°F.
The water heater will be orphaned on the masonry chimney: quote a listed liner sized per the fuel gas code tables and the water heater manual, then a worst-case draft test after installation."
(A learner's real plan uses their own climate, prices and cited documents.)""",
"terms": [
{"t": "Capstone", "d": "A final project that applies everything learned in a course to one realistic task."},
{"t": "Thermal balance point", "d": "The outdoor temperature where heat pump capacity equals the home's heat loss."},
{"t": "Economic balance point", "d": "The outdoor temperature below which a backup fuel becomes cheaper to run than the heat pump."},
{"t": "AHRI-matched system", "d": "An outdoor and indoor equipment combination with certified ratings in the AHRI Directory."},
{"t": "Commissioning checklist", "d": "A list of measurements and tests recorded at startup to prove the system works as designed."},
],
"apply": "Complete the capstone plan described in this lesson and save it to your portfolio. Score it with the course rubric, then list three things you would improve. If you can, ask a licensed HVAC professional or instructor to review it and record their feedback.",
"practice": [
{"task": "Why must you check heat pump capacity at your winter design temperature?", "answer": "Heat pump capacity falls as outdoor temperature drops; rated capacity at 47°F does not show whether it can heat the house on design days or how much backup heat is needed."},
{"task": "Why does removing the furnace from the chimney matter for the water heater?", "answer": "The water heater becomes orphaned on an oversized chimney that may not draft properly, risking backdrafting and CO; it must be resized or relined and tested."},
{"task": "What should every requirement in your capstone cite?", "answer": "The code section, standard or manufacturer document (with edition) that requires it."},
],
"quiz": [
{"q": "What should come before equipment selection in your capstone?", "choices": ["The load calculation", "The customer's invoice", "The thermostat color", "The warranty registration"], "answer": 0, "explanation": "Equipment is selected to match calculated loads."},
{"q": "What is the capstone in this course?", "choices": ["A paper plan for a heat pump replacement", "An EPA 608 exam", "A live installation at home", "A NATE certification test"], "answer": 0, "explanation": "It is a planning exercise only."},
{"q": "Who should ideally review your capstone?", "choices": ["A licensed HVAC professional or instructor", "Only an online search engine", "Nobody at all", "The equipment distributor's sales staff"], "answer": 0, "explanation": "Expert feedback strengthens your plan and portfolio."},
],
"sources": [
["ACCA: Manual J residential load calculation", "https://www.acca.org/standards/technical-manuals/manual-j"],
["U.S. Department of Energy: Heat pump systems", "https://www.energy.gov/energysaver/heat-pump-systems"],
["AHRI Directory of Certified Product Performance", "https://www.ahridirectory.org/"],
],
},
],
}
