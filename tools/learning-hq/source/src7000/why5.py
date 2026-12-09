# Why-not rationales generated from bank5.py.
WHY = {
'A lamp does not turn on. What is the simplest thing to check first?': {
  'The wiring inside the wall': 'Wall wiring is hard and unsafe to check. Start with the simple checks: is it plugged in and switched on?',
  'The building transformer': 'The building transformer is far down the list. If other things in the room work, it is not the problem.',
  "The bulb's brand": "The bulb's brand does not matter. Check power and the switch first.",
},
'Three bulbs are wired in series. One bulb burns out. What happens?': {
  'The other two stay lit': 'In series there is only one path. When one bulb breaks it, current stops for all three.',
  'The other two get brighter': 'The others cannot get brighter; with the path broken, no current flows at all.',
  'Only the burned-out bulb goes dark': 'All three bulbs share one path, so the whole string goes dark, not just one bulb.',
},
'Three bulbs are wired in parallel. One bulb burns out. What happens?': {
  'All three go out': "In parallel each bulb has its own path, so one burned-out bulb does not break the others' paths.",
  'The other two flicker and go out': 'Nothing in a parallel circuit makes the other bulbs fail when one burns out.',
  'The breaker trips': 'A burned-out bulb opens its own path; it does not draw extra current, so the breaker has no reason to trip.',
},
'A circuit breaker trips every time a space heater and a microwave run at the same time. What is the most likely cause?': {
  'A burned-out bulb': 'A bulb is not involved. Two high-power appliances on one circuit draw more current than the breaker allows.',
  'Low water pressure': 'Water pressure has nothing to do with an electrical circuit.',
  'A loose belt': 'A loose belt is a mechanical problem. The breaker trips because of electrical overload.',
},
'A 120-volt appliance draws 10 amps. How much power does it use? (Power = volts × amps)': {
  '130 watts': '130 adds volts and amps. Power is volts times amps: 120 × 10 = 1,200 watts.',
  '12 watts': '12 is off by a factor of 100. 120 × 10 = 1,200 watts.',
  '110 watts': '110 subtracts. Power = 120 × 10 = 1,200 watts.',
},
'A 120-volt circuit is protected by a 15-amp breaker. Which combination can run at the same time without tripping it?': {
  'Two 1,200-watt heaters (2,400 watts)': 'Two 1,200-watt heaters total 2,400 watts (20 amps), over the 1,800-watt limit (15 × 120).',
  'A 1,500-watt heater and a 1,000-watt microwave': '1,500 + 1,000 = 2,500 watts, about 20.8 amps, over the 15-amp limit.',
  'Three 900-watt heaters': '3 × 900 = 2,700 watts, 22.5 amps, over the limit.',
},
'Using V = I × R, if voltage stays the same and resistance doubles, what happens to current?': {
  'It doubles': 'Current is I = V ÷ R. With R in the denominator, doubling R halves the current; it does not double it.',
  'It stays the same': 'Current depends on resistance. Doubling R halves I.',
  'It drops to zero': 'Current drops to half, not zero, as long as there is voltage.',
},
'A worker notices a power cord that is warm to the touch and slightly melted near the plug. What is the best action?': {
  'Wrap it in tape and keep using it': 'Tape does not fix an overheating cord. Heat and melting mean it must come out of service.',
  'Move it to a different outlet': 'The cord itself is faulty, so a different outlet does not fix it.',
  'Turn the device to a lower setting': 'A lower setting may still overheat a damaged cord. Take it out of service.',
},
'A small gear with 10 teeth drives a large gear with 30 teeth. When the small gear turns 3 times, how many times does the large gear turn?': {
  '3': 'The gears have different sizes, so they turn different amounts. 3 turns × 10 teeth = 30 teeth = 1 turn of the large gear.',
  '9': '9 multiplies instead of dividing. The large gear turns fewer times: 30 ÷ 30 = 1.',
  '1/3': '1/3 is how far the large gear turns for each single turn of the small gear. Three turns make 1 full turn.',
},
'Gear A turns clockwise and meshes directly with gear B. Which way does gear B turn?': {
  'Clockwise': 'Meshed gears turn in opposite directions, so B cannot also turn clockwise.',
  'It does not turn': 'A meshed gear must turn when the other turns.',
  'It alternates': 'Gear B turns steadily in the opposite direction; it does not alternate.',
},
'Why does a longer wrench make it easier to loosen a tight bolt?': {
  'It weighs more': 'The weight of the wrench is not what helps. A longer handle increases leverage (torque = force × distance).',
  'It grips the bolt more tightly': 'Grip depends on the wrench head, not the handle length.',
  'It reduces friction in the threads': 'Handle length does not change friction in the threads; it increases torque.',
},
'A load of 300 pounds hangs from a pulley system with 3 supporting rope segments. Ignoring friction, about how much force is needed to lift it?': {
  '300 pounds': '300 pounds is lifting with no mechanical advantage. Three supporting segments share the load: 300 ÷ 3 = 100.',
  '900 pounds': '900 multiplies by 3. A pulley system reduces the force needed: 300 ÷ 3 = 100.',
  '150 pounds': '150 divides by 2. With 3 supporting segments, 300 ÷ 3 = 100.',
},
'In the 3-segment pulley system, how much rope must be pulled to raise the load 2 feet?': {
  '2 feet': '2 feet is how far the load rises. With 3 supporting segments, you pull 3 times as much rope: 6 feet.',
  '3 feet': '3 feet is the number of segments, not the distance. 3 × 2 = 6 feet.',
  '1 foot': 'A pulley system trades force for distance, so you pull more rope, not less: 6 feet.',
},
'A conveyor motor runs, but the belt barely moves and squeals. What is the most likely cause?': {
  'The motor has no power': 'The motor runs, so it has power.',
  'The breaker is off': 'The motor runs, so the breaker is on.',
  'The belt is too tight to move at all': 'A belt too tight to move would not slip and squeal. Slipping and squealing point to a loose or worn belt.',
},
'Two metal parts rub together and get hot. What is the usual fix?': {
  'Paint them': 'Paint does not reduce friction between moving parts.',
  'Tighten them more': 'Tightening increases pressure between the parts and makes friction worse.',
  'Run the machine faster': 'Running faster creates more heat. Lubrication reduces friction.',
},
"A bicycle's pedals turn a front sprocket with 48 teeth that drives a rear sprocket with 16 teeth. How many times does the rear wheel turn for each full turn of the pedals?": {
  '1/3': '1/3 flips the ratio. The smaller rear sprocket turns more: 48 ÷ 16 = 3.',
  '16': "16 is the rear sprocket's tooth count, not the number of turns.",
  '48': "48 is the front sprocket's tooth count. 48 ÷ 16 = 3 turns.",
},
'Water flows through a hose from a tap. If the hose is kinked, what happens downstream of the kink?': {
  'Flow increases': 'A kink restricts the hose, so flow goes down, not up.',
  'The water gets hotter': 'A kink does not heat the water.',
  'Pressure at the tap drops to zero': 'The tap still has its pressure. The kink restricts flow past it.',
},
'Pressure is high before a filter and very low after it. What is the most likely problem?': {
  'The pump is too weak': 'A weak pump would give low pressure before the filter too. The drop happens across the filter.',
  'The pipe is too wide': 'A wide pipe lowers resistance; it would not cause a large drop at the filter.',
  'The water is too cold': 'Water temperature does not cause a large pressure drop across a filter.',
},
'Fluids flow from areas of ___ pressure to areas of ___ pressure.': {
  'Low; high': 'This is backward. Fluids flow from high pressure to low.',
  'Equal; equal': 'With equal pressure there is no flow.',
  'Low; zero': 'Fluids flow toward lower pressure, which need not be zero.',
},
'A hydraulic jack has a small piston of 1 square inch and a large piston of 20 square inches. A 50-pound force on the small piston can support about how much load on the large one?': {
  '50 pounds': '50 pounds ignores the area ratio. 50 lb per sq in × 20 sq in = 1,000 pounds.',
  '70 pounds': '70 adds 50 and 20. Pressure times area: 50 × 20 = 1,000.',
  '2.5 pounds': '2.5 divides by 20. The larger piston multiplies the force: 50 × 20 = 1,000.',
},
'An air compressor runs constantly but the tank pressure never reaches its set point. What should be checked first?': {
  'The paint on the tank': 'Paint does not affect air pressure. Check for leaks first.',
  'The color of the hose': 'Hose color does not matter. Leaks let air escape.',
  'The building thermostat': "The building thermostat does not affect a compressor's tank pressure.",
},
'A pump moves water through a pipe. The pipe narrows to half its diameter for a section. In that narrow section, the water': {
  'moves slower': 'The same flow passes through a smaller area, so the water must move faster.',
  'stops': 'The water keeps flowing; it speeds up through the narrow section.',
  'moves at the same speed': 'Same flow through a smaller area means higher speed, not the same speed.',
},
'Heat flows naturally from': {
  'a cooler object to a hotter one': 'Heat does not flow naturally from cooler to hotter; that takes added work, as in a refrigerator.',
  'a heavier object to a lighter one': 'Weight does not decide heat flow. Temperature does.',
  'a larger object to a smaller one': 'Size does not decide heat flow. Temperature does.',
},
'A metal lid is stuck on a glass jar. Running hot water over the lid helps because': {
  'the glass shrinks when heated': 'Glass expands when heated, though less than metal. It does not shrink.',
  'hot water is slippery': 'Slipperiness is not why it works. The metal lid expands more than the glass.',
  'heat makes metal stronger': 'Heat does not make metal stronger. It makes the lid expand.',
},
'Why are pipes in unheated spaces wrapped with insulation?': {
  'To make the water flow faster': 'Insulation does not change flow speed. It slows heat loss.',
  'To increase the water pressure': 'Insulation does not change water pressure.',
  'To make the pipes conduct heat better': 'Insulation slows heat transfer. Conducting heat better would make freezing more likely.',
},
"A room heater's thermostat is set to 70°F. The room is 62°F and the heater is off, but it has power. What is the most likely cause?": {
  'The room is too warm': 'The room is 62°F, below the 70°F setting, so it is not too warm.',
  'The heater is working normally': 'A working heater with power would turn on when the room is 8 degrees below the setting.',
  'The breaker is tripped': 'The heater has power, so the breaker is not tripped.',
},
'A walk-in cooler runs constantly and the coils behind the unit are covered in dust. What is the most likely effect?': {
  'The cooler will get too cold': 'Dirty coils make cooling worse, not colder.',
  'The cooler will use less electricity': 'A cooler with dirty coils runs longer and uses more electricity.',
  'Nothing; dust has no effect': 'Dust insulates the coils and cuts heat transfer.',
},
'A steel rail section is 100 feet long. Why are small gaps left between sections when it is installed?': {
  'To save steel': 'The gaps are not about saving steel. They leave room for thermal expansion.',
  'To let water drain': 'Drainage is not the reason. Steel expands in heat.',
  'To make the rails lighter': 'The gaps are tiny and do not change the weight.',
},
"Which is the safest first step before repairing a machine's electrical panel?": {
  'Wear rubber-soled shoes and start work': 'Rubber-soled shoes do not make live work safe. De-energize and lock out first.',
  'Work quickly while it runs': 'Never work on a running electrical panel.',
  'Ask a coworker to watch the switch': 'A coworker watching is not lockout/tagout.',
},
'A pressure relief valve on a water heater is dripping. What does this most likely indicate?': {
  'The tank is empty': 'An empty tank would not build pressure that opens the relief valve.',
  'The heater is off': 'A heater that is off would not usually build excess pressure.',
  'The water is too cold': 'Cold water does not raise tank pressure. Dripping points to high pressure or temperature, or a worn valve.',
},
'A motor overheats and shuts off after 20 minutes. The fan cover is blocked by boxes. What is the best explanation and fix?': {
  'The motor needs more voltage; raise it': 'Nothing points to voltage. The blocked fan cover stops cooling.',
  'The breaker is too large; replace it': 'A larger breaker would not cool the motor, and oversizing a breaker is unsafe.',
  'The belt is too loose; tighten it': 'No belt problem is described. Airflow is blocked.',
},
'A string of 12 decorative lights in series stops working. Testing shows power reaches the first bulb. What is the most efficient way to find the fault?': {
  'Replace all 12 bulbs': 'Replacing all 12 bulbs wastes parts and time. Half-splitting finds the one bad bulb quickly.',
  'Replace the plug': 'Power reaches the first bulb, so the plug works.',
  'Test each bulb from the start in order': 'Testing one by one works but is slower than splitting the string in halves.',
},
'An electric motor hums but does not turn. The shaft is hard to rotate by hand with power off and locked out. What is the most likely cause?': {
  'No power at the motor': 'Humming shows power reaches the motor.',
  'A blown fuse': 'A blown fuse would cut power, and the motor would not hum.',
  'The switch is off': 'With the switch off, the motor would not hum.',
},
'A garden hose sprays farther when you put your thumb over part of the opening. Why?': {
  'The pressure at the tap increases': 'Your thumb does not change the pressure at the tap.',
  'Less water is wasted': 'Covering the opening does not affect waste; the water exits faster.',
  'The water gets heavier': "The water's weight does not change.",
},
'Two identical heaters are connected to the same outlet: in the first case in series, in the second case in parallel. Which setup produces more heat?': {
  'Series': 'In series the heaters share the voltage and total resistance doubles, so much less power is made.',
  'They produce the same heat': 'In parallel each heater gets full voltage, so parallel makes more heat.',
  'Neither produces heat': 'Both setups make heat, but parallel makes much more.',
},
'A bicycle tire feels soft. What happens to its pressure when it is pumped up?': {
  'It decreases': 'Adding air to a fixed space raises the pressure; it does not lower it.',
  'It stays the same': 'Adding air changes the pressure; it goes up.',
  'It drops to zero': 'Pumping adds air, so pressure goes up, not to zero.',
},
}
