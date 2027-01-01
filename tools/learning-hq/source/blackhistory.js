/* ===================== Black history: worldwide first, with your own state or country as a choice =====================
   Adds to the black_history course: proof labels on big claims, ten ways to look at a lesson, a timeline of every century,
   and a place picker (S.place from states.js fills it in; nothing is chosen for the learner). Facts are general history, not legal or health advice. */
const BH_LABEL = {doc:['Documented', 'Records, objects or science show it.'], oral:['Oral tradition', 'Passed down by word of mouth. Real evidence, and worth checking against other kinds.'], faith:['Religious text', 'Told in scripture. People of faith hold it as true; historians study it as a text.'], debate:['Contested', 'Experts disagree. You will hear both sides.'], spec:['Not proven', 'Possible or popular, but there is no good proof.'], myth:['False', 'The evidence shows it is not true.']};
const BH_LENS = [['Historian', 'Who made this record, when, and why?'], ['Elder', 'What did my family or neighbors say about this?'], ['Faith', 'What does this mean to people of my faith, and to people of other faiths?'], ['Young person', 'What were people my age doing in this story?'], ['World', 'What was happening in Africa, the Caribbean, Europe or Asia at the same time?'], ['Teacher', 'What is the one thing everybody should remember?'], ['Skeptic', 'What proof would change my mind?'], ['Parent or organizer', 'How would I explain this at home or at a meeting?'], ['African studies', 'How do people in Africa tell this story?'], ['Justice', 'Who was harmed, who fought back, and what is still not fixed?']];
/* lesson number → claims with their proof label */
const BH_EV = {
0:[['doc', 'The oldest known fossils of our species come from Africa.']], 2:[['faith', 'The Bible names Cush as a grandson of Noah.'], ['doc', 'In the Bible and in Egyptian records, Cush or Kush is a land south of Egypt.']], 3:[['doc', 'Nubia and Egypt traded, fought and shared ideas for thousands of years.'], ['debate', 'How modern words like "Black" and "white" fit ancient Egypt. Ancient people did not use our groups.']],
4:[['doc', 'The Ishango bone is about 20,000 years old and has groups of cut marks.'], ['debate', 'Whether the marks are math, a calendar or something else.']], 7:[['doc', 'Ancestors of the Shona people built Great Zimbabwe.'], ['myth', 'Outsiders built Great Zimbabwe.']], 8:[['doc', 'Kings of Kush ruled Egypt as its 25th Dynasty.']], 9:[['doc', 'Mansa Musa traveled to Mecca in 1324 with a great deal of gold.'], ['oral', 'Griots have kept the story of Sundiata, founder of Mali, for centuries.']],
13:[['faith', 'The story of Saint Maurice and his soldiers.'], ['debate', 'How much of that story happened as it is told.']], 16:[['doc', 'Millions of Native people lived in the Americas before 1492.']], 17:[['doc', 'Around 1340 al-Umari wrote down a story that Mali sent ships into the Atlantic.'], ['spec', 'Those ships landed in the Americas.'], ['spec', 'The Olmec heads show Africans. Most experts say they show Native rulers.'], ['doc', 'Norse people were in Newfoundland in 1021.']],
20:[['doc', 'Popes wrote orders in the 1400s that let Portugal conquer and enslave.']], 24:[['doc', 'Some African rulers and traders sold captives.'], ['debate', 'How much choice they had, and how to share out the blame.']], 27:[['doc', 'Laws in different countries drew color lines in different places.']], 29:[['doc', 'Haiti became independent on January 1, 1804, after enslaved people won a war.']], 31:[['doc', 'Ethiopia defeated Italy at Adwa on March 1, 1896.']], 34:[['doc', 'A mob destroyed the Greenwood district of Tulsa in 1921.'], ['debate', 'How many people were killed. The counts range from 36 to about 300.']], 38:[['doc', 'Belgium has admitted moral responsibility in Lumumba\'s death.'], ['debate', 'Exactly who ordered what.']],
40:[['doc', 'Juan Garrido, a free African, was in Florida in 1513.'], ['doc', 'Enslaved Africans rebelled at San Miguel de Gualdape in 1526.'], ['spec', 'Africans lived in North America before Columbus or Leif Erikson.']], 41:[['myth', 'John Hanson, the "Continental president," was Black.'], ['doc', 'Vicente Guerrero was president of Mexico in 1829.'], ['doc', 'Barack Obama was the first Black president of the United States.'], ['spec', 'Earlier U.S. presidents hid Black ancestors.']],
42:[['myth', 'The Willie Lynch letter was written in 1712.'], ['myth', 'The Irish were held in lifelong, inherited slavery in America.'], ['doc', 'Claudette Colvin was arrested nine months before Rosa Parks.']], 43:[['doc', 'Robert Smalls took the Planter to the Union in 1862.'], ['debate', 'Exactly how many cowboys were Black. One in four is an estimate.']], 44:[['doc', 'New England ships carried captives, and slavery was legal in the North.'], ['debate', 'How many people took part in the 1811 revolt in Louisiana.']], 45:[['doc', 'About 460,000 students stayed out of New York City schools on February 3, 1964.']],
46:[['doc', 'Brazil was the last country in the Americas to end slavery, in 1888.'], ['oral', 'Much of the story of Palenque and Palmares was kept alive by families and song.']], 47:[['doc', 'The Supreme Court decided Louisiana v. Callais in April 2026.'], ['debate', 'What that ruling will do to Black voting power.']], 48:[['doc', 'From 2019 to 2021 life expectancy fell 4 years for Black people and 2.4 for white people.'], ['myth', 'Black people could not catch COVID-19.'], ['myth', 'The government gave the men at Tuskegee the disease.']], 49:[['doc', 'About 15,000 Africans were buried in Lower Manhattan.'], ['oral', 'Songs and customs at the graveside were handed down by families.'], ['faith', 'What happens to us after death.']],
50:[['faith', 'Ebed-Melech the Cushite saved Jeremiah from a well.'], ['doc', 'Aksum put the cross on its coins in the 300s.'], ['spec', 'Anything about the 22nd and 23rd centuries. They have not happened.']], 51:[['oral', 'What elders in your town tell you. Write it down, then look for a second source.']],
52:[['doc', 'Four Habshi sultans ruled Bengal from about 1487 to 1493.'], ['doc', 'The army that entered Spain in 711 was mostly Berber.'], ['myth', 'Black people ruled all of Europe.'], ['spec', 'Africans ruled land in North or South America before Columbus.'], ['debate', 'What Hannibal, Septimius Severus and Augustine looked like.']],
53:[['doc', 'Lewis Latimer patented a better light bulb thread in 1882.'], ['myth', 'Latimer invented the light bulb.'], ['myth', 'George Washington Carver invented peanut butter.'], ['myth', 'Garrett Morgan made the first traffic light.']],
54:[['doc', "Freedom's Journal was first printed on March 16, 1827."], ['doc', 'The United Nations voted on slavery on March 25, 2026.'], ['debate', 'Who should pay for repair, who should receive it, and in what form.']]};
/* [century number (negative = BC), when, where, what, label] — where: af Africa, am Americas and Caribbean, us United States, eu Europe, as Asia and Middle East, w world */
const BH_TIME = [
[-99, "About 300,000 years ago", "af", "The oldest known fossils of our species, at Jebel Irhoud in Morocco.", "doc"],
[-99, "About 3.3 million years ago", "af", "The oldest stone tools yet found are made at Lomekwi, Kenya, long before our own species.", "doc"],
[-98, "About 20,000 years ago", "af", "Someone cuts groups of marks into the Ishango bone, in what is now the Democratic Republic of the Congo.", "doc"],
[-98, "About 75,000 years ago", "af", "People at Blombos Cave in South Africa cut patterns into colored stone and make shell beads.", "doc"],
[-97, "About 5000 BC", "af", "People set up a circle of stones at Nabta Playa that may have marked the summer sun.", "debate"],
[-97, "About 9000 to 3000 BC", "af", "The Sahara is green, with lakes and grass. Rock art at Tassili in Algeria shows cattle and people.", "doc"],
[-31, "About 3100 BC", "af", "King Narmer joins Upper and Lower Egypt.", "doc"],
[-27, "About 2670 BC", "af", "Imhotep plans the first great stone pyramid in Egypt, for King Djoser.", "doc"],
[-25, "About 2500 BC", "af", "Kerma, a powerful city of Nubia, begins to grow south of Egypt.", "doc"],
[-20, "By about 2000 BC", "af", "People at Tichitt, in Mauritania, build some of the first stone towns in West Africa.", "doc"],
[-15, "1400s BC", "af", "Queen Hatshepsut of Egypt sends ships to Punt, a rich land in the Horn of Africa.", "doc"],
[-10, "From about 1000 BC", "af", "Speakers of Bantu languages keep spreading farming and language across central, eastern and southern Africa, over many centuries.", "doc"],
[-10, "About 900s BC", "af", "The Bible tells of the Queen of Sheba, who visits Solomon. Ethiopia and Yemen both claim her.", "faith"],
[-9, "814 BC", "af", "Phoenicians from the coast of Lebanon found Carthage, in Tunisia. This is the date told by ancient writers.", "debate"],
[-8, "About 747 BC", "af", "King Piye of Kush takes control of Egypt. His family rules it as the 25th Dynasty.", "doc"],
[-6, "About 587 BC", "as", "Ebed-Melech, a Cushite at the court in Jerusalem, pulls the prophet Jeremiah out of a well.", "faith"],
[-5, "About 500 BC", "af", "The Nok people of Nigeria make iron and large clay figures.", "doc"],
[-3, "218 BC", "eu", "Hannibal of Carthage crosses the Alps. We do not know what he looked like.", "doc"],
[-2, "100s BC", "af", "Kush uses its own writing, called Meroitic. We can sound it out, but we still cannot read most of it.", "doc"],
[-1, "About 25 to 21 BC", "af", "Kandake Amanirenas of Kush fights Rome and wins a fair peace.", "doc"],
[1, "About AD 30s", "as", "Simon of Cyrene, from North Africa, carries the cross of Jesus. An Ethiopian official is baptized by Philip.", "faith"],
[2, "AD 197", "eu", "Septimius Severus, born in Libya, becomes emperor of Rome. He later leads an army in Britain.", "doc"],
[3, "200s", "af", "Aksum, in Ethiopia and Eritrea, makes its own coins. It is one of the great powers of its time.", "doc"],
[4, "About 330", "af", "King Ezana of Aksum becomes a Christian.", "doc"],
[5, "400 to 430", "af", "Augustine, a North African bishop, writes books that shape Christianity. His color is not recorded.", "doc"],
[6, "500s", "af", "The Nubian kingdoms of Nobadia, Makuria and Alodia become Christian. Makuria lasts for centuries.", "doc"],
[6, "About 520", "as", "King Kaleb of Aksum crosses the Red Sea and takes control of Yemen.", "doc"],
[7, "About 615", "af", "Early Muslims in danger find safety with the king of Aksum.", "faith"],
[7, "About 622", "as", "Bilal, a Black man who had been enslaved, gives the first call to prayer in Islam.", "faith"],
[8, "700s", "af", "Ghana, also called Wagadu, grows rich on the gold trade across the Sahara.", "doc"],
[8, "711", "eu", "A mostly Berber army from North Africa crosses into Spain. Some Black Africans are part of the world of the Moors.", "doc"],
[9, "800s", "af", "The state of Kanem, later Kanem-Bornu, grows near Lake Chad. It lasts about 1,000 years.", "doc"],
[9, "859", "af", "Fatima al-Fihri is said to have founded al-Qarawiyyin, a mosque and center of learning in Fez, Morocco.", "oral"],
[9, "869 to 883", "as", "The Zanj, many of them enslaved East Africans, rise up in southern Iraq and hold land for 14 years.", "doc"],
[10, "900s", "af", "Igbo-Ukwu artists in Nigeria make some of the finest bronze work in the world.", "doc"],
[11, "1000s", "af", "Kilwa and other Swahili cities trade with Arabia, Persia and India.", "doc"],
[12, "About 1200", "af", "Workers begin to carve the churches of Lalibela, Ethiopia, out of solid rock.", "doc"],
[13, "1200s to 1400s", "af", "Artists of Ife, in Nigeria, make heads of metal and clay that look almost alive.", "doc"],
[13, "1235", "af", "Sundiata wins a great battle and founds the Mali Empire. Griots still sing about it.", "oral"],
[14, "About 1311", "af", "The king before Mansa Musa, often called Abubakari II today, is said to have sailed into the Atlantic. No landing has been found.", "spec"],
[14, "1324", "af", "Mansa Musa of Mali travels to Mecca through Cairo with a great deal of gold.", "doc"],
[15, "1400s", "af", "Benin City has huge earth walls and master metal workers. Great Zimbabwe has passed its peak.", "doc"],
[15, "About 1440", "af", "Ewuare the Great begins to build up the kingdom of Benin.", "doc"],
[15, "1441 to 1492", "af", "Portuguese ships begin to carry captives from West Africa. Columbus crosses the Atlantic.", "doc"],
[15, "1487", "as", "Habshi sultans, of African family, begin to rule Bengal. Four rule in about seven years.", "doc"],
[15, "1493", "af", "Askia Muhammad takes power and makes Songhai the largest empire in West Africa.", "doc"],
[16, "Early 1500s", "af", "Queen Mother Idia helps her son, the king of Benin. Her ivory mask is famous today.", "doc"],
[16, "1513", "us", "Juan Garrido, a free African, lands in Florida.", "doc"],
[16, "1526", "us", "Enslaved Africans rebel at San Miguel de Gualdape, on the coast of Georgia or South Carolina.", "doc"],
[16, "1526", "af", "King Afonso of Kongo writes to the king of Portugal to protest the slave trade.", "doc"],
[16, "1570s", "am", "Gaspar Yanga escapes slavery in Mexico and leads a free town. Spain later has to recognize it.", "doc"],
[17, "1600s", "af", "The Oyo Empire grows into the largest Yoruba kingdom.", "doc"],
[17, "About 1607 to 1626", "as", "Malik Ambar, born in Ethiopia and once enslaved, leads a kingdom in India in war and peace.", "doc"],
[17, "1619", "us", "About 20 captives from Angola are brought to Virginia.", "doc"],
[17, "1624 to 1663", "af", "Queen Nzinga of Ndongo and Matamba holds off Portugal.", "doc"],
[17, "1690s", "am", "Palmares, a free Black nation in Brazil, falls after about 90 years. Zumbi is killed in 1695.", "doc"],
[18, "1701", "af", "Osei Tutu and the Asante win their freedom and build a strong nation around the Golden Stool.", "doc"],
[18, "1721", "us", "Onesimus, an enslaved man in Boston, shares an African way to guard against smallpox.", "doc"],
[18, "1738", "us", "Fort Mose, a free Black town, is founded in Spanish Florida.", "doc"],
[18, "1739", "us", "The Stono Rebellion in South Carolina.", "doc"],
[18, "1739 and 1740", "am", "The Maroons of Jamaica sign treaties with the British. They win land and freedom, and must return new runaways.", "doc"],
[18, "1773", "us", "Phillis Wheatley publishes a book of poems while she is still enslaved.", "doc"],
[18, "1790s", "us", "Benjamin Banneker, a free Black man who taught himself the stars, publishes almanacs.", "doc"],
[18, "1791", "am", "The Haitian Revolution begins.", "doc"],
[19, "March 16, 1827", "us", "Freedom's Journal, the first newspaper in the country owned by Black people, is printed in New York.", "doc"],
[19, "1804", "am", "Haiti becomes the first free Black republic in the world.", "doc"],
[19, "1816 to 1828", "af", "Shaka builds the Zulu kingdom.", "doc"],
[19, "1821", "us", "Thomas Jennings is the first Black American known to receive a patent.", "doc"],
[19, "1829", "am", "President Vicente Guerrero ends slavery in most of Mexico.", "doc"],
[19, "1848", "af", "Joseph Jenkins Roberts, born free in Virginia, becomes the first president of Liberia.", "doc"],
[19, "1865", "us", "The 13th Amendment ends legal slavery, except as punishment for a crime. June 19 becomes Juneteenth.", "doc"],
[19, "1870", "us", "Hiram Revels is the first Black U.S. senator. Joseph Rainey is the first Black member of the House.", "doc"],
[19, "1872 to 1887", "us", "Elijah McCoy, Lewis Latimer and Granville T. Woods receive patents for trains and electric light.", "doc"],
[19, "1884 and 1885", "eu", "At the Berlin Conference, European countries set rules for taking African land. No African rulers are invited.", "doc"],
[19, "1888", "am", "Brazil ends slavery.", "doc"],
[19, "1896", "af", "Ethiopia defeats Italy at Adwa.", "doc"],
[20, "1900", "af", "Yaa Asantewaa, a queen mother, leads the Asante in war against the British.", "doc"],
[20, "1904 to 1908", "af", "German soldiers kill most of the Herero people and about half of the Nama in what is now Namibia.", "doc"],
[20, "1921", "us", "A mob destroys Black Wall Street in Tulsa.", "doc"],
[20, "1923", "us", "Garrett Morgan patents a traffic signal. It was not the first one.", "doc"],
[20, "1948", "eu", "The Empire Windrush brings Caribbean workers to Britain.", "doc"],
[20, "1957", "af", "Ghana becomes independent.", "doc"],
[20, "1960", "af", "Seventeen African countries become independent in one year.", "doc"],
[20, "1963", "us", "About 250,000 people march on Washington.", "doc"],
[20, "1963", "af", "African countries form the Organisation of African Unity. In 2002 it becomes the African Union.", "doc"],
[20, "1965", "us", "The Voting Rights Act becomes law.", "doc"],
[20, "1968", "us", "Shirley Chisholm is elected the first Black woman in Congress. She runs for president in 1972.", "doc"],
[20, "1983", "us", "Guion Bluford is the first Black American in space.", "doc"],
[20, "1994", "af", "Nelson Mandela becomes president of South Africa.", "doc"],
[21, "March 25, 2026", "w", "The United Nations votes 123 to 3 to call the slave trade the gravest crime against humanity. 52 countries do not take a side.", "doc"],
[21, "2006", "af", "Ellen Johnson Sirleaf of Liberia takes office as the first woman elected president in Africa.", "doc"],
[21, "2009", "us", "Barack Obama becomes the first Black president of the United States.", "doc"],
[21, "2019", "am", "Mexico adds Afro-Mexicans to its constitution.", "doc"],
[21, "2020", "w", "COVID-19. George Floyd is killed, and people march around the world.", "doc"],
[21, "2020", "us", "Dr. Kizzmekia Corbett helps to lead the work behind a COVID-19 vaccine.", "doc"],
[21, "2021", "us", "Juneteenth becomes a national holiday. Kamala Harris becomes vice president.", "doc"],
[21, "2026", "us", "The Supreme Court decides Louisiana v. Callais. San Miguel de Gualdape turns 500.", "doc"],
[21, "April 2026", "w", "Victor Glover pilots Artemis II and is the first Black astronaut to fly around the Moon.", "doc"],
[22, "2101 to 2200", "w", "Not history yet. The United Nations expects Africa to have about 3.8 billion people by 2100. What will they build?", "spec"],
[23, "2201 to 2300", "w", "Not history yet. In 1966 Nichelle Nichols played an officer on a starship in this century. What will you put here?", "spec"]];
const BH_PLACES = {
AL:['In 1860 the Clotilda, the last known U.S. slave ship, came to Mobile. Its survivors built Africatown, and the wreck was found in 2019.', 'Black riders in Montgomery stayed off the buses for 381 days in 1955 and 1956.', 'Marchers were beaten in Selma on March 7, 1965. The Voting Rights Act followed.'],
AK:['In 1942 thousands of Black Army engineers helped to build the Alaska Highway.', 'In 1945 Alaska passed a law against discrimination, led by Elizabeth Peratrovich, a Tlingit woman. It protected Black people too.'],
AZ:['Estevanico, an African explorer, crossed what is now Arizona in 1539.', 'Black soldiers known as Buffalo Soldiers served at Fort Huachuca.'],
AR:['Nine Black students entered Central High in Little Rock in 1957.', 'In 1919 white mobs killed many Black farmers near Elaine after they met to ask for fair pay.'],
CA:['Of the 44 settlers who founded Los Angeles in 1781, 26 had African ancestry.', 'In 1908 Allen Allensworth and others founded a Black town that carries his name.', 'The Black Panther Party began in Oakland in 1966 and fed children breakfast.'],
CO:['In 1910 O. T. Jackson founded Dearfield, a Black farm town on the plains.', 'Dr. Justina Ford cared for thousands of babies in Denver when the hospital would not let her work there.'],
CT:['In 1833 Prudence Crandall opened a school for Black girls in Canterbury. A mob attacked it.', 'The Africans who took over the ship Amistad were tried here, and won their freedom in 1841.'],
DE:['Delaware did not approve the 13th Amendment until 1901.', 'Parents in Claymont and Hockessin won a school case that became part of Brown v. Board.'],
DC:['Slavery ended here on April 16, 1862, before the Emancipation Proclamation.', 'Howard University opened in 1867.', 'About 250,000 people marched here on August 28, 1963.'],
FL:['Fort Mose, near St. Augustine, became a free Black town in 1738.', 'Eatonville, founded in 1887, was the home of writer Zora Neale Hurston.', 'A mob destroyed the Black town of Rosewood in 1923.'],
GA:['Georgia banned slavery in 1735, then allowed it in 1751.', 'First African Baptist Church in Savannah is one of the oldest Black churches in the country.', 'Dr. Martin Luther King Jr. was born in Atlanta in 1929.'],
HI:['Anthony Allen, who had been enslaved in New York, lived in Waikiki by about 1811 and ran a farm, a boarding house and a small hospital.', 'In 1915 chemist Alice Ball found a new treatment for leprosy at the college in Honolulu.'],
ID:['York crossed Idaho with Lewis and Clark in 1805.', 'A Black church built in Boise in 1921 is now the Idaho Black History Museum.'],
IL:['Jean Baptiste Point du Sable, a Black trader, was the first known lasting settler of Chicago who was not Native American, in the 1780s.', 'Hundreds of thousands of Black Southerners moved to Chicago in the Great Migration.', 'Dr. King moved into a Chicago apartment in 1966 to fight for fair housing.'],
IN:['Madam C. J. Walker moved her hair care company to Indianapolis in 1910.', 'Lyles Station was a strong Black farm town in the 1800s.'],
IA:['In 1839 the Iowa court ruled that Ralph, a man who had been enslaved, was free.', 'In 1868 Alexander Clark won a case that opened Iowa schools to Black children, 86 years before Brown.'],
KS:['Nicodemus was founded by Black settlers in 1877.', 'Young people won a sit-in at a Wichita drugstore in 1958.', 'The case Brown v. Board of Education is named for a Topeka family.'],
KY:['Thousands of Black men joined the Union army at Camp Nelson.', 'Kentucky did not approve the 13th Amendment until 1976.', 'Muhammad Ali was born in Louisville in 1942.'],
LA:['Hundreds of enslaved people rose up along the river near New Orleans in 1811.', 'P. B. S. Pinchback became the first Black governor of a U.S. state in December 1872.', 'Ruby Bridges, age six, entered a white school in New Orleans in 1960.'],
ME:['In 1844 Macon Bolling Allen passed the bar in Maine and became the first licensed Black lawyer in the country.', 'In 1912 the state forced a mixed-race community off Malaga Island.'],
MD:['Frederick Douglass and Harriet Tubman were both born on the Eastern Shore.', 'Benjamin Banneker, a free Black man, wrote almanacs here in the 1790s.', 'Thurgood Marshall was born in Baltimore in 1908.'],
MA:['Massachusetts made slavery legal in 1641. Court cases in the 1780s ended it.', 'Crispus Attucks was killed in the Boston Massacre in 1770.', 'The 54th Massachusetts was one of the first Black regiments in the Civil War.'],
MI:['Sojourner Truth lived in Battle Creek.', 'In 1925 Dr. Ossian Sweet defended his Detroit home from a mob, and a jury set his family free.', 'Berry Gordy started Motown in Detroit in 1959.'],
MN:['Dred Scott lived at Fort Snelling in the 1830s. That became part of his case for freedom.', 'A mob in Duluth killed three Black circus workers in 1920.', 'The killing of George Floyd in Minneapolis in 2020 led to marches around the world.'],
MS:['Hiram Revels became the first Black U.S. senator in 1870.', 'Mound Bayou, an all-Black town, was founded in 1887.', 'Fannie Lou Hamer, Medgar Evers and many others risked their lives for the vote.'],
MO:['Dred and Harriet Scott sued for freedom in St. Louis in 1846.', 'In 1948 a St. Louis case, Shelley v. Kraemer, stopped courts from enforcing rules against selling homes to Black families.'],
MT:['Mary Fields carried the mail by wagon near Cascade in the 1890s.', 'In 1897 Black soldiers rode bicycles from Fort Missoula to St. Louis, about 1,900 miles.'],
NE:['Malcolm X was born in Omaha in 1925.', 'DeWitty was a community of Black homesteaders in the Sandhills.'],
NV:['The Moulin Rouge opened in Las Vegas in 1955 as its first hotel casino open to all races.', 'In 1960 Black leaders planned a march, and the casinos on the Strip agreed to end segregation.'],
NH:['Ona Judge escaped from George Washington\'s house in 1796 and lived free here.', 'An African burying ground was found under a street in Portsmouth in 2003.'],
NJ:['New Jersey still held 18 people in slavery in 1860.', 'Paul Robeson, a singer, actor and activist, was born in Princeton in 1898.'],
NM:['Estevanico reached the Zuni town of Hawikuh in 1539 and was killed there.', 'Blackdom was a Black farm town near Roswell in the early 1900s.'],
NY:['About 15,000 Africans were buried in Lower Manhattan from the 1690s to the 1790s.', 'Seneca Village, where many Black families owned land, was torn down in the 1850s to make Central Park.', 'The Harlem Renaissance changed world art in the 1920s.'],
NC:['Four college students began the Greensboro sit-in on February 1, 1960.', 'In 1898 a mob overthrew the elected government of Wilmington.', 'Students started SNCC at Shaw University in Raleigh in 1960.'],
ND:['Era Bell Thompson grew up on a farm near Driscoll and became a top editor of Ebony magazine.', 'Black homesteaders farmed here in the early 1900s.'],
OH:['Oberlin College began to admit Black students in 1835.', 'John Parker of Ripley, who bought his own freedom, helped hundreds of people cross the Ohio River.', 'Writer Toni Morrison was born in Lorain in 1931.'],
OK:['More than 50 all-Black towns were founded here, such as Boley.', 'A mob destroyed the Greenwood district of Tulsa in 1921.', 'Clara Luper led children in sit-ins in Oklahoma City in 1958.'],
OR:['The 1857 constitution barred Black people from moving in. Voters removed the words in 1926.', 'A flood destroyed Vanport in 1948 and left thousands of Black residents without homes.'],
PA:['Quakers in Germantown signed a protest against slavery in 1688.', 'Richard Allen founded Mother Bethel Church in Philadelphia in 1794.', 'In 1985 the police dropped a bomb on a house in Philadelphia. Eleven people died and about 60 homes burned.'],
RI:['More slave voyages left from Rhode Island than from any other colony.', 'The 1st Rhode Island Regiment let enslaved men fight for freedom in 1778.'],
SC:['The Stono Rebellion took place in 1739.', 'Robert Smalls sailed a Confederate ship out of Charleston to freedom in 1862.', 'The Gullah Geechee people have kept African words, food and crafts alive.'],
SD:['Filmmaker Oscar Micheaux had a farm near Gregory before he made movies.', 'Black families farmed in the Sully County Colored Colony.'],
TN:['Ida B. Wells began her fight against lynching in Memphis in 1892.', 'Nashville students trained for sit-ins in 1959 and 1960.', 'Dr. King was killed in Memphis on April 4, 1968, while he was helping sanitation workers.'],
TX:['People in Galveston were told they were free on June 19, 1865. That is Juneteenth.', 'In 1944 a Houston dentist, Lonnie Smith, won a case that opened the Democratic primary to Black voters.'],
UT:['Green Flake, Hark Lay and Oscar Crosby, all enslaved, came to the Salt Lake Valley with the first wagons in 1847.', 'Slavery was legal in Utah from 1852 to 1862.'],
VT:['Vermont\'s 1777 constitution was the first to ban adult slavery.', 'Alexander Twilight finished Middlebury College in 1823. He is known as the first Black American to earn a bachelor\'s degree.'],
VA:['About 20 captives from Angola were brought to Point Comfort in 1619.', 'Maggie Lena Walker opened a bank in Richmond in 1903.', 'Barbara Johns, age 16, led a school strike in Farmville in 1951.', 'L. Douglas Wilder became the first elected Black governor of a U.S. state in 1990.'],
WA:['George Bush, a Black pioneer, settled near Puget Sound in 1845 and shared food with other settlers.', 'George Washington, a Black pioneer, founded the town of Centralia in 1875.'],
WV:['John Brown, with Black and white men, attacked Harpers Ferry in 1859.', 'Math genius Katherine Johnson was born in White Sulphur Springs in 1918.'],
WI:['In 1854 a crowd broke Joshua Glover out of a Milwaukee jail so he could not be sent back to slavery.', 'In 1866 Ezekiel Gillespie won the right to vote for Black men in Wisconsin.', 'Young people marched for fair housing in Milwaukee for 200 nights.'],
WY:['Empire was a Black farm town founded in 1908.', 'In 1969 fourteen Black football players at the University of Wyoming were put off the team when they asked to protest.'],
PR:['Slavery ended here on March 22, 1873.', 'Arturo Schomburg, whose books started a great Black history library in Harlem, was born in San Juan in 1874.'],
VI:['Enslaved people took control of most of St. John for months in 1733 and 1734.', 'On July 3, 1848, thousands of people marched in Frederiksted, and the governor ended slavery that day.'],
'Brazil':['Palmares, a free Black nation, lasted almost 100 years.', 'Brazil ended slavery on May 13, 1888.', 'Black Awareness Day is November 20.'],
'Canada':['Thousands of people escaped slavery by reaching Canada.', 'Viola Desmond stood up to segregation in Nova Scotia in 1946.', 'Africville, a Black community in Halifax, was torn down in the 1960s.'],
'Colombia':['San Basilio de Palenque is known as the first free town of Africans in the Americas.', 'Francia Márquez became the first Black vice president in 2022.'],
'Ethiopia':['Lalibela\'s churches were carved from solid rock.', 'Ethiopia defeated Italy at Adwa in 1896 and stayed independent.'],
'France':['General Thomas-Alexandre Dumas, born enslaved in Haiti, led French armies in the 1790s. His son wrote The Three Musketeers.', 'Students from Africa and the Caribbean started the Négritude movement in Paris in the 1930s.'],
'Germany':['Anton Wilhelm Amo, born in Ghana, taught at German universities in the 1730s.', 'Writer May Ayim helped to start the Black German movement in the 1980s.'],
'Ghana':['The castles at Elmina and Cape Coast held captives before they were put on ships.', 'Ghana became independent on March 6, 1957.'],
'Haiti':['Enslaved people began a revolution in 1791 and won a free country in 1804.', 'France made Haiti pay for its freedom. The debt lasted until 1947.'],
'Jamaica':['The Maroons fought the British until they signed treaties in 1739 and 1740.', 'Sam Sharpe led an uprising that began on December 25, 1831.', 'Jamaica became independent on August 6, 1962.'],
'Kenya':['Swahili cities on the coast traded with Asia for hundreds of years.', 'Wangari Maathai won the Nobel Peace Prize in 2004 for planting trees.', 'Kenya became independent in 1963.'],
'Mexico':['Gaspar Yanga led a free town near Veracruz.', 'Vicente Guerrero, of African and Native family, was president in 1829.', 'Afro-Mexicans were added to the constitution in 2019.'],
'Nigeria':['Benin City artists made famous works in metal. British troops took thousands of them in 1897.', 'Nigeria became independent on October 1, 1960.', 'Wole Soyinka won the Nobel Prize for writing in 1986.'],
'South Africa':['Police killed 69 people at Sharpeville in 1960.', 'Students marched in Soweto on June 16, 1976.', 'Nelson Mandela became president in 1994.'],
'Trinidad and Tobago':['Steelpan was invented here in the 1930s and 1940s by Black young people.', 'Eric Williams, a historian of slavery, led the country to independence in 1962.'],
'United Kingdom':['Olaudah Equiano\'s 1789 book helped to end the British slave trade.', 'The Windrush brought Caribbean workers in 1948.', 'A bus boycott in Bristol ended a ban on Black drivers in 1963.']};
const BH_WHERE = {all:'The whole world', af:'Africa', am:'Caribbean and Latin America', us:'United States', eu:'Europe', as:'Asia and the Middle East'};
const bhIs = c => c && c.id === 'black_history';
const bhTag = k => `<span class="bh-tag bh-${k}">${BH_LABEL[k][0]}</span>`;
const BH_US = {AL:'Alabama',AK:'Alaska',AZ:'Arizona',AR:'Arkansas',CA:'California',CO:'Colorado',CT:'Connecticut',DE:'Delaware',DC:'Washington, D.C.',FL:'Florida',GA:'Georgia',HI:'Hawaii',ID:'Idaho',IL:'Illinois',IN:'Indiana',IA:'Iowa',KS:'Kansas',KY:'Kentucky',LA:'Louisiana',ME:'Maine',MD:'Maryland',MA:'Massachusetts',MI:'Michigan',MN:'Minnesota',MS:'Mississippi',MO:'Missouri',MT:'Montana',NE:'Nebraska',NV:'Nevada',NH:'New Hampshire',NJ:'New Jersey',NM:'New Mexico',NY:'New York',NC:'North Carolina',ND:'North Dakota',OH:'Ohio',OK:'Oklahoma',OR:'Oregon',PA:'Pennsylvania',RI:'Rhode Island',SC:'South Carolina',SD:'South Dakota',TN:'Tennessee',TX:'Texas',UT:'Utah',VT:'Vermont',VA:'Virginia',WA:'Washington',WV:'West Virginia',WI:'Wisconsin',WY:'Wyoming',PR:'Puerto Rico',VI:'U.S. Virgin Islands'};
/* lesson number → a first-hand source to read closely: [what it is, what it says, what it does not say, question, answer, link] */
const BH_SRC = {
2:['The Bible, Genesis 9:25, King James Version', 'Noah wakes up angry and says, "Cursed be Canaan." Canaan is the son of Ham.', 'It does not curse Ham. It does not curse Cush or Africa. It does not say a word about skin color.', 'For hundreds of years people used this verse to defend slavery. What did they have to add to it?', 'They added skin color and Africa. Neither one is in the verse. The name "curse of Ham" is not in the Bible at all.', 'https://www.biblegateway.com/passage/?search=Genesis%209%3A18-27&version=KJV'],
33:['The 15th Amendment, 1870', 'The right to vote "shall not be denied or abridged" because of "race, color, or previous condition of servitude."', 'It does not say that everyone can vote. Women are not named. Taxes and reading tests are not named.', 'How did states keep Black men from voting for 90 years without saying "because of race"?', 'They used the gaps: poll taxes, reading tests, and threats and killing that went unpunished.', 'https://www.archives.gov/milestone-documents/15th-amendment'],
37:['The Voting Rights Act, August 6, 1965', 'It ended reading tests in many places, and sent federal workers to sign up voters where people had been kept out.', 'It did not change where district lines are drawn by itself. People still had to sign up, vote and go to court.', 'The 15th Amendment was already 95 years old. Why was a new law needed?', 'The amendment gave a right. The law gave a way to enforce it.', 'https://www.archives.gov/milestone-documents/voting-rights-act'],
40:['Juan Garrido\'s letter to the king of Spain, September 27, 1538', 'He calls himself Black and a resident of Mexico City. He lists his years of service, and says that he was the first to plant wheat there.', 'He was asking for a reward, so he tells his best side. He does not say much about the Native people who were hurt.', 'Why is this letter stronger proof than a story told much later?', 'He was there, he signed it, it has a date, and it is still kept in Seville, Spain.', 'https://www.historyworkshop.org.uk/empire-decolonisation/the-story-of-juan-garrido/'],
47:['Louisiana v. Callais, Supreme Court, April 29, 2026', 'By 6 to 3 the Court threw out a voting map with a second mostly Black district. It said that the Voting Rights Act did not require that district.', 'It did not strike down Section 2 of the Voting Rights Act. It did make those cases harder to win.', 'How did the two sides see it?', 'Justice Alito wrote that the map sorted people by race, which the Constitution does not allow here. Justice Kagan wrote that the ruling leaves Section 2 almost without power.', 'https://www.supremecourt.gov/opinions/25pdf/24-109_21o3.pdf']};
const bhSource = i => { const r = BH_SRC[i]; return !r ? '' : `<section class="band bh-src" style="box-shadow:none;margin:22px 0"><h2>Look at the evidence</h2><p><b>${esc(r[0])}</b></p><dl><dt>What it says</dt><dd>${esc(r[1])}</dd><dt>What it does not say</dt><dd>${esc(r[2])}</dd><dt>Think</dt><dd>${esc(r[3])}</dd></dl><details><summary>Check your answer</summary><p>${esc(r[4])}</p></details><p class="small"><a href="${esc(r[5])}" target="_blank" rel="noopener">Read more about this source<span class="sr"> (opens in a new tab)</span></a></p></section>`; };
/* [claim, label, why] */
const BH_MYTH = [
['John Hanson was a Black man and the first president.', 'myth', 'John Hanson of Maryland was white and led Congress in 1781. The photo is of a different man, a senator in Liberia.'],
['Kings of Kush ruled Egypt.', 'doc', 'They were the 25th Dynasty, in the 700s and 600s BC.'],
['A free African was in Florida in 1513.', 'doc', 'Juan Garrido wrote about it himself.'],
['Africans reached America before Columbus.', 'spec', 'A story says ships left Mali. No African object or bone from that time has been found here.'],
['The Bible curses Black people.', 'myth', 'Genesis 9 curses Canaan. It says nothing about skin color.'],
['Lewis Latimer invented the light bulb.', 'myth', 'He patented a better way to make the thread that glows, in 1882.'],
['Haiti had to pay France after it won its freedom.', 'doc', 'France sent warships in 1825 and demanded money.'],
['Black people ruled all of Europe.', 'myth', 'Muslims ruled parts of Spain and Portugal. Most of the first soldiers were Berbers, and some were Black Africans.'],
['Africans once ruled Bengal, in Asia.', 'doc', 'Four Habshi sultans ruled from about 1487 to 1493.'],
['George Washington Carver invented peanut butter.', 'myth', 'He taught farmers to plant peanuts to heal the soil.'],
['Victor Glover was the first Black astronaut.', 'myth', 'Guion Bluford was the first Black American in space, in 1983. Glover was the first Black astronaut to fly around the Moon, in 2026.'],
['People who were enslaved did not fight back.', 'myth', 'They fought on ships, on farms and in court. In Haiti they won a country.']];
const BH_PICK = [['doc', 'True'], ['myth', 'False'], ['spec', 'Not proven']];
const bhMyths = () => `<details class="band bh-tl bh-game" style="margin:22px 0"><summary>Play: true, false or not proven?</summary><p class="small" id="bhScore" role="status">0 of ${BH_MYTH.length} answered</p><ol class="bh-list">${BH_MYTH.map(([c], n) => `<li data-bhq="${n}"><p id="bhq${n}">${esc(c)}</p><div class="row" role="group" aria-labelledby="bhq${n}">${BH_PICK.map(([k, t]) => `<button type="button" class="btn quiet sm" data-bha="${k}">${t}</button>`).join('')}</div><p class="bh-why" role="status"></p></li>`).join('')}</ol><button type="button" class="btn quiet sm" data-bhagain="1">Start over</button></details>`;
document.addEventListener('click', e => {
  const g = e.target.closest && e.target.closest('.bh-game'); if (!g) return;
  if (e.target.closest('[data-bhagain]')) { const t = document.createElement('div'); t.innerHTML = bhMyths(); const n = t.firstElementChild; n.open = true; g.replaceWith(n); n.querySelector('summary').focus(); return; }
  const b = e.target.closest('[data-bha]'); if (!b) return; const li = b.closest('[data-bhq]'); if (li.dataset.done) return;
  const q = BH_MYTH[+li.dataset.bhq], ok = b.dataset.bha === q[1]; li.dataset.done = ok ? 'yes' : 'no'; b.setAttribute('aria-pressed', 'true');
  li.querySelectorAll('[data-bha]').forEach(x => x.setAttribute('aria-disabled', 'true'));
  li.querySelector('.bh-why').innerHTML = `<b>${ok ? 'Yes.' : 'Not quite.'}</b> ${bhTag(q[1])} ${esc(q[2])}`;
  const all = g.querySelectorAll('[data-done]').length, r = g.querySelectorAll('[data-done=yes]').length; g.querySelector('#bhScore').textContent = `${all} of ${BH_MYTH.length} answered, ${r} right`; });
