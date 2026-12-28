document.addEventListener('keydown',e=>{if(e.key==='Tab'||e.key==='Enter'||e.key===' '||e.key.startsWith('Arrow'))window.__v8key=Date.now()},true);
/* McLearn Arena 8 Grand Collection — original social games, deliberately local/offline.
   Existing v7 engines, progress, rules and navigation remain intact. */
(() => {
'use strict';
const S = window.McShared, $ = id => document.getElementById(id), L = S.LS;
const esc = x => String(x).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const shuffle = arr => {const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)), pick=a=>a[Math.floor(Math.random()*a.length)];
const groups = [
 {id:'cookout',name:'Saturday Cookout',sub:'Good food, backyard challenges and friendly rivalry.',art:4,c:'cookout'},
 {id:'friday',name:'Friday Night Live',sub:'Rhythm, music and friendly competition.',art:7,c:'friday'},
 {id:'sunday',name:"Sunday at Mama’s",sub:'Wisdom, fellowship and family traditions.',art:8,c:'sunday'},
 {id:'kitchen',name:'The Kitchen Table',sub:'Dominoes, cards and familiar faces.',art:0,c:'partner'},
 {id:'reunion',name:'Family Reunion',sub:'Generations come together for the crown.',art:11,c:'reunion'},
 {id:'quiet',name:'The Quiet Corner',sub:'Take a breath with a solo puzzle.',art:1,c:'quiet'}
];
const defs = [
 ['pitmaster','Pitmaster Championship','cookout',4,'grill','Master the grill in a simulated cooking contest.','Match the requested heat, time and seasoning to earn a judge’s score.','Game of simulated grilling; the values are fictional game units, not food-safety instructions.'],
 ['potato','Who Made the Potato Salad?','cookout',5,'detective','Follow clues to identify the mystery cook.','Read the clues and choose the only family cook matching all of them.','Deduction challenge'],
 ['plate','Fix Me a Plate','cookout',5,'plate','Remember a guest’s order, then build their plate.','Study the requested dishes; recreate the correct plate in order from memory.','Memory and service'],
 ['backyard','Backyard Boss','cookout',6,'aim','Aim and throw in three backyard contests.','Adjust aim and power for wind and distance; land close to the target.','Beanbag toss, ring toss and horseshoes simulation'],
 ['dj','DJ Battle: Control the Crowd','friday',7,'rhythm','Memorize and replay a sequence of rhythm pads.','Study the beat-pad sequence, then replay it in order.','Original rhythm challenge; no copyrighted recordings'],
 ['generations','Generations Battle','reunion',8,'quiz','Compete across generations of culture and knowledge.','Answer a rotating set of questions about everyday history, music, culture and technology.','Knowledge challenge'],
 ['grandma','Grandma Said What?','sunday',9,'sayings','Finish the familiar expression.','Choose the phrase that completes a traditional saying; review its meaning.','Wisdom and language challenge'],
 ['sundayschool','Sunday School Showdown','sunday',10,'bible','Explore Bible stories and characters.','Choose the correct answer to an original Bible knowledge question.','Bible knowledge; questions use broad familiar narratives'],
 ['court','Cookout Court','reunion',8,'court','Settle lighthearted family debates with a real local jury.','Pass the device to two advocates; each makes a case, then the jury votes.','Local group play; no AI impersonation or online voting'],
 ['fishfry','Fish Fry Change','cookout',5,'change','Run the family fish-fry counter with quick mental math.','Work out the change from a fictional order, then choose the exact amount.','Arithmetic practice; no real money, purchases or wagers.'],
 ['porchlight','Porchlight Paths','reunion',8,'route','Walk the neighborhood and find the shortest safe route home.','Move one space at a time along open sidewalks; reach the porch in the fewest steps.','Original grid-route puzzle; no timed reactions required.'],
 ['blockline','Block Party Lineup','friday',7,'lineup','Put the neighborhood performers in the correct order.','Use position clues to arrange the performers in order.','Original logic and sequencing challenge.'],
 ['crown','The Family Crown','reunion',11,'mix','Earn the crown across knowledge, memory and precision.','Alternate a quiz, a memory plate and a backyard throw.','Three-skill championship']
].map(([v,title,room,art,kind,sub,goal,theme])=>({v,title,room,art,kind,sub,goal,theme}));
const catalog=defs.map(d=>({v:d.v,title:d.title,sub:d.sub,cats:['orig',d.room],icon:'showdown',h1:'#2a1720',h2:'#cba45d',original:true,art:d.art,keys:'mclearn original '+d.room+' '+d.kind,stat:()=>{const p=L.get('v8-'+d.v+'-best',0);return p?'Best '+p:'New game'}}));
const topics=[
 ['Which decade first saw the Apollo 11 Moon landing?',['1960s','1970s','1950s','1980s'],0,'Apollo 11 landed in 1969.'],
 ['What device commonly played cassette tapes on the go?',['Portable cassette player','Slide projector','Typewriter','Film camera'],0,'Portable cassette players made music mobile.'],
 ['Which instrument has black and white keys?',['Piano','Trumpet','Violin','Drum'],0,'The piano uses a keyboard to produce notes.'],
 ['What is a vinyl record played on?',['Turntable','Scanner','Projector','Calculator'],0,'A turntable rotates a record beneath a stylus.'],
 ['Which state is home to Jackson and the Mississippi Delta?',['Mississippi','Alabama','Georgia','Texas'],0,'Jackson is Mississippi’s capital.'],
 ['What does a hometown library lend?',['Books','Driver licenses','Gasoline','Airline tickets'],0,'Libraries lend books and other resources.'],
 ['What carries a televised picture and sound through the air?',['Broadcast signal','Postal stamp','Compass','Thermometer'],0,'A broadcast signal carries information.'],
 ['Which artist is known for blues guitar and the song “The Thrill Is Gone”?',['B.B. King','Louis Armstrong','Duke Ellington','Scott Joplin'],0,'B.B. King was a major blues guitarist.'],
 ['What does an album’s liner note typically contain?',['Credits and recording information','A grocery receipt','A road map','A weather forecast'],0,'Liner notes identify contributors and context.'],
 ['What does a decade represent?',['Ten years','Five years','Twelve months','A century'],0,'A decade is ten years.'],
 ['What instrument is frequently associated with jazz musician Louis Armstrong?',['Trumpet','Harp','Tuba','Flute'],0,'Armstrong was a celebrated trumpet player.'],
 ['Which is a form of digital communication?',['Email','Stone carving','Smoke-free cooking','Handwritten postcard'],0,'Email sends electronic messages.'],
 ["What year did the first iPhone go on sale?", ["2007", "2001", "2012", "1998"], 0, "Apple released the first iPhone in June 2007."],
 ["Which format replaced cassettes for many listeners in the 1980s and 1990s?", ["Compact disc (CD)", "Vinyl 78", "Wax cylinder", "Reel film"], 0, "CDs became the leading music format in the 1990s."],
 ["What did people use to rewind a cassette when the player wasn’t handy?", ["A pencil", "A spoon", "A comb", "A stapler"], 0, "Turning the reel with a pencil saved batteries."],
 ["Which Motown group sang “My Girl”?", ["The Temptations", "The Supremes", "The Jackson 5", "The Four Tops"], 0, "The Temptations released “My Girl” in 1964."],
 ["Who was the lead singer of The Supremes?", ["Diana Ross", "Aretha Franklin", "Gladys Knight", "Patti LaBelle"], 0, "Diana Ross led The Supremes in the 1960s."],
 ["Which city is known as the birthplace of Motown Records?", ["Detroit", "Memphis", "Atlanta", "Chicago"], 0, "Berry Gordy founded Motown in Detroit in 1959."],
 ["Who is called the “Queen of Soul”?", ["Aretha Franklin", "Tina Turner", "Whitney Houston", "Mahalia Jackson"], 0, "Aretha Franklin earned the title in the 1960s."],
 ["Which TV dance show hosted by Don Cornelius started in 1971?", ["Soul Train", "American Bandstand", "In Living Color", "Showtime at the Apollo"], 0, "Soul Train premiered in 1971."],
 ["What did a pager do?", ["Showed a number to call back", "Played movies", "Took photos", "Printed letters"], 0, "Pagers displayed a callback number or short message."],
 ["What sound did dial-up internet make when connecting?", ["Screeches and beeps", "Silence", "A song", "A doorbell"], 0, "Dial-up modems “talked” over phone lines with audible tones."],
 ["Which game console did Nintendo release in North America in 1985?", ["Nintendo Entertainment System", "PlayStation", "Xbox", "Wii"], 0, "The NES launched in North America in 1985."],
 ["What do you call a recorded mix of songs passed between friends on tape?", ["Mixtape", "Playlist file", "Podcast", "Ringtone"], 0, "Mixtapes were hand-made song collections."],
 ["Which Mississippi city is the state capital?", ["Jackson", "Biloxi", "Tupelo", "Hattiesburg"], 0, "Jackson is the capital of Mississippi."],
 ["Which Mississippi city is the birthplace of Elvis Presley?", ["Tupelo", "Natchez", "Oxford", "Meridian"], 0, "Elvis Presley was born in Tupelo in 1935."],
 ["Which river forms much of Mississippi’s western border?", ["Mississippi River", "Ohio River", "Tennessee River", "Red River"], 0, "The Mississippi River runs along the state’s west side."],
 ["What style of music grew from the Mississippi Delta?", ["Delta blues", "Polka", "Bluegrass only", "K-pop"], 0, "The Delta is widely called the birthplace of the blues."],
 ["What is the “Juneteenth” holiday about?", ["The end of slavery in the United States", "The first Moon landing", "Independence from Britain", "Labor rights"], 0, "It marks June 19, 1865, when news of emancipation reached Galveston, Texas."],
 ["Who gave the “I Have a Dream” speech?", ["Martin Luther King Jr.", "Malcolm X", "Frederick Douglass", "John Lewis"], 0, "Dr. King gave it at the 1963 March on Washington."],
 ["Who refused to give up her bus seat in Montgomery in 1955?", ["Rosa Parks", "Harriet Tubman", "Coretta Scott King", "Fannie Lou Hamer"], 0, "Rosa Parks’ arrest sparked the Montgomery Bus Boycott."],
 ["Fannie Lou Hamer was a civil rights leader from which state?", ["Mississippi", "Ohio", "Maine", "Oregon"], 0, "Hamer organized voters in the Mississippi Delta."],
 ["What did people use before streaming to rent movies?", ["Video rental stores", "Libraries only", "Gas stations only", "Radio"], 0, "Video stores rented VHS tapes and later DVDs."],
 ["Which phone feature lets you send short typed messages?", ["Text messaging", "Fax", "Telegraph", "Pager tone"], 0, "Text messages (SMS) spread widely in the 2000s."],
 ["What does “HBCU” stand for?", ["Historically Black Colleges and Universities", "Higher Business College Union", "Home-Based College Unit", "Historic Building Conservation Unit"], 0, "HBCUs were founded mainly to educate Black Americans."],
 ["Jackson State University is in which city?", ["Jackson, Mississippi", "Jackson, Tennessee", "Jacksonville, Florida", "Jackson Hole, Wyoming"], 0, "JSU is an HBCU in Jackson, Mississippi."],
 ["Which instrument does a drummer use a “hi-hat” on?", ["Drum kit", "Guitar", "Piano", "Saxophone"], 0, "A hi-hat is a pair of cymbals on a drum kit."],
 ["What do you call the low-pitched string instrument in a band, often four strings?", ["Bass guitar", "Ukulele", "Banjo", "Mandolin"], 0, "The bass guitar usually has four strings."],
 ["What does a DJ use to blend two songs together?", ["A mixer", "A blender", "A stapler", "A typewriter"], 0, "A DJ mixer combines and fades between sources."],
 ["How many years are in a century?", ["100", "10", "50", "1,000"], 0, "A century is 100 years."],
 ["What did a “boombox” do?", ["Played radio and tapes loudly on the go", "Cooked food", "Measured rain", "Printed photos"], 0, "Portable stereos were popular in the 1980s."],
 ["What app category lets you join video calls with family far away?", ["Video chat", "Calculator", "Flashlight", "Weather"], 0, "Video chat apps connect people face to face."]
];
const sayings=[
 ['A stitch in time saves…',['nine','twenty','money','daylight'],0,'Fix a small problem early before it becomes bigger.'],
 ['Don’t count your chickens before…',['they hatch','the bell rings','you eat','the rain stops'],0,'Avoid assuming a result before it happens.'],
 ['A watched pot never…',['boils','cools','shines','falls'],0,'Waiting can make time feel slower.'],
 ['Many hands make…',['light work','heavy bags','quick money','new shoes'],0,'Teamwork makes work easier.'],
 ['Look before you…',['leap','sleep','eat','sing'],0,'Think about the consequences before acting.'],
 ['Where there’s a will, there’s…',['a way','a wall','a wheel','a window'],0,'Determination helps overcome challenges.'],
 ['Actions speak louder than…',['words','music','cars','bells'],0,'What you do matters more than what you say.'],
 ['The early bird catches the…',['worm','rain','train','leaf'],0,'Getting started early can help.'],
 ['Don’t put all your eggs in one…',['basket','pan','box','cup'],0,'Avoid relying on a single option.'],
 ['Slow and steady wins the…',['race','raffle','game of chance','argument'],0,'Persistence can overcome haste.'],
 ['Two heads are better than…',['one','three','five','ten'],0,'Working together can improve decisions.'],
 ['Practice makes…',['perfect','a shortcut','a rule','a recipe'],0,'Repeated practice helps build skill.'],
 ["Don’t judge a book by its…", ["cover", "author", "price", "last page"], 0, "Look past first impressions."],
 ["The apple doesn’t fall far from the…", ["tree", "basket", "table", "store"], 0, "Children often resemble their parents."],
 ["You can lead a horse to water, but you can’t make it…", ["drink", "run", "sing", "sleep"], 0, "You can offer help, but people must choose to take it."],
 ["If it ain’t broke, don’t…", ["fix it", "sell it", "paint it", "move it"], 0, "Leave working things alone."],
 ["Every cloud has a silver…", ["lining", "spoon", "dollar", "edge"], 0, "Something good can come from hard times."],
 ["Birds of a feather flock…", ["together", "south", "at dawn", "in silence"], 0, "People with similar interests tend to gather."],
 ["Don’t cry over spilled…", ["milk", "tea", "water", "juice"], 0, "Don’t dwell on mistakes you can’t undo."],
 ["When it rains, it…", ["pours", "clears", "freezes", "stops"], 0, "Troubles often come all at once."],
 ["Kill them with…", ["kindness", "patience only", "silence", "money"], 0, "Answer rudeness with kindness."],
 ["What goes around comes…", ["around", "back home", "to church", "too late"], 0, "Actions tend to come back to you."],
 ["A closed mouth don’t get…", ["fed", "heard", "paid", "tired"], 0, "If you don’t ask, you won’t receive."],
 ["Don’t let your mouth write a check your…", ["behind can’t cash", "wallet can’t hold", "bank won’t take", "hands can’t sign"], 0, "Don’t make claims you can’t back up."],
 ["Every shut eye ain’t…", ["sleep", "closed", "resting", "dreaming"], 0, "Someone may be paying attention even if they look away."],
 ["You made your bed, now…", ["lie in it", "make another", "wash the sheets", "sell it"], 0, "Accept the consequences of your choices."],
 ["The squeaky wheel gets the…", ["grease", "road", "car", "repair bill"], 0, "Those who speak up get attention."],
 ["Too many cooks spoil the…", ["broth", "dinner bell", "kitchen", "recipe card"], 0, "Too many people in charge can ruin the work."],
 ["Bless your…", ["heart", "hands", "home", "plate"], 0, "A Southern phrase that can mean sympathy — or gentle shade."],
 ["Don’t bite the hand that…", ["feeds you", "shakes yours", "writes", "waves"], 0, "Don’t hurt those who help you."],
 ["Rome wasn’t built in a…", ["day", "week", "hurry", "storm"], 0, "Big things take time."],
 ["Better late than…", ["never", "early", "sorry", "tomorrow"], 0, "Arriving late beats not coming at all."],
 ["An ounce of prevention is worth a pound of…", ["cure", "gold", "sugar", "trouble"], 0, "Preventing a problem beats fixing it."],
 ["Hard head makes a soft…", ["behind", "pillow", "heart", "landing"], 0, "Not listening leads to painful lessons."],
 ["Can’t see the forest for the…", ["trees", "leaves", "fence", "fog"], 0, "Too focused on details to see the big picture."],
 ["The proof is in the…", ["pudding", "paper", "pot", "pie crust"], 0, "Judge by results."],
 ["You catch more flies with honey than with…", ["vinegar", "salt", "water", "sugar"], 0, "Kindness works better than harshness."],
 ["It’s raining cats and…", ["dogs", "birds", "frogs", "mice"], 0, "It’s raining very hard."],
 ["Let sleeping dogs…", ["lie", "eat", "bark", "run"], 0, "Don’t stir up old trouble."],
 ["Fool me once, shame on you; fool me twice, shame on…", ["me", "them", "everybody", "the weather"], 0, "Learn from being tricked."],
 ["Ain’t no use in crying over…", ["spilt milk", "burnt toast", "lost keys", "rain"], 0, "A Southern twist on letting go of mistakes."],
 ["God don’t like…", ["ugly", "Mondays", "noise", "waiting"], 0, "Treat people right; bad behavior catches up with you."]
];
const bible=[
 ['Who built the ark in Genesis?',['Noah','Moses','David','Solomon'],0,'Noah builds the ark in Genesis 6–9.'],
 ['Who led the Israelites out of Egypt?',['Moses','Peter','Paul','Samuel'],0,'Exodus recounts Moses leading the Israelites.'],
 ['Which shepherd defeated Goliath?',['David','Joseph','Joshua','Jonah'],0,'The story appears in 1 Samuel 17.'],
 ['Who was swallowed by a great fish?',['Jonah','Daniel','Elijah','Isaiah'],0,'Jonah 1–2 tells this story.'],
 ['Which book opens with creation?',['Genesis','Revelation','Acts','Romans'],0,'Genesis opens with the creation account.'],
 ['Who was known for asking God for wisdom?',['Solomon','Cain','Esau','Saul'],0,'Solomon asks for wisdom in 1 Kings 3.'],
 ['Who was placed in a den of lions?',['Daniel','Noah','Aaron','John'],0,'Daniel 6 tells the account.'],
 ['What is the name of Jesus’ mother?',['Mary','Ruth','Esther','Martha'],0,'Mary is identified in the Gospel accounts.'],
 ['Who was Ruth’s mother-in-law?',['Naomi','Sarah','Rebecca','Deborah'],0,'The book of Ruth recounts their relationship.'],
 ['Which disciple denied knowing Jesus three times?',['Peter','Thomas','John','Andrew'],0,'The denial appears in the Gospel accounts.'],
 ['Which biblical book contains many songs and prayers?',['Psalms','Numbers','Esther','Acts'],0,'Psalms is a collection of poetic texts.'],
 ['Who received a coat of many colors in a familiar translation?',['Joseph','Jacob','Isaac','Abraham'],0,'Genesis 37 recounts Joseph’s distinctive garment.'],
 ["Who was the first man in Genesis?", ["Adam", "Abel", "Seth", "Enoch"], 0, "Genesis 2 names Adam."],
 ["Who were Adam and Eve’s first two sons?", ["Cain and Abel", "Jacob and Esau", "Moses and Aaron", "Peter and Andrew"], 0, "Genesis 4 tells of Cain and Abel."],
 ["What sign did God set in the sky after the flood?", ["A rainbow", "A star", "A cloud of fire", "An eclipse"], 0, "Genesis 9 describes the rainbow covenant."],
 ["Who was the father of Isaac?", ["Abraham", "Jacob", "Noah", "Lot"], 0, "Abraham and Sarah’s son was Isaac."],
 ["Who had twelve sons who became the tribes of Israel?", ["Jacob", "Abraham", "David", "Joshua"], 0, "Jacob’s sons founded the twelve tribes."],
 ["What did Moses see that was burning but not consumed?", ["A bush", "A tree", "A tent", "A chariot"], 0, "Exodus 3 recounts the burning bush."],
 ["How many commandments did God give Moses?", ["Ten", "Seven", "Twelve", "Five"], 0, "The Ten Commandments are in Exodus 20."],
 ["Whose walls fell after the Israelites marched around them?", ["Jericho", "Babylon", "Nineveh", "Rome"], 0, "Joshua 6 tells of Jericho."],
 ["Which judge had great strength tied to his hair?", ["Samson", "Gideon", "Eli", "Samuel"], 0, "Judges 13–16 tells Samson’s story."],
 ["Which queen risked her life to save her people?", ["Esther", "Jezebel", "Sheba", "Vashti"], 0, "The book of Esther recounts her courage."],
 ["Who was the first king of Israel?", ["Saul", "David", "Solomon", "Samuel"], 0, "Samuel anointed Saul as the first king."],
 ["Which prophet was taken up in a whirlwind?", ["Elijah", "Elisha", "Jeremiah", "Amos"], 0, "2 Kings 2 describes Elijah’s departure."],
 ["In which town was Jesus born?", ["Bethlehem", "Nazareth", "Jerusalem", "Capernaum"], 0, "Matthew and Luke place the birth in Bethlehem."],
 ["Who baptized Jesus in the Jordan River?", ["John the Baptist", "Peter", "Paul", "James"], 0, "All four Gospels describe John’s ministry."],
 ["What was Jesus’ first miracle in the Gospel of John?", ["Turning water into wine", "Walking on water", "Feeding five thousand", "Healing a blind man"], 0, "John 2 tells of the wedding at Cana."],
 ["How many disciples did Jesus choose as the Twelve?", ["12", "7", "10", "40"], 0, "The Gospels list twelve apostles."],
 ["What did Jesus feed five thousand people with?", ["Five loaves and two fish", "Manna", "Ten loaves and honey", "Figs and grapes"], 0, "The feeding appears in all four Gospels."],
 ["Who climbed a sycamore tree to see Jesus?", ["Zacchaeus", "Nicodemus", "Lazarus", "Bartimaeus"], 0, "Luke 19 tells this story."],
 ["Whom did Jesus raise from the dead in Bethany?", ["Lazarus", "Jairus", "Stephen", "Timothy"], 0, "John 11 recounts Lazarus."],
 ["Which parable tells of a son who returns home and is welcomed?", ["The prodigal son", "The sower", "The talents", "The mustard seed"], 0, "Luke 15 tells the parable."],
 ["Which parable is about helping a stranger on the road?", ["The good Samaritan", "The lost coin", "The ten virgins", "The rich fool"], 0, "Luke 10 tells the parable."],
 ["Who betrayed Jesus?", ["Judas Iscariot", "Thomas", "Matthew", "Philip"], 0, "The Gospels name Judas."],
 ["Which disciple doubted until he saw Jesus’ wounds?", ["Thomas", "John", "Andrew", "Bartholomew"], 0, "John 20 tells of Thomas."],
 ["On which day did the Holy Spirit come in Acts 2?", ["Pentecost", "Passover", "Sabbath", "Purim"], 0, "Acts 2 describes Pentecost."],
 ["Who was blinded on the road to Damascus?", ["Saul (Paul)", "Peter", "Barnabas", "Silas"], 0, "Acts 9 tells of Saul’s conversion."],
 ["Which book comes right after the four Gospels?", ["Acts", "Romans", "Revelation", "Hebrews"], 0, "Acts follows John."],
 ["Which psalm begins “The Lord is my shepherd”?", ["Psalm 23", "Psalm 1", "Psalm 100", "Psalm 150"], 0, "Psalm 23 is among the best known."],
 ["Who wrote many of the Psalms?", ["David", "Solomon", "Moses", "Isaiah"], 0, "Many psalms are attributed to David."],
 ["What is the last book of the Bible?", ["Revelation", "Jude", "Malachi", "Acts"], 0, "Revelation closes the New Testament."],
 ["Which chapter is often called the “love chapter”?", ["1 Corinthians 13", "John 3", "Genesis 1", "Psalm 91"], 0, "1 Corinthians 13 describes love."]
];
const foods=['Ribs','Cornbread','Mac & cheese','Baked beans','Coleslaw','Corn','Greens','Sweet potato','Fruit salad','Lemonade'];
const cooks=[['Mama Jean','yellow apron','pickle relish','green bowl'],['Uncle Ray','blue apron','dill','white bowl'],['Miss Loretta','yellow apron','mustard','blue bowl'],['Cousin Dre','blue apron','paprika','red bowl'],['Aunt Evelyn','red apron','pickle relish','white bowl'],['Brother Earl','green apron','dill','red bowl'],["Aunt Pearl", "red apron", "paprika", "glass bowl"],["Cousin Tasha", "green apron", "mustard", "white bowl"],["Big Mike", "black apron", "pickle relish", "blue bowl"],["Grandma Lou", "yellow apron", "dill", "glass bowl"],["Deacon Earl", "blue apron", "paprika", "green bowl"],["Sister Bev", "red apron", "sweet relish", "white bowl"]];
const cases=['Who gets the last piece of cornbread?','Should the cook control the playlist?','Is the best seat saved for Grandma?','Should a domino slam count as style points?','Who should pack the leftovers first?','Is a second plate before dessert acceptable?','Should kids choose the next family game?','Who gets to name the family reunion team?','Should the dessert table open early?','Should the cookout start with music or games?'];
const modeText={standard:'Friendly defaults; play the regular game.',custom:'Choose difficulty and round count (and judge names in Court).',tournament:'Three equal-difficulty Intermediate heats; win by reaching the championship score. No money or external leaderboard.',trinity:'Three stages: Foundation, Focus and Mastery. Complete all three at rising difficulty; average 75 and score at least 60 in every stage.'};
const levels=['Beginner','Intermediate','Expert'];
const detail={
 change:['Read the fictional order, amount paid and price; choose the correct change.','Exact change earns 100 points; incorrect earns 0, with an explanation.','Beginner: single item; Intermediate: multiples; Expert: two item types.'],
 route:['Start at the street and move up, down, left, or right. Blocked tiles cannot be entered.','100 points for the shortest route; subtract 10 points for each extra move.','Beginner: 4×4; Intermediate: 5×5; Expert: 6×6, with more obstacles.'],
 lineup:['Read the position clues, select starting positions, and arrange the performers. Undo or reset before submitting.','Each correct position earns an equal share of 100 points.','Beginner: three performers; Intermediate: four; Expert: five.'],
 grill:['Set heat, time and seasoning to match the judge’s order. Fictional units only.','Score = 100 minus the combined absolute heat/time error and any seasoning penalty, multiplied by the difficulty penalty.','Beginner: 1.5× error; Intermediate: 2×; Expert: 3×.'],
 detective:['Read the clue cards and compare every cook’s apron, seasoning and bowl.','Select the uniquely matching cook. Correct earns 100; incorrect earns 0.','Beginner: 3 suspects/3 clues; Intermediate: 4 suspects/3 clues; Expert: 5 suspects/2 clues.'],
 plate:['Study the entire food order before hiding it, then tap foods in exactly that order.','Each correct position earns an equal share of 100 points.','Beginner: 3 foods; Intermediate: 4; Expert: 5.'],
 aim:['Read target distance and wind. Set aim near 50 minus wind, then use power to match distance.','Score is 100 minus distance error multiplied by the difficulty penalty.','Beginner: 1.5× error; Intermediate: 2×; Expert: 3×.'],
 rhythm:['Study the beat sequence, hide it, then tap the pads in the same order.','Each correct position earns an equal share of 100 points. No musical timing requirement.','Beginner: 3 beats; Intermediate: 4; Expert: 5.'],
 quiz:['Read the question, choose one answer, and review the explanation.','Correct earns 100; incorrect earns 0.','Beginner: 2 choices; Intermediate: 3; Expert: 4.'],
 sayings:['Complete each familiar expression, then review its meaning.','Correct earns 100; incorrect earns 0.','Beginner: 2 choices; Intermediate: 3; Expert: 4.'],
 bible:['Select an answer and review the associated Bible story reference.','Correct earns 100; incorrect earns 0.','Beginner: 2 choices; Intermediate: 3; Expert: 4.'],
 court:['Two advocates take turns presenting arguments. A separate jury records one collective verdict.','A jury verdict earns one point; a tie splits the point. Most points wins.','Beginner: informal discussion; Intermediate: give specific reasons; Expert: address a counterargument. Jury is responsible for judging the debate.'],
 mix:['Cycle between knowledge, memory and precision challenges.','Score each round out of 100; average all rounds.','Difficulty changes answer choices, sequence length and throw precision.']
};
const availableModes=d=>d.kind==='court'?Object.entries(modeText).filter(([k])=>k==='standard'||k==='custom'):Object.entries(modeText);
const guides=defs.reduce((o,d)=>(o[d.v]={goal:d.goal,turn:[detail[d.kind][0],detail[d.kind][1],'Select a format, then Start. After a round, read feedback and continue.'],win:[d.kind==='court'?'Each jury vote awards a point to an advocate. The advocate with the most votes wins; ties are shared.':'Every round earns 0–100 points. Your final score is the average. Reach the mode target to win.'],modes:availableModes(d).map(([k,v])=>[k[0].toUpperCase()+k.slice(1),d.kind==='court'?(k==='standard'?'Five jury verdicts; most points wins.':'Choose jury rounds and discussion difficulty.'):v]),keys:['Use touch, mouse, or Tab and Enter. Labeled sliders also support arrow keys.'],tips:[d.theme,detail[d.kind][2],d.kind==='court'?'Start with informal discussion; every verdict comes from the jury.':'Start at Beginner before attempting Expert or Trinity.']},o),{});
if(S.howto&&S.howto._G) Object.assign(S.howto._G,guides);
let current=null;

// Local career ledger. No purchases, expiry, deductions or cash redemption.
const ledger='originals-career-1';
function calendar(){
 const t=new Date(),day=Math.floor(Date.UTC(t.getFullYear(),t.getMonth(),t.getDate())/86400000);
 return {day,picks:[0,4,8].map(i=>defs[(day+i)%defs.length])};
}
function career(){
 const x=L.get(ledger,null),{day}=calendar();
 const c=x&&Number.isSafeInteger(x.total)&&x.games?x:{total:0,games:{}};
 if(c.day!==day){c.day=day;c.today=[]}
 return c;
}
const ranks=[[0,'Rookie'],[150,'Regular'],[400,'Headliner'],[900,'All-Star'],[1800,'Legend']];
function medal(c){return ranks.filter(r=>r[0]<=c.total).at(-1)[1]}
function board(c,recap=''){
 const {picks}=calendar(),next=ranks.find(r=>r[0]>c.total);
 const cups=defs.filter(d=>c.games[d.v]?.cup).length;
 return `<section class="career" aria-label="Originals career">
 <small>MCLEARN ORIGINALS · ${medal(c)} · ${cups}/13 cups</small>
 <h2>${c.total.toLocaleString()} Arena Points</h2>
 ${recap}
 <progress max="${next?.[0]||Math.max(1800,c.total)}" value="${c.total}" aria-label="Career progress"></progress>
 <p>${next?next[0]-c.total+' to '+next[1]:'Legend rank earned'} · ${c.total<150?'Gold trim at 150':'Gold trim earned'} · ${cups<3?'Win 3 different cups to unlock Masters':'Masters unlocked'}</p>
 <strong>Today’s three tables</strong>
 <p>Finish each for +25. Complete all three for another +75. New lineup at local midnight.</p>
 <div>${picks.map(d=>'<button data-go="'+d.v+'">'+(c.today.includes(d.v)?'✓ ':'')+esc(d.title)+'</button>').join('')}</div>
 <small>Saved on this browser · No cash value</small></section>`;
}
function refreshCareer(){
 const c=career();document.body.classList.toggle('career-gold',c.total>=150);
 const box=$('career-home');if(box)box.innerHTML=board(c);
}
const home=document.createElement('div');home.id='career-home';
($('shelves')||$('view-lobby')).before(home);refreshCareer();
window.addEventListener('storage',refreshCareer);document.addEventListener('visibilitychange',refreshCareer);
function settle(d,st,won,beat){
 const c=career(),g=c.games[d.v]||={plays:0,best:0},court=d.kind==='court';
 const parts=[['Finish',10]],cup=st.cup&&won;
 if(!court){
  parts.push(['Skill',Math.floor(st.scores.reduce((a,b)=>a+b,0)/st.n)]);
  if(beat)parts.push(['Race',15]);
  if(won)parts.push([st.cup?'Cup':'Goal',st.master?100:cup?50:20]);
 }else if(st.cup)parts.push(['Jury series',25]);
 if(cup&&!g.cup){g.cup=true;parts.push(['First cup',60])}
 if(st.master&&won)g.master=true;
 g.plays++;g.best=Math.max(g.best,st.seals||0);
 if(calendar().picks.includes(d)&&!c.today.includes(d.v)){
  c.today.push(d.v);parts.push(['Daily',25]);if(c.today.length===3)parts.push(['Three tables',75]);
 }
 const gain=parts.reduce((a,b)=>a+b[1],0);c.total+=gain;
 L.set(ledger,c);refreshCareer();
 const saved=career().total===c.total;
 return board(c,'<h3 role="status">+'+gain+' Arena Points'+(saved?'':' · storage unavailable, unsaved')+'</h3><p>'+parts.map(p=>p.join(' +')).join(' · ')+'</p>');
}
function renderGame(d){
 const root=$('view-'+d.v); if(!root)return;
 let st=null, memoryTimer=null, pending=0;
 const stop=()=>{clearTimeout(memoryTimer);pending++;};
 const saved=L.get('v8-'+d.v+'-config',{}), cfg={mode:availableModes(d).some(([m])=>m===saved.mode)?saved.mode:'standard',level:clamp(+saved.level||0,0,2),rounds:clamp(+saved.rounds||5,3,10)};
 let active=false;
 // ---- Showtime: clock, speed bonus, hot streaks and a live race against a Family Table rival (not in Cookout Court) ----
 const RIVALS=['Cousin Dre','Miss Loretta','Uncle Ray'], SKILL={'Cousin Dre':.56,'Miss Loretta':.72,'Uncle Ray':.86};
 const PAR={quiz:15,sayings:15,bible:15,detective:25,grill:20,aim:20,memory:25,plate:25,rhythm:25,change:15,route:30,lineup:40};
 const showtime=()=>d.kind!=='court';
 const fmt=n=>Math.round(n).toLocaleString();
 function raceHTML(){if(!showtime()||!st)return'';const tot=Math.max(1,st.pts+st.rpts),you=Math.round(100*st.pts/tot);return `<div class="sh-race" aria-label="Score race"><div class="sh-side me"><small>You</small><b>${fmt(st.pts)}</b>${st.streak>=3?`<em>🔥 ×${st.streak>=5?2:1.5}</em>`:''}</div><div class="sh-bar"><i style="width:${st.pts+st.rpts?you:50}%"></i></div><div class="sh-side them"><small>${esc(st.rival)}</small><b>${fmt(st.rpts)}</b></div></div>`}
 function rivalRound(){const k=SKILL[st.rival]||.7,r=Math.random();const acc=r<k?70+Math.random()*30:Math.random()*45;const spd=acc>=70?Math.random()*48*k:0;st.rstreak=acc>=70?st.rstreak+1:0;const m=st.rstreak>=5?2:st.rstreak>=3?1.5:1;const g=Math.round((acc+spd)*m*([1,1.25,1.5][difficulty()]||1));st.rpts+=g;return g}
 // keyboard players keep their place: after a redraw, move focus to the next sensible control (keyboard input only)
 function refocus(host,sel){if(Date.now()-(window.__v8key||0)>2000)return;const a=document.activeElement;if(a&&a!==document.body&&!root.contains(a))return;requestAnimationFrame(()=>{const t=host.querySelector(sel)||host.querySelector('button:not([disabled]),select,input');if(t)t.focus()})}
 function setup(){
   stop();active=false;st=null;
   // only replace the dedicated new-game panel; retain the common gbar
   const host=root.querySelector('.v8-game');
   host.innerHTML=`<div class="v8-gamehead art-${d.art}"><div><span class="v8-exclusive">McLearn Original</span><h1>${esc(d.title)}</h1><p>${esc(d.sub)}</p></div></div>
   <div class="v8-layout"><section class="v8-panel"><h2>Select your play</h2><div class="v8-modegrid">${availableModes(d).map(([m,t])=>`<button type="button" class="v8-mode ${cfg.mode===m?'selected':''}" data-mode="${m}" aria-pressed="${cfg.mode===m}"><b>${m==='custom'?'Custom Play':m==='standard'?'Standard Play':m==='tournament'?'Tournament Play':'Trinity Play'}</b><span>${esc(d.kind==='court'?(m==='standard'?'Five jury verdicts; most points wins.':'Choose discussion difficulty and verdict count.'):t)}</span></button>`).join('')}</div>
   <div class="v8-controls"><label>Difficulty<select id="v8level-${d.v}">${levels.map((x,i)=>`<option value="${i}" ${i===cfg.level?'selected':''}>${x}</option>`).join('')}</select></label><label>Rounds<select id="v8rounds-${d.v}">${[3,5,7,10].map(x=>`<option ${x===cfg.rounds?'selected':''}>${x}</option>`).join('')}</select></label></div>
   ${d.kind==='court'?'<p>Local multiplayer: you need two advocates and at least one separate juror. Hand the device to the current role.</p><label>Advocate A<input id="v8-a" maxlength="24" value="Team A"></label><label>Advocate B<input id="v8-b" maxlength="24" value="Team B"></label>':''}
   <button class="v8-action" data-start>Start game</button><div class="career"><small>SEASON PLAY · ${career().games[d.v]?.cup?'CUP WON':'OPEN'}</small><h2>Neighborhood Cup</h2><p>${d.kind==='court'?'Five cases. Jurors decide evidence, delivery and rebuttal. Most cases wins. Finish the series together for the table cup.':'Pick your risk each round. Win 10 seals in five rounds. Final pays double. One safety net.'}</p><button data-cup>Enter Cup</button>${showtime()&&Object.values(career().games).filter(g=>g.cup).length>=3?'<button data-master>Masters · 15 seals, no safety net</button>':''}</div></section><aside class="v8-panel"><h2>How to play</h2><p>${esc(d.goal)}</p><ol><li>Choose your format and begin.</li><li>Follow the on-screen instructions to complete each round.</li><li>${d.kind==='court'?'A separate jury records its vote.':'Review your score and feedback, then advance.'}</li></ol><p><b>Scoring:</b> ${esc(detail[d.kind][1])}</p><p><b>Difficulty:</b> ${esc(detail[d.kind][2])}</p>${d.kind==='court'?'':`<p><b>Record:</b> ${L.get('v8-'+d.v+'-best',0)} / 100</p>`}<button class="v8-secondary" data-htopen="${d.v}">Full rules & controls</button></aside></div>`;
   host.insertAdjacentHTML('beforeend',board(career()));
   host.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{cfg.mode=b.dataset.mode;setup()});
   $(`v8level-${d.v}`).onchange=e=>{cfg.level=+e.target.value;};
   $(`v8rounds-${d.v}`).onchange=e=>{cfg.rounds=+e.target.value;};
   $(`v8rounds-${d.v}`).disabled=cfg.mode!=='custom';
   refocus(host,`[data-mode="${cfg.mode}"]`);
   $(`v8level-${d.v}`).disabled=cfg.mode==='trinity'||cfg.mode==='tournament';
   const begin=(cup=false,master=false)=>{
     L.set('v8-'+d.v+'-config',cfg); active=true;
     const n=cup?5:cfg.mode==='trinity'||cfg.mode==='tournament'?3:cfg.mode==='standard'?5:cfg.rounds;
     st={cup,master,seals:0,goal:master?15:10,shield:!master,mode:cup?"cup":cfg.mode,level:cfg.level,n,round:0,scores:[],wins:[0,0],names:d.kind==='court'?[$('v8-a').value.trim()||'Team A',$('v8-b').value.trim()||'Team B']:[],used:[],phase:'',seq:[],answer:[],pts:0,rpts:0,streak:0,rstreak:0,bestStreak:0,t0:0,rival:cup?RIVALS[master?2:1]:RIVALS[cfg.mode==='trinity'||cfg.mode==='tournament'?2:cfg.level]};
     if(showtime()){S.talkRival=S.talkRival||{};S.talkRival[d.v]=st.rival;}
     next();
   };
   host.querySelector('[data-start]').onclick=()=>begin();
   host.querySelector('[data-cup]').onclick=()=>begin(true);
   const master=host.querySelector('[data-master]');if(master)master.onclick=()=>begin(true,true);
 }
 function difficulty(){return st.mode==='trinity'?st.round:st.mode==='tournament'?1:st.level;}
 function stage(kind, inner, instruction){
   const host=root.querySelector('.v8-game');
   host.innerHTML=`<div class="v8-playing"><div><span class="v8-exclusive">McLearn Original</span><h1>${esc(d.title)}</h1></div><div class="v8-session"><span>${esc(st.mode==='trinity'?['Foundation','Focus','Mastery'][st.round]:st.mode==='tournament'?'Championship heat':levels[difficulty()])}</span><strong>Round ${st.round+1} / ${st.n}</strong><span aria-live="polite">Score ${d.kind==='court'?st.wins.join(' – '):st.scores.length?Math.round(st.scores.reduce((a,b)=>a+b,0)/st.scores.length):'—'}</span></div></div>
   ${raceHTML()}${showtime()&&kind!=='result'&&kind!=='draft'?`<div class="sh-clock" aria-hidden="true"><i style="animation-duration:${PAR[kind]||20}s"></i></div>`:''}<div class="v8-stage"><p class="v8-instruction">${esc(instruction)}</p><div class="v8-playbody">${inner}</div></div><div class="v8-bottom"><button class="v8-secondary" data-exit>Exit to setup</button><button class="v8-secondary" data-htopen="${d.v}">Rules</button></div>`;
   if(kind!=='result'&&kind!=='draft'){st.t0=performance.now();st.par=PAR[kind]||20;}
   host.querySelector('[data-exit]').onclick=()=>{if(confirm('End this round and return to setup?')) setup()};
   refocus(host,kind==='result'?'[data-next]':'.v8-playbody button:not([disabled]),.v8-playbody input,.v8-playbody select');
   return host.querySelector('.v8-playbody');
 }
 function result(score,msg){
   if(st.scores.length!==st.round)return;
   stop(); st.scores.push(clamp(Math.round(score),0,100));
   if(st.cup&&showtime()){
     const hit=st.scores.at(-1)>=70+10*st.level;
     const earned=hit?(st.level+1)*(st.round===4?2:1):st.cover?1:0;
     st.seals+=earned;msg+=' +'+earned+' seals · '+st.seals+'/'+st.goal+' total.';
   }
   const last=st.round+1===st.n;
   let sh='';
   if(showtime()){
     const acc=st.scores.at(-1), secs=Math.max(0,(performance.now()-(st.t0||performance.now()))/1000);
     const speed=acc>0?Math.round(50*clamp(1-secs/(st.par||20),0,1)*(acc/100)):0;
     st.streak=acc>=70?st.streak+1:0; st.bestStreak=Math.max(st.bestStreak,st.streak);
     const mult=st.streak>=5?2:st.streak>=3?1.5:1, lvx=[1,1.25,1.5][difficulty()]||1, gained=Math.round((acc+speed)*mult*lvx); st.pts+=gained;
     const rg=rivalRound();
     try{S.Sound?.play?.(acc>=70?'good':'bad')}catch(e){}
     sh=`<div class="sh-break ${acc>=70?'hit':'miss'}"><div class="sh-gain" aria-live="polite">+${fmt(gained)} pts</div><ul><li>Accuracy <b>${acc}</b></li><li>Speed bonus <b>+${speed}</b> <small>${secs.toFixed(1)} s</small></li><li>${st.streak>=3?'🔥 Hot streak':'Streak'} <b>${mult>1?'×'+mult:st.streak+' in a row'}</b></li>${lvx>1?`<li>Difficulty bonus <b>×${lvx}</b></li>`:''}</ul><p class="sh-rv">${esc(st.rival)} scored <b>+${fmt(rg)}</b> this round · ${st.pts>=st.rpts?'you lead by '+fmt(st.pts-st.rpts):'you trail by '+fmt(st.rpts-st.pts)}</p></div>`;
   }
   const b=stage('result',`<section class="v8-result"><div class="v8-score">${d.kind==='court'?'Vote recorded':st.scores.at(-1)+'/100'}</div><p>${esc(msg)}</p>${sh}<button class="v8-action" data-next>${last?'See final result':'Next round'}</button></section>`,'Round complete');
   b.querySelector('[data-next]').onclick=e=>{if(e.currentTarget.disabled)return;e.currentTarget.disabled=true;st.round++;last?finish():next()};
 }
 function finish(){
   if(st.paid)return;st.paid=true;
   stop();active=false;
   const score=Math.round(st.scores.reduce((a,b)=>a+b,0)/st.n), target=st.mode==='trinity'?75:st.mode==='tournament'?80:[65,70,75][st.level];
   const won=st.cup?(!showtime()||st.seals>=st.goal):score>=target&&(st.mode!=='trinity'||st.scores.every(x=>x>=60));
   const sht=showtime(), beat=sht&&st.pts>st.rpts, stars=score>=90?3:score>=75?2:score>=50?1:0;
   const bestPts=sht?L.get('v8-'+d.v+'-pts',0):0, newBest=sht&&st.pts>bestPts; if(newBest)L.set('v8-'+d.v+'-pts',st.pts);
   const verdict0=d.kind==='court'?(st.wins[0]===st.wins[1]?'Shared verdict':st.names[st.wins[0]>st.wins[1]?0:1]+' wins the court'):(won?'Challenge complete!':'Keep practicing');
   const verdict=st.cup&&sht?(won?(st.master?'Masters champion':'Neighborhood Cup won'):'Cup run complete'):sht?(beat?'You beat '+st.rival+'!':st.pts===st.rpts?'Dead even with '+st.rival:st.rival+' takes this one'):verdict0;
   if(d.kind!=='court'){L.set('v8-'+d.v+'-best',Math.max(score,L.get('v8-'+d.v+'-best',0)));S.onResult?.(d.v,st.cup?(won?'w':'l'):beat?'w':st.pts===st.rpts?'d':'l',{score,vs:st.rival,pts:st.pts,goal:won,pro:false});try{S.Sound?.play?.((st.cup?won:beat)?'victory':'defeat');if((st.cup?won:beat)&&stars>=2)S.celebrate?.(stars===3)}catch(e){}}else{S.family?._stamp?.(d.v,false);}
   const payout=settle(d,st,won,beat);
   const host=root.querySelector('.v8-game');host.innerHTML=`<div class="v8-panel v8-finish"><span class="v8-exclusive">McLearn Original</span><h1>${esc(verdict)}</h1>${sht?`<div class="sh-final"><div class="sh-stars" aria-label="${stars} of 3 stars">${[0,1,2].map(i=>`<span class="${i<stars?'on':''}">★</span>`).join('')}</div><div class="sh-vs"><span class="${beat?'win':''}"><small>You</small><b>${fmt(st.pts)}</b></span><i>vs</i><span class="${beat?'':'win'}"><small>${esc(st.rival)}</small><b>${fmt(st.rpts)}</b></span></div>${newBest?'<div class="sh-best">New personal best</div>':bestPts?`<div class="sh-pb">Your best: ${fmt(bestPts)} pts</div>`:''}<p class="sh-meta">Best streak ${st.bestStreak} · ${st.cup?"Cup decided by seals":"Race decided by points"}</p></div>`:''}<div class="v8-score">${d.kind==='court'?st.wins.join(' – '):score+' / 100'}</div><p>${d.kind==='court'?'Your jury’s votes determined this result.':st.cup?st.seals+' / '+st.goal+' seals':'Target: '+target+(st.mode==='trinity'?' · Each stage: 60+':'')+' · '+(won?'Goal achieved':'Try another round')}</p><div class="v8-heat">${st.scores.map((x,i)=>`<span>${st.mode==='trinity'?['Foundation','Focus','Mastery'][i]:'Round '+(i+1)}<b>${d.kind==='court'?'Vote':x}</b></span>`).join('')}</div>${payout}<button data-replay class="v8-action">Play again</button><button class="v8-secondary" data-go="lobby">Back to Arena</button></div>`;host.querySelector('[data-replay]').onclick=setup;
   refocus(root.querySelector('.v8-game'),'button');
 }
 function used(pool){let choices=pool.filter(x=>!st.used.includes(x));if(!choices.length){st.used=[];choices=pool}const item=pick(choices);st.used.push(item);return item}
 function quiz(pool){
   const q=used(pool), choices=q[1].map((a,i)=>({a,i})), wrong=shuffle(choices.filter(x=>x.i!==q[2])), answers=shuffle([choices[q[2]],...wrong.slice(0,difficulty()+1)]);
   let cap=100;
   const b=stage('quiz',`<h2>${esc(q[0])}</h2>${st.cup&&difficulty()===1?'<button class="v8-secondary" data-help>Remove one wrong answer · cap at 80</button>':""}<div class="v8-choice">${answers.map(x=>`<button data-ans="${x.i}">${esc(x.a)}</button>`).join('')}</div>${difficulty()===0?'<p>Take your time. Read every answer.</p>':''}`,'Choose one answer');
   const help=b.querySelector('[data-help]');if(help)help.onclick=()=>{cap=80;b.querySelector('[data-ans="'+wrong[0].i+'"]').disabled=true;help.disabled=true};
   b.querySelectorAll('[data-ans]').forEach(x=>x.onclick=()=>{const ok=+x.dataset.ans===q[2];result(ok?cap:0,(ok?'Correct! ':'Correct answer: '+q[1][q[2]]+'. ')+q[3])})
 }
 function deduction(){
   const p=used(cooks); const options=shuffle([p,...shuffle(cooks.filter(c=>c!==p)).slice(0,2+difficulty())]); const pairs=shuffle([[1,2],[1,3],[2,3]]); const attrs=difficulty()===2?(pairs.find(a=>options.filter(c=>a.every(i=>c[i]===p[i])).length===1)||[1,2,3]):[1,2,3];
   const b=stage('deduction',`<div class="v8-clues"><h2>Clue cards</h2>${attrs.map(i=>`<span>${esc(p[i])}</span>`).join('')}</div><div class="v8-choice">${options.map((c,i)=>`<button data-cook="${cooks.indexOf(c)}"><b>${c[0]}</b><small>${c.slice(1).join(' · ')}</small></button>`).join('')}</div>`,'Which cook matches every clue?');
   b.querySelectorAll('[data-cook]').forEach(x=>x.onclick=()=>result(cooks[+x.dataset.cook]===p?100:0,'The mystery cook was '+p[0]+'. Their clues: '+p.slice(1).join(', ')+'.'));
 }
 function numbers(kind){
   const aim=kind==='aim',lv=difficulty(), item=aim?['Beanbag toss','Ring toss','Horseshoes'][st.round%3]:pick(['Southern ribs','Grilled corn','Barbecue chicken','Vegetable skewers']);
   const wind=aim?Math.floor(Math.random()*41)-20:0, dist=aim?40+Math.floor(Math.random()*41):0;
   const heat=aim?0:20+Math.floor(Math.random()*61), time=aim?0:25+Math.floor(Math.random()*51), season=aim?0:pick(['Smoky','Sweet','Savory']);
   let a=50,p=50,s='Smoky';
   const b=stage(kind,`<div class="v8-sim"><div class="v8-target art-${aim?6:4}"><h2>${esc(item)}</h2><p>${aim?'Target '+dist+' · wind '+(wind>=0?'+':'')+wind:'Judge’s order: heat '+heat+' · time '+time+' · '+season}</p></div><label>${aim?'Aim (left/right)':'Heat'} <output data-av>50</output><input data-a type="range" min="0" max="100" value="50"></label><label>${aim?'Power':'Cook time'} <output data-pv>50</output><input data-p type="range" min="0" max="100" value="50"></label>${aim?'':'<label>Seasoning<select data-s><option>Smoky</option><option>Sweet</option><option>Savory</option></select></label>'}<p>${aim?'A centered aim is 50. Wind shifts the throw; power determines distance.':'Use fictional game units and match the judge’s requested values.'}</p><button data-shoot class="v8-action">${aim?'Throw':'Serve the judges'}</button></div>` ,aim?'Set aim and power':'Match the judge’s order');
   b.querySelector('[data-a]').oninput=e=>{a=+e.target.value;b.querySelector('[data-av]').textContent=a};
   b.querySelector('[data-p]').oninput=e=>{p=+e.target.value;b.querySelector('[data-pv]').textContent=p};
   if(!aim)b.querySelector('[data-s]').onchange=e=>s=e.target.value;
   b.querySelector('[data-shoot]').onclick=()=>{
     const error=aim?Math.hypot(a-50+wind,p-dist):Math.abs(a-heat)+Math.abs(p-time)+(s!==season?20:0);
     const score=100-error*[1.5,2,3][lv];
     result(score,aim?'Your landing was '+Math.round(error)+' units from the target.':'Judge’s score: '+(s===season?'seasoning matched':'seasoning missed')+'; heat/time difference '+(Math.abs(a-heat)+Math.abs(p-time))+' units.');
   };
 }
 function recall(rhythm){
   const source=rhythm?['Kick','Snare','Hi-hat','Clap']:foods, count=3+difficulty();
   const seq=rhythm?Array.from({length:count},()=>pick(source)):shuffle(source).slice(0,count);
   let i=0,heard=[],audioOn=false;
   const tone=(name)=>{
     if(!rhythm||!audioOn)return;
     try{const C=window.AudioContext||window.webkitAudioContext;if(!C)return;const ctx=window.McArenaV8.audio||(window.McArenaV8.audio=new C());if(ctx.state==='suspended')ctx.resume().catch(()=>{});const osc=ctx.createOscillator(),gain=ctx.createGain();osc.type=['sine','triangle','square','triangle'][source.indexOf(name)];osc.frequency.value=[75,180,700,320][source.indexOf(name)];gain.gain.setValueAtTime(.055,ctx.currentTime);gain.gain.exponentialRampToValueAtTime(.001,ctx.currentTime+.18);osc.connect(gain);gain.connect(ctx.destination);osc.start();osc.stop(ctx.currentTime+.2)}catch{}
   };
   const reverse=st.cup&&st.round%2===1;
   const b=stage('memory',`<h2>${rhythm?'Learn the beat':'Remember the order'}</h2><div class="v8-pattern ${rhythm?'v8-rhythm':''}" aria-live="polite">${seq.map((x,j)=>`<span data-beat="${j}" class="beat-${source.indexOf(x)}">${esc(x)}</span>`).join('')}</div>${rhythm?'<button class="v8-secondary" data-listen>Listen & watch</button>':''}<button class="v8-action" data-recall>Ready — hide the ${rhythm?'pattern':'order'}</button><p>${reverse?'Reverse round! Enter the last item first, working backward.':'Remember all '+count+' items in sequence.'}</p>`,'Study the sequence');
   if(rhythm)b.querySelector('[data-listen]').onclick=()=>{
      audioOn=true;stop();const run=pending,play=b.querySelector('[data-listen]'),pads=[...b.querySelectorAll('[data-beat]')];play.disabled=true;let j=0;
      const step=()=>{if(run!==pending)return;pads.forEach(x=>x.classList.remove('beat-active'));if(j>=seq.length){play.disabled=false;return}pads[j].classList.add('beat-active');tone(seq[j++]);memoryTimer=setTimeout(step,420)};step();
   };
   b.querySelector('[data-recall]').onclick=()=>{stop();if(reverse)seq.reverse();
      const bb=stage('memory',`<h2>${rhythm?'Rebuild the rhythm':'Build the plate'}</h2>${reverse?"<p>Reverse order</p>":""}<p data-heard aria-live="polite">0 / ${count} selected</p><div class="v8-choice ${rhythm?'v8-rhythm':''}">${source.map((x,j)=>`<button data-item="${j}" class="beat-${j}">${esc(x)}</button>`).join('')}</div>`,reverse?'Enter the items in reverse order':'Choose the items in the same order');
      bb.querySelectorAll('[data-item]').forEach(x=>x.onclick=()=>{
        heard.push(source[+x.dataset.item]);tone(source[+x.dataset.item]); i++;
        bb.querySelector('[data-heard]').textContent=heard.join(' · ')+' ('+i+'/'+count+')';
        if(i===count){const correct=heard.filter((x,j)=>x===seq[j]).length;result(100*correct/count,'Correct order: '+seq.join(' · ')+'. You matched '+correct+' of '+count+'.')}
      });
   };
 }
 function court(){
   const q=used(cases);
   let turn=0;
   const say=()=>{const b=stage('court',`<h2>${esc(q)}</h2><p>Advocate: <strong>${esc(st.names[turn])}</strong></p><p>${st.cup||difficulty()===2?'Present your case and respond to a counterargument.':difficulty()===1?'Present your case and give at least two specific reasons.':'Present your argument to the room.'}</p><button data-done class="v8-action">Argument complete</button>`,'Pass the device to the advocate');
     b.querySelector('[data-done]').onclick=()=>{if(turn++===0)say();else vote()}
   };
   let votes=[];const vote=()=>{const b=stage('court',`<h2>${st.cup?["Strongest evidence","Clearest delivery","Best rebuttal"][votes.length]:"Jury verdict"}</h2><p>Jurors only: choose the stronger case. Do not vote for yourself.</p><div class="v8-choice">${st.names.map((x,i)=>`<button data-vote="${i}">${esc(x)}</button>`).join('')}<button data-vote="2">Tie / shared verdict</button></div>`,'Hand this device to the jury');
     b.querySelectorAll('[data-vote]').forEach(x=>x.onclick=()=>{let i=+x.dataset.vote;if(st.cup){votes.push(i);if(votes.length<3)return vote();const diff=votes.reduce((s,v)=>s+(v===0?1:v===1?-1:0),0);i=diff===0?2:diff>0?0:1;}if(i===2){st.wins[0]+=.5;st.wins[1]+=.5}else st.wins[i]++;result(100,i===2?'Shared verdict.':st.names[i]+' receives the jury vote.')})
   };say();
 }
 function change(){
   if(st.cup){
     const lv=difficulty(), plates=1+lv, price=pick([875,950,1125]),tea=lv*175,discount=lv===2?250:0;
     const bill=plates*price+tea-discount,paid=Math.ceil((bill+100)/1000)*1000;
     const money=n=>'$'+(n/100).toFixed(2),cash=[];
     const b=stage('change',`<div class="southern-receipt"><h2>Ticket #${st.round+1}</h2><p>${plates} × ${money(price)} · Tea ${money(tea)} · Coupon −${money(discount)}</p><p>Paid ${money(paid)}</p></div><h2>Count out the change</h2><output aria-live="polite">$0.00</output><div class="v8-choice">${[500,100,25].map(n=>'<button data-bill="'+n+'">'+money(n)+'</button>').join('')}</div><button class="v8-secondary" data-back>Undo</button><button class="v8-action" data-pay>Close ticket</button>`,'Add bills and quarters. Exact change earns 100. Practice only.');
     const sum=()=>cash.reduce((x,y)=>x+y,0),draw=()=>b.querySelector('output').textContent=money(sum());
     b.querySelectorAll('[data-bill]').forEach(x=>x.onclick=()=>{if(cash.length<50)cash.push(+x.dataset.bill);draw()});
     b.querySelector('[data-back]').onclick=()=>{cash.pop();draw()};
     b.querySelector('[data-pay]').onclick=()=>result(sum()===paid-bill?100:0,'Bill '+money(bill)+' · Change '+money(paid-bill)+' · You returned '+money(sum()));return;
   }
   const lv=difficulty(), a=2+Math.floor(Math.random()*8), n=lv?2+Math.floor(Math.random()*3):1, b=lv===2?1+Math.floor(Math.random()*5):0;
   const total=a*n+b, paid=Math.ceil((total+1)/5)*5, correct=paid-total;
   const distract=[...new Set([Math.max(0,correct-1),correct+1,correct+2,correct+3])].filter(x=>x!==correct);
   const choices=shuffle([correct,...shuffle(distract).slice(0,lv+1)]);
   const host=stage('change',`<div class="southern-receipt"><span>FAMILY FISH FRY · PRACTICE</span><h2>Order total</h2><p>${n} fish plate${n===1?'':'s'} × $${a}</p>${b?'<p>Sweet tea $'+b+'</p>':''}<hr><p>Paid: $${paid}</p></div><h2>How much change?</h2><div class="v8-choice">${choices.map(x=>'<button data-change="'+x+'">$'+x+'</button>').join('')}</div>`,'Work out the transaction. This is a fictional game, not a purchase.');
   host.querySelectorAll('[data-change]').forEach(x=>x.onclick=()=>result(+x.dataset.change===correct?100:0,'Total $'+total+'; paid $'+paid+'; change $'+correct+'.'));
 }
 function route(){
   const n=4+difficulty(), goal=n*n-1, blocked=new Set();
   const safe=new Set([0]);let row=0,col=0;
   while(row<n-1||col<n-1){if(row===n-1||(col<n-1&&Math.random()<.5))col++;else row++;safe.add(row*n+col);}
   for(let i=0;i<n*n;i++)if(!safe.has(i)&&Math.random()<.44)blocked.add(i);
   let pos=0,moves=0;
   const neighbors=i=>{const r=Math.floor(i/n),c=i%n;return [r>0?i-n:-1,r<n-1?i+n:-1,c>0?i-1:-1,c<n-1?i+1:-1].filter(j=>j>=0&&!blocked.has(j))};
   const best=2*(n-1);
   const host=stage('route',`<h2>Find the porch</h2><p>Shortest possible route: ${best} moves.</p><div data-board class="southern-route" style="--cols:${n}"></div><p data-route-log aria-live="polite"></p><button class="v8-secondary" data-reset-route>Restart path</button>`,'Select an open adjacent sidewalk tile. No diagonal moves.');
   const board=host.querySelector('[data-board]');
   const stopAt=[...safe][n-1];let visited=!st.cup;
   function draw(){board.replaceChildren(); const legal=neighbors(pos);
     for(let i=0;i<n*n;i++){const b=document.createElement('button');b.type='button';b.dataset.cell=i;b.className=blocked.has(i)?'blocked':i===pos?'current':i===goal?'goal':'open';b.disabled=!legal.includes(i)||(i===goal&&!visited);b.textContent=i===pos?'You':i===stopAt&&!visited?'★':i===goal?'Home':blocked.has(i)?'×':'·';b.setAttribute('aria-label','Row '+(Math.floor(i/n)+1)+', column '+(i%n+1)+': '+(i===pos?'your position':i===stopAt&&!visited?'collect lantern':i===goal?'home':blocked.has(i)?'blocked':'walkway'));b.onclick=()=>{if(!neighbors(pos).includes(i))return;if(i===goal&&!visited)return;pos=i;if(i===stopAt)visited=true;moves++;if(pos===goal)result(Math.max(0,100-10*(moves-best)),'You reached home in '+moves+' moves. Best possible: '+best+'.');else{draw();board.querySelector('button:not(:disabled)')?.focus()}};board.append(b)}
     host.querySelector('[data-route-log]').textContent=(visited?'':'Collect ★ before home · ')+'Moves: '+moves+' · Position: row '+(Math.floor(pos/n)+1)+', column '+(pos%n+1);
   } host.querySelector('[data-reset-route]').onclick=()=>{visited=!st.cup;pos=0;moves=0;draw()};draw();
 }
 function lineup(){
   const names=shuffle(['Poet','Drummer','Dancer','Comedian','Step team']).slice(0,3+difficulty());
   const answer=shuffle(names), placed=[];
   const clues=shuffle(answer.slice(0,-1).map((x,i)=>x+' performs immediately before '+answer[i+1]+'.'));
   const host=stage('lineup',`<h2>Set the running order</h2><ul class="southern-clues">${clues.map(x=>'<li>'+esc(x)+'</li>').join('')}</ul><ol data-line-slots aria-live="polite"></ol><div class="v8-choice" data-act></div><div class="southern-actions"><button class="v8-secondary" data-undo>Undo</button><button class="v8-secondary" data-reset>Reset</button><button class="v8-action" data-submit>Submit lineup</button></div>`,'Arrange each act once; read all clues before submitting.');
   const controls=host.querySelector('[data-act]'), slots=host.querySelector('[data-line-slots]');
   function draw(){slots.innerHTML=answer.map((_,i)=>'<li>'+esc(placed[i]||'Open slot')+'</li>').join('');controls.replaceChildren();for(const name of names){const b=document.createElement('button');b.textContent=name;b.disabled=placed.includes(name);b.onclick=()=>{placed.push(name);draw();controls.querySelector('button:not(:disabled)')?.focus()};controls.append(b)}host.querySelector('[data-submit]').disabled=placed.length!==answer.length;host.querySelector('[data-undo]').disabled=!placed.length}
   host.querySelector('[data-undo]').onclick=()=>{placed.pop();draw()};host.querySelector('[data-reset]').onclick=()=>{placed.length=0;draw()};host.querySelector('[data-submit]').onclick=()=>{if(placed.length!==answer.length)return;const correct=placed.filter((x,i)=>x===answer[i]).length;result(100*correct/answer.length,'Correct order: '+answer.join(' → ')+'. You matched '+correct+' of '+answer.length+'.')};draw();
 }

 function next(){
   if(!st.cup||!showtime())return playRound();
   const last=st.round===4;
   const b=stage('draft',`<div class="career"><small>${st.master?'MASTERS':'NEIGHBORHOOD CUP'} · ${last?'FINAL':'ROUND '+(st.round+1)}</small>
   <h2>${st.seals} / ${st.goal} seals</h2>
   <progress aria-label="Cup seals" max="${st.goal}" value="${Math.min(st.goal,st.seals)}"></progress>
   <p>Earn the target in five rounds. The final pays double. Miss the accuracy minimum and earn zero seals. Race points count separately.</p>
   ${st.shield?'<label><input type="checkbox" data-cover> Use your one safety net now. A miss still earns one seal.</label>':''}
   </div><div class="v8-choice">${levels.map((x,i)=>'<button data-tier="'+i+'">'+x+' · '+(70+i*10)+'% accuracy → '+((i+1)*(last?2:1))+' seals</button>').join('')}</div>`,'Choose your difficulty before seeing the challenge');
   b.querySelectorAll('[data-tier]').forEach(x=>x.onclick=()=>{
    st.cover=!!b.querySelector('[data-cover]')?.checked;if(st.cover)st.shield=false;
    st.level=+x.dataset.tier;playRound();
   });
 }
 function playRound(){
   const kind=d.kind==='mix'?(st.cup?['quiz','plate','aim','route','lineup'][st.round]:['quiz','plate','aim'][st.round%3]):d.kind;
   if(kind==='quiz'||kind==='sayings'||kind==='bible')quiz(kind==='sayings'?sayings:kind==='bible'?bible:topics);
   else if(kind==='detective')deduction();else if(kind==='grill'||kind==='aim')numbers(kind);
   else if(kind==='plate'||kind==='rhythm')recall(kind==='rhythm');
   else if(kind==='court')court();else if(kind==='change')change();else if(kind==='route')route();else if(kind==='lineup')lineup();
 }
 S.games[d.v]={onShow(){if(!active||!root.querySelector('.v8-game').children.length)setup()},onHide(){stop();const b=root.querySelector('[data-listen]');if(b)b.disabled=false;root.querySelectorAll('.beat-active').forEach(x=>x.classList.remove('beat-active'))},_v8:true};
}
for(const d of defs){const root=document.createElement('main');root.id='view-'+d.v;root.className='gwrap hidden v8-original';root.innerHTML='<div class="v8-game"></div>';document.getElementById('view-lobby').after(root);renderGame(d)}
window.McArenaV8={catalog,defs,groups,guides,modeText,version:'9.1-cup-rc1'};
})();

