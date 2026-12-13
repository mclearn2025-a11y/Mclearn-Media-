# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'An apprentice wants to know exactly how many hours their state requires before the journeyman exam. Where is the most reliable answer?': {
  'A national trade magazine article': "Magazines summarize, but hours differ by state and change; the board's rules govern.",
  'The answer most coworkers give': 'Coworkers may be remembering another state or old rules.',
  "The NEC's introduction chapter": 'The NEC sets installation rules, not licensing hours.',
},
"A worker's wet hand contacts 120 V through a body path of about 1,000 ohms. About how much current flows?": {
  '12 mA': '12 mA would need 10,000 ohms; the decimal is off by ten.',
  '1.2 mA': '1.2 mA matches dry skin of about 100,000 ohms, not 1,000.',
  '1,200 mA': '1,200 mA would need only 100 ohms.',
},
"In OSHA's training ranges, what can happen at roughly 6 to 16 mA of 60-Hz current through the body?": {
  'A faint tingle that is barely felt': 'A barely felt tingle is around 1 mA.',
  'Ventricular fibrillation in most adults': 'Fibrillation is associated with roughly 100 mA and above.',
  'Nothing; currents that small are harmless': 'Even a few milliamperes can freeze a grip or cause a fall.',
},
'A coworker is frozen to an energized extension cord. What should you do first?': {
  'Grab their arm and pull them free': 'Grabbing them puts you in the current path too.',
  'Throw water to break the contact': 'Water lowers resistance and makes the shock worse.',
  'Wait for the breaker to trip': 'The breaker will not trip on milliampere shock currents.',
},
'Why does the live-dead-live test check the tester on a known live source twice?': {
  "To measure the circuit's load current": 'Live-dead-live checks for voltage, not load current.',
  'To discharge stored energy in the circuit': 'Discharging stored energy is a separate step with proper equipment.',
  'To calibrate the meter to the panel': 'Field testers are not calibrated this way; the check proves they function.',
},
'During a group lockout, three electricians work on one motor. How is the disconnect secured?': {
  'The foreman applies one lock for all three': 'One shared lock lets one person remove protection while others still work.',
  'A tag is hung and the door is closed': 'A tag alone is weaker than a lock and only used when a lock cannot be applied.',
  'The first worker to arrive locks it': "Other workers would then rely on someone else's lock.",
},
'Is a non-contact voltage tester enough to verify a circuit is dead before touching it?': {
  'Yes, if the batteries are new': 'Fresh batteries do not fix shielding, DC or conduit limitations.',
  'Yes, for circuits under 600 V': 'Voltage level does not make a screening tool proof of absence of voltage.',
  'Yes, when the panel label agrees': 'Panel labels are often wrong; testing is still required.',
},
'What is the maximum use voltage (AC) of Class 0 rubber insulating gloves?': {
  '500 V': '500 V is Class 00.',
  '7,500 V': '7,500 V is Class 1.',
  '17,000 V': '17,000 V is Class 2.',
},
'Which ladder should an electrician choose for work near energized equipment?': {
  'An aluminum extension ladder': 'Aluminum conducts electricity.',
  'A metal stepladder with rubber feet': 'Rubber feet do not make metal rails nonconductive.',
  'A wooden ladder reinforced with wire': 'Metal reinforcing wire can conduct along the rails.',
},
'How often is a new edition of NFPA 70, the National Electrical Code, published?': {
  'Every year': 'Annual revision would not match the published cycle.',
  'Every five years': 'Five years is not the NEC cycle.',
  'Every ten years': 'Ten years is far longer than the NEC cycle.',
},
'An inspector and a coworker disagree on a code requirement on your job. Whose interpretation governs that job?': {
  'The coworker with more years': 'Experience does not override the enforcing authority.',
  'The equipment manufacturer': 'Manufacturers set listing instructions, not code interpretation.',
  'The customer paying for the job': 'The customer cannot waive code requirements.',
},
'In the NEC, what is the status of an informational note?': {
  'A mandatory requirement equal to a section': 'Only rules using shall or shall not are mandatory.',
  'A rule that applies only to dwellings': 'Informational notes are not limited to dwellings.',
  'A local amendment added by the inspector': 'Local amendments come from the adopting jurisdiction, not notes.',
},
'A 240-V water heater element is rated 4,500 W. What current does it draw?': {
  '37.5 A': '37.5 A uses 120 V instead of 240 V.',
  '9.4 A': '9.4 A halves the correct answer.',
  '1,080 A': '1,080 A is not P / V; it comes from mixing up the formula.',
},
'A 120-V circuit supplies a 40-ohm load. What power does the load use?': {
  '4,800 W': '4,800 W multiplies voltage by resistance.',
  '3 W': '3 is the current in amperes, not the power.',
  '160 W': '160 W adds voltage and resistance.',
},
'Three resistors of 10, 20 and 30 ohms are in series across 120 V. What current flows?': {
  '6 A': '6 A comes from using 20 ohms alone.',
  '12 A': '12 A comes from using 10 ohms alone.',
  '0.5 A': '0.5 A inverts the formula (R / V).',
},
'A 60-ohm and a 30-ohm load are connected in parallel. What is the total resistance?': {
  '90 ohms': '90 ohms adds them as if they were in series.',
  '45 ohms': '45 ohms is the average, not the parallel result.',
  '30 ohms': 'Total parallel resistance must be less than 30 ohms.',
},
'Why do receptacles on a branch circuit add current at the breaker as more loads are plugged in?': {
  'Series loads raise the circuit voltage': 'Receptacles are in parallel, and voltage stays the same.',
  'Each load lowers the line frequency': 'Frequency is set by the utility, not by loads.',
  'Parallel wiring increases total resistance': 'Adding parallel branches lowers total resistance.',
},
'What is the approximate peak voltage of a 120-V RMS circuit?': {
  'About 85 V': '85 V divides by 1.414 instead of multiplying.',
  'About 208 V': '208 V is a three-phase line-to-line value.',
  'About 240 V': '240 V is the split-phase hot-to-hot value.',
},
'In a 480Y/277-V system, what voltage is measured from a phase conductor to neutral?': {
  '480 V': '480 V is line-to-line.',
  '208 V': '208 V belongs to a 208Y/120-V system.',
  '120 V': '120 V belongs to a 208Y/120-V system.',
},
'A three-phase 208-V load draws 20 A at a power factor of 1.0. About how much power does it use?': {
  'About 4.2 kW': '4.2 kW omits the 1.732 factor.',
  'About 12.5 kW': '12.5 kW multiplies by 3 instead of 1.732.',
  'About 2.4 kW': '2.4 kW uses 120 V and drops the 1.732 factor.',
},
'A single-phase transformer steps 480 V down to 240 V and supplies 40 A on the secondary. About what is the primary current?': {
  '80 A': '80 A doubles the current the wrong way.',
  '40 A': 'Current changes with the voltage ratio; it is not equal.',
  '10 A': '10 A divides by four instead of two.',
},
'What is the synchronous speed of a 2-pole motor on 60 Hz?': {
  '1,800 rpm': '1,800 rpm is a 4-pole motor.',
  '1,200 rpm': '1,200 rpm is a 6-pole motor.',
  '7,200 rpm': '7,200 rpm would need a single pole, which does not exist.',
},
'A 120-V, 15-A copper circuit runs 80 ft one way on 12 AWG (6,530 CM). Using K = 12.9, what is the voltage drop?': {
  'About 2.4 V': '2.4 V leaves out the 2 for the return conductor.',
  'About 9.5 V': '9.5 V doubles the correct answer.',
  'About 0.6 V': '0.6 V is far too low; it does not follow from the formula with these values.',
},
'Why must an aluminum conductor usually be larger than a copper conductor for the same voltage drop?': {
  'Aluminum carries AC only': 'Aluminum carries AC and DC alike.',
  'Aluminum has a lower melting point': 'Melting point is not what sets voltage drop.',
  'Aluminum insulation is thicker': 'Insulation thickness does not change conductor resistance.',
},
'What maximum overcurrent protection does the small-conductor rule generally allow for 14 AWG copper?': {
  '20 A': '20 A is the limit for 12 AWG copper.',
  '25 A': '25 A is the limit for 10 AWG aluminum.',
  '30 A': '30 A is the limit for 10 AWG copper.',
},
"A store's lighting will run 10 hours a day at 16 A. What minimum branch-circuit rating is needed?": {
  '16 A': '16 A ignores the 125 percent continuous-load rule.',
  '15 A': '15 A is below even the load itself.',
  '25 A': '25 A works but is not the minimum.',
},
'What does the -2 in THWN-2 indicate?': {
  'Two conductors in one jacket': 'Conductor count is not shown by the -2 suffix.',
  'Second-grade insulation': 'There is no second-grade designation in wire types.',
  'Only for 240-V circuits': 'The marking says nothing about circuit voltage limits.',
},
'A box holds two 14/2 NM cables with ground, one switch, and has internal clamps. How many 14 AWG allowances are counted?': {
  '6': '6 leaves out the clamps and counts the switch once.',
  '7': '7 leaves out the internal clamps.',
  '10': '10 counts each ground conductor separately.',
},
'What is the maximum fill for three or more conductors in a conduit?': {
  '53 percent': '53 percent is for a single conductor.',
  '31 percent': '31 percent is for two conductors.',
  '75 percent': '75 percent is not a conduit fill limit.',
},
'A cable passes through a stud 3/4 inch from its edge. What does the code require?': {
  'Wrapping the cable in tape': 'Tape gives no protection from a nail or screw.',
  'A plastic grommet in the hole': 'A grommet does not stop fasteners from reaching the cable.',
  'No protection is needed': 'The hole is closer than 1¼ inches, so protection is needed.',
},
'Where is the neutral bonded to the equipment grounding system in a typical building?': {
  'At every subpanel': 'Subpanels keep neutrals isolated from grounds.',
  'At each receptacle': 'Bonding neutral to ground at receptacles is a bootleg ground.',
  'At the farthest outlet': 'Downstream bonding puts neutral current on grounding paths.',
},
'A 120-V fault returns only through earth with 30 ohms of resistance. About how much current flows?': {
  '40 A': '40 A would need only 3 ohms.',
  '360 A': '360 A multiplies instead of dividing.',
  '0.25 A': '0.25 A inverts the formula.',
},
'A single ground rod measures more than 25 ohms. What does the NEC generally require?': {
  'Pouring salt water around the rod': 'Chemical treatment is not the code requirement.',
  'Removing the rod entirely': 'Removing the electrode leaves no grounding electrode.',
  'Doubling the main breaker size': 'Breaker size has nothing to do with electrode resistance.',
},
'At what leakage level does a Class A GFCI used for personnel protection trip?': {
  'About 60 mA': '60 mA is ten times the trip level, in a dangerous range.',
  'About 0.6 mA': '0.6 mA would cause constant tripping.',
  'About 600 mA': '600 mA is far into the deadly range.',
},
'Which device is designed mainly to prevent fires caused by arcing in branch circuits?': {
  'A GFCI': 'GFCIs protect people from shock by sensing leakage.',
  'A surge-protective device': 'SPDs limit voltage spikes, not arcing.',
  'A time-delay fuse': 'Time-delay fuses handle motor starting and overloads.',
},
'A homeowner plans a storage cabinet 2 feet in front of the main panel. What is the problem?': {
  'Panels must be painted before storage': 'Paint is unrelated to working space.',
  'Cabinets must be metal near panels': 'Any storage in the working space is a violation.',
  'The panel must face the cabinet': 'Orientation is not the issue; the space must stay clear.',
},
}