const bhEvidence = i => { const E = BH_EV[i]; return !E ? '' : `<section class="band bh-ev" style="box-shadow:none;margin:22px 0"><h2>How sure are we?</h2><ul class="bh-list">${E.map(([k, t]) => `<li>${bhTag(k)}<span>${esc(t)}</span></li>`).join('')}</ul><details><summary>What the labels mean</summary><ul class="bh-list">${Object.keys(BH_LABEL).map(k => `<li>${bhTag(k)}<span>${esc(BH_LABEL[k][1])}</span></li>`).join('')}</ul></details></section>`; };
const bhLens = i => { const n = [0, 3, 7].map(x => BH_LENS[(i + x) % BH_LENS.length]); return `<section class="bh-lens" style="margin:22px 0"><h2>Look at it another way</h2><ul class="bh-list">${n.map(([a, q]) => `<li><b>${esc(a)}</b><span>${esc(q)}</span></li>`).join('')}</ul></section>`; };
const bhCent = n => n <= -97 ? 'Long before Christ' : n < 0 ? `${ordinal(-n)} century BC` : `${ordinal(n)} century`;
const ordinal = n => n + (n % 100 > 10 && n % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th');
const bhRows = (w, q) => { const k = String(q || '').trim().toLowerCase(), L = BH_TIME.filter(r => (w === 'all' || r[2] === w || r[2] === 'w') && (!k || (bhCent(r[0]) + ' ' + r[1] + ' ' + r[3]).toLowerCase().includes(k))); if (!L.length) return '<li>No match. Try one name, place or year, such as Mali or 1804.</li>'; const G = [...new Set(L.map(r => bhCent(r[0])))]; return G.map(g => `<li><h3>${g}</h3><ul>${L.filter(r => bhCent(r[0]) === g).map(r => `<li><b>${esc(r[1])}</b> · ${esc({...BH_WHERE, w:'World'}[r[2]])}<br>${esc(r[3])} ${bhTag(r[4])}</li>`).join('')}</ul></li>`).join(''); };
const bhTimeline = () => `<section class="band bh-time" style="margin:22px 0"><h2>Timeline: every century</h2><label for="bhW">Show</label> <select id="bhW">${Object.keys(BH_WHERE).map(k => `<option value="${k}">${BH_WHERE[k]}</option>`).join('')}</select> <label for="bhQ">Find a name, place or year</label> <input id="bhQ" type="search" autocomplete="off"><p class="small muted" id="bhN" role="status">${BH_TIME.length} events. Nobody can list them all.</p><ol class="bh-line" id="bhLine">${bhRows('all')}</ol></section>`;
const bhMine = () => { const p = typeof myPlace === 'function' && myPlace(); return p && !p.out && BH_PLACES[p.code] ? p.code : ''; };
const bhFacts = k => !k ? `<p>Choose a place to see its Black history. Nothing is chosen for you.</p>` : `<h3>${esc(BH_US[k] || k)}</h3><ul class="list">${BH_PLACES[k].map(t => `<li>${esc(t)}</li>`).join('')}</ul><p class="small muted">These are starting points. Use the steps in this lesson to find more, and check each one.</p>`;
const bhPicker = () => { const m = bhMine(), K = Object.keys(BH_PLACES), o = k => `<option value="${esc(k)}"${k === m ? ' selected' : ''}>${esc(BH_US[k] || k)}</option>`; return `<section class="band bh-place" style="margin:22px 0"><h2>Black history where you live</h2><label for="bhP">State or country</label> <select id="bhP"><option value="">Choose a place</option><optgroup label="United States">${K.filter(k => BH_US[k]).map(o).join('')}</optgroup><optgroup label="Other countries">${K.filter(k => !BH_US[k]).map(o).join('')}</optgroup></select><div id="bhF" aria-live="polite">${bhFacts(m)}</div></section>`; };
const bhLesson = (c, i) => !bhIs(c) ? '' : (i === 50 ? bhTimeline() : '') + (i === 51 || i === 44 ? bhPicker() : '') + bhEvidence(i) + bhSource(i) + bhLens(i);
// On the course page both tools are open to everyone, with no lesson to pass first.
const bhCourse = c => !bhIs(c) ? '' : `<p class="note small bh-tl"><b>Preview.</b> No historian or teacher has reviewed this course yet. Every big claim has a label that shows how sure we are.</p>` + bhPicker() + `<details class="band bh-tl" style="margin:22px 0"><summary>Open the timeline: every century, from before Christ to the 23rd</summary>${bhTimeline()}</details>` + bhMyths();
document.addEventListener('change', e => { if (e.target.id === 'bhW') bhFind(); if (e.target.id === 'bhP') document.getElementById('bhF').innerHTML = bhFacts(e.target.value); });
const bhFind = () => { const l = document.getElementById('bhLine'); if (!l) return; l.innerHTML = bhRows(document.getElementById('bhW').value, document.getElementById('bhQ').value); const n = l.querySelectorAll('ul > li').length; document.getElementById('bhN').textContent = n + (n === 1 ? ' event' : ' events'); };
document.addEventListener('input', e => { if (e.target.id === 'bhQ') bhFind(); });
