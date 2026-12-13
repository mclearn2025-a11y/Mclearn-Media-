UNIT = {
"title": "Materials, protection and the service",
"summary": "The parts every installation is built from and the rules that protect people and property: conductors, insulation and ampacity; cables, raceways and boxes; grounding and bonding; overcurrent, ground-fault and arc-fault protection; and the residential service and panelboard.",
"lessons": [
{
"title": "Conductors, insulation and ampacity",
"objective": "Identify conductor types, insulation markings and color rules, and explain the factors that set a conductor's ampacity, including temperature ratings, terminations, continuous loads and the small-conductor rule.",
"content": """A conductor is only as good as the size, material and insulation chosen for it. Get those right and the wire will run cool for decades. Get them wrong and it can overheat inside a wall where nobody sees it.

Materials. Most building wire is copper. Aluminum is lighter and cheaper and is common for larger feeders and service conductors. Aluminum has higher resistance and expands more with heat, so it must be larger than copper for the same current and must be terminated only on devices and lugs listed for aluminum (marked AL or AL/CU), with the manufacturer's instructions and torque followed exactly. Many old fires blamed on "aluminum wiring" came from small branch-circuit aluminum on devices not made for it.

Solid and stranded. Small conductors (14 and 12 AWG) are often solid. Larger conductors, and conductors in raceways that must be pulled around bends, are usually stranded for flexibility.

Insulation types. Building wire is marked on its insulation with letters that describe it. The common letters:
- T: thermoplastic insulation.
- H: rated for higher heat (75°C); HH: 90°C.
- W: suitable for wet locations.
- N: a nylon outer jacket that resists abrasion and chemicals.
- X: cross-linked polymer insulation (as in XHHW).
- -2: rated 90°C in wet as well as dry locations (as in THWN-2).
THHN/THWN-2 is the most common single conductor in conduit. Nonmetallic-sheathed cable (type NM-B, often called by the brand name Romex) contains conductors rated 90°C, but the NEC limits its ampacity to the 60°C column, so it is sized like 60°C wire.

Color rules. The NEC sets colors for two kinds of conductors:
- The grounded conductor (usually the neutral) is white, gray, or has three continuous white or gray stripes; larger sizes may be re-identified at terminations.
- The equipment grounding conductor is bare, green, or green with yellow stripes.
Ungrounded ("hot") conductors may be any other color. Common conventions are black and red for 120/240-V residential circuits, black, red and blue for 208Y/120-V systems, and brown, orange and yellow for 480Y/277-V systems. Where a building has more than one system voltage, the NEC requires ungrounded conductors to be identified by phase and system, with the method posted at each panel. Never use a white or green wire as a hot conductor except where the code specifically permits re-identification (for example, a white wire in a cable used as a switch loop and re-marked).

Ampacity. Ampacity is the maximum current a conductor can carry continuously under its conditions of use without exceeding its temperature rating. It is not one number per wire size. It depends on:
- Size and material (copper or aluminum).
- Insulation temperature rating (60°C, 75°C or 90°C).
- Ambient temperature: hot attics and sunny rooftops reduce ampacity through correction factors.
- How many current-carrying conductors share a raceway or cable bundle: more than three requires adjustment (derating) factors, because they heat each other.
- Termination temperature ratings: a conductor's usable ampacity is limited by the lowest temperature rating of anything it connects to. Equipment for circuits of 100 amperes or less, or with 14 through 1 AWG conductors, is generally treated as 60°C unless listed and marked for 75°C. Most modern breakers and panels are rated 75°C.
Ampacity values come from the NEC's ampacity tables (Article 310). Learn to read the table columns and apply corrections and adjustments in the right order: start with the right temperature column, apply correction and adjustment factors (often you may start from the 90°C column for this when the insulation is rated 90°C), then make sure the result does not exceed the ampacity allowed by the termination temperature.

The small-conductor rule. For the most common sizes, the NEC limits the overcurrent protection regardless of what the table shows (with some exceptions for motors and other specific equipment):
- 14 AWG copper: 15 amperes
- 12 AWG copper: 20 amperes
- 10 AWG copper: 30 amperes
- 12 AWG aluminum: 15 amperes; 10 AWG aluminum: 25 amperes
This is why a 20-amp breaker on 14 AWG wire is a code violation and a fire risk.

Continuous loads. A continuous load is one expected to run at maximum current for three hours or more, such as store lighting, a water heater or an EV charger. Unless the equipment is listed for 100 percent operation, the branch circuit's conductors and overcurrent device must be sized for at least 125 percent of the continuous load plus 100 percent of the noncontinuous load. A 16-A continuous load therefore needs at least a 20-A circuit (16 × 1.25 = 20).

Protecting conductors physically. Ampacity is about heat; conductors also need protection from damage: bushings where conductors enter metal boxes, nail plates where cables pass near stud faces, and sleeves or raceways where cables could be hit.""",
"example": """Show me: sizing for a continuous load.

A shop has a 240-V heater that draws 22 A and runs for hours at a time (continuous). Copper THHN conductors in EMT; breaker and terminals rated 75°C; three current-carrying conductors in the raceway; normal ambient temperature.

1. Continuous load: 22 × 1.25 = 27.5 A minimum. Next standard breaker size: 30 A.
2. Conductor: it must have at least 27.5 A of ampacity and be protected by the 30-A breaker. 10 AWG copper is permitted on a 30-A overcurrent device by the small-conductor rule, and its 75°C table ampacity is well above 27.5 A.
3. Terminations: the 75°C ratings on breaker and heater allow use of the 75°C column.
4. No correction or adjustment is needed (normal ambient, three conductors).
Result: 10 AWG copper on a 30-A, two-pole breaker. If the run were long, the electrician would also check voltage drop (Unit 2) and upsize if needed.""",
"terms": [
{"t": "Ampacity", "d": "The maximum current a conductor can carry continuously under its conditions of use without exceeding its temperature rating."},
{"t": "Grounded conductor", "d": "A system conductor intentionally connected to earth, usually the neutral; identified by white or gray."},
{"t": "Equipment grounding conductor (EGC)", "d": "The bare, green or green-and-yellow conductor that connects metal parts of equipment to the grounding system and carries fault current."},
{"t": "Continuous load", "d": "A load whose maximum current is expected to continue for three hours or more; circuits are sized at 125 percent of it."},
{"t": "Adjustment factor", "d": "A reduction of ampacity applied when more than three current-carrying conductors are bundled together."},
],
"apply": "Look at the printing on a piece of cable or building wire (scrap or at a store). Record the type letters, size, conductor material, voltage rating and temperature rating, and explain in your own words what each marking means. Then, for a 13-A continuous load, write the minimum breaker size and conductor size and show your math. Save it to your portfolio.",
"practice": [
{"task": "What does the marking THWN-2 tell you about a conductor?", "answer": "Thermoplastic insulation (T), heat-resistant (H), suitable for wet locations (W), nylon jacket (N), and rated 90°C in wet and dry locations (-2)."},
{"task": "A circuit feeds 12 A of continuous lighting and 4 A of noncontinuous load. What is the minimum overcurrent device rating before rounding up?", "answer": "(12 × 1.25) + 4 = 15 + 4 = 19 A, so the next standard size is a 20-A device."},
{"task": "Why might a 90°C-rated conductor be limited to its 75°C or 60°C ampacity?", "answer": "Because the breaker, panel or equipment terminals it connects to are rated only 75°C or 60°C, and the conductor's usable ampacity is limited by the lowest temperature rating in the circuit."},
],
"quiz": [
{"q": "What is the largest overcurrent protection generally allowed for 12 AWG copper branch-circuit conductors?", "choices": ["20 amperes", "15 amperes", "25 amperes", "30 amperes"], "answer": 0, "explanation": "The small-conductor rule limits 12 AWG copper to 20 A in most applications."},
{"q": "Which color identifies an equipment grounding conductor?", "choices": ["Green, green with yellow stripes, or bare", "White or gray", "Orange", "Red"], "answer": 0, "explanation": "Equipment grounding conductors are bare, green or green with yellow stripes."},
{"q": "A load runs at full current for four hours at a time. How is it treated?", "choices": ["As a continuous load, sized at 125 percent", "As a noncontinuous load", "As a motor load at 250 percent", "It needs no special sizing"], "answer": 0, "explanation": "Three hours or more makes a load continuous."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["U.S. Consumer Product Safety Commission", "https://www.cpsc.gov/"],
["Electrical Safety Foundation (ESFi): Home electrical safety", "https://www.esfi.org/"],
],
},
{
"title": "Cables, raceways and boxes",
"objective": "Choose an appropriate wiring method for a location, describe how cables are supported and protected, and calculate box fill and conduit fill limits.",
"content": """A wiring method is the system that carries and protects conductors from the panel to the outlet. The NEC devotes Chapter 3 to them. Choosing the right method for the location is one of the first decisions on every job.

Cable wiring methods.
- Nonmetallic-sheathed cable (NM-B): the standard for most dwellings and some other wood-frame buildings. Dry locations only, protected from physical damage, and limited in the types of buildings where it may be used. It must be secured near boxes and at regular intervals along its run, and its sheath must enter the box. Commonly secured within 12 inches of a box and at intervals not exceeding 4½ feet, though some boxes and situations have different rules.
- Underground feeder cable (UF): similar but rated for wet locations and direct burial at the depths the code requires.
- Armored cable (AC) and metal-clad cable (MC): conductors inside a flexible metal armor. Common in commercial work where the building type does not allow NM. MC usually has its own equipment grounding conductor; some types use the armor with a bonding strip as part of the ground path. Follow the listing.
- Service-entrance cable (SE) and other special cables for their listed uses.

Raceway wiring methods. A raceway is an enclosed channel through which conductors are pulled:
- Electrical metallic tubing (EMT): thin-wall steel, common indoors in commercial work, joined with set-screw or compression fittings, and permitted as an equipment grounding conductor.
- Rigid metal conduit (RMC) and intermediate metal conduit (IMC): heavy, threaded, used where damage is likely and in many outdoor and hazardous locations.
- Rigid PVC conduit (Schedule 40 and the thicker Schedule 80 for areas subject to damage): nonmetallic, used underground and in wet and corrosive places. Needs a separate equipment grounding conductor, and expansion fittings on long runs exposed to temperature changes.
- Flexible metal conduit (FMC) and liquidtight flexible conduit (LFMC and LFNC): short connections to motors and equipment that vibrate or need adjustment.
- Electrical nonmetallic tubing (ENT): flexible corrugated plastic for certain concealed uses.
Raceway rules you will use constantly: no more than the equivalent of four quarter bends (360 degrees total) between pull points, raceways complete before conductors are pulled, proper support intervals, and bushings or fittings to protect conductors at ends.

Protecting cables in framing. Where cables run through holes in wood studs or joists, the edge of the hole should be at least 1¼ inches from the nearest edge of the framing; if it is closer, a steel plate (nail plate) at least 1/16 inch thick must cover the area so drywall screws and nails cannot reach the cable. Cables run in notches need similar protection. Bored holes and notches in structural members must also meet building code limits, so check with the framer or inspector before cutting load-bearing members.

Boxes. Every splice, switch and receptacle goes in a box (or a listed device or fitting that serves as one), and every box must remain accessible. Boxes protect splices, contain arcs and support devices. Key rules:
- Box fill: a box must have enough volume for its conductors, devices and fittings. The NEC assigns a volume allowance for each conductor size: for example, 2.0 cubic inches for 14 AWG, 2.25 for 12 AWG and 2.5 for 10 AWG.
- How to count: each insulated conductor entering and ending or spliced in the box counts once; a conductor passing through without a splice counts once; all equipment grounding conductors together count once (at the largest size); each device yoke (receptacle or switch) counts twice (at the largest conductor connected to it); internal cable clamps together count once; each fixture stud or hickey counts once.
- Free conductor length: leave at least 6 inches of free conductor at each box, with at least 3 inches extending outside the box opening for most boxes, so devices can be connected safely.
- Boxes in walls must be set so they are flush or only slightly set back from the finished surface, as the code specifies for combustible and noncombustible finishes.

Conduit fill. Conductors pulled into a raceway must not take more than a set share of its cross-section, so they can be pulled without damage and can cool. Chapter 9 of the NEC sets the percentages: 53 percent for one conductor, 31 percent for two, and 40 percent for three or more. Annex C of the NEC gives ready-made tables showing how many conductors of a given size and type fit in each raceway size. For a mix of sizes, add the area of each conductor from the Chapter 9 conductor tables and compare with 40 percent of the raceway's area.

Underground. Cables and raceways underground must be buried at minimum cover depths that depend on the wiring method, location and circuit. The NEC's burial depth table is a common exam lookup. Call 811 before digging, every time, so utilities can mark their lines.""",
"example": """Show me: box fill for a receptacle box.

A single-gang box marked 18 cubic inches will hold: two 12/2 NM cables with ground (one in, one out), one duplex receptacle, and the box has no internal clamps.

Count:
- Insulated conductors: 2 cables × 2 conductors = 4
- Equipment grounding conductors (all together): 1
- Receptacle yoke: 2
Total: 7 volume allowances at 12 AWG.
Required volume: 7 × 2.25 = 15.75 cubic inches.
The box is 18 cubic inches, so it is large enough.

What if a third 12/2 cable is added? 6 + 1 + 2 = 9 allowances × 2.25 = 20.25 cubic inches, more than 18. The electrician would need a larger box (for example, a deeper or two-gang box).""",
"terms": [
{"t": "Wiring method", "d": "A recognized system for running and protecting conductors, such as NM cable, MC cable or EMT."},
{"t": "Raceway", "d": "An enclosed channel, such as conduit or tubing, designed to hold conductors."},
{"t": "Box fill", "d": "The calculation that ensures a box has enough volume for its conductors, devices and fittings."},
{"t": "Conduit fill", "d": "The maximum share of a raceway's area that conductors may occupy: 53, 31 or 40 percent for one, two, or three or more conductors."},
{"t": "Nail plate", "d": "A steel plate at least 1/16 inch thick that protects cables in framing members closer than 1¼ inches to the edge."},
],
"apply": "For one room you know, choose a wiring method and justify it (dry or wet, exposed or concealed, building type). Then do a box fill calculation for its most crowded box, listing each item you counted. Save it to your portfolio.",
"practice": [
{"task": "How many 14 AWG volume allowances fit in a 16-cubic-inch box?", "answer": "16 / 2.0 = 8 allowances."},
{"task": "A box contains three 14/2 cables with ground, a single-pole switch and internal clamps. How many allowances, and what volume is required?", "answer": "Conductors 6 + grounds 1 + switch 2 + clamps 1 = 10 allowances; 10 × 2.0 = 20 cubic inches required."},
{"task": "Why does rigid PVC conduit need a separate equipment grounding conductor while EMT may not?", "answer": "PVC is nonmetallic and cannot carry fault current. EMT is a metal raceway the NEC permits to serve as an equipment grounding conductor when its fittings are properly made up."},
],
"quiz": [
{"q": "What is the maximum conduit fill for three or more conductors?", "choices": ["40 percent", "53 percent", "31 percent", "60 percent"], "answer": 0, "explanation": "Chapter 9 limits three or more conductors to 40 percent of the raceway area."},
{"q": "In a box fill calculation, how many allowances does a duplex receptacle count?", "choices": ["Two", "One", "Zero", "Four"], "answer": 0, "explanation": "Each device yoke counts as two volume allowances based on the largest conductor connected to it."},
{"q": "What protects a cable in a stud hole that is closer than 1¼ inches to the stud's edge?", "choices": ["A steel nail plate", "Electrical tape around the cable", "A larger hole", "A plastic grommet only"], "answer": 0, "explanation": "A steel plate at least 1/16 inch thick protects the cable from nails and screws."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["Call 811 before you dig (Common Ground Alliance)", "https://call811.com/"],
["OSHA: Electrical safety topics", "https://www.osha.gov/electrical"],
],
},
{
"title": "Grounding and bonding",
"objective": "Distinguish grounding from bonding and the grounded conductor from the equipment grounding conductor, trace a ground-fault current path, and explain why the earth alone cannot clear a fault.",
"content": """Grounding and bonding are the most misunderstood topics in the trade, and among the most important. When they are done right, a fault trips the breaker in a fraction of a second. When they are wrong, metal surfaces can stay energized and waiting for someone to touch them.

Two different jobs.
- Grounding means connecting the electrical system and equipment to the earth. Its purposes: to limit the voltage caused by lightning, utility line surges or accidental contact with higher-voltage lines, and to stabilize the system's voltage to earth during normal operation.
- Bonding means connecting metal parts together so they are at the same electrical potential and form a continuous, low-impedance path that can safely carry any fault current back to the source.
They work together, but they are not the same thing.

Three conductors with three different names. Learn these precisely:
- The grounded conductor is a circuit conductor intentionally connected to earth at the service, usually the neutral. It is white or gray, and it carries normal current.
- The equipment grounding conductor (EGC) is the bare or green conductor (or a metal raceway or cable armor that qualifies) that connects metal enclosures, boxes and equipment frames back to the service. It carries current only during a fault.
- The grounding electrode conductor (GEC) connects the service (or a separately derived system) to the grounding electrode system: the connection to earth.

The effective ground-fault current path. Picture a hot conductor rubbing through its insulation and touching a metal box. Fault current flows from the box, through the EGC, back to the service panel, through the main bonding jumper to the neutral, and back to the utility transformer. Because this path has very low impedance, the current is large, often hundreds or thousands of amperes, and the breaker trips almost instantly. The box is de-energized before anyone touches it. This path is the heart of electrical safety.

Why the earth is not the fault path. A ground rod might have 25 ohms of resistance to earth, or much more. If a 120-V fault had to return through the earth: I = 120 / 25 = 4.8 A. A 20-A breaker would never trip, and the metal would stay energized at a dangerous voltage. The NEC states plainly that the earth shall not be considered an effective ground-fault current path. Equipment must be bonded back to the source through conductors, not through dirt.

The main bonding jumper and the one-bond rule. At the service, and only there (and at separately derived systems such as a transformer's secondary), the neutral is connected to the equipment grounding system and enclosure through the main bonding jumper. Downstream of the service, in subpanels and equipment, the neutral and the equipment grounds must be kept separate:
- A subpanel gets a four-wire feeder (for 120/240 V: two hots, a neutral and an EGC).
- In the subpanel, the neutral bar is isolated from the enclosure (the bonding screw or strap is removed) and the EGCs land on a separate ground bar bonded to the enclosure.
If neutrals and grounds are tied together downstream, normal neutral current flows on the grounding conductors and metal parts. That can shock people and confuse ground-fault protection.

The grounding electrode system. At each building, the NEC requires all of certain electrodes that are present to be bonded together: metal underground water pipe in contact with earth for 10 feet or more (which must be supplemented by another electrode), a concrete-encased electrode (often called a Ufer ground: at least 20 feet of rebar or bare copper in a footing), a ground ring, and metal building frames that qualify. Where none of these is present, rods, pipes or plates are installed. A single rod, pipe or plate electrode must be supplemented by a second electrode unless it is shown to have a resistance to earth of 25 ohms or less; supplemental rods are spaced at least 6 feet apart. Rods are normally 8 feet long and driven fully into the earth.

Bonding other systems. Metal water piping, and gas piping as its rules and manufacturer instructions require (such as for corrugated stainless steel tubing, CSST), are bonded to the electrical system so they cannot become energized at a different voltage. An intersystem bonding termination near the service gives phone, cable TV and other communications systems a place to bond.

A common myth. "The ground wire is there to carry current to the earth when something goes wrong." Not quite: the EGC is there to carry fault current back to the source so the breaker trips. The connection to earth handles lightning and surges. Mixing up these two ideas leads to dangerous shortcuts, such as driving a ground rod at a piece of equipment instead of running an EGC.""",
"example": """Show me: diagnosing a subpanel mistake.

A homeowner complains of tingles when touching a metal sink in a garage workshop, fed from a subpanel.

The electrician (after lockout and testing procedures) finds the subpanel's neutral bar bonded to the enclosure with the green bonding screw still installed, and the feeder has only three wires (two hots and a neutral, no EGC).

What is happening: neutral current returning from workshop loads splits. Part goes back on the neutral, and part travels through the enclosure, metal conduit, bonded plumbing and other metal paths. Those metal parts carry current and can have voltage on them.

Fix: install a four-wire feeder with an equipment grounding conductor, remove the bonding screw so the neutral is isolated in the subpanel, land all equipment grounds on a ground bar bonded to the enclosure, and verify bonding of the metal piping. Then test: with loads running, there should be essentially no current on the grounding conductors.""",
"terms": [
{"t": "Grounding", "d": "Connecting the electrical system or equipment to the earth to limit voltages from lightning, surges and line contact."},
{"t": "Bonding", "d": "Connecting metal parts together to create electrical continuity and a low-impedance path for fault current."},
{"t": "Main bonding jumper", "d": "The connection at the service between the grounded (neutral) conductor and the equipment grounding system."},
{"t": "Grounding electrode conductor (GEC)", "d": "The conductor connecting the service or separately derived system to the grounding electrode system."},
{"t": "Effective ground-fault current path", "d": "A permanent, low-impedance conductive path that carries fault current back to the source so the overcurrent device opens."},
],
"apply": "Draw a simple one-line sketch of a house service and one subpanel. Label the grounded conductor, the EGCs, the main bonding jumper, the GEC and the grounding electrodes, and draw the path fault current takes when a hot conductor touches a metal box on a subpanel circuit. Save it to your portfolio.",
"practice": [
{"task": "A ground rod measures 50 ohms. If a 120-V fault had to return only through the earth, about how much current would flow? Would a 15-A breaker trip?", "answer": "I = 120 / 50 = 2.4 A. No; that is far below 15 A, so the breaker would not trip and the faulted metal would stay energized."},
{"task": "Where is the only place in a typical building's premises wiring that the neutral and equipment grounding conductors are connected together?", "answer": "At the service equipment, through the main bonding jumper (and at a separately derived system such as a transformer secondary)."},
{"task": "Name three electrodes that must be bonded together into the grounding electrode system if they are present at a building.", "answer": "Any three of: metal underground water pipe (10 feet or more in contact with earth), concrete-encased electrode, ground ring, qualifying metal building frame, rod and pipe electrodes, plate electrodes, other listed electrodes."},
],
"quiz": [
{"q": "What is the main purpose of the equipment grounding conductor?", "choices": ["To carry fault current back to the source so the breaker trips", "To carry normal neutral current", "To lower the electric bill", "To carry current into the earth during normal use"], "answer": 0, "explanation": "The EGC provides the low-impedance fault path that operates the overcurrent device."},
{"q": "In a subpanel fed from the main panel, how are neutrals and equipment grounds arranged?", "choices": ["Kept separate, with the neutral bar isolated from the enclosure", "Bonded together on one bar", "Both connected to a new ground rod only", "Neutral connected to the enclosure, grounds isolated"], "answer": 0, "explanation": "Neutral-to-ground bonding happens only at the service (or a separately derived system)."},
{"q": "Why can't the earth serve as the effective ground-fault current path?", "choices": ["Its resistance is too high to let enough current flow to trip the breaker", "The earth carries no current at all", "It would trip the breaker too quickly", "Earth contact is not allowed by utilities"], "answer": 0, "explanation": "Earth resistance limits fault current to a few amperes, far below breaker trip levels."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["OSHA: Electrical safety topics", "https://www.osha.gov/electrical"],
["International Association of Electrical Inspectors (IAEI)", "https://www.iaei.org/"],
],
},
{
"title": "Overcurrent, ground-fault and arc-fault protection",
"objective": "Distinguish overloads, short circuits and ground faults, explain how breakers, fuses, GFCIs and AFCIs work, and identify what each one protects.",
"content": """Protective devices are the silent guards of every installation. Each kind watches for a different danger, and an electrician must know exactly what each one does and does not protect.

Three kinds of trouble.
- Overload: too much load on a circuit for too long, such as two heaters on one 15-A circuit. Current is moderately above the rating; conductors heat slowly.
- Short circuit: a hot conductor contacts another hot or the neutral with little resistance in between. Current jumps very high almost instantly.
- Ground fault: a hot conductor contacts a grounded metal part or the earth. If the fault path is good, current is high, like a short circuit; if it is through a person or damp material, current may be small but still deadly.

Circuit breakers. A standard thermal-magnetic breaker has two trip mechanisms:
- A thermal element (a bimetal strip) bends as it heats, tripping on sustained overloads. It responds slowly to small overloads and faster to larger ones (inverse time).
- A magnetic element trips instantly on the very high current of a short circuit or bolted ground fault.
Breakers can be reset after the cause is found. Never reset a breaker repeatedly without finding out why it tripped.

Fuses. A fuse has a metal link that melts and opens the circuit. Time-delay (dual-element) fuses ride through motor starting current but still open quickly on short circuits. A fuse must be replaced with one of the same type and rating. Never replace a fuse with a larger one, a penny or a piece of wire; doing so removes the protection and has caused deadly fires.

Ratings to know.
- Ampere rating: the current the device carries continuously without tripping (standard sizes include 15, 20, 25, 30, 35, 40, 45, 50, 60 and up).
- Voltage rating: must be at least the circuit voltage.
- Interrupting rating (AIC): the maximum fault current the device can safely interrupt. The NEC requires it to be at least the available fault current at its line terminals. A breaker asked to interrupt more than its rating can explode. Many residential breakers are rated 10,000 amperes; larger services and commercial buildings often need higher ratings. Available fault current is increasingly marked on commercial service equipment.

What overcurrent devices protect. Breakers and fuses protect conductors and equipment from overheating and limit damage during faults. They do not protect people from shock, because deadly shock current is far below their trip levels.

Ground-fault circuit interrupters (GFCIs). A GFCI protects people. It continuously compares the current leaving on the hot conductor with the current returning on the neutral. If they differ by more than a few thousandths of an ampere, some current is leaking through another path, maybe a person, and the GFCI opens the circuit in a fraction of a second. Class A GFCIs, the type used for personnel protection, trip at about 6 milliamperes (and are designed not to trip below about 4). Key facts:
- A GFCI does not need an equipment grounding conductor to protect people. The NEC permits a GFCI to replace an ungrounded two-wire receptacle in an older home when it is marked "No Equipment Ground" (and receptacles it feeds are marked "GFCI Protected" and "No Equipment Ground").
- GFCI protection can be provided by a GFCI receptacle (which can also protect receptacles downstream on its load terminals) or a GFCI breaker.
- The NEC lists where GFCI protection is required in dwelling units and other occupancies (for example bathrooms, kitchens, outdoors, garages, basements, laundry areas and near sinks). The list has grown with nearly every edition, so check your adopted edition.
- Press the TEST button monthly, or as the manufacturer recommends, to make sure it trips.

Arc-fault circuit interrupters (AFCIs). An AFCI protects against fires. It watches the current waveform for the signatures of dangerous arcing, such as a damaged cord or a loose connection arcing behind a wall, which can start a fire without ever drawing enough current to trip a regular breaker. The NEC requires AFCI protection for many 120-V, 15- and 20-A branch circuits in dwelling units (bedrooms, living areas, kitchens, laundry areas and more, depending on the edition), and for certain circuits when they are modified or extended. Combination-type AFCI breakers are the common way to provide it.

Dual-function devices. Breakers and receptacles that provide both GFCI and AFCI protection are available and save space.

Why a device trips. When something trips, think first:
- Breaker trips immediately on reset: probably a short circuit or ground fault. Find it before resetting again.
- Breaker trips after running a while: probably an overload. Check the load.
- GFCI trips: leakage, often moisture in an outdoor box, a failing appliance or damaged cord.
- AFCI trips: arcing, or sometimes a shared neutral or a neutral and ground mixed downstream, which the device can detect.
Unit 5 covers troubleshooting in detail.""",
"example": """Show me: choosing the right protection for a basement remodel.

A homeowner is finishing a basement with a bedroom, a family room and a bathroom (the jurisdiction uses the 2023 NEC).

- Branch-circuit overcurrent protection: 15-A or 20-A breakers matched to 14 AWG or 12 AWG copper conductors, to protect the wiring.
- AFCI protection: the bedroom and family room circuits need AFCI protection under the dwelling-unit requirements; the electrician uses combination AFCI breakers.
- GFCI protection: the bathroom receptacles need GFCI protection, and so do basement receptacles in unfinished areas; the electrician checks the 210.8 list for every location in the plan.
- Dual function: for the circuit that serves both a family room area and receptacles that also need GFCI protection, a dual-function breaker provides both.
- Interrupting rating: the new breakers are the type listed for the existing panel and carry an interrupting rating at least equal to the available fault current.
Each device has a specific job; none substitutes for another.""",
"terms": [
{"t": "Overload", "d": "Current above a circuit's rating for long enough to cause damaging heat, usually from too many loads."},
{"t": "Short circuit", "d": "An unintended low-resistance connection between conductors, causing very high current."},
{"t": "Interrupting rating", "d": "The highest fault current an overcurrent device can safely interrupt; it must meet or exceed the available fault current."},
{"t": "GFCI", "d": "A device that opens a circuit when current leaving and returning differs by about 6 mA (Class A), protecting people from shock."},
{"t": "AFCI", "d": "A device that detects dangerous arcing and opens the circuit to prevent electrical fires."},
],
"apply": "Walk through a home (yours or one you know) and make a table of every location that has, or should have, GFCI or AFCI protection under the edition your area uses. Note which are protected now and how (receptacle or breaker), and press the TEST button on each GFCI you can safely reach. Save the table to your portfolio.",
"practice": [
{"task": "A GFCI receptacle replaces a two-wire receptacle in a 1950s home with no equipment ground. What labels are required?", "answer": "The GFCI receptacle is marked \"No Equipment Ground\"; receptacles it protects downstream are marked \"GFCI Protected\" and \"No Equipment Ground\"."},
{"task": "Why can a loose connection start a fire without tripping a standard breaker?", "answer": "An arcing loose connection produces intense local heat while drawing normal or low current, below the breaker's trip level. An AFCI can detect the arcing signature."},
{"task": "A 20-A breaker trips immediately every time it is reset. What should you suspect and do?", "answer": "Suspect a short circuit or ground fault. Leave it off, lock it out, and find the fault (Unit 5 methods) before resetting."},
],
"quiz": [
{"q": "What does a GFCI compare to decide when to trip?", "choices": ["Current on the hot and neutral conductors", "Voltage between two hots", "The temperature of the wire", "The waveform of the arc"], "answer": 0, "explanation": "A GFCI trips when outgoing and returning current differ, meaning current is leaking elsewhere."},
{"q": "Which device is mainly designed to prevent electrical fires from arcing?", "choices": ["AFCI", "GFCI", "Time-delay fuse", "Surge protector"], "answer": 0, "explanation": "An AFCI detects arcing signatures that standard breakers miss."},
{"q": "What must a breaker's interrupting rating be compared with?", "choices": ["The available fault current where it is installed", "The normal load current", "The wire's insulation color", "The panel's paint color"], "answer": 0, "explanation": "The interrupting rating must be at least the available fault current at the line terminals."},
],
"sources": [
["U.S. Consumer Product Safety Commission", "https://www.cpsc.gov/"],
["Electrical Safety Foundation (ESFi): AFCI and GFCI resources", "https://www.esfi.org/"],
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
],
},
{
"title": "The residential service and panelboard",
"objective": "Trace power from the utility to the branch circuits through the service drop or lateral, meter, service disconnect and panelboard, and apply working-space and panel-location rules.",
"content": """The service is where the utility's system ends and the customer's begins. It is where the largest currents in a home flow and where most grounding and bonding rules come together, so it deserves careful study.

From the utility to the meter.
- Overhead service: the utility's service drop runs from the pole to the building. It attaches to the building and connects to the service-entrance conductors, which run down through a weatherhead and mast (or along the wall in cable) to the meter base. The mast and the attachment height must meet the NEC and the utility's clearance rules over roofs, yards and driveways.
- Underground service: the service lateral runs underground from the utility transformer or handhole to the meter base.
- Where the utility's equipment ends and the customer's begins is called the service point. Its location, plus meter location, sizes and installation details, are set by the utility's own service requirements (often a booklet on the utility's website). Read them before every service job; the inspector may approve your work and the utility can still refuse to connect it.

The meter. The meter base belongs to the customer's installation, but the meter belongs to the utility, and the utility seals it. Never cut a meter seal or pull a meter unless the utility authorizes you; in many places only the utility may do it. Pulling a meter under load can draw an arc. Service upgrades are scheduled with the utility so it can disconnect and reconnect.

The service disconnect. Every service needs a way to disconnect all ungrounded conductors from the building, at a readily accessible location nearest the point of entrance of the service conductors (outside or just inside). In most homes, the main breaker at the top of the panel is the service disconnect. Since the 2020 edition, the NEC requires one- and two-family dwellings to have an emergency disconnect at a readily accessible outdoor location, so firefighters can shut off power without entering; it can be the service disconnect itself if that is outdoors, or a separate marked device. Check what your edition and jurisdiction require.

Service size. The NEC requires at least a 100-ampere service for a one-family dwelling. Many new homes have 200-ampere services, and electrification (heat pumps, EV chargers, induction ranges) is pushing more homes to 200 A or more, or to load management devices that keep the total load within the service rating. The service size is chosen from a load calculation (Unit 6).

The panelboard. Inside a typical residential panel:
- Two hot bus bars, fed from the main breaker, alternate down the panel so each two-pole breaker gets both and supplies 240 V.
- A neutral bar for grounded conductors.
- A grounding bar (in the service panel, bonded to the neutral through the main bonding jumper).
- Breakers listed for that panel. Using breakers that are not listed or classified for the panel violates its listing.
- A circuit directory. The NEC requires every circuit to be legibly identified by its specific purpose or use, so anyone can find the right breaker. "Kitchen" is weaker than "Kitchen counter receptacles, left of sink."

Subpanels. A subpanel (another panelboard fed from the main panel by a feeder) gives more circuit spaces closer to the loads, such as in a garage or an addition. In a subpanel, the neutral bar is isolated from the enclosure and equipment grounds land on a separate bonded bar (Lesson 3). A detached building fed from the house needs its own grounding electrode system and, with modern editions, a four-wire feeder with an equipment grounding conductor.

Working space and location. Electrical equipment that may be serviced while energized needs clear working space so a worker can stand, move and escape:
- For typical residential panels (up to 150 V to ground, the most common condition), the space in front must be at least 3 feet deep, at least 30 inches wide (or the width of the equipment, if greater) and at least 6½ feet high (or the height of the equipment).
- The working space must be kept clear; it is not storage space.
- Panels may not be located in bathrooms or in clothes closets, or near easily ignitible material.
- Panels need illumination for the working space and must be readily accessible.
These are among the most common violations inspectors find in remodels: a new shelf, a water heater or a washer installed in front of a panel.

Surge protection. Since the 2020 edition, the NEC requires a surge-protective device (SPD) for dwelling unit services, either at the service equipment or immediately next to it. An SPD limits voltage spikes from lightning and utility switching. It does not prevent all damage, but it greatly reduces it.

Service upgrades. A typical upgrade involves a permit, a load calculation, utility coordination, a new meter base and panel, new service-entrance conductors, a grounding electrode system brought up to the current code, bonding, labeling and inspections before the utility reconnects. It is one of the most complex jobs in residential work, and one that apprentices learn alongside experienced electricians over many installations.""",
"example": """Show me: a pre-upgrade survey.

A customer wants a 240-V EV charger and a heat pump. The existing panel is 100 A, crowded and in a laundry room.

Survey notes:
1. Service: overhead drop, 100-A main breaker panel, no spaces left. Meter base worn.
2. Working space: a utility sink sits 24 inches in front of the panel. Working space must be at least 3 feet deep, so the current layout does not comply. A new panel location or moving the sink is needed.
3. Grounding: one ground rod and a clamp on the water pipe near the heater; no bond to the gas piping; no concrete-encased electrode is accessible.
4. Protection: no surge-protective device; no outdoor emergency disconnect.
5. Loads: a load calculation (Unit 6) is needed with the new heat pump and charger to choose between a 200-A upgrade and a load management device.
6. Utility: download the utility's service requirements and call for a disconnect and reconnect appointment once the permit is issued.

The survey turns "add a charger" into a clear, code-compliant scope that the customer can understand.""",
"terms": [
{"t": "Service drop and service lateral", "d": "The utility's overhead and underground conductors, respectively, that bring power to a building's service."},
{"t": "Service point", "d": "The point where the utility's conductors connect to the premises wiring."},
{"t": "Service disconnect", "d": "The device that disconnects all ungrounded service conductors from the building's wiring, usually the main breaker."},
{"t": "Working space", "d": "The clear area required in front of electrical equipment; typically at least 3 feet deep, 30 inches wide and 6½ feet high for residential panels."},
{"t": "Surge-protective device (SPD)", "d": "A device that limits transient voltage spikes; required for dwelling unit services since the 2020 NEC."},
],
"apply": "Find your local electric utility's service requirements (often called a service manual or blue book) on its website. Note three requirements in it that go beyond or alongside the NEC (for example, meter height, meter base type or clearance rules). Then look at a panel you can safely see (without opening it) and check its working space. Save your notes to your portfolio.",
"practice": [
{"task": "A homeowner wants to build shelves directly in front of the main panel, 18 inches deep. Is this allowed?", "answer": "No. The working space in front of the panel must be kept clear at least 3 feet deep (for typical residential conditions), 30 inches wide and 6½ feet high. Shelves there would violate it."},
{"task": "Why should an electrician never pull a sealed meter without the utility's authorization?", "answer": "The meter belongs to the utility and is sealed. Pulling it is usually prohibited without authorization, and doing so under load can draw a dangerous arc."},
{"task": "What is the minimum service rating the NEC requires for a one-family dwelling?", "answer": "100 amperes."},
],
"quiz": [
{"q": "Who owns and seals the electric meter?", "choices": ["The utility", "The homeowner", "The electrical inspector", "The panel manufacturer"], "answer": 0, "explanation": "The meter is utility property and is sealed by the utility."},
{"q": "Which location is not allowed for a residential panelboard?", "choices": ["A clothes closet", "A garage wall", "A basement wall with clear working space", "An exterior wall in a listed enclosure"], "answer": 0, "explanation": "The NEC prohibits overcurrent devices in clothes closets and bathrooms."},
{"q": "What does a surge-protective device do?", "choices": ["Limits voltage spikes from lightning and switching", "Trips on 6 mA of leakage", "Detects arcing in branch circuits", "Measures energy use for billing"], "answer": 0, "explanation": "SPDs limit transient overvoltages; they are required for dwelling services since the 2020 NEC."},
],
"sources": [
["NFPA 70: National Electrical Code", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
["U.S. Department of Energy: Electrification and your home", "https://www.energy.gov/energysaver/energy-saver"],
["Electrical Safety Foundation (ESFi): Surge protection", "https://www.esfi.org/"],
],
},
],
}
