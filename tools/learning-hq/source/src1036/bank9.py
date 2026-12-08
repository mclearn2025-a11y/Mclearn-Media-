# ACT passage sets, batch 2: 4 Reading passages (36 questions) and 6 Science passages (40 questions),
# so repeat practice exams draw different passages. Original passages written for McLearn Media;
# science data are made up for practice but physically realistic.
# Note: keep bank file names single-digit (bank1..bank9). merge.py sorts names as text, and a
# "bank10.py" would sort before bank2.py and move published questions.
PASSAGES = [
{
"id": "actR5", "cat": "Reading",
"title": "Literary Narrative: adapted from an original story, \"Second Chair\"",
"text": """Mina had played second-chair violin in the Westbrook Youth Orchestra for two years, which meant she sat beside Elena Ruiz and turned the pages. Elena played first chair. Elena played the solos. When the conductor, Mr. Adair, nodded toward the violins at the end of a concert, it was Elena who stood, and Mina who stayed seated, smiling at the audience as if she had planned it that way.

She told herself she didn't mind. Second chair was an honor; there were eleven violinists behind her who would have traded places in a heartbeat. But at home, alone in her room, Mina practiced Elena's solos. She practiced them until she could play them with her eyes closed, until her mother knocked on the door and asked whether the neighbors were going to start charging admission.

Three days before the spring concert, Elena broke her wrist falling off a bike.

Mr. Adair called Mina into his office after rehearsal. The room smelled of old paper and rosin. Scores were stacked on every surface, including the chair he did not offer her because it was covered in Brahms.

"You know the solo in the second movement," he said. It was not a question.

"Yes."

"Good." He looked at her over his glasses. "Then you know it's harder than it sounds."

She did know. The solo was only sixteen measures, but they were exposed, the orchestra falling silent beneath a single line that climbed higher and higher until it seemed to hang in the air on nothing. In her room, she had played it perfectly a hundred times. In her room, nobody was listening.

For three days she practiced with a new kind of attention, as if the notes were a path across ice. On the night of the concert, she sat in the first chair, and the seat felt wrong, a few inches too far forward, the music stand at an angle she wasn't used to. To her right, a ninth grader named Theo sat in her old place, turning pages, his face so pale she wanted to tell him it would be fine, except she could not have said it with any confidence.

The first movement passed in a blur. Then the second movement began, and the orchestra thinned around her like fog lifting, and it was time.

She would remember afterward that she missed the fourth note. Not badly. A shade flat, a slip that maybe three people in the hall would notice. In her room, a mistake like that would have stopped her; she would have gone back to the beginning and started again. Here there was no going back. There was only the next note, and the one after it, and the line rising, and she followed it up because there was nowhere else to go.

When she finished, the silence lasted a breath too long, and then the orchestra came in beneath her, warm and full, as if catching her.

At the end of the concert, Mr. Adair nodded toward the violins. Mina stood. Then, before she understood what she was doing, she turned and gestured for Theo to stand with her.

Later, Elena called, her voice tinny through the phone. "I heard you missed a note in the solo."

"Who told you?"

"Everyone," Elena said, and laughed. "They also said it was the best they'd ever heard it played." She paused. "I always miss that fourth note, you know. Every single time. I just never told anyone."

Mina sat on her bed with the phone pressed to her ear and felt something she could not name loosen in her chest. All that time in the second chair, she had believed Elena never made mistakes. It had not occurred to her that the person in the first chair might simply be the one who kept going.""",
"qs": [
("The passage is mainly about a young musician who:",
 ["learns, by performing a solo, that confidence comes from continuing after mistakes rather than from never making them", "decides to quit the orchestra after a poor performance", "competes with a friend for first chair and loses", "convinces her conductor to let her play an easier solo"], 0,
 "Mina plays the solo, misses a note, keeps going and learns that Elena also missed it but 'kept going.'"),
("The details in the first paragraph mainly establish that Mina:",
 ["has been in a supporting role beside a more prominent player", "is the best violinist in the orchestra", "dislikes Elena", "is new to the orchestra"], 0,
 "She turns pages, Elena plays the solos and stands; Mina stays seated in a secondary role."),
("The mother's question about the neighbors 'charging admission' most strongly suggests that Mina:",
 ["practiced often and loudly enough that others could hear", "performed concerts for the neighbors", "wanted to start charging for lessons", "rarely practiced at home"], 0,
 "It's a humorous comment on how much and how audibly Mina practiced the solos."),
("The description of the chair 'covered in Brahms' most likely means the chair was covered in:",
 ["sheet music by the composer Brahms", "dust", "violin cases", "photographs of musicians"], 0,
 "Scores were stacked everywhere; 'Brahms' refers to music by that composer."),
("Mr. Adair's comment that the solo is 'harder than it sounds' mainly refers to the fact that:",
 ["the solo is exposed, with the orchestra silent beneath a single line", "the solo is very long", "the solo requires two violinists", "the solo uses notes a violin cannot play"], 0,
 "The next paragraph explains the solo is 'exposed, the orchestra falling silent beneath a single line.'"),
("The phrase 'as if the notes were a path across ice' suggests that Mina practiced:",
 ["carefully, aware that one slip could be costly", "quickly and carelessly", "without her violin", "only the easiest parts"], 0,
 "Crossing ice requires careful steps; the simile conveys cautious, focused practice."),
("Compared with how she handled mistakes in her room, during the concert Mina:",
 ["kept playing after a mistake instead of starting over", "stopped and restarted the solo", "refused to play the solo", "asked Theo to take over"], 0,
 "In her room she 'would have gone back to the beginning'; on stage 'there was only the next note.'"),
("Mina's gesture for Theo to stand with her most likely shows that she:",
 ["recognizes the importance of the person in the supporting role she used to fill", "wants Theo to take the blame for the missed note", "is embarrassed to stand alone because she missed a note", "plans to give Theo the first chair permanently"], 0,
 "Having sat in the second chair herself, she honors the page-turner, sharing the recognition."),
("Elena's statement that she 'always' misses the fourth note leads Mina to realize that:",
 ["she had wrongly assumed the first-chair player never made mistakes", "Elena was jealous of her performance", "the solo had been poorly written", "she should practice the fourth note more"], 0,
 "Mina had 'believed Elena never made mistakes' and realizes the first chair may 'simply be the one who kept going.'"),
]},
{
"id": "actR6", "cat": "Reading",
"title": "Social Science: \"The Unexpected Power of Default Settings\"",
"text": """When a company offers employees a retirement savings plan, it faces a choice that seems minor: should workers be enrolled automatically and allowed to opt out, or should they be left out unless they sign up? Traditional economic theory suggests the answer should hardly matter. A rational worker who wants to save will fill out the form; one who doesn't will skip it or opt out. The default, in this view, is just paperwork.

The evidence says otherwise. In a widely cited 2001 study, economists Brigitte Madrian and Dennis Shea examined a large U.S. company that switched from opt-in enrollment to automatic enrollment for new hires. Under the old system, roughly a third of new employees joined the plan within their first year or so. After the switch, participation among new hires rose to well over 80 percent. The workers had not changed. The plan had not changed. Only the default had.

Behavioral economists offer several explanations for why defaults are so powerful. One is inertia: making any active decision takes time and effort, and people tend to postpone tasks that offer no immediate reward. A second is that a default can look like a recommendation. Employees may reason that if the company enrolled them, enrollment is probably the sensible choice. A third is loss aversion, the tendency to feel losses more sharply than equal gains. Once money is flowing into a savings account, stopping it can feel like giving something up.

Defaults appear in many places beyond retirement plans. Countries differ sharply in the share of citizens registered as organ donors, and some researchers have linked part of that difference to whether registration is opt-in or opt-out. Software ships with privacy settings already chosen. Restaurants decide which side dish comes with a meal unless the customer asks for another. In each case, someone has to choose the default, and that choice shapes what most people end up doing.

This observation led economist Richard Thaler and legal scholar Cass Sunstein to argue for what they called "libertarian paternalism." Because some default must always be set, they reasoned, institutions should set defaults that help people while keeping every option open. Workers who do not want to save can still opt out; no one is forced. Thaler and Sunstein called such design choices "nudges."

Critics raise several concerns. Some argue that nudges can be used to steer people toward choices that benefit the institution rather than the individual, such as a default insurance add-on that mostly profits the seller. Others worry that automatic enrollment, if it sets a low contribution rate, can actually lead some workers to save less than they would have chosen on their own, because they stay at the default instead of picking a higher amount. Madrian and Shea themselves observed this effect: many automatically enrolled workers remained at the plan's low default contribution rate.

Still, the larger lesson has proved durable. Choices are never made in a vacuum. The way options are arranged, what one study called the "choice architecture," influences decisions as surely as the options themselves. Recognizing that fact does not settle which defaults are best, but it makes clear that pretending defaults do not matter is itself a choice, and often not a neutral one.""",
"qs": [
("The passage as a whole is mainly intended to:",
 ["explain how default options influence people's choices and discuss debates about using them", "argue that retirement plans should be eliminated", "describe the life of Richard Thaler", "prove that traditional economic theory is always wrong"], 0,
 "The passage describes evidence on defaults, explanations, applications, the nudge idea and its critics."),
("According to traditional economic theory as described in the passage, the default enrollment option should:",
 ["hardly affect whether a rational worker saves", "strongly increase savings", "reduce savings for all workers", "be chosen by the government"], 0,
 "First paragraph: 'Traditional economic theory suggests the answer should hardly matter.'"),
("The sentences 'The workers had not changed. The plan had not changed. Only the default had.' mainly serve to:",
 ["emphasize that the change in participation can be traced to the default", "suggest the study was poorly designed", "show that the company changed its retirement plan", "introduce the idea of loss aversion"], 0,
 "By ruling out other differences, they isolate the default as the cause."),
("Which situation best illustrates 'inertia' as the passage uses the term?",
 ["A worker means to change her savings rate but keeps putting off the paperwork", "A worker chooses not to save because he needs the money now", "A company raises its default contribution rate", "A customer asks for a different side dish"], 0,
 "Inertia is postponing an active decision that takes effort and offers no immediate reward."),
("The passage suggests that a default may look like a recommendation because employees may assume:",
 ["the company chose the option it considered sensible", "the law requires that option", "their coworkers all chose it", "the option is the cheapest"], 0,
 "Third paragraph: employees 'may reason that if the company enrolled them, enrollment is probably the sensible choice.'"),
("According to the passage, Thaler and Sunstein argued that institutions should:",
 ["set helpful defaults while leaving people free to choose otherwise", "require everyone to save for retirement", "avoid setting any defaults", "let customers design their own software"], 0,
 "Libertarian paternalism: 'set defaults that help people while keeping every option open.'"),
("Which of the following is an example the critics in the sixth paragraph would most likely object to?",
 ["An online store that automatically adds a costly warranty that mostly benefits the store", "A plan that enrolls workers automatically at a high savings rate with easy opt-out", "A form that asks people to choose actively without any default", "A restaurant that lets customers choose any side dish"], 0,
 "Critics worry that nudges can steer people toward choices that benefit the institution, like 'a default insurance add-on that mostly profits the seller.'"),
("According to the passage, one drawback of automatic enrollment that Madrian and Shea observed was that many workers:",
 ["stayed at the plan's low default contribution rate", "opted out immediately", "complained to the company", "stopped working at the company"], 0,
 "Sixth paragraph: 'many automatically enrolled workers remained at the plan's low default contribution rate.'"),
("In the last paragraph, the author's claim that 'pretending defaults do not matter is itself a choice' suggests that:",
 ["designers of choices cannot avoid influencing decisions, so they should take responsibility for that influence", "defaults should be removed from all forms", "people should ignore choice architecture", "economists have proven which defaults are best"], 0,
 "Because some default always exists and shapes behavior, ignoring that influence is not neutral."),
]},
{
"id": "actR7", "cat": "Reading",
"title": "Humanities: \"The Problem of Translating a Poem\"",
"text": """Every translator of poetry eventually meets the same impossible demand. A poem is made of meaning, but also of sound, rhythm, shape on the page, and the echoes its words carry in their own language. A translation can rarely preserve all of these at once. To gain one, the translator usually gives up another. The history of poetic translation is, in large part, a history of arguments about which losses are acceptable.

Consider rhyme. A poem in a language rich in rhyming endings, such as Italian, may rhyme effortlessly. English has fewer rhymes, so a translator who insists on reproducing an Italian rhyme scheme must often bend the meaning, add words the poet never wrote, or twist the word order until the lines sound strained. Translators of Dante's Divine Comedy have divided sharply on this point. Some have kept a version of his interlocking three-line rhyme, accepting some distortion in exchange for the forward-rolling music of the original. Others have abandoned rhyme entirely in favor of accurate, plain lines, arguing that a faithful account of what Dante said is worth more than an imitation of how he said it.

The Russian-American novelist Vladimir Nabokov took the second view to an extreme. When he translated Alexander Pushkin's verse novel Eugene Onegin into English, he produced a deliberately literal version, unrhymed and often awkward, accompanied by hundreds of pages of notes. Nabokov argued that any attempt to reproduce Pushkin's elegant rhymes in English would inevitably betray the original's sense, and that readers deserved the truth even at the cost of beauty. His critics replied that a poem stripped of its music is no longer a poem at all, only a set of instructions for imagining one.

Between these poles lies a wide range of approaches. Some translators aim for "equivalent effect," trying to make an English reader feel what a reader of the original felt, even if this means replacing a cultural reference with a different one more familiar to English speakers. Others prefer to keep the foreign references and let the reader encounter the strangeness of another culture. The scholar Lawrence Venuti described this as a choice between "domesticating" a text, making it read as though it had been written in the reader's language, and "foreignizing" it, preserving signs of its origin.

None of these approaches is simply right. Each reveals something and hides something else. That is why great poems are translated again and again. Each new version is less a replacement for the last than another window onto the original, framed from a slightly different angle.

Readers who know only one language sometimes conclude from all this that translated poetry is not worth reading, since so much is lost. Most translators would answer that the losses are real but so are the gains. Without translation, most readers would never encounter Dante, Pushkin, or the poets of ancient China at all. And sometimes a translation becomes a fine poem in its own right, carrying something genuine of the original into a language its author never spoke.""",
"qs": [
("The main idea of the passage is that translating poetry:",
 ["requires trade-offs among meaning, sound and other qualities, so many valid versions can exist", "is impossible, so translated poems should not be read", "should always preserve rhyme", "is easier than writing original poetry"], 0,
 "The passage discusses losses and choices and concludes that each version is 'another window onto the original.'"),
("According to the passage, rhyme is especially difficult to carry from Italian into English because:",
 ["English has fewer rhyming words than Italian", "English poems never rhyme", "Italian has no rhythm", "Dante did not use rhyme"], 0,
 "Second paragraph: Italian is 'rich in rhyming endings'; 'English has fewer rhymes.'"),
("Translators of Dante who abandoned rhyme believed that:",
 ["accurately conveying what Dante said matters more than imitating how he said it", "rhyme is the most important quality of any poem", "Dante's poem did not rhyme", "English readers dislike long poems"], 0,
 "They argued 'a faithful account of what Dante said is worth more than an imitation of how he said it.'"),
("Nabokov's translation of Eugene Onegin is described as:",
 ["literal and unrhymed, with extensive notes", "loose and rhymed, with no notes", "a novel rewritten as a play", "a translation into Russian"], 0,
 "He 'produced a deliberately literal version, unrhymed and often awkward, accompanied by hundreds of pages of notes.'"),
("The critics' description of Nabokov's version as 'a set of instructions for imagining' a poem suggests they believed it:",
 ["conveyed meaning but lost the qualities that make a poem a poem", "was too creative", "contained errors of fact", "was written in the wrong language"], 0,
 "They said a poem 'stripped of its music is no longer a poem at all.'"),
("A translator who replaces a Russian holiday mentioned in a poem with a holiday more familiar to American readers is following which approach?",
 ["Domesticating", "Foreignizing", "Literal translation", "Rhyme preservation"], 0,
 "Domesticating makes the text read as though written in the reader's language and culture."),
("The author's statement that each translation is 'another window onto the original' mainly suggests that:",
 ["different translations each reveal different aspects of the same poem", "only the newest translation is accurate", "translations should replace the original", "windows are a common image in poetry"], 0,
 "The fifth paragraph: each approach 'reveals something and hides something else'; new versions are not replacements."),
("In the last paragraph, the author responds to readers who think translated poetry isn't worth reading by arguing that:",
 ["translation lets readers encounter poets they otherwise never would, and can produce good poems itself", "nothing is lost in translation", "everyone should learn several languages", "only literal translations are worth reading"], 0,
 "The author cites the gains: access to Dante, Pushkin and Chinese poets, and translations that are 'fine poems' themselves."),
("The author's attitude toward the different approaches to translation is best described as:",
 ["even-handed, recognizing strengths and costs in each", "strongly favoring Nabokov's method", "dismissive of all translators", "strongly favoring rhymed translation"], 0,
 "'None of these approaches is simply right. Each reveals something and hides something else.'"),
]},
{
"id": "actR8", "cat": "Reading",
"title": "Natural Science: \"How Birds Find Their Way\"",
"text": """Each autumn, billions of birds leave their breeding grounds and fly hundreds or thousands of miles to places many of them have never seen. A young bird making its first migration may travel alone, at night, across mountains and open water, and still arrive at a wintering area used by its species for generations. How birds accomplish this has puzzled scientists for centuries, and the answer, it turns out, is not one system but several.

One tool is the sun. In experiments beginning in the 1950s, the German ornithologist Gustav Kramer placed starlings in circular cages and found that, during migration season, the birds tended to face the direction they would normally fly. When he used mirrors to shift the apparent position of the sun, the birds shifted their orientation by a corresponding amount. Because the sun moves across the sky during the day, a bird using it as a compass must also keep track of time; birds appear to rely on an internal clock to correct for the sun's movement.

Many birds migrate at night, however, and for them the stars matter. In planetarium studies in the 1960s, the American biologist Stephen Emlen raised young indigo buntings under an artificial sky. He found that the birds learned to recognize the point around which the stars appear to rotate, which in the Northern Hemisphere lies near the North Star. Birds raised under a planetarium sky that rotated around a different star oriented themselves according to that false center. The birds were not born knowing a map of the constellations; they learned where north was by watching the sky turn.

A third tool is Earth's magnetic field. In the 1960s, researchers in Germany found that European robins kept in cages without a view of the sky still oriented in their migratory direction, and that altering the magnetic field around the cages changed the direction they faced. Curiously, the robins' compass did not detect whether the field pointed north or south, as a human compass does. Instead, it seemed to sense the angle at which the field lines dip toward the Earth, which differs between the poles and the equator. How birds sense magnetism remains an active research question. One leading hypothesis involves light-sensitive proteins in the eye called cryptochromes, which may let birds perceive the magnetic field as a pattern overlaid on their vision.

These compasses tell a bird which direction to fly, but not necessarily where it is. Experienced birds appear to use additional cues, possibly including smell, landmarks, and features of the magnetic field that vary from place to place, to build something like a map. Evidence for this comes from displacement experiments, in which birds are captured and moved before release. Young birds on their first migration often continue flying in their original direction, ending up far off course. Adults, by contrast, frequently correct for the displacement and head toward their usual destination.

The picture that emerges is one of redundancy. A bird may rely on the sun on a clear day, the stars on a clear night, and the magnetic field when clouds hide both, using each system to check and calibrate the others. Such redundancy may explain how migration remains so reliable, and why, when it fails, the cause is often a disturbance that confuses several cues at once, such as bright city lights on overcast nights.""",
"qs": [
("The main point of the passage is that birds navigate during migration by:",
 ["using several cues, including the sun, stars and Earth's magnetic field, that back one another up", "following older birds at all times", "relying only on the magnetic field", "memorizing maps from birth"], 0,
 "The passage presents several systems and concludes 'The picture that emerges is one of redundancy.'"),
("According to the passage, a bird that uses the sun as a compass must also:",
 ["keep track of the time of day", "see the North Star", "sense the magnetic field", "fly only at noon"], 0,
 "Because the sun moves, the bird 'must also keep track of time,' using an internal clock."),
("In Kramer's experiments, shifting the apparent position of the sun with mirrors caused the starlings to:",
 ["shift the direction they faced by a matching amount", "stop moving entirely", "fly toward the mirrors", "lose interest in migration"], 0,
 "'The birds shifted their orientation by a corresponding amount.'"),
("Emlen's planetarium experiments suggest that indigo buntings:",
 ["learn where north is by observing the rotation of the night sky", "are born knowing the constellations", "cannot see stars", "use the moon rather than stars"], 0,
 "'The birds were not born knowing a map of the constellations; they learned where north was by watching the sky turn.'"),
("According to the passage, the robins' magnetic compass differs from a human compass in that it:",
 ["senses the angle at which field lines dip toward Earth rather than which way is north", "works only during the day", "requires a view of the sky", "points toward the equator"], 0,
 "It 'seemed to sense the angle at which the field lines dip toward the Earth.'"),
("The passage describes the role of cryptochromes as:",
 ["a leading but unconfirmed hypothesis about how birds sense magnetism", "a proven explanation of bird navigation", "a type of bird found in Germany", "a cue birds use to smell their destination"], 0,
 "'How birds sense magnetism remains an active research question. One leading hypothesis involves... cryptochromes.'"),
("The displacement experiments described in the fifth paragraph suggest that:",
 ["experienced adult birds have a sense of location that young birds lack", "young birds are better navigators than adults", "all birds correct for displacement", "birds cannot migrate after being moved"], 0,
 "Young birds continued in their original direction; adults 'frequently correct for the displacement.'"),
("As used in the last paragraph, 'redundancy' most nearly means:",
 ["having multiple systems that can substitute for or check one another", "unnecessary repetition that wastes energy", "the failure of all systems", "the use of only one reliable cue"], 0,
 "The birds use each system 'to check and calibrate the others,' and switch when one is unavailable."),
("Based on the last paragraph, bright city lights on overcast nights are a problem for migrating birds most likely because:",
 ["clouds hide the stars while artificial lights add misleading cues, confusing more than one system", "city lights change Earth's magnetic field", "birds are attracted to the warmth of cities", "overcast nights stop all migration"], 0,
 "Failures happen when a disturbance 'confuses several cues at once'; clouds remove the star compass while lights mislead."),
]},
{
"id": "actS7", "cat": "Science",
"title": "Data representation: the boiling point of water at altitude",
"text": """The temperature at which water boils depends on the air pressure above it. At lower pressure, water molecules escape into the air more easily, so water boils at a lower temperature. Air pressure decreases as altitude (height above sea level) increases.

Table 1 shows typical air pressure and the boiling point of pure water at several altitudes.

Table 1

| Altitude (m) | Air pressure (kPa) | Boiling point of water (°C) |
| 0 | 101.3 | 100.0 |
| 1,000 | 89.9 | 96.7 |
| 2,000 | 79.5 | 93.4 |
| 3,000 | 70.1 | 90.2 |
| 4,000 | 61.6 | 87.0 |
| 5,000 | 54.0 | 83.8 |

Food cooks more slowly in boiling water at high altitude because the water is cooler.""",
"qs": [
("According to Table 1, as altitude increases, air pressure:",
 ["decreases", "increases", "stays the same", "increases, then decreases"], 0,
 "Air pressure falls from 101.3 kPa at sea level to 54.0 kPa at 5,000 m."),
("Based on Table 1, the boiling point of water drops by about how much for each 1,000 m increase in altitude?",
 ["3.2°C", "1.0°C", "10°C", "16°C"], 0,
 "100.0 to 96.7 to 93.4 to 90.2 and so on: about 3.2 to 3.3°C per 1,000 m."),
("Based on Table 1, at an altitude of 2,500 m, water would boil at about:",
 ["91.8°C", "93.4°C", "90.2°C", "95.0°C"], 0,
 "Halfway between 93.4°C (2,000 m) and 90.2°C (3,000 m) is about 91.8°C."),
("A hiker finds that water boils at 87°C. Based on Table 1, the hiker is most likely at an altitude of about:",
 ["4,000 m", "1,000 m", "2,000 m", "5,000 m"], 0,
 "Table 1 lists 87.0°C at 4,000 m."),
("Which statement best explains why pasta takes longer to cook at 3,000 m than at sea level?",
 ["The boiling water is only about 90°C instead of 100°C, so it transfers heat more slowly", "Water boils faster at high altitude", "Pasta absorbs less water at high altitude", "Air pressure is higher at 3,000 m"], 0,
 "At 3,000 m boiling water is about 90.2°C; cooler water cooks food more slowly."),
("A pressure cooker raises the pressure inside the pot above the outside air pressure. Based on the passage, the water inside a pressure cooker would boil at:",
 ["a higher temperature than in an open pot", "a lower temperature than in an open pot", "the same temperature as in an open pot", "0°C"], 0,
 "Lower pressure means a lower boiling point, so higher pressure means a higher boiling point."),
]},
{
"id": "actS8", "cat": "Science",
"title": "Data representation: reaction time and distraction",
"text": """Students tested how distractions affect reaction time. Each participant watched a screen and pressed a button as soon as a red circle appeared. The computer recorded the reaction time in milliseconds (ms). Each participant did 20 trials under each condition, and the results were averaged across 30 participants.

Table 1

| Condition | Average reaction time (ms) | Missed circles (average per 20 trials) |
| No distraction | 285 | 0.2 |
| Music playing | 298 | 0.3 |
| Talking with a partner | 341 | 0.9 |
| Reading text messages on a phone | 412 | 2.6 |

At highway speed (30 m/s), a car travels about 3 cm in each millisecond.""",
"qs": [
("According to Table 1, which condition resulted in the longest average reaction time?",
 ["Reading text messages on a phone", "Talking with a partner", "Music playing", "No distraction"], 0,
 "412 ms, the largest value, is for reading text messages."),
("Compared with no distraction, reading text messages increased the average reaction time by about:",
 ["127 ms", "13 ms", "56 ms", "412 ms"], 0,
 "412 − 285 = 127 ms."),
("Based on Table 1, as reaction time increased across the conditions, the number of missed circles:",
 ["also increased", "decreased", "stayed the same", "had no relationship to reaction time"], 0,
 "Missed circles rose from 0.2 to 0.3, 0.9 and 2.6 as reaction times rose."),
("Using the information about the car, about how much farther would a car at highway speed travel before the driver reacts if the driver is reading a text message instead of not distracted?",
 ["About 3.8 m", "About 0.4 m", "About 12 m", "About 127 m"], 0,
 "127 ms × 3 cm/ms ≈ 381 cm, or about 3.8 m."),
("Why did the students most likely average results across 30 participants?",
 ["To reduce the effect of differences between individuals", "To make reaction times shorter", "To increase the number of distractions", "To test a different color of circle"], 0,
 "Averaging over many people reduces the influence of any one person's unusually fast or slow times."),
("Which conclusion is best supported by the data?",
 ["Phone use slowed reactions more than music or conversation did", "Music has no effect on any person's reaction time", "Talking improves reaction time", "All distractions affect reaction time equally"], 0,
 "Texting produced the largest increase (127 ms) compared with music (13 ms) and talking (56 ms). The data show averages, so they can't show that music has no effect on any person."),
("A student wants to test whether hands-free phone calls slow reactions. Which new condition should she add, keeping everything else the same?",
 ["Talking on a hands-free phone call", "Reading a paper book", "Pressing the button with the other hand", "Using a green circle instead of red"], 0,
 "To test hands-free calls, add that condition and keep the procedure otherwise identical."),
]},
{
"id": "actS9", "cat": "Science",
"title": "Research summary: water filtration through soil",
"text": """Rainwater soaks into the ground at different rates depending on the soil. Students tested how quickly water drains through three soil types and how much sediment remains in the water that drains out.

# Experiment 1

Students packed 500 cm³ of dry sand, loam, and clay into identical funnels lined with filter paper. They poured 200 mL of water into each funnel and measured the volume that drained out in 10 minutes.

| Soil | Water drained in 10 min (mL) |
| Sand | 152 |
| Loam | 96 |
| Clay | 18 |

# Experiment 2

Students repeated Experiment 1 with muddy water (water mixed with fine silt). They measured turbidity, a measure of cloudiness, of the drained water in nephelometric turbidity units (NTU). Higher NTU means cloudier water. The muddy water started at 250 NTU.

| Soil | Turbidity of drained water (NTU) |
| Sand | 64 |
| Loam | 21 |
| Clay | 5 |

# Experiment 3

Students repeated Experiment 1 with sand only, but packed the sand at different depths in the funnel.

| Sand depth (cm) | Water drained in 10 min (mL) | Turbidity of drained muddy water (NTU) |
| 5 | 171 | 112 |
| 10 | 152 | 64 |
| 20 | 128 | 30 |""",
"qs": [
("In Experiment 1, which soil allowed water to drain fastest?",
 ["Sand", "Loam", "Clay", "All drained equally"], 0,
 "Sand drained 152 mL in 10 minutes, the most."),
("Based on Experiments 1 and 2, the soil that drained most slowly also produced:",
 ["the clearest drained water", "the cloudiest drained water", "the most drained water", "no change in turbidity"], 0,
 "Clay drained the least (18 mL) and had the lowest turbidity (5 NTU)."),
("In Experiment 3, as sand depth increased, turbidity of the drained water:",
 ["decreased", "increased", "stayed the same", "increased, then decreased"], 0,
 "112, 64, then 30 NTU as depth went from 5 to 20 cm."),
("Which variable was kept the same in Experiments 1 and 2 but changed in Experiment 3?",
 ["The depth of the soil", "The type of funnel", "The volume of water poured", "The time allowed for draining"], 0,
 "Experiment 3 varied sand depth; the earlier experiments used a set volume of soil and varied soil type."),
("In Experiment 2, sand reduced the turbidity of the muddy water by about:",
 ["74%", "26%", "64%", "250%"], 0,
 "From 250 to 64 NTU is a drop of 186; 186 ÷ 250 ≈ 0.74, or 74%."),
("A town wants a filter that removes as much silt as possible but still lets water through reasonably quickly. Based on the results, which choice is best supported?",
 ["A deep layer of sand", "A thin layer of sand", "A thin layer of clay only", "No soil at all"], 0,
 "Deeper sand lowered turbidity (30 NTU at 20 cm) while still draining 128 mL, far more than clay's 18 mL."),
("Based on Experiment 3, if the sand were 40 cm deep, the volume drained in 10 minutes would most likely be:",
 ["less than 128 mL", "between 128 and 152 mL", "between 152 and 171 mL", "more than 171 mL"], 0,
 "Drained volume fell as depth increased, so 40 cm should give less than the 128 mL at 20 cm."),
]},
{
"id": "actS10", "cat": "Science",
"title": "Research summary: antibiotics and bacterial growth",
"text": """Antibiotics are drugs that kill bacteria or stop them from growing. Researchers tested three antibiotics, X, Y and Z, against two strains of bacteria, Strain 1 and Strain 2.

# Study 1

Researchers spread each strain evenly over agar plates. They placed paper disks soaked in each antibiotic on the plates and incubated them at 37°C for 24 hours. Where the antibiotic stops bacteria from growing, a clear circle, called a zone of inhibition, forms around the disk. A larger zone means the bacteria are more susceptible.

| Antibiotic | Zone diameter, Strain 1 (mm) | Zone diameter, Strain 2 (mm) |
| X | 24 | 23 |
| Y | 18 | 6 |
| Z | 9 | 8 |
| Plain disk (no antibiotic) | 6 | 6 |

The paper disks are 6 mm wide.

# Study 2

Researchers grew Strain 2 in liquid broth with different concentrations of Antibiotic X and measured the number of living bacteria after 24 hours, in millions of cells per mL.

| Concentration of X (μg/mL) | Living bacteria (millions/mL) |
| 0 | 950 |
| 1 | 610 |
| 2 | 140 |
| 4 | 3 |
| 8 | 0 |""",
"qs": [
("In Study 1, which antibiotic was most effective against both strains?",
 ["X", "Y", "Z", "The plain disk"], 0,
 "X produced the largest zones for both strains (24 mm and 23 mm)."),
("What was the purpose of the plain disk with no antibiotic?",
 ["To serve as a control showing the disk itself does not stop growth", "To test a fourth antibiotic", "To feed the bacteria", "To measure the temperature"], 0,
 "Its 6 mm 'zone' is just the disk's width, showing no inhibition without antibiotic."),
("Based on Study 1, Strain 2 appears to be resistant to which antibiotic?",
 ["Y", "X", "Z", "Neither X nor Y"], 0,
 "Y gave an 18 mm zone for Strain 1 but only 6 mm, the width of the disk, for Strain 2: no inhibition."),
("According to Study 2, as the concentration of Antibiotic X increased, the number of living bacteria:",
 ["decreased", "increased", "stayed the same", "increased, then decreased"], 0,
 "950, 610, 140, 3, 0 million per mL."),
("Based on Study 2, the lowest concentration tested that killed or stopped all Strain 2 bacteria was:",
 ["8 μg/mL", "4 μg/mL", "2 μg/mL", "1 μg/mL"], 0,
 "Only at 8 μg/mL did the count reach 0."),
("Based on both studies, a doctor treating an infection caused by Strain 2 would most likely choose:",
 ["Antibiotic X", "Antibiotic Y", "Antibiotic Z", "A plain disk"], 0,
 "X gave a large zone against Strain 2 and eliminated it at 8 μg/mL; Y had no effect, and Z had a small effect."),
("Antibiotic Z produced 9 mm and 8 mm zones. Compared with the plain disk, these results suggest Z:",
 ["had a small effect on both strains", "had no effect on either strain", "was the most effective antibiotic", "helped the bacteria grow"], 0,
 "Zones slightly larger than the 6 mm disk mean Z inhibited growth a little."),
]},
{
"id": "actS11", "cat": "Science",
"title": "Research summary: how temperature affects a gas balloon",
"text": """Students studied how a gas's volume changes with temperature when pressure stays constant. They partly inflated a thin rubber balloon with air, sealed it, and placed it in water baths at different temperatures. They measured the balloon's volume by how much water it displaced.

# Experiment 1

| Water temperature (°C) | Temperature (K) | Balloon volume (mL) |
| 0 | 273 | 910 |
| 20 | 293 | 977 |
| 40 | 313 | 1,044 |
| 60 | 333 | 1,111 |
| 80 | 353 | 1,178 |

The kelvin (K) temperature equals the Celsius temperature plus 273.

# Experiment 2

Students repeated Experiment 1 with a balloon filled with helium instead of air. They found the volumes at each temperature were within 1% of those in Experiment 1.""",
"qs": [
("According to Experiment 1, as temperature increased, the balloon's volume:",
 ["increased", "decreased", "stayed the same", "decreased, then increased"], 0,
 "Volume rose from 910 mL to 1,178 mL."),
("Based on Experiment 1, for each 20°C increase, the volume increased by about:",
 ["67 mL", "20 mL", "100 mL", "268 mL"], 0,
 "977 − 910 = 67; each step adds 67 mL."),
("Based on Experiment 1, the balloon's volume at 50°C would be closest to:",
 ["1,078 mL", "1,044 mL", "1,111 mL", "1,000 mL"], 0,
 "Halfway between 1,044 (40°C) and 1,111 (60°C) is about 1,078 mL."),
("Volume divided by kelvin temperature in Experiment 1 is about 3.33 mL/K at every temperature. This shows that the volume is:",
 ["directly proportional to the kelvin temperature", "inversely proportional to the kelvin temperature", "unrelated to temperature", "proportional to the Celsius temperature"], 0,
 "A constant ratio V/T means V is directly proportional to T in kelvins (Charles's law)."),
("The results of Experiment 2 suggest that, under these conditions:",
 ["different gases change volume with temperature in nearly the same way", "helium expands much more than air", "helium does not change volume", "air shrinks when heated"], 0,
 "Helium volumes were within 1% of air volumes at every temperature."),
("If the pattern in Experiment 1 continues, at what temperature would the balloon's volume theoretically shrink to zero?",
 ["About −273°C", "About 0°C", "About −100°C", "About 273°C"], 0,
 "V is proportional to kelvin temperature, so V = 0 at 0 K, which is −273°C. Real gases liquefy before reaching this."),
("Why did the students seal the balloon before placing it in the water baths?",
 ["To keep the amount of gas constant", "To raise the pressure", "To keep the water out of the bath", "To make the balloon heavier"], 0,
 "Sealing kept the same amount of gas inside, so only temperature changed the volume."),
]},
{
"id": "actS12", "cat": "Science",
"title": "Conflicting viewpoints: why is the Moon's surface covered in craters but Earth's is not?",
"text": """The Moon's surface is covered with craters, while Earth has relatively few visible ones. Two students explain the difference.

# Student 1

Earth and the Moon have been hit by similar numbers of objects per square kilometer over their history, because they are so close together in space. Earth's craters have mostly disappeared because Earth's surface is constantly changing. Wind, water and ice erode crater rims, sediment fills crater bowls, plants cover the land, and plate tectonics recycles old crust into the mantle. The Moon has almost no atmosphere, no liquid water and no plate tectonics, so its craters remain for billions of years.

# Student 2

Earth's atmosphere protects it from most impacts. Small objects entering Earth's atmosphere heat up from friction with the air and burn up as meteors before reaching the ground. The Moon has no atmosphere, so every object, large or small, reaches the surface and makes a crater. This is the main reason Earth has fewer craters than the Moon.""",
"qs": [
("Student 1 explains the lack of craters on Earth mainly by processes that:",
 ["erase craters after they form", "prevent objects from reaching Earth", "make objects avoid Earth", "only affect the Moon"], 0,
 "Student 1 cites erosion, sediment, plants and plate tectonics, which remove craters after impact."),
("Student 2 explains the lack of craters on Earth mainly by:",
 ["the atmosphere stopping many objects before they hit the ground", "erosion by wind and water", "plate tectonics", "Earth being farther from the asteroid belt"], 0,
 "Student 2 says small objects 'burn up as meteors before reaching the ground.'"),
("Both students would most likely agree that the Moon:",
 ["has no significant atmosphere", "has active plate tectonics", "is hit by fewer objects than Earth", "has liquid water that erodes craters"], 0,
 "Student 1 says the Moon has 'almost no atmosphere'; Student 2 says it has 'no atmosphere.'"),
("Which finding would most strongly support Student 1?",
 ["The oldest regions of Earth's crust that have changed little show more craters than younger regions", "Small meteors often burn up in Earth's atmosphere", "The Moon has no atmosphere", "Large asteroids pass through the atmosphere without slowing"], 0,
 "If old, stable crust keeps more craters, surface renewal (Student 1's idea) explains why most crust lacks them."),
("Large objects, such as asteroids several kilometers wide, pass through the atmosphere without burning up. This fact is a problem mainly for:",
 ["Student 2, because large impacts should still have left many large craters on Earth", "Student 1, because erosion cannot affect large craters", "both students equally", "neither student, because large objects never hit Earth"], 0,
 "If the atmosphere can't stop large objects, Student 2's explanation can't account for the missing large craters; erosion and recycling (Student 1) can."),
("Mars has a thin atmosphere and little erosion today, and its old southern highlands are heavily cratered. Which student's explanation is better supported by this observation?",
 ["Student 1, because craters survive where surface change is slow", "Student 2, because Mars has a thick atmosphere", "Student 2, because Mars has no craters", "Neither, because Mars has no surface"], 0,
 "Mars's old, little-changed surface keeps its craters, matching Student 1's idea that craters last where surfaces don't change. (Scientists in fact think both factors matter, with surface renewal the larger one for big craters.)"),
]},
]
