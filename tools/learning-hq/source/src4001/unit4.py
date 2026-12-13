UNIT = {
"title": "Wiring practice: homes, businesses and equipment",
"summary": "How the theory and the code turn into real installations: branch circuits and receptacles in dwellings, switching and lighting, the sequence of a job from rough-in to final inspection, commercial work and conduit bending, and the circuits for motors, air conditioners and appliances.",
"lessons": [
{
"title": "Branch circuits and receptacles in homes",
"objective": "Identify the branch circuits a dwelling commonly requires, connect receptacles correctly, and apply the main rules for receptacle placement, tamper resistance, weather resistance and multiwire branch circuits.",
"content": """A branch circuit is the part of the wiring between the final overcurrent device (the breaker) and the outlets. Most of an electrician's residential work is branch circuits, and most residential exam questions are about them.

Common branch-circuit ratings. Dwelling general-purpose circuits are usually 15 A (14 AWG copper) or 20 A (12 AWG copper). Individual circuits for appliances and equipment are sized for that equipment. A 15-A circuit may supply 15-A receptacles; a 20-A circuit with more than one receptacle may supply 15-A or 20-A receptacles.

Circuits the NEC commonly requires in dwellings. Details vary by edition, but the classic requirements include:
- At least two 20-A small-appliance branch circuits for the kitchen, pantry, dining room and similar areas' receptacles, including the countertop receptacles. These circuits generally may not serve other outlets such as lighting.
- At least one 20-A circuit for the laundry receptacles.
- At least one 20-A circuit for bathroom receptacles (one circuit may serve several bathrooms' receptacles, or one bathroom's receptacles and other equipment in that same bathroom, under conditions the code sets).
- At least one 120-V, 20-A circuit for receptacles in an attached garage (and in a detached garage with power), in recent editions.
- Individual circuits for fixed appliances as their ratings and instructions require: range, dryer, water heater, dishwasher, disposal, microwave, furnace, air conditioner and more.
General lighting and receptacles in bedrooms, living rooms and similar rooms are spread over general-purpose circuits based on the load calculation and practical design.

Receptacle placement. The NEC sets minimums so that people do not need extension cords:
- Along general walls of habitable rooms, receptacles must be placed so that no point along the floor line of any wall space is more than 6 feet from a receptacle. A wall space 2 feet or wider counts.
- Kitchen and similar countertops have their own spacing rules, and island and peninsula rules have changed in recent editions.
- Bathrooms need a receptacle within a set distance of each basin.
- Outdoor receptacles are required at the front and back of one-family dwellings, accessible from grade, and at balconies, decks and porches that are accessible from inside.
- Hallways, basements, garages, laundry areas and HVAC equipment locations have their own requirements.
Because these rules change between editions, use your adopted edition every time and learn the reasons: reach, safety and fewer cords.

Tamper-resistant and weather-resistant. In dwelling units, nearly all 125-V and 250-V, 15- and 20-A receptacles must be tamper-resistant (TR): internal shutters keep children from inserting objects. Receptacles in damp and wet locations must be weather-resistant (WR), and wet-location receptacles need covers that stay weatherproof while a cord is plugged in ("in-use" or "extra-duty" covers).

Connecting a receptacle correctly.
- Brass (darker) screws: the ungrounded (hot) conductor.
- Silver screws: the grounded (neutral) conductor.
- Green screw: the equipment grounding conductor.
- On a standard duplex receptacle, the narrower slot is the hot and the wider slot is the neutral. Reversed polarity (hot and neutral swapped) can leave a lamp's screw shell energized.
- Wrap conductors clockwise around screws, or use the device's back-wire clamp if it is designed for it. "Push-in" or "backstab" connections are permitted where listed, typically only for 14 AWG solid copper; many electricians avoid them because loose push-in connections are a common cause of failures.
- Pigtails: instead of using a receptacle's terminals to feed through to the next receptacle, many electricians splice a short pigtail so the circuit continues even if the receptacle fails or is removed. Where a grounded conductor in a multiwire branch circuit passes through a box, the NEC requires that its continuity not depend on a device connection.
- Ground: in metal boxes, the EGC must bond the box as well as the device.

Multiwire branch circuits (MWBC). A multiwire branch circuit uses two (or three) ungrounded conductors that share one neutral, for example a 12/3 cable feeding two kitchen circuits. It saves copper, but it has strict rules:
- The ungrounded conductors must be on different phases (opposite legs in a home) so the shared neutral carries only the difference. If both are accidentally on the same leg, the neutral can carry the sum and overheat.
- The ungrounded conductors must be disconnected simultaneously at the panel, by a two-pole breaker or by single-pole breakers with an identified handle tie. That keeps someone from turning off one breaker and getting shocked by the "dead" circuit's shared neutral carrying current from the other.
- The grounded conductor must not depend on device terminals for continuity (use pigtails).
- In panels, circuit conductors of an MWBC must be grouped together.

Dedicated and individual circuits. Equipment instructions often require a dedicated circuit even when the code does not. Follow the listing and instructions; they are part of the code through Article 110.""",
"example": """Show me: laying out receptacles on a bedroom wall.

A bedroom wall runs 14 feet from the door to the corner. A receptacle at 6 feet from the door covers the wall from the door (0 feet) to 12 feet. Is the last 2 feet covered? A receptacle covers 6 feet in each direction along the wall line. From the receptacle at 6 feet, coverage reaches 12 feet. The section from 12 to 14 feet is more than 6 feet from the receptacle at 6 feet, so it is not covered.

Option: move the receptacle to 7 feet. It now covers 1 foot to 13 feet. The first foot is within 6 feet of the receptacle; the last foot (13 to 14) is within 7 feet, so still not covered.

Better: two receptacles, one at about 4 feet and one at about 10 feet from the door. Every point from 0 to 14 feet is within 6 feet of one of them (0 to 4 is within 4 feet of the first; 10 to 14 is within 4 feet of the second; the middle is close to both). The electrician also checks the adjoining walls, since wall space continues around corners.""",
"terms": [
{"t": "Branch circuit", "d": "The circuit conductors between the final overcurrent device and the outlets."},
{"t": "Small-appliance branch circuit", "d": "One of the at least two 20-A dwelling circuits required for kitchen, pantry and dining area receptacles."},
{"t": "Tamper-resistant (TR) receptacle", "d": "A receptacle with internal shutters that block objects from being inserted into one slot alone."},
{"t": "Multiwire branch circuit (MWBC)", "d": "Two or more ungrounded conductors sharing one grounded conductor, which must be disconnected simultaneously."},
{"t": "Reversed polarity", "d": "Hot and neutral conductors swapped at a receptacle, which can leave parts of connected equipment energized."},
],
"apply": "Sketch the floor plan of one room you know, mark the wall spaces, and place receptacles so that no point along any wall space is more than 6 feet from a receptacle. Then list which receptacles in that room must be tamper-resistant and which (if any) need GFCI or AFCI protection under your adopted edition. Save the sketch to your portfolio.",
"practice": [
{"task": "Which screw on a duplex receptacle receives the neutral conductor?", "answer": "The silver screw."},
{"task": "A 12/3 cable feeds two kitchen circuits with a shared neutral. What must be true at the panel?", "answer": "The two hot conductors must be on opposite legs (phases) and must be disconnected simultaneously by a two-pole breaker or handle-tied single-pole breakers, grouped together in the panel."},
{"task": "Why do many electricians pigtail receptacles instead of feeding through the device terminals?", "answer": "So the circuit downstream does not depend on the receptacle's terminals; if a device fails or is removed, the rest of the circuit keeps working, and for MWBCs the neutral's continuity is required not to depend on the device."},
],
"quiz": [
{"q": "How many 20-A small-appliance branch circuits does the NEC require at minimum in a dwelling kitchen area?", "choices": ["Two", "One", "Three", "Four"], "answer": 0, "explanation": "At least two 20-A small-appliance branch circuits are required."},
{"q": "On a duplex receptacle, which slot is connected to the hot conductor?", "choices": ["The narrower slot", "The wider slot", "The round hole", "Either slot"], "answer": 0, "explanation": "The narrow slot is the hot; the wide slot is the neutral."},
{"q": "Along general walls, how far may any point be from a receptacle?", "choices": ["No more than 6 feet", "No more than 12 feet", "No more than 3 feet", "No more than 10 feet"], "answer": 0, "explanation": "The general wall rule places receptacles so no point along the floor line is more than 6 feet from one."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["Electrical Safety Foundation (ESFi): Tamper-resistant receptacles", "https://www.esfi.org/"],
["U.S. Consumer Product Safety Commission", "https://www.cpsc.gov/"],
],
},
{
"title": "Switching and lighting circuits",
"objective": "Wire and troubleshoot single-pole, three-way and four-way switching, explain switch loops and the switch-box neutral requirement, and select boxes, dimmers and luminaires that match the load.",
"content": """Switching is where many apprentices first get confused, and where a clear picture in your head saves hours. Always draw the circuit before you wire it.

Single-pole switches. A single-pole switch controls a light from one place. It opens and closes the ungrounded (hot) conductor; the neutral goes straight to the light. The NEC requires switches to interrupt the ungrounded conductor, not the neutral (with limited exceptions), so that a switched-off fixture is not left energized.

Switch loops. When power reaches the light fixture box first, a two-wire cable (a switch loop) runs down to the switch. The white conductor in that cable is used as a hot conductor and must be re-identified (for example with black tape) at both ends, and it must be the supply to the switch, not the return to the light.

The neutral at switch boxes. Since the 2011 edition, the NEC has generally required a grounded conductor (neutral) to be present at switch locations that control lighting, with some exceptions. The reason: modern occupancy sensors, timers and smart switches need a neutral to power their electronics. Without one, people used to wire such devices to the equipment ground, which put current on the grounding system. Plan your cables so the neutral is in the box.

Three-way switches. Two three-way switches control a light from two places, such as the top and bottom of a stair. Each three-way switch has a common terminal (usually a darker screw) and two traveler terminals:
- The common of the first switch connects to the incoming hot.
- Two travelers run between the switches' traveler terminals.
- The common of the second switch connects to the light.
Flipping either switch changes which traveler is connected, turning the light on or off. Most three-way mistakes come from landing the common on a traveler terminal.

Four-way switches. For control from three or more places, four-way switches go between the two three-way switches, in the traveler run. Each four-way switch either passes the travelers straight through or crosses them. Any number of four-ways can be added between the two three-ways.

Dimmers and LED loads. A dimmer must be rated for the load type. LED lamps and drivers do not dim like incandescent lamps; use dimmers listed as compatible with the LEDs, and check the minimum and maximum load ratings. Flicker, buzz and lights that will not turn fully off are common symptoms of a mismatch. Many dimmers also need a neutral.

Switch and receptacle details.
- Switches are rated for amperes and voltage; use switches rated for the load (motor loads may need a horsepower rating).
- Switch plates in metal boxes must be grounded (through the yoke and box or a ground wire).
- Switches in wet locations need weatherproof enclosures.

Luminaires (light fixtures).
- Outlet boxes for luminaires: a box designed for luminaires can support up to 50 pounds unless it is marked for more. Heavier luminaires need independent support.
- Ceiling fans need boxes listed for fan support; a standard light box can be torn out by a fan's movement. The NEC also requires a fan-rated box (or a box that can be replaced easily) in certain dwelling ceiling locations where a fan could later be installed.
- Recessed luminaires must be rated for the insulation conditions: IC-rated fixtures can be in direct contact with insulation; non-IC fixtures need clearances. Many energy codes require airtight-rated fixtures in insulated ceilings.
- Closet luminaires have required clearances from storage areas, and some types (open lamps, for example) are not allowed in clothes closets.
- Luminaires in wet or damp locations (showers, outdoors) must be listed for those locations.

Lighting outlets the code requires. Dwellings need switched lighting outlets in habitable rooms (a switched receptacle can substitute in some rooms), bathrooms, hallways, stairways (with switches at each floor level in many cases), garages, attics and crawl spaces used for storage or containing equipment, and at outdoor entrances.

Low-voltage and smart controls. Many new installations use occupancy sensors, daylight sensors and networked lighting controls, especially in commercial buildings where energy codes require automatic shutoff. Follow the device instructions, and keep Class 2 control wiring separated from power conductors as Unit 5 explains.""",
"example": """Show me: wiring a stairway with three-way switches (power at the bottom switch).

Cables: 12/2 from the panel to the bottom switch box; 12/3 from the bottom switch box to the light box; 12/3 from the light box to the top switch box (a common layout).

Bottom box: incoming black (hot) goes to the common of the bottom three-way. The red and black of the 12/3 to the light box land on the two traveler screws. Incoming white is spliced to the white of the 12/3 (neutral continues to the light). Grounds spliced and pigtailed to the switch.

Light box: the red and black travelers from the bottom are spliced straight through to the red and black of the 12/3 going to the top. The white from the top cable is re-marked black (it will carry switched hot) and connects to the light's hot lead. The neutral from the bottom connects to the light's neutral lead.

Top box: red and black (travelers) to the traveler screws; the re-marked white to the common screw. Grounds to the switch.

Test: with power restored, each switch turns the light on and off from any position of the other.""",
"terms": [
{"t": "Single-pole switch", "d": "A switch that controls a load from one location by opening the ungrounded conductor."},
{"t": "Three-way switch", "d": "A switch with a common and two traveler terminals, used in pairs to control a load from two locations."},
{"t": "Four-way switch", "d": "A switch installed in the traveler run between two three-way switches to add more control locations."},
{"t": "Switch loop", "d": "A cable that runs from a light box to a switch, carrying supply to the switch and switched hot back to the light."},
{"t": "IC-rated luminaire", "d": "A recessed luminaire listed for direct contact with thermal insulation."},
],
"apply": "Draw a complete wiring diagram for one switching arrangement you would actually install: a three-way stair circuit, or a room with switches at two doors. Show every cable, conductor color, splice and terminal, including grounds and the neutral at each switch box. Save it to your portfolio.",
"practice": [
{"task": "In a three-way circuit, which terminal of the first switch connects to the incoming hot?", "answer": "The common terminal (usually the darker screw)."},
{"task": "How many four-way switches are needed to control one light from five locations?", "answer": "Three: two three-way switches at the ends and three four-way switches between them."},
{"task": "Why does the NEC require a neutral at most switch boxes that control lighting?", "answer": "Electronic controls such as occupancy sensors, timers and smart switches need a neutral to operate. Without one, installers were tempted to use the equipment grounding conductor, which put current on the grounding system."},
],
"quiz": [
{"q": "Which conductor must a switch interrupt?", "choices": ["The ungrounded (hot) conductor", "The grounded (neutral) conductor", "The equipment grounding conductor", "Both hot and neutral always"], "answer": 0, "explanation": "Switching the hot leaves the fixture de-energized when off."},
{"q": "What should a ceiling fan be mounted on?", "choices": ["A box listed for fan support", "Any plastic light box", "Drywall anchors only", "A switch box"], "answer": 0, "explanation": "Fan movement can pull out an ordinary box; boxes must be listed for fan support."},
{"q": "A recessed light will be covered with attic insulation. What rating does it need?", "choices": ["IC-rated", "Wet-location rated only", "Non-IC with no clearance", "Any rating works"], "answer": 0, "explanation": "IC-rated luminaires are listed for direct contact with insulation."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["U.S. Department of Energy: Lighting choices to save you money", "https://www.energy.gov/energysaver/lighting-choices-save-you-money"],
["ENERGY STAR: Light bulbs and fixtures", "https://www.energystar.gov/products/light_bulbs"],
],
},
{
"title": "From rough-in to final: running a residential job",
"objective": "Sequence a residential wiring job from plans and permit through rough-in, makeup, inspection, trim-out and final testing, and document the work so it passes inspection.",
"content": """Knowing the rules is half the trade. The other half is running a job: doing things in the right order, so nothing gets buried before it is inspected and the last day is not a scramble.

1. Plans, scope and permit. Read the drawings or walk the space with the customer. Electrical plans use standard symbols for receptacles, switches, lights, panels and special outlets; a legend explains them. Confirm locations for appliances, equipment and anything the plans do not show (smart doorbell, under-cabinet lights, a future EV charger). Pull the permit before starting; many jurisdictions require a licensed contractor to pull it.

2. Layout. Walk the framing and mark every box location on the studs, often with the box itself and a marker or paint. Common heights are conventions rather than code: receptacles often about 12 to 16 inches to the bottom or center, switches about 44 to 48 inches. In accessible designs, controls must be within reach ranges that the ADA standards set (generally 15 to 48 inches above the floor for an unobstructed reach). Keep switches on the latch side of doors. Coordinate with other trades: plumbers, HVAC installers and framers all need the same spaces.

3. Setting boxes. Mount boxes so they will finish flush with the planned wall surface (check the drywall thickness), at the marked heights, with the right box type and size for box fill and support. Use fan-rated boxes where needed.

4. Drilling and pulling. Drill holes in the center of studs and joists where possible, staying within structural limits, and install nail plates where cables come within 1¼ inches of the face. Pull home runs from the panel location, then the runs between boxes. Leave enough cable at each box, and secure and support cables as the code requires. Label each home run with its circuit and room.

5. Makeup. Strip the cable sheath inside the box only to where it enters, splice equipment grounds together with a pigtail for each device, splice through-neutrals, and fold conductors neatly into the box. Use only listed wire connectors in combinations their packaging permits, and tighten connections to manufacturer instructions. Good makeup makes trim-out fast and inspection easy.

6. Rough-in inspection. Before insulation or drywall covers anything, the inspector checks boxes, cables, supports, protection, box fill, grounding and bonding, and that the circuits match the permit. Fix corrections promptly and reschedule. Never cover work that has not passed rough inspection.

7. After drywall: trim-out. Install receptacles, switches, plates, luminaires and fans; set the panel's breakers (AFCI, GFCI and dual-function where required); land circuits neatly in the panel; and write a complete, specific circuit directory.

8. Testing before you leave. With power on, and using safe procedures:
- Check every receptacle with a receptacle tester or meter for correct polarity, ground and voltage.
- Test every GFCI and AFCI with its test button and, for GFCIs, a GFCI tester.
- Operate every switch, three-way and four-way from every position.
- Check that the circuit directory matches reality by switching breakers off one at a time.
- Look for loose devices, crooked plates and gaps around boxes (the NEC limits gaps around boxes in walls).

9. Final inspection and closeout. The inspector checks the finished installation. Then hand the customer the paperwork: the permit card, a clear directory, product manuals and warranty information, and an explanation of GFCI and AFCI test buttons.

Professional habits that make a difference.
- Keep a clean job: sweep, remove scraps, protect floors.
- Communicate: tell the customer or general contractor when power will be off.
- Take photos of every wall before drywall, with a tape measure in the frame. They are invaluable for future service.
- Respect other trades' work: do not cut their pipes or ducts to fit your cable.

Remodel and old work. Existing homes add challenges: fishing cables through closed walls, cutting in "old work" boxes, finding where old circuits go, dealing with ungrounded wiring and checking whether existing circuits can carry new loads. Extending or modifying circuits can trigger current AFCI and GFCI requirements. Older wiring types (knob-and-tube, cloth-covered cable, aluminum branch circuits) need careful assessment and sometimes replacement. Permits are still required for most remodel electrical work.""",
"example": """Show me: a rough-in day plan for a kitchen remodel.

Morning:
- Review the plan and the 2023 NEC requirements with the lead electrician: two 20-A small-appliance circuits, a dedicated circuit for the dishwasher, the disposal, the microwave and the refrigerator (per the manufacturer's instructions), the range circuit, and the lighting circuit.
- Mark box locations: countertop receptacles at the spacing the code requires, switch boxes at 46 inches on the latch side of the doorway, under-cabinet lighting supply points.
- Confirm the window and the sink location with the plumber so receptacles are placed correctly around them.

Afternoon:
- Drill and pull home runs, labeled "SA-1," "SA-2," "DW," "DISP," "MW," "REF," "RANGE," "LTG."
- Install nail plates where cables are close to the stud faces.
- Make up the ground splices and pigtails in every box.
- Take photos of every wall with a tape measure in view.
- Call in the rough-in inspection for the next morning, before insulation.""",
"terms": [
{"t": "Rough-in", "d": "The stage of a job when boxes are set and cables or raceways installed before walls are closed."},
{"t": "Makeup", "d": "Preparing conductors in boxes: stripping, splicing grounds and neutrals, and folding conductors for trim-out."},
{"t": "Trim-out", "d": "Installing devices, plates, luminaires and breakers after walls are finished."},
{"t": "Home run", "d": "The cable or conductors running from the first outlet of a circuit back to the panel."},
{"t": "Circuit directory", "d": "The panel schedule identifying each circuit by its specific purpose, as the NEC requires."},
],
"apply": "Write a step-by-step job plan for wiring a small room addition (one bedroom with a closet), from permit to final inspection. List the inspections, the tests you would run before final, and the documents you would hand the customer. Save it to your portfolio.",
"practice": [
{"task": "Why must the rough-in inspection happen before insulation and drywall?", "answer": "Because the inspector must see the boxes, cables, supports, protection and grounding. Once walls are closed, problems are hidden and costly to fix."},
{"task": "Name three tests to run during trim-out before calling for final inspection.", "answer": "Any three of: receptacle polarity and ground test, GFCI test with the button and a tester, AFCI test, operation of all switches including three- and four-way from every position, voltage checks, and verifying the circuit directory breaker by breaker."},
{"task": "Why take photos of walls before drywall?", "answer": "They show exactly where cables, boxes and nail plates are, helping future service, remodels and troubleshooting and preventing nails or saws from hitting cables."},
],
"quiz": [
{"q": "What should happen before insulation or drywall covers new wiring?", "choices": ["The rough-in inspection must pass", "The final inspection", "Trim-out of all devices", "The customer's walkthrough only"], "answer": 0, "explanation": "Work must not be covered until the rough-in inspection is approved."},
{"q": "Where do switches usually go relative to a door?", "choices": ["On the latch side", "On the hinge side", "Behind the door when open", "Above the door frame"], "answer": 0, "explanation": "Switches on the latch side are reachable as the door opens."},
{"q": "What should a circuit directory say?", "choices": ["Each circuit's specific purpose or location", "Only circuit numbers", "The installer's name only", "Nothing; directories are optional"], "answer": 0, "explanation": "The NEC requires circuits to be legibly identified by specific purpose or use."},
],
"sources": [
["U.S. Access Board: ADA Accessibility Standards", "https://www.access-board.gov/ada/"],
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["International Code Council: Building safety and permits", "https://www.iccsafe.org/"],
],
},
{
"title": "Commercial work and conduit bending",
"objective": "Describe common features of commercial electrical systems and calculate 90-degree stubs, offsets and saddles in EMT using take-up, multipliers and shrink.",
"content": """Commercial and industrial work looks different from residential: more conduit, three-phase panels, higher voltages and bigger teams. The same principles apply, with more emphasis on planning, coordination and precise raceway work.

Commercial systems at a glance.
- Service and distribution: switchboards feed panelboards; dry-type transformers often step 480 V down to 208Y/120 V for receptacles and small loads.
- Lighting: in many buildings, lighting runs on 277 V from a 480Y/277-V system, with lighting controls required by energy codes (occupancy sensors, daylight controls, time scheduling).
- Raceways: EMT is the workhorse indoors; MC cable is common in walls and ceilings where permitted; rigid conduit and PVC underground and outdoors.
- Life safety: emergency lighting and exit signs (often battery units or a central emergency system with automatic transfer), fire alarm systems (usually installed by fire alarm specialists but powered and coordinated by electricians), and egress lighting.
- Documentation: electrical sheets in the construction drawings (one-line diagrams, panel schedules, lighting plans, power plans, details), specifications, submittals (product data the engineer approves) and requests for information (RFIs) when something is unclear.
- Teams: a foreman runs the crew; a project manager handles schedules and money; the general contractor coordinates all trades.

Why bending matters. Conduit must reach boxes and equipment cleanly, run parallel and neat, and keep bends within limits (no more than 360 degrees between pull points). A good bender saves fittings and time, and neat runs are a point of pride in the trade. Hand benders are used for EMT up to about 1¼ inch; larger sizes use mechanical, hydraulic or electric benders.

The 90-degree stub. A stub-up is a 90-degree bend that turns conduit up from the floor or out from a wall to a set height. The bender's shape adds length, so you subtract the take-up (also called deduct) from the desired stub height when marking. Common hand-bender take-up values (check your bender's markings):
- ½-inch EMT: 5 inches
- ¾-inch EMT: 6 inches
- 1-inch EMT: 8 inches
For a 12-inch stub in ½-inch EMT, mark at 12 − 5 = 7 inches from the end, line the mark up with the bender's arrow, and bend to 90 degrees.

Offsets. An offset is two equal bends in opposite directions that move the conduit over an obstruction or into a box. The distance between the two bend marks depends on the angle, using a multiplier (the cosecant of the angle):
- 10 degrees: multiplier 6.0
- 22½ degrees: 2.6
- 30 degrees: 2.0
- 45 degrees: 1.4
- 60 degrees: 1.2
Distance between marks = offset depth × multiplier.
Offsets also use up a little length, called shrink. The conduit gets shorter by about this much per inch of offset depth:
- 10 degrees: 1/16 inch
- 22½ degrees: 3/16 inch
- 30 degrees: 1/4 inch
- 45 degrees: 3/8 inch
- 60 degrees: 1/2 inch
Smaller angles make gentler offsets that are easier to pull wire through but take more length; 30 degrees is a common choice because the multiplier (2) is easy.

Saddles. A three-point saddle crosses a pipe or obstruction with three bends: a center bend (commonly 45 degrees) and two outer bends (22½ degrees each). With the common 45/22½ method, the outer marks are placed about 2.5 times the obstruction height on each side of the center mark, and the shrink is about 3/16 inch per inch of saddle height. A four-point saddle is two offsets back to back for wider obstructions.

Good bending habits.
- Measure twice, and mark clearly around the conduit.
- Keep the conduit and bender on a flat, firm surface, and use foot pressure on the bender's heel.
- Check for dog legs (bends not in the same plane) by laying the conduit on the floor.
- Ream cut ends to remove sharp edges that strip insulation; this is a code requirement for raceway ends, not just neatness.

Coordination in commercial work. Above a commercial ceiling, ducts, sprinkler pipes, plumbing, cable trays and conduit all compete for space. Building information models (BIM) and coordination meetings help. Install supports and keep raceways off ceiling grid wires, which are for the ceiling, not for conduit (unless the system is designed and listed for it).""",
"example": """Show me: an offset into a box.

A run of ½-inch EMT along a wall must rise 4 inches to enter a surface box. The electrician chooses 30-degree bends.

Distance between bends: 4 × 2.0 = 8 inches.
Shrink: 4 inches × 1/4 inch per inch = 1 inch.

The box is 40 inches from the end of the last coupling. To have the offset finish just before the box, the electrician wants the second bend about 6 inches before the box: at 34 inches. Adding shrink, the second mark goes at 34 + 1 = 35 inches from the end, and the first mark 8 inches before that, at 27 inches.

Bend 30 degrees at the first mark, rotate the conduit 180 degrees, bend 30 degrees at the second mark, and check that the conduit is straight and the offset measures 4 inches.""",
"terms": [
{"t": "Take-up (deduct)", "d": "The amount subtracted from the desired stub height when marking a 90-degree bend, set by the bender size."},
{"t": "Offset", "d": "Two equal bends in opposite directions that shift the conduit's path around an obstruction."},
{"t": "Multiplier", "d": "The number (cosecant of the bend angle) that, times the offset depth, gives the distance between offset bends."},
{"t": "Shrink", "d": "The length lost when making offsets and saddles, added when marking to keep the bend in the right place."},
{"t": "Three-point saddle", "d": "A center bend with two outer bends that carries a raceway over an obstruction."},
],
"apply": "Using the tables in this lesson, calculate the marks for three bends: a 10-inch stub in ¾-inch EMT, a 6-inch offset at 30 degrees, and a three-point saddle over a 3-inch pipe using 45 and 22½ degrees. If you have access to a bender and scrap EMT under supervision, practice them. Save your calculations to your portfolio.",
"practice": [
{"task": "What are the marks for a 15-inch stub using ½-inch EMT (take-up 5 inches)?", "answer": "15 − 5 = 10 inches from the end of the conduit."},
{"task": "Find the distance between bends and the shrink for a 5-inch offset using 45-degree bends.", "answer": "Distance = 5 × 1.4 = 7 inches. Shrink = 5 × 3/8 = 1⅞ inches."},
{"task": "Why must conduit ends be reamed after cutting?", "answer": "Cutting leaves sharp burrs that can cut conductor insulation during pulling; the NEC requires raceway ends to be reamed to remove rough edges."},
],
"quiz": [
{"q": "What is the multiplier for a 30-degree offset?", "choices": ["2.0", "1.4", "2.6", "6.0"], "answer": 0, "explanation": "For 30 degrees the multiplier is 2.0."},
{"q": "What is the maximum total of bends allowed between pull points in a conduit run?", "choices": ["360 degrees", "180 degrees", "270 degrees", "450 degrees"], "answer": 0, "explanation": "The equivalent of four quarter bends, 360 degrees, is the maximum."},
{"q": "On many commercial buildings, what voltage commonly supplies lighting?", "choices": ["277 V", "24 V", "600 V", "12 V"], "answer": 0, "explanation": "480Y/277-V systems commonly supply lighting at 277 V."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["NFPA 101: Life Safety Code", "https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101"],
["U.S. Department of Energy: Building Energy Codes Program", "https://www.energycodes.gov/"],
],
},
{
"title": "Motors, air conditioners and appliances",
"objective": "Identify the parts of a motor branch circuit, size overload protection from the nameplate, use MCA and MOCP for HVAC equipment, and apply disconnect-in-sight and appliance circuit rules.",
"content": """Motors and appliances follow special rules because they behave differently from lights and receptacles: motors draw high starting current, run for long periods, and can overheat if stalled. The NEC's Article 430 covers motors, Article 440 air-conditioning and refrigeration equipment, and Article 422 appliances.

The parts of a motor circuit. A complete motor branch circuit has several separate functions. Some devices perform more than one:
- A disconnecting means, to isolate the motor and controller for safe work.
- Branch-circuit short-circuit and ground-fault protection (breaker or fuses), sized to allow the starting current.
- A motor controller (starter or contactor) that starts and stops the motor.
- Motor overload protection, which protects the motor and conductors from overheating during running overloads or a stall.
- Branch-circuit conductors.
Understanding that short-circuit protection and overload protection are different jobs, sized differently, is the key to motor questions.

Tables versus nameplate. For most general motor applications, the NEC requires using its full-load current tables (not the nameplate) to size conductors, short-circuit and ground-fault protection, and disconnects. Overload protection, however, is based on the motor's nameplate full-load current. On exams, a common trap is a question that gives both numbers.

Conductors for a single motor. Branch-circuit conductors for a single continuous-duty motor must have an ampacity of at least 125 percent of the motor's full-load current from the tables.

Overload protection. For a typical continuous-duty motor protected by a separate overload device, the device is generally sized at no more than 125 percent of the nameplate full-load current for motors with a service factor of 1.15 or more or a marked temperature rise of 40°C or less, and no more than 115 percent for other motors. Many motors also have built-in thermal protectors.

Short-circuit and ground-fault protection. Because starting current is high, the NEC allows motor branch-circuit protection to be much larger than the running current, set as a percentage of full-load current by device type in its motor table (inverse-time breakers and time-delay fuses have different maximums). This is why a motor circuit may have a breaker larger than the conductor's ampacity would normally allow: the overload device protects the conductors from overload, and the breaker handles faults.

Disconnecting means in sight. A motor's disconnect must generally be in sight from the controller and from the motor and its driven machinery. In the NEC, "in sight from" means visible and not more than 50 feet away. Where a disconnect cannot be in sight, some cases permit a disconnect that can be locked in the open position. The point is safety: a worker on the machine can see that the disconnect is open, or keep it locked.

Air conditioners and heat pumps (Article 440). Hermetic refrigerant compressors are sized differently from ordinary motors. The equipment's nameplate gives two key numbers:
- MCA (minimum circuit ampacity): use it to size the branch-circuit conductors.
- MOCP (maximum overcurrent protection), sometimes listed as maximum fuse or breaker size: the overcurrent device must not exceed this value.
Choose a conductor with at least the MCA and a breaker or fuse no larger than the MOCP (and of the type the nameplate allows, such as "HACR" breakers or time-delay fuses). Outdoor units need a disconnect within sight and readily accessible, and a service receptacle is required within 25 feet of HVAC equipment on rooftops and in attics and crawl spaces in many cases.

Appliances (Article 422).
- Fixed storage water heaters (120 gallons or less) are treated as continuous loads: the branch circuit is rated at least 125 percent of the nameplate. A 4,500-W, 240-V water heater draws 18.75 A; 125 percent is 23.4 A, so a 25-A or 30-A circuit with suitable conductors is used (commonly 10 AWG on 30 A).
- Ranges and dryers: new installations use four-wire circuits (two hots, neutral and a separate equipment grounding conductor). Older three-wire connections that used the neutral to ground the frame are allowed to remain only for existing branch circuits. Never add a new three-wire range or dryer circuit.
- Dishwashers, disposals and other built-ins: follow the nameplate and instructions; many need GFCI protection under recent editions.
- Every appliance needs a disconnecting means. For cord-and-plug-connected appliances, an accessible plug and receptacle often serve this purpose; for hard-wired appliances, a breaker that can be locked or a local switch is required depending on the rating and location.

Reading nameplates carefully. Nameplates give voltage, phase, amperes or watts, MCA and MOCP for HVAC equipment, and sometimes required overcurrent device types. Read the installation instructions too: they may require a dedicated circuit, a specific breaker type or a particular conductor material. Equipment installed contrary to its listing and instructions violates the NEC.""",
"example": """Show me: wiring a new heat pump condenser.

Nameplate: 208/230 V, single-phase, MCA 25.6 A, MOCP 40 A, "Max fuse or HACR breaker 40 A."

1. Conductor: at least 25.6 A of ampacity. Copper 10 AWG is a common choice (check its ampacity in the right temperature column for the terminals; the outdoor unit and breaker are rated 75°C). The small-conductor rule's 30-A limit for 10 AWG does not apply to air-conditioning equipment circuits sized under Article 440, which is why the code allows a larger breaker here.
2. Overcurrent device: no larger than 40 A, and an HACR-rated breaker or fuses as marked. The electrician selects a 40-A, two-pole HACR breaker (the panel's breakers carry this rating).
3. Disconnect: a fused or non-fused disconnect, readily accessible and within sight of the unit, mounted so it does not block the unit's service access.
4. Service receptacle: a GFCI-protected 120-V receptacle within the distance required (if not already present).
5. Raceway outdoors: liquidtight flexible conduit for the final connection to allow for vibration.
Every number traces back to the nameplate and the code articles for this equipment.""",
"terms": [
{"t": "Overload protection", "d": "A device that protects a motor and its conductors from overheating during running overloads, sized from the motor nameplate."},
{"t": "Full-load current (FLC) tables", "d": "NEC tables of motor currents used to size motor conductors, short-circuit protection and disconnects."},
{"t": "MCA", "d": "Minimum circuit ampacity on HVAC equipment nameplates, used to size branch-circuit conductors."},
{"t": "MOCP", "d": "Maximum overcurrent protection on HVAC equipment nameplates; the breaker or fuse must not exceed it."},
{"t": "In sight from", "d": "NEC term meaning visible and not more than 50 feet away."},
],
"apply": "Find the nameplate of an air conditioner, heat pump or water heater (without opening anything). Record the voltage, MCA and MOCP (or watts). Choose a conductor size and an overcurrent device and explain each choice with the rules from this lesson. Save it to your portfolio.",
"practice": [
{"task": "A motor nameplate shows 20 A full-load current and a service factor of 1.15. What is the maximum separate overload setting under the general rule?", "answer": "125 percent of the nameplate: 20 × 1.25 = 25 A."},
{"task": "An AC unit's nameplate shows MCA 18 A and MOCP 30 A. What are the minimum conductor ampacity and maximum breaker size?", "answer": "Conductors with at least 18 A ampacity, and a breaker (of the type marked, such as HACR) no larger than 30 A."},
{"task": "A disconnect for a pump motor is 70 feet away and around a corner. Does it meet the \"in sight from\" rule?", "answer": "No. In sight from means visible and not more than 50 feet away; this disconnect is too far and not visible. Another disconnect or an allowed lockable arrangement is needed."},
],
"quiz": [
{"q": "Which nameplate value sizes HVAC branch-circuit conductors?", "choices": ["MCA", "MOCP", "Compressor RLA only", "The unit's weight"], "answer": 0, "explanation": "Conductors are sized from the minimum circuit ampacity."},
{"q": "For most motors, what sizes the overload protection?", "choices": ["The nameplate full-load current", "The NEC table full-load current", "The breaker size", "The conductor's insulation color"], "answer": 0, "explanation": "Overloads are based on the nameplate; tables are used for conductors and short-circuit protection."},
{"q": "How should a new electric range circuit be wired?", "choices": ["Four-wire: two hots, neutral and equipment ground", "Three-wire with the neutral bonded to the frame", "Two-wire with no neutral", "Any method the homeowner prefers"], "answer": 0, "explanation": "New range and dryer circuits require a separate equipment grounding conductor."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["U.S. Department of Energy: Heat pump systems", "https://www.energy.gov/energysaver/heat-pump-systems"],
["U.S. Department of Energy: Energy Saver", "https://www.energy.gov/energysaver/energy-saver"],
],
},
],
}
