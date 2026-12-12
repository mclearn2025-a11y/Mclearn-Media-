# Fuller explanations and why-nots (see merge.py, rat*.py).
RAT = {
 'A third-grade teacher reads aloud a passage that describes how a caterpillar becomes a butterfly, stage by stage. She asks students to name the text structure. How is the passage organized?': ('The passage moves stage by stage through a life cycle, so it uses sequence (time order). Signal words such as first, next, then and finally point to this structure.', {
  'Compare and contrast': 'Compare and contrast shows likenesses and differences, which this passage does not focus on.',
  'Problem and solution': 'Problem and solution names a problem and how it is solved; a life cycle has no problem.',
  'Opinion and reasons': 'Opinion and reasons argues a point; this passage describes stages.',
 }),
 'A fourth-grade teacher has students stop after each section of a science chapter and write a two-sentence summary. What does this mainly help students do?': ('Writing a short summary after each section makes students check whether they understood, and it locks in the main ideas before they read on. Gaps show up early, while rereading can still fix them.', {
  'Spell new words correctly': 'Summaries are about meaning, not spelling.',
  'Read the section faster': 'Stopping to summarize slows reading on purpose; speed is not the goal.',
  'Avoid rereading the text': 'Summaries often show where students need to reread.',
 }),
 'A second grader reads "chicken" as "chick" and "basket" as "bask." She reads one-syllable words well. What does she most likely need?': ('She reads the first syllable and stops, so she needs to learn to divide longer words into syllables and read each part, then blend them.', {
  'Learning more sight words by memory': 'Memorizing sight words does not teach how to read new multisyllable words.',
  'Practicing letter names': 'She already reads one-syllable words, so letter names are known.',
  'Rhyming games only': 'Rhyming is a phonological skill; her problem is reading longer printed words.',
 }),
 'A preschool teacher coaches parents to read picture books with their children using a back-and-forth routine. Dialogic reading uses the PEER sequence. The letters stand for': ('In dialogic reading, the adult uses PEER: Prompt the child to say something about the book, Evaluate the response, Expand it with more language, and have the child Repeat the expanded version.', {
  'Predict, Explain, Evaluate, Read': 'These words do not match the PEER steps.',
  'Pause, Echo, Explain, Read': 'These words do not match the PEER steps.',
  'Preview, Engage, Explore, Reflect': 'These words do not match the PEER steps.',
 }),
 'A kindergarten teacher is sorting her warm-up activities by skill. Which task is phonemic awareness rather than broader phonological awareness?': ('Phonemic awareness works with individual sounds (phonemes). Deleting /f/ from "fish" is a phoneme-level task. Phonological awareness also includes larger units such as words, syllables and rhymes.', {
  "Clapping syllables in 'butterfly'": 'Syllables are larger than phonemes, so this is broader phonological awareness.',
  "Telling whether 'cat' and 'hat' rhyme": 'Rhyme works at the onset-rime level, not with single phonemes.',
  'Counting words in a sentence': 'Counting words is word awareness, the largest unit.',
 }),
 'A third grader reads fast but makes many errors that change the meaning of the text. What is the first instructional priority?': ('Fluency rests on accuracy. A reader who is fast but makes meaning-changing errors needs careful decoding first; speed comes after accuracy.', {
  'Reading even faster to raise WCPM': 'Pushing speed adds errors and hurts comprehension.',
  'Expression practice with no decoding work': 'Expression practice does not fix decoding errors.',
  'More silent reading on harder texts': 'Harder texts without support add more errors.',
 }),
 'A third grader reads 38 words correct per minute in grade-level text. A phonics survey shows he misses vowel teams, r-controlled vowels and two-syllable words. What is the best fluency plan?': ('The survey shows decoding gaps (vowel teams, r-controlled vowels, two-syllable words) are causing low fluency. The plan is to teach those patterns and practice them in decodable text, then build speed.', {
  'Timed repeated reading of grade-level text only': 'Repeated reading of grade-level text alone does not teach the missing patterns.',
  "Readers' theater with hard scripts only": 'Hard scripts give practice with words he cannot decode yet.',
  'Silent reading of chapter books daily': 'Silent reading gives no feedback on his decoding errors.',
 }),
 "A teacher keeps a record of each group's mastery checks, notes and next steps. This mainly supports": ('Records of mastery checks and next steps let the teacher adjust instruction and move students between groups as their needs change.', {
  'Report cards only': 'Records serve daily planning, not only report cards.',
  'Testing only': 'The records guide teaching, not just testing.',
  'Classroom decoration': 'The records are working data, not decoration.',
 }),
 'Response to literature in a reading journal supports comprehension by': ("A reading journal asks students to reflect on and analyze the text, such as making connections or explaining a character's choice. Writing about reading deepens comprehension.", {
  'Testing spelling of new words': "The journal's purpose is thinking about text, not spelling tests.",
  'Replacing the reading itself': 'Writing responds to reading; it does not replace it.',
  'Practicing neat handwriting': 'Handwriting is not the purpose of a response journal.',
 }),
 'A first-grade teacher wants students to recognize "the," "said" and "was" automatically. She is choosing a daily routine. Which practice is best?': ('High-frequency words like "the," "said" and "was" become automatic through orthographic mapping: linking each sound to its letters, including the irregular part, then reading the word often in text.', {
  'Flash the words with no sound mapping': 'Flashing words without linking sounds to letters gives weak memory.',
  'Copy each word five times a day': 'Copying is passive and does not map sounds to letters.',
  'Send word lists home only': 'Lists sent home give little guided practice.',
 }),
 'A first grader reads "cot" for "coat" and "bet" for "beat." He spells "rain" as "ran." What is the likely instructional need?': ('He reads only the first letter of each vowel team (oa, ea) and spells "rain" without the i, so he needs instruction in vowel teams for long vowel sounds.', {
  'Consonant blends at the start': 'Blends at the start of words are not the error.',
  'Short vowels in CVC words': 'He reads short vowels in CVC words correctly.',
  'R-controlled vowels': 'R-controlled vowels are not involved in these errors.',
 }),
 'Encouraging kindergartners to write words using their knowledge of sounds (with feedback) supports': ('When kindergartners write words with their own spellings, they must segment each sound and choose a letter for it. With feedback, this builds phonemic awareness and the alphabetic principle.', {
  'Handwriting neatness and spacing': 'Neat handwriting is not the main benefit.',
  'Memorizing whole words by shape': 'Invented spelling works by sounds, not by whole-word shape.',
  'Learning to spell irregular words': 'Irregular words cannot be spelled from sounds alone.',
 }),
 'A preschool teacher wants to teach concepts of print this week. She is choosing among several activities. Which activity best teaches them?': ('Shared reading of a big book while pointing to the print teaches concepts of print, such as reading left to right, top to bottom, and where words begin and end.', {
  'A worksheet on letter formation': 'Letter formation is handwriting, not concepts of print.',
  'A rhyming song with no print': 'A song with no print builds phonological awareness, not print concepts.',
  'Silent reading of a chapter book': 'A chapter book read silently is too advanced and shows no print modeling.',
 }),
 'Which of the following best describes the relationship between vocabulary and comprehension?': ('Vocabulary and comprehension build each other. Knowing more words helps students understand text, and understanding text helps them learn new words.', {
  'They are unrelated skills': 'The two skills are closely linked.',
  'Vocabulary depends only on phonics': 'Vocabulary grows from language and reading, not phonics alone.',
  'Comprehension alone causes vocabulary': 'The relationship runs both ways, not only from comprehension.',
 }),
 'A kindergarten teacher wants a quick informal check of phonemic segmentation. She will work with each child for two minutes. Which assessment is best?': ('Phonemic segmentation is an oral skill, so the best quick check asks the child to say each sound in spoken words, such as /m/ /a/ /p/ for "map."', {
  'Have the student copy a list of words': 'Copying words does not require segmenting sounds.',
  'Have the student name the alphabet letters': 'Naming letters measures letter knowledge, not segmentation.',
  'Have the student read a story silently': 'Silent reading does not show whether the child can segment sounds.',
 }),
 "A fourth grader understands complex stories read aloud but reads grade-level text slowly with many decoding errors. In Simple View terms, the student's main weakness is": ('In the Simple View of Reading, comprehension = word recognition × language comprehension. This student understands complex stories aloud but decodes poorly, so word recognition is the weakness.', {
  'Language comprehension': 'The student understands complex stories read aloud, so language comprehension is a strength.',
  'Both components equally': 'Listening comprehension is strong, so the weakness is not shared equally.',
  'Neither component': 'Slow, error-filled decoding shows a clear weakness in word recognition.',
 }),
 "A Spanish-speaking student says 'chip' for 'ship.' The teacher should": ('Spanish does not have /sh/ as a separate phoneme, so the student needs explicit teaching of the /sh/ and /ch/ contrast. A known first-language difference is not a disability.', {
  'Refer to special education': 'A first-language sound difference is not a reason for special education referral.',
  'Ignore it': 'The contrast should be taught, not ignored.',
  'Mark the student as having dyslexia': 'A sound substitution from the home language is not dyslexia.',
 }),
 'Which choice correctly lists a phonics sequence from simpler to more complex?': ('Phonics moves from simple single-letter patterns to complex ones: CVC words, then digraphs, then VCe (silent e), then vowel teams and r-controlled vowels.', {
  'Vowel teams, VCe, CVC, digraphs, blends': 'This order puts vowel teams before CVC words, which is backward.',
  'R-controlled, CVC, vowel teams, VCe': 'This order puts r-controlled vowels before CVC words, which is backward.',
  'Multisyllable words, then CVC words': 'Multisyllable words come after one-syllable patterns, not before.',
 }),
 "A third grader's independent reading level is two years below her grade. Which is the most appropriate use of a student's independent reading level?": ("A student's independent level is text read with high accuracy without help, so it suits practice on their own, such as reading at home or free choice.", {
  'Selecting texts for guided instruction': 'Guided lessons use the instructional level, where some support is needed.',
  'Selecting texts for a complex close reading lesson': 'Close reading lessons use complex text with teacher support.',
  'Determining grade placement': 'Reading levels are not used to decide grade placement.',
 }),
 "A kindergarten teacher wants to know whether a new student can hear individual sounds in words. Which is the best way to assess a kindergartner's phonemic awareness?": ('Phonemic awareness is an oral skill, so kindergartners are best assessed one on one with spoken tasks, such as segmenting words into phonemes.', {
  'A written test': 'Written tests add reading and writing demands young children lack.',
  'A spelling test': 'Spelling requires letter knowledge, so it does not isolate phonemic awareness.',
  'A silent reading test': 'Silent reading does not measure phonemic awareness.',
 }),
 'A fourth grader reads grade-level text accurately and fluently but scores low in comprehension. The best intervention focus is': ('The student decodes accurately and fluently, so the weakness is on the language comprehension side. Instruction should target vocabulary, background knowledge, text structure and comprehension strategies.', {
  'Phonics': 'Decoding is already accurate, so phonics is not the need.',
  'Phonemic awareness': 'Accurate decoding shows phonemic awareness is in place.',
  'Letter naming': 'The student already knows letters.',
 }),
 'A kindergarten teacher uses "Say it and move it" with tokens. Later she switches to letter tiles. What does this progression do?': ('"Say it and move it" with tokens builds phoneme segmentation. Switching to letter tiles links each sound to its letter, moving from phonemic awareness to phonics.', {
  'Moving from letters to spelling tests': 'The progression is from sounds to letters, not to spelling tests.',
  'Moving from words to sentences': 'The task stays at the word level; it does not move to sentences.',
  'Moving from rhymes to syllables': 'Rhymes and syllables are larger units; this progression works with phonemes.',
 }),
 'Which describes automaticity?': ('Automaticity means reading words quickly and effortlessly, with little attention, so the mind is free for comprehension.', {
  'Reading words very slowly': 'Slow word reading is the opposite of automaticity.',
  'Guessing words from pictures': 'Guessing from pictures is not word reading.',
  'Sounding out every word aloud': 'Sounding out every word takes effort, so it is not automatic.',
 }),
 'A first-grade teacher is teaching onset and rime with words that begin with consonant clusters. In the word splash, the onset is': ('The onset is all the consonants before the vowel. In "splash" the onset is /spl/ and the rime is -ash.', {
  '/s/': 'The onset includes all the consonants before the vowel, not just /s/.',
  '/ash/': '/ash/ is the rime, not the onset.',
  '/sh/': '/sh/ is the final digraph, part of the rime.',
 }),
 'Text complexity is judged by': ('Text complexity is judged with three parts: quantitative measures (numbers such as Lexile), qualitative features (structure, language, knowledge demands) and reader and task considerations.', {
  'Word count and nothing more': 'Word count alone ignores structure, language and the reader.',
  'How many pictures the book has': 'The number of pictures does not measure complexity.',
  'The size and style of the font': 'Font size and style do not measure complexity.',
 }),
 "A fifth-grade teacher wants richer discussion of a novel. She is choosing among several formats for tomorrow's lesson. Which discussion format best promotes comprehension?": ('Comprehension improves most when students talk with each other about open-ended questions and support their ideas with evidence from the text.', {
  'Teacher asks, one student answers': 'One teacher question with one student answer limits talk and thinking.',
  'No discussion at all': 'Skipping discussion loses a strong way to build comprehension.',
  'Students fill in worksheets silently': 'Silent worksheets involve no discussion at all.',
 }),
 "The -ed ending in 'wanted' is pronounced": ('After /t/ or /d/, the -ed ending adds a syllable pronounced /ed/ (or /id/), as in "wanted."', {
  '/t/': '/t/ is used after voiceless sounds, as in "jumped."',
  '/d/': '/d/ is used after voiced sounds, as in "played."',
  'Silent': 'The -ed ending is always pronounced in some way.',
 }),
 'A second grader with a language disorder struggles to remember new words from read-alouds. Explicit vocabulary instruction for students with language disorders should include': ('Students with language disorders need intensive vocabulary teaching: many repetitions, several modalities (seeing, saying, acting) and use of words in varied contexts.', {
  'One exposure per word': 'One exposure is far too few for lasting learning.',
  'Only dictionary work': 'Dictionary work alone does not build deep word knowledge.',
  'No visual supports': 'Visual supports help students with language disorders learn words.',
 }),
 'Multisensory instruction, such as tracing letters while saying sounds, aims to': ('Multisensory routines, such as tracing letters while saying their sounds, link sight, sound and movement. Orton-Gillingham approaches use them inside explicit phonics instruction.', {
  'Keep students busy and quiet': 'The goal is learning, not keeping students busy.',
  'Teach handwriting only': 'The routines teach sound-letter links, not handwriting only.',
  'Replace explicit phonics teaching': 'Multisensory work supports explicit phonics; it does not replace it.',
 }),
 "A student's comprehension is weak on a grade-level passage but strong on an easier passage. The teacher should next check": ('When comprehension drops on harder text, the teacher checks what changed: decoding accuracy, vocabulary or background knowledge.', {
  'Handwriting': 'Handwriting does not affect reading comprehension.',
  'Spelling only': 'Spelling alone does not explain the drop.',
  'Vision': 'Vision is not suggested, since the easier passage was understood.',
 }),
 'Informational read-alouds in kindergarten and first grade are important because': ("Informational read-alouds in the early grades build background knowledge, vocabulary and familiarity with text structures such as cause and effect. Duke's research found young children got very little informational text, which leaves gaps later.", {
  "Young children can't understand them": 'Young children can understand and enjoy informational texts when read aloud.',
  'They replace phonics instruction': 'Read-alouds add to phonics instruction; they do not replace it.',
  'They are short and quick to read': 'Their value is knowledge and vocabulary, not length.',
 }),
 'A second-grade teacher wants students to notice and enjoy new words they meet in books. She is planning a routine for the year. Which activity builds word consciousness?': ('Word consciousness is noticing and enjoying words. A word wall that students add to and use keeps them collecting and playing with new words all year.', {
  'A weekly spelling test': 'A spelling test checks spelling, not interest in words.',
  'Copying definitions': 'Copying definitions is passive and does not build word interest.',
  'Silent reading with no talk': 'Silent reading without talk gives no chance to notice and share words.',
 }),
 'Which is NOT a characteristic of a good summary?': ("A good summary is brief, in the reader's own words and captures the main ideas. It leaves out opinions and minor details, so including them is NOT a feature of a good summary.", {
  'Is brief and to the point': 'Being brief is a feature of a good summary.',
  "Is in the reader's own words": "Using one's own words is a feature of a good summary.",
  'Captures the main ideas': 'Capturing main ideas is the core of a good summary.',
 }),
 'A first grader reads "sip" for "ship" and "cop" for "chop." His short vowels are correct. Where should the teacher focus instruction?': ('He reads only the first letter of sh and ch, so he needs instruction in these digraphs: two letters that make one sound.', {
  'Short vowel sounds': 'His short vowels are already correct.',
  'Final consonant blends': 'The errors are at the start of words, not final blends.',
  'Long vowel teams': 'No long vowel teams appear in these words.',
 }),
 'The alphabetic principle is the understanding that': ('The alphabetic principle is the understanding that letters and letter patterns systematically represent the sounds of spoken words. It is the foundation of decoding and spelling.', {
  'Letters must be learned in A to Z order': 'Alphabetical order is not the alphabetic principle.',
  'Words are memorized by their shape': 'Memorizing word shapes is not how the alphabetic principle works.',
  'Every letter has exactly one sound': 'Many letters represent more than one sound, such as c and g.',
 }),
 'Sentence-combining exercises support reading because they': ('Combining short sentences into longer ones builds skill with complex syntax, which helps students understand the long sentences in academic texts.', {
  'Teach phonics spelling patterns': 'Sentence combining works with sentence structure, not phonics patterns.',
  "Improve students' handwriting": 'It is about syntax, not handwriting.',
  'Reduce time spent writing': 'It is a writing practice, so it does not reduce writing time.',
 }),
 'A first grader reads aloud, "The horse was big and white." She stops, rereads, and says, "house, not horse," because the next sentence is about the house\'s door. What does this self-correction show?': ('She noticed "horse" did not fit the meaning, checked the print and fixed it. Self-correction shows she monitors for both meaning and print.', {
  'Weak phonemic awareness': 'Correcting the word shows she can use sounds well.',
  'A vision problem': 'Nothing suggests a vision problem.',
  'Guessing from the pictures': 'She corrected by meaning and print, not by pictures.',
 }),
 'Evaluating the credibility of an online source involves checking': ("To judge an online source, readers check the author's expertise, the publisher, the date and whether claims are supported with evidence.", {
  'The font size used on the page': 'Font size says nothing about credibility.',
  'How many pictures it includes': 'The number of pictures says nothing about credibility.',
  'The background color': 'Background color says nothing about credibility.',
 }),
 'A student reads the text of a science article on rainfall but skips the bar graph. The graph is the only place that shows monthly totals. What will the student most likely do?': ('The bar graph is the only place with the monthly totals, so a reader who skips it will miss that information. Graphics often hold data the text does not repeat.', {
  'Understand everything anyway': 'Skipping the only source of the totals means missing them.',
  'Read faster with no loss': 'Skipping a key graphic causes a loss of information.',
  'Improve reading fluency': 'Skipping a graph does not affect fluency.',
 }),
 'Distinguishing fact from opinion in informational text means recognizing that': ('Facts can be checked and proven; opinions express beliefs or feelings. Signal words such as "best" or "should" often mark opinions.', {
  'Everything printed in books is fact': 'Books can contain opinions as well as facts.',
  'Opinions are always simply wrong': 'Opinions are not right or wrong in the same way; they cannot be proven.',
  'Facts always appear in bold print': 'Bold print is a text feature, not a sign of fact.',
 }),
 'A CVC word is': ('A CVC word is consonant, vowel, consonant, such as "map." It usually has a short vowel and is one of the first patterns taught.', {
  'Vowel, consonant, vowel, as in "ape"': '"Ape" is a VCe pattern, not CVC.',
  'Consonant, vowel, vowel, as in "pie"': '"Pie" has a vowel pair, not CVC.',
  'Two consonants then a vowel, "she"': '"She" is a digraph followed by a vowel, not CVC.',
 }),
 'A concern about overemphasizing strategy instruction is that': ('Research shows strategy gains come quickly. Too much time on strategies can crowd out rich texts that build knowledge, so strategies should serve understanding of content.', {
  'Strategies never help any reader at all': 'Strategies do help; the concern is overuse.',
  'Strategies are too hard for young students': 'Young students can learn strategies; that is not the concern.',
  'It improves comprehension too quickly': 'Quick gains are not a concern; crowding out content is.',
 }),
 'A first-grade teacher notices most of her class reading new words by looking at the pictures. What should she do?': ('Guessing from pictures skips the print. Prompting students to sound out and blend the whole word builds the orthographic mapping that makes words automatic.', {
  'Praise picture guessing as a strategy': 'Praising picture guessing reinforces a weak habit.',
  'Hide the pictures and give no prompts': 'Hiding pictures without teaching gives no support.',
  "Have them skip any word they don't know": 'Skipping words gives no decoding practice.',
 }),
 'During a warm-up, a teacher says the sounds /m/ /a/ /p/ and asks students for the word. This task is a phoneme': ('Combining separately spoken sounds into a word, such as /m/ /a/ /p/ to "map," is phoneme blending.', {
  'Segmentation task': 'Segmentation breaks a word into sounds, the reverse.',
  'Deletion task': 'Deletion removes a sound from a word.',
  'Substitution task': 'Substitution swaps one sound for another.',
 }),
 'A school is planning support for fourth graders who read below grade level. Which approach do these students benefit from most?': ('Older struggling readers do best with targeted help on their specific skill gaps plus continued access to grade-level texts, ideas and vocabulary.', {
  'Easier texts only, all year long': 'Easier texts all year limit access to grade-level knowledge and vocabulary.',
  'Whole-class phonics review for all': "Whole-class phonics review does not target each student's needs.",
  'Waiting to see if they catch up': 'Waiting delays help and lets gaps grow.',
 }),
 'Homographs are words that': ('Homographs share spelling but have different meanings and sometimes different pronunciations, such as "lead" (metal) and "lead" (guide).', {
  'Sound alike but differ in spelling': 'Words that sound alike but differ in spelling are homophones.',
  'Are always nouns in a sentence': 'Homographs can be any part of speech.',
  'Are synonyms of each other': 'Homographs have different meanings, so they are not synonyms.',
 }),
 'A kindergarten class reads a predictable book: "I see a cat. I see a dog." Each page has a matching picture. What does this kind of text mostly encourage?': ('Predictable books repeat a pattern and match pictures, so children can "read" them from memory and pictures. That builds confidence but not decoding.', {
  'Decode every word carefully': 'The pattern and pictures let children read without decoding.',
  'Build vocabulary for science': 'This text is not about science vocabulary.',
  'Read with prosody and phrasing': 'Prosody is not the main effect of a predictable pattern.',
 }),
 'Teaching students to use context to read unknown words should be': ('Skilled readers decode first. Context should be used to check that the decoded word makes sense, not as a substitute for decoding.', {
  'The first strategy taught for any word': 'Using context first encourages guessing.',
  'Avoided entirely in all reading': 'Context is still useful to confirm words and meanings.',
  'Used only for long words': 'Context checks apply to all words, not just long ones.',
 }),
 'Read-alouds of complex texts support vocabulary because': ("Children's books contain more rare words than everyday conversation, so read-alouds of complex texts expose children to vocabulary they would not hear otherwise.", {
  "Children can't learn words by listening": 'Children do learn words by listening, especially with discussion.',
  'They are short and easy': 'Complex texts are chosen for richness, not ease.',
  'They avoid any discussion': 'Discussion during read-alouds helps word learning.',
 }),
 'Close reading of a complex text typically involves': ('Close reading means rereading short, complex passages carefully, answering text-dependent questions and citing evidence from the text.', {
  'Reading the text once, quickly': 'One quick reading is the opposite of close reading.',
  'Sharing personal opinions only': 'Close reading focuses on the text, not only personal opinions.',
  'Looking only at the pictures': 'Close reading focuses on the words, not only the pictures.',
 }),
 'A first-grade team gathers screening, diagnostic and progress data every few weeks. Assessment data are most useful when': ('Assessment data are most useful when teachers use them to group students, plan instruction and check whether instruction is working.', {
  'Filed away': 'Filed data do not help students.',
  'Used only for grades': 'Data serve instruction, not just grades.',
  'Shared only with administrators': 'Teachers need the data to plan; it should not go only to administrators.',
 }),
 'A third grader answers literal questions about a passage correctly. She struggles when asked why events happened or what a character feels. Which areas should the teacher focus on?': ('She answers literal questions, so decoding is fine. Trouble with why and how questions points to gaps in vocabulary, background knowledge and inference skills, which can be taught directly.', {
  'Decoding and letter knowledge': 'Correct literal answers show decoding and letter knowledge are in place.',
  'Handwriting and spelling': 'Handwriting and spelling do not explain inference trouble.',
  'Hearing and vision only': 'Nothing points to hearing or vision problems.',
 }),
 'A school is setting up a reading screening schedule for kindergarten through grade 3. Universal screeners in the early grades are typically given': ('Universal screeners are given to all students, usually three times a year (fall, winter, spring), so students who begin to struggle are caught early.', {
  'Once every five years': 'Once every five years is far too rare to catch risk early.',
  'Only in grade 5': 'Screening matters most in the early grades, not only grade 5.',
  'Only to struggling students': 'Universal screening means all students, not only those already struggling.',
 }),
 'Teaching vocabulary in thematic text sets is effective because': ('In a thematic text set, the same words show up across several linked texts. Repeated exposure in connected contexts deepens word knowledge.', {
  'It avoids direct instruction': 'Text sets still use direct teaching of words.',
  'The texts are always easier': 'Text sets are not always easier.',
  'There are fewer words to learn': 'The benefit is repetition, not fewer words.',
 }),
 'A teacher wants students to wrestle with a hard text instead of just collecting facts from it. She plans to use Questioning the Author. What does QtA encourage students to do?': ('Questioning the Author treats the text as written by a fallible person. Students ask what the author is trying to say and whether it is clear, making them active meaning-makers.', {
  'Accept everything in the text': 'QtA asks students to question the text, not accept it.',
  'Memorize facts from the text': 'QtA builds understanding, not memorized facts.',
  'Write letters to authors': 'Students question the author in discussion, not in letters.',
 }),
 'Engagement and motivation affect reading comprehension because': ("Engaged, motivated readers read more and keep going when text is hard. Guthrie's research links engagement to higher reading achievement.", {
  "They don't affect comprehension": 'Engagement strongly affects comprehension.',
  'They replace reading skill': 'Engagement supports skill; it does not replace it.',
  'They lower test scores': 'Engagement is linked to higher, not lower, scores.',
 }),
 'A first grader scores well on letter-sound fluency but poorly on nonsense word fluency. The most likely need is': ('She knows letter sounds but struggles with nonsense words, which require blending those sounds. The need is blending.', {
  'Letter-sound knowledge': 'Her letter-sound fluency is already strong.',
  'Vocabulary': 'Nonsense words have no meaning, so vocabulary is not tested.',
  'Comprehension': 'Nonsense word fluency does not measure comprehension.',
 }),
 'A second-grade teacher reads a story aloud and plans questions at several levels. Which question requires an inference?': ('Asking why the boy hid the letter requires readers to infer his motive from clues, because the reason is not stated.', {
  'What color was the dog?': "The dog's color is stated in the text.",
  'What is the title?': 'The title is stated on the cover.',
  'Where did the story take place, according to page 1?': 'The setting is stated on page 1.',
 }),
 'A first-grade teacher is teaching students to divide words that end in a consonant plus le. How should table be divided?': ('For a consonant-le syllable, count back three letters from the end: "table" divides ta/ble, and the first syllable is open, so the a is long.', {
  'tab-le': 'Consonant-le takes the consonant before it, so the split is ta-ble.',
  'tabl-e': 'A lone e is not a syllable.',
  't-able': 'A single consonant is not a syllable.',
 }),
 'The theme of a story is': ('A theme is the story\'s central message about life, written as a statement such as "Courage means facing your fears," not a one-word topic.', {
  'Its topic, stated in one word': 'A one-word topic such as "courage" is not a theme.',
  'Where the story takes place': 'Where the story takes place is the setting.',
  "The story's main character": 'The main character is not the theme.',
 }),
 'A nominalization, common in academic texts, turns': ('A nominalization turns a verb or adjective into a noun, such as "evaporate" into "evaporation." Nominalizations pack ideas densely and can challenge readers.', {
  'A noun into a verb form': 'Turning a noun into a verb is the reverse.',
  'A word into a contraction': 'A contraction combines two words, which is different.',
  'A sentence into a phrase': 'Shortening a sentence into a phrase is not nominalization.',
 }),
 'A second grader with a speech articulation difference says "wabbit" for "rabbit." The teacher is giving an oral reading assessment. How should she score it?': ('Articulation differences are not reading errors. The teacher should not count "wabbit" as an error and should consult the speech-language pathologist.', {
  'Count each sound substitution as an error': 'Counting speech differences as errors would underestimate her reading.',
  "Stop assessing the student's reading": 'She can still be assessed; the scoring just accounts for her speech.',
  'Refer the student for dyslexia at once': 'A speech articulation difference is not a sign of dyslexia.',
 }),
 'A kindergarten parent asks why the teacher teaches letter names along with sounds. Why does knowing letter names help children learn letter sounds?': ("Many letter names contain the letter's sound, such as b, d, m and s, so knowing the name gives children a cue to the sound.", {
  'Letter names are easier to say': 'Ease of saying names is not the reason.',
  'Names replace letter sounds': 'Names help children learn sounds; they do not replace them.',
  'Names show how to write letters': 'Letter names do not show how to write letters.',
 }),
 'Inflectional suffixes differ from derivational suffixes because inflectional suffixes': ('Inflectional suffixes (-s, -ed, -ing) mark tense or number and do not change the part of speech. Derivational suffixes (-ness, -ful) can change part of speech.', {
  "Change a word's part of speech": 'Changing part of speech is what derivational suffixes do.',
  "Change a word's meaning entirely": 'Inflectional suffixes add grammar information, not a whole new meaning.',
  "Appear only at a word's start": 'Parts added at the start of a word are prefixes.',
 }),
 'Synthetic phonics emphasizes': ('Synthetic phonics teaches the sound for each letter or letter pattern, then has students blend (synthesize) the sounds into words.', {
  'Learning words by their shape': 'Learning words by shape is not phonics.',
  'Guessing from pictures': 'Guessing from pictures is not phonics.',
  'Using analogies only': 'Using analogies to known words is analytic phonics.',
 }),
 'A fourth-grade class reads a poem aloud and taps out its beat. Which poetic element creates a regular pattern of stressed and unstressed syllables?': ('Meter is the regular pattern of stressed and unstressed syllables that gives a poem its rhythm.', {
  'Rhyme scheme': 'Rhyme scheme is the pattern of end sounds.',
  'Stanza': 'A stanza is a group of lines.',
  'Imagery': 'Imagery is sensory language.',
 }),
 'Which sequence reflects the typical progression of phonological awareness from easier to harder?': ('Children usually become aware of larger sound units first: words, then syllables, then onsets and rimes, and finally individual phonemes.', {
  'Phonemes, syllables, words, rhymes': 'This order is backward, starting with the hardest unit.',
  'Onset-rime, words, phonemes, syllables': 'This order puts onset-rime before words and syllables last.',
  'Syllables, phonemes, words, onsets': 'This order puts phonemes before words.',
 }),
 'A third-grade teacher teaches suffixes with words from a story about a brave knight. The suffix -less in fearless means': ('The suffix -less means "without," so "fearless" means without fear.', {
  'Full of': '"Full of" is the meaning of -ful.',
  'Again': '"Again" is the meaning of the prefix re-.',
  'Before': '"Before" is the meaning of the prefix pre-.',
 }),
 'A second-grade teacher is teaching three-letter spellings for one sound. Which word ends with a trigraph?': ('A trigraph is three letters representing one sound. "Catch" ends with tch, which spells /ch/.', {
  'Cat': '"Cat" ends with a single letter, t.',
  'Cast': '"St" in "cast" is a blend of two sounds.',
  'Cart': '"Rt" in "cart" is two sounds.',
 }),
 'A sixth grader still decodes slowly and spells "stamp" as "stap." His teacher believes phonemic awareness only matters in kindergarten. Which statement about older struggling readers is accurate?': ('Weak phonemic awareness can underlie the decoding and spelling problems of older struggling readers. Spelling "stamp" as "stap" misses a sound in a blend. Phonemic awareness work linked to phonics helps at any age.', {
  'Phonemic awareness can no longer be taught after third grade': 'Phonemic awareness can be taught to older students.',
  'Older students should skip straight to comprehension work': 'Skipping to comprehension ignores the cause of his slow decoding.',
  'Spelling errors at this age reflect carelessness only': 'Missing a sound in a blend points to a phonemic gap, not carelessness.',
 }),
 'Setting a purpose for reading helps comprehension because it': ('A purpose for reading tells students what to look for, which focuses attention on what matters and helps them monitor understanding.', {
  'It speeds up reading rate': 'Purpose is about focus, not speed.',
  'It replaces vocabulary work': 'Purpose setting does not replace vocabulary work.',
  'It makes the text shorter': 'Purpose setting does not change the text.',
 }),
 'A new teacher plans to have students take turns reading aloud cold to the whole class. A literacy coach advises against it. Why is round-robin reading discouraged?': ('Round-robin reading gives each student little practice, can embarrass weak readers and offers weak models. Partner, choral and echo reading are better.', {
  'It gives every student plenty of practice': 'Each student reads only a small part, so practice is limited.',
  'It is a research-based fluency method': 'Research does not support round-robin reading.',
  'It builds strong prosody for all': 'Cold reading by weak readers models poor prosody.',
 }),
 'A third-grade teacher has students break words into meaningful parts. How many morphemes are in unhelpful?': ('A morpheme is the smallest unit of meaning. "Unhelpful" has three: un + help + ful.', {
  'Two': 'Two misses one of the three parts: un-, help and -ful.',
  'One': '"Unhelpful" has more than one meaningful part.',
  'Four': 'There are only three meaningful parts.',
 }),
 'A teacher has students clap the syllables in vocabulary words from a library unit. How many syllables are in information?': ('Each syllable has one vowel sound. "Information" has four: in-for-ma-tion.', {
  'Three': 'Three misses a vowel sound.',
  'Two': 'Two is too few vowel sounds.',
  'Five': 'Five counts an extra syllable.',
 }),
 'Why do many programs teach high-utility letters such as s, a, t, p, i and n early?': ('Letters like s, a, t, p, i and n quickly form many CVC words (sat, pin, tap), so children can start blending real words early.', {
  'They are the first letters of the alphabet': 'These are not the first letters of the alphabet.',
  'They never appear in irregular words': 'These letters do appear in irregular words.',
  'They are the hardest letters to learn': 'They are taught early because they are useful, not hard.',
 }),
 'A kindergarten teacher starts blending lessons with words that begin with /m/, /s/ and /f/. Why are these continuous sounds used first?': ('Continuous sounds such as /m/, /s/ and /f/ can be stretched ("mmm") without adding an extra vowel sound, so children can hold each sound into the next and blend smoothly. Stop sounds such as /b/ often get an added "uh."', {
  'They are always vowels': '/m/, /s/ and /f/ are consonants, not vowels.',
  'They appear only at word endings': 'These sounds appear at the start, middle and end of words.',
  'They are the quietest sounds': 'They are chosen because they can be held, not because they are quiet.',
 }),
 'A student remembers the exact sentences of a story. He cannot explain why a character acted as she did. What kind of mental representation does this suggest?': ('Recalling exact sentences shows a textbase (memory of what the text says). Explaining why a character acted requires a situation model, built by connecting the text with background knowledge through inference.', {
  'A strong situation model': "A strong situation model would let him explain the character's motives.",
  'No representation at all': 'Exact recall shows he has some representation of the text.',
  'A phonological representation': 'A phonological representation is about speech sounds, not story meaning.',
 }),
 'A screener flags a second grader as at risk, and the teacher wants to know exactly which skills to teach. A diagnostic assessment is used to': ("A diagnostic assessment pinpoints a student's specific skill strengths and weaknesses, such as which phonics patterns are missing, so instruction starts in the right place.", {
  'Identify which students are at risk': 'Identifying which students are at risk is the job of screening.',
  'Compare schools': 'Comparing schools is not the purpose of a diagnostic.',
  'Measure end-of-year achievement': 'End-of-year achievement is measured by outcome assessments.',
 }),
 'A fourth-grade teacher gives students a short survey at the start of the year about what they like to read. An attitude or interest survey is useful for': ('Attitude and interest surveys show what motivates a student and what topics they enjoy, which helps the teacher choose engaging texts.', {
  'Diagnosing phonics': 'Phonics skills are measured with decoding tasks, not surveys.',
  'Screening dyslexia': 'Dyslexia screening uses skill measures, not interest surveys.',
  'Measuring fluency': 'Fluency is measured by timed oral reading, not surveys.',
 }),
 'Cognates are especially useful for English learners whose home language is': ('Many academic English words share Latin roots with Spanish, Portuguese, French and Italian, such as "information" and "información," so cognates are especially useful for speakers of Romance languages.', {
  'Chinese, a non-Romance language': 'Chinese shares few cognates with English.',
  'Arabic, a Semitic language': 'Arabic shares few cognates with English.',
  'Any language equally': 'Languages differ greatly in how many cognates they share with English.',
 }),
 'According to the Simple View of Reading, reading comprehension is the product of': ("Gough and Tunmer's Simple View says reading comprehension = decoding × language comprehension. If either is zero, comprehension fails.", {
  'Fluency and handwriting': 'Fluency and handwriting are not the two parts of the Simple View.',
  'Phonics and spelling': 'Phonics is part of decoding, but spelling is not the second factor.',
  'Motivation and reading speed': 'Motivation and speed are not the two parts of the Simple View.',
 }),
 'Which classroom routine gives the most varied encounters with new words?': ('Students learn words deeply when they meet them many times in different ways: using them in talk, writing and games.', {
  'A weekly vocabulary quiz on Friday': 'A weekly quiz gives only one encounter.',
  'A list of words handed out Monday': 'Handing out a list gives only one exposure.',
  'Copying the words into notebooks': 'Copying is a single, passive encounter.',
 }),
 'A teacher teaches the spelling pattern "oy at the end of a word, oi in the middle." She asks which word follows it. What is the answer?': ('The pattern is oy at the end of a word and oi in the middle. "Toy" ends with oy and "boil" has oi in the middle, so both follow it.', {
  'Neither toy nor boil': 'Both words follow the pattern.',
  'Only toy': '"Boil" follows it too, with oi in the middle.',
  'Only boil': '"Toy" follows it too, with oy at the end.',
 }),
 'A school uses a screener with many false positives. A reasonable safeguard is': ('A screener with many false positives flags students who are not truly at risk. Following up with a brief diagnostic before placing students in intervention reduces misidentification.', {
  'Ignore the screener': 'Ignoring the screener throws away useful data.',
  'Place every flagged student in special education': 'A screener flag alone is not grounds for special education.',
  'Screen less often': 'Screening less often would miss students who need help.',
 }),
 'A fourth-grade class reads a text about deforestation. The teacher wants to check whether students understand cause and effect. Which question best does that?': ('Asking what happens to animals and why targets the cause-and-effect relationship in the text.', {
  'What does "forest" mean here?': 'Asking what a word means checks vocabulary, not cause and effect.',
  'How many pages is the text?': 'Page count has nothing to do with comprehension.',
  'Who is the author of the text?': "The author's name is not a cause-and-effect question.",
 }),
 "A teacher suspects a first grader has memorized many words but can't sound out new ones. Which assessment best measures phonics without the influence of memorized words?": ('Nonsense words cannot be memorized, so reading them shows whether a student can truly decode with phonics.', {
  'Sight word list': 'Sight words can be memorized, so they do not isolate phonics.',
  'Vocabulary test': 'A vocabulary test measures word meaning, not decoding.',
  'Listening comprehension': 'Listening comprehension does not involve print.',
 }),
 'A fourth-grade teacher teaches words built with the suffix -ible during a science unit on light. Which word means able to be seen?': ('"Vis" means see and "-ible" means able to be, so "visible" means able to be seen.', {
  'Vision': '"Vision" is the noun for the sense of sight.',
  'Invisible': '"Invisible" means not able to be seen.',
  'Visit': '"Visit" means to go and see someone or something.',
 }),
 'Which is the most important reason phonological awareness matters for reading?': ('Decoding and spelling depend on linking phonemes to letters. Children must first be able to hear and work with the sounds in words before they can map letters to them.', {
  'It replaces the need for phonics': 'Phonological awareness supports phonics; it does not replace it.',
  'It builds handwriting skill': 'Phonological awareness is oral and does not build handwriting.',
  'It matters only for poetry': 'It matters for all reading, not only poetry.',
 }),
 'A third-grade teacher wants a writing prompt that sends students back into an article about beavers. She is choosing among four prompts. Which is the best text-based prompt?': ('A text-based prompt sends students back to the reading for evidence. "Using the article, explain how beavers change land" requires them to use the text.', {
  'Write about what you did last summer break': 'Summer break is a personal topic unrelated to the article.',
  'Write a story about a dragon and a knight': 'A dragon story is creative writing unrelated to the article.',
  'List your five favorite foods and drinks': 'Favorite foods are unrelated to the article.',
 }),
 'A kindergarten teacher notices that several children mix up two letters when reading and writing. Which pair of letters is most likely to be confused by beginning readers because of visual similarity?': ('Letters that are mirror images, such as b and d, are often confused by beginning readers. Explicit instruction and memory aids help.', {
  'm and t': 'm and t look very different.',
  'a and s': 'a and s look very different.',
  'k and o': 'k and o look very different.',
 }),
 "A second-grade teacher explains that some word parts can't stand alone as words. Which is a bound morpheme?": ('A bound morpheme, such as -ing, cannot stand alone as a word. Free morphemes, such as "play," can.', {
  'Play': '"Play" stands alone, so it is a free morpheme.',
  'Cat': '"Cat" stands alone, so it is a free morpheme.',
  'Run': '"Run" stands alone, so it is a free morpheme.',
 }),
 'A second-grade teacher shows "miss," "bell" and "stuff" and asks students to find the pattern. What does the floss rule explain?': ('The floss rule: after a short vowel at the end of a one-syllable word, f, l, s and z are usually doubled, as in miss, bell and stuff.', {
  'A silent e at the end of the word': 'A silent e at the end is the VCe pattern, not floss.',
  'A long vowel spelled with two letters': 'Long vowels spelled with two letters are vowel teams, not floss.',
  'A consonant blend at the beginning': 'Beginning blends are not what the floss rule explains.',
 }),
 'A district is choosing a new reading test and asks whether it truly measures comprehension. Validity refers to': ('Validity is whether a test measures what it claims to measure and supports the decisions made from it.', {
  'Consistency': 'Consistency of scores is reliability.',
  'Test length': 'Test length is not validity.',
  'Scoring speed': 'Scoring speed is not validity.',
 }),
 "Sentence anatomy or 'sentence unpacking' activities help students": ('Sentence unpacking breaks long academic sentences into their parts, showing who did what and how ideas connect, so students can understand dense text.', {
  'Spell long words': 'The activity works with sentence structure, not spelling.',
  'Learn phonics rules': 'It works with syntax, not phonics rules.',
  'Read silently faster': 'It aims at understanding, not reading speed.',
 }),
 'A decodable text is one in which': ('In a decodable text, most words use sound-spelling patterns students have already been taught, so they can practice those patterns in connected reading.', {
  'Words repeat in a fixed pattern': 'Repeating patterns describe predictable text.',
  "Pictures show every word's meaning": 'Pictures that show meaning do not make a text decodable.',
  'All words are long and complex': 'Decodable texts use simple, taught patterns, not long complex words.',
 }),
 'Academic language includes': ('Academic language includes school vocabulary, complex sentence structures (syntax) and the ways ideas are organized in discussion and writing (discourse).', {
  'Slang and informal talk': 'Slang and informal talk are the opposite of academic language.',
  'Spoken language only': 'Academic language appears in writing as well as speech.',
  'Tier 3 science words only': 'It includes general academic words and structures, not only science terms.',
 }),
 'When reading, students should generally know about what percentage of words for adequate comprehension?': ('Research suggests readers need to know about 95% to 98% of the running words in a text for good comprehension.', {
  'About 50%': 'Knowing only half the words makes the text far too hard.',
  'About 70%': 'Knowing 70% of the words still leaves too many unknown.',
  'Exactly 100%': 'Knowing every single word is not required.',
 }),
 'Which activity best supports synthesis across texts?': ('Synthesis means combining ideas from several sources. A chart comparing two texts, followed by writing that pulls them together, supports synthesis.', {
  'Answering literal questions on each': 'Literal questions on each text keep them separate.',
  'A spelling test on both texts': 'A spelling test does not combine ideas from texts.',
  'Reading each text aloud, no talk': 'Reading aloud without talk does not connect the texts.',
 }),
 'A school team is planning services for students identified with dyslexia. Which approach serves them best?': ('Students with dyslexia need intensive, explicit, systematic structured literacy instruction, plus accommodations. Colored overlays and vision training lack research support.', {
  'Waiting until third grade to help': 'Waiting delays help while gaps grow.',
  'Colored overlays and vision training': 'Colored overlays and vision training are not supported by evidence.',
  'Memorizing words by their shape': 'Memorizing word shapes does not teach decoding.',
 }),
 'A second grader with weak fluency reads the same passage three times with feedback. Her WCPM rises from 52 to 74 on that passage. What is the best interpretation?': ('Gains on a practiced passage show repeated reading is working. The real test is whether her fluency improves on new, unpracticed text, so the teacher should check transfer.', {
  'She has reached grade-level fluency': 'Gains on one practiced passage do not show grade-level fluency.',
  'Repeated reading is not working': 'A rise from 52 to 74 shows the practice is working.',
  'She should stop all fluency work': 'She still needs fluency work until gains transfer to new text.',
 }),
 "'Say 'mat.' Now change /m/ to /s/.' This task asks students to": ('Replacing one phoneme with another, such as /m/ with /s/ to change "mat" to "sat," is phoneme substitution.', {
  'Delete a phoneme': 'Deletion removes a sound without replacing it.',
  'Isolate a phoneme': 'Isolation names one sound in a word.',
  'Blend onset and rime': 'Blending joins sounds into a word.',
 }),
 'A second grader spells train as trane and float as flote in her journal. Which developmental spelling stage fits?': ('Using long-vowel patterns but confusing them, such as "trane" for "train," is the hallmark of the within word pattern stage.', {
  'Emergent': 'Emergent spellers do not yet represent sounds this completely.',
  'Letter name-alphabetic': 'Letter name-alphabetic spellers are still mastering short vowels.',
  'Derivational relations': 'Derivational relations spellers work with meaning-related roots, a much later stage.',
 }),
 "A teacher's phonics group has practiced the vowel team ai for a week. Which data source best tells a teacher whether a phonics group is ready to move to the next pattern?": ('Mastery checks of reading and spelling words with the current pattern show whether the group has learned it well enough to move on.', {
  "Students' opinions": "Students' opinions do not measure mastery.",
  'Grade-level state test': 'A state test is given once a year and is too broad.',
  'Attendance': 'Attendance does not measure mastery.',
 }),
 'A second-grade teacher has partners turn and talk about their ideas before they write a response. Why does this help students?': ('Talking with a partner lets students rehearse and organize their ideas aloud before writing, which makes writing easier and stronger.', {
  'Saving class time': 'The goal is better writing, not saving time.',
  'Avoiding the writing': 'Talk comes before writing; it does not replace it.',
  'Checking their spelling': 'Turn and talk is about ideas, not spelling.',
 }),
 'Phonological awareness is best defined as': ('Phonological awareness is awareness of the sound structure of spoken language: words, syllables, onsets and rimes, and phonemes. It is oral, not about print.', {
  'Knowledge of letter names': 'Letter names are print knowledge.',
  'Skill in handwriting letters': 'Handwriting is a motor skill.',
  'Recognizing printed words': 'Recognizing printed words is word reading.',
 }),
 "The word 'shoe' has how many letters and how many phonemes?": ('"Shoe" has four letters (s-h-o-e) but only two phonemes: /sh/ and /oo/.', {
  '4 letters, 4 phonemes': '"Sh" is one sound and "oe" is one sound, so there are two phonemes.',
  '3 letters, 2 phonemes': '"Shoe" has four letters.',
  '4 letters, 3 phonemes': '"Shoe" has two phonemes, not three.',
 }),
 'A teacher gives a timed fluency probe but lets the student take extra time. This mainly affects': ('Norms come from students tested under standard conditions. Allowing extra time on a timed probe means the score can no longer be validly compared with the norms.', {
  'Nothing': 'Changing the timing changes what the score means.',
  "The student's vocabulary": 'Extra time does not affect vocabulary.',
  'The text difficulty': 'The text stays the same; the scoring conditions changed.',
 }),
 'A reading coach is setting up Tier 2 groups for struggling first graders. The What Works Clearinghouse recommends Tier 2 groups of about': ('The What Works Clearinghouse recommends Tier 2 groups of about three to four students, which allows focused practice and frequent feedback.', {
  'Ten to fifteen students': 'Ten to fifteen students is too large for targeted support.',
  'One student only': 'One-to-one support is more typical of Tier 3.',
  'The whole class': 'The whole class is Tier 1 core instruction.',
 }),
 'A fifth grader has five minutes to decide whether an article is useful for a report. Which describes skimming?': ('Skimming is reading quickly to get the general idea. Scanning is searching for one specific fact.', {
  'Reading every word carefully': 'Reading every word carefully is close reading.',
  'Searching for one specific fact': 'Searching for one fact is scanning.',
  'Reading aloud': 'Reading aloud is not skimming.',
 }),
 "'Use but confuse' in spelling inventories refers to": ('"Use but confuse" features are spelling patterns a student tries but uses inconsistently. Instruction is most productive at this point.', {
  'Features already fully mastered': 'Fully mastered features are used correctly every time.',
  'Features never attempted at all': 'Features never attempted are absent, not "use but confuse."',
  "Features the teacher hasn't taught": "The term is about the student's spelling, not what the teacher has taught.",
 }),
 'A school is choosing a reading intervention for students below benchmark. Which is an effective feature of explicit reading intervention?': ('Explicit intervention includes clear modeling, guided practice with immediate corrective feedback and many chances for students to respond.', {
  'Long periods of independent work with no feedback': 'Long independent work without feedback is not explicit instruction.',
  'Students choosing skills to learn': 'Teachers choose skills from assessment data.',
  'Only computer games': 'Computer games alone do not provide explicit teaching.',
 }),
 'After a fifth-grade class reads a science article about the water cycle, the teacher plans a writing task. Which writing activity most deepens comprehension of the article?': ('Explaining the water cycle in their own words requires students to understand and reorganize the ideas, which deepens comprehension.', {
  'Copying the first paragraph': 'Copying a paragraph takes little thinking.',
  'Writing spelling words': 'Spelling words do not deepen understanding of the article.',
  'Drawing with no words': 'Drawing without words gives less depth than explaining.',
 }),
 'A first-grade teacher is planning a lesson on vowel sounds that glide. Which word contains a diphthong?': ('A diphthong is a vowel sound that glides from one position to another in the same syllable. The oi in "coin" is a diphthong.', {
  'Cot': '"Cot" has a short o, a single steady sound.',
  'Coat': '"Oa" in "coat" is a vowel team with one steady sound.',
  'Cone': '"Cone" has a VCe long o, a steady sound.',
 }),
 'A first grader knows all her letter sounds. Given "sat," she says /s/ /a/ /t/ clearly but then says "sun." What should the teacher do next?': ('She knows the sounds but cannot blend them into a word. The teacher should teach continuous blending, starting with words that begin with continuous sounds like /s/ or /m/.', {
  'Teach more letter sounds before any blending': 'She already knows all her letter sounds.',
  'Move her to reading chapter books': 'Chapter books are too hard before she can blend.',
  'Give her a list of sight words to memorize': 'Memorizing sight words does not teach blending.',
 }),
 "Continuous blending, in which the student holds each sound into the next ('mmmaaat'), helps students who": ('In continuous blending, students hold each sound into the next ("mmmaaat"), so there are no gaps between sounds. This helps students who cannot blend.', {
  "Can't name the letters": 'Letter naming is a different skill.',
  "Can't write their name": "Writing one's name is a different skill.",
  "Can't rhyme words": 'Rhyming is a different phonological skill.',
 }),
 "A child reads 'jump' as 'jam', using the first letter and guessing the rest. Ehri would place this child in the": ('Ehri\'s partial alphabetic readers use some letters, often the first and last, to guess words. Reading "jump" as "jam" from the first letter fits this phase.', {
  'Pre-alphabetic phase': 'Pre-alphabetic readers use no letter-sound cues; this child uses the first letter.',
  'Full alphabetic phase': 'A full alphabetic reader would decode every letter.',
  'Consolidated alphabetic phase': 'Consolidated readers use larger chunks such as -amp.',
 }),
 'A psychologist reports that a third grader earned a standard score of 85 on a reading test. A standard score of 85 on a test with a mean of 100 and standard deviation of 15 is': ('With a mean of 100 and standard deviation of 15, a score of 85 is exactly one standard deviation below the mean (100 − 15 = 85).', {
  'Above average': '85 is below the mean of 100.',
  'Exactly average': 'The mean is 100, not 85.',
  'Two standard deviations above the mean': '85 is below the mean, not above it.',
 }),
 'During a fluency check, a second grader reads 92 words in one minute with 5 errors. The WCPM is': ('Words correct per minute = words read − errors. 92 − 5 = 87.', {
  '97': '97 adds the errors instead of subtracting them.',
  '92': '92 ignores the errors.',
  '82': '82 subtracts the errors twice.',
 }),
 "A teacher uses a checklist to observe students' concepts of print during shared reading. This is": ('A checklist used while watching students during shared reading is an informal observational assessment.', {
  'A standardized norm-referenced test': 'A checklist is not a standardized, norm-referenced test.',
  'A summative state test': 'It is not a summative state test.',
  'A diagnostic for dyslexia': 'It observes print concepts; it does not diagnose dyslexia.',
 }),
 'A kindergarten teacher uses sound boxes with words from a farm story. How many phonemes are in the word sheep?': ('"Sheep" has five letters but three phonemes: /sh/ /ee/ /p/.', {
  'Five': 'Five counts letters, not sounds.',
  'Four': '"Sh" and "ee" are each one sound, so there are three phonemes.',
  'Two': 'Two misses one of the three sounds.',
 }),
 'A Frayer model asks students to record': ('A Frayer model has four boxes: definition, characteristics (traits), examples and non-examples. Thinking about what a word is and is not deepens understanding of the concept.', {
  'Syllables and phonemes in the word': 'Syllables and phonemes are sound analysis, not the Frayer model.',
  'A rhyme scheme and meter': 'Rhyme scheme and meter are poetry elements, not the Frayer model.',
  'Story characters and setting': 'Characters and setting are story elements, not the Frayer model.',
 }),
 'A second-grade teacher is teaching students to tell facts from opinions in a whale article. Which statement is an opinion?': ('"Most fascinating" is a personal judgment that cannot be proven, so it is an opinion. Facts can be checked.', {
  'The Pacific is the largest ocean': 'The Pacific being the largest ocean can be checked, so it is a fact.',
  'Water freezes at 32 degrees Fahrenheit': 'Water freezing at 32°F can be checked, so it is a fact.',
  'The Moon orbits Earth': 'The Moon orbiting Earth can be checked, so it is a fact.',
 }),
 'A fourth-grade class must read a grade-level history text that many students cannot yet read on their own. The teacher wants all students to reach its content. Which approach fits best?': ('Scaffolds such as reading aloud, chunking the text and pre-teaching key words give all students access to complex grade-level text and its content.', {
  'Replace it with an easier text': 'Replacing the text takes away access to grade-level content and vocabulary.',
  'Assign it as homework alone': 'Homework alone gives no support to students who cannot read it yet.',
  'Skip the text entirely': 'Skipping the text takes away the content altogether.',
 }),
 'A third grader decodes a social studies passage accurately. He doesn\'t understand "colony" or "settler," which the passage depends on. What does he need?': ('He decodes well, but "colony" and "settler" are concept words the passage depends on. Explicit teaching of these words unlocks the content.', {
  'More phonics and decoding practice': 'His decoding is already accurate.',
  'Skipping over the hard words': 'Skipping the key words leaves the passage unclear.',
  'Reading the passage faster': 'Reading faster does not teach word meanings.',
 }),
 'Asking students to notice how their mouth moves for /p/ and /b/ helps them': ('/p/ and /b/ are both made with the lips. /b/ is voiced (the throat vibrates) and /p/ is not. Noticing mouth movements helps students tell similar sounds apart.', {
  'Spell both sounds the same way': 'The two sounds are spelled with different letters, p and b.',
  'Learn their letter names': 'The activity is about sounds, not letter names.',
  'Read faster aloud': 'It builds sound discrimination, not reading speed.',
 }),
 "How many phonemes are in 'thought'?": ('"Thought" has three phonemes: /th/ /aw/ /t/. The letters "ough" spell one sound here.', {
  'Seven': 'Seven counts letters, not sounds.',
  'Five': 'Five counts too many sounds.',
  'Four': '"Ough" is one sound here, so there are three phonemes, not four.',
 }),
 "A teacher is checking a kindergartner's receptive vocabulary. She says a word and looks for a response. What should the task ask the child to do?": ('Receptive vocabulary is words a child understands. Pointing to the matching picture shows understanding without requiring speech. Expressive vocabulary is words the child uses.', {
  'Say the word out loud': 'Saying the word tests expressive vocabulary.',
  'Write the word on paper': 'Writing the word tests expressive and spelling skills.',
  'Read the word aloud': 'Reading the word tests decoding.',
 }),
 'A second-grade teacher is teaching the two sounds of c with a word sort. The letter c usually represents /s/ when followed by': ('The letter c usually says /s/ (soft c) before e, i or y, as in cent, city and cycle. Otherwise it usually says /k/ (hard c).', {
  'a, o or u': 'Before a, o or u, c is usually hard /k/, as in cat.',
  'Any consonant': 'Before most consonants, c is hard, as in clap.',
  'A silent e only': 'A silent e alone does not decide the sound of c.',
 }),
 'A third grader decodes accurately but slowly. A phonics survey shows no gaps. What is the most appropriate intervention?': ('He decodes accurately with no phonics gaps, so the need is speed. Guided repeated reading with feedback builds automaticity.', {
  'More phonics lessons on known patterns': 'More lessons on known patterns do not address speed.',
  'Easier texts with no practice': 'Easier texts without practice will not build automaticity.',
  'Silent reading with no feedback': 'Silent reading gives no feedback or modeling.',
 }),
 'A first grader reads CVC words accurately but sounds out every letter aloud each time, even for words she has read many times. What does she need?': ('She reads accurately, so the next step is practice for automaticity: reading the same words many times so they become instant and free attention for meaning.', {
  'Teach new vowel patterns now': 'New patterns can wait until current words are automatic.',
  'Stop CVC practice entirely': 'She still needs CVC practice to build speed.',
  'Have them guess from context': 'Guessing from context does not build automatic word reading.',
 }),
 'Which is a common characteristic of spelling in students with dyslexia?': ('Spelling problems in dyslexia are persistent and often remain even after reading improves.', {
  'Spelling that is always perfect': 'Spelling is usually a weakness, not perfect.',
  'Only reversals of b and d': 'Dyslexic spelling errors are broader than b and d reversals.',
  'Spelling that improves on its own': 'Spelling difficulty usually does not improve without instruction.',
 }),
 'Graphic organizers are most effective when': ("Graphic organizers help when they match the text's structure, such as a cause-effect chart, and lead to discussion and writing.", {
  'They are filled in by copying': 'Copying answers takes little thinking.',
  'They are used without instruction': 'Organizers need to be taught and modeled.',
  'They are used only for stories': 'Organizers work for informational text as well as stories.',
 }),
 'Which is a qualitative dimension of text complexity?': ('Qualitative dimensions of text complexity, such as meaning, structure and language, need human judgment. Quantitative measures can be counted.', {
  'Average sentence length': 'Average sentence length is a quantitative measure.',
  "The text's Lexile measure": 'A Lexile measure is a quantitative measure.',
  'Word frequency counts': 'Word frequency counts are quantitative.',
 }),
 'A second-grade teacher wants to measure automatic word recognition for her whole class. Which assessment fits best?': ('Automatic word recognition is measured by speed and accuracy together, so a timed reading of words fits best.', {
  'An untimed spelling test': 'An untimed spelling test does not measure speed of word recognition.',
  'A vocabulary quiz': 'A vocabulary quiz measures meaning, not automatic recognition.',
  'A retell of a story': 'A story retell measures comprehension.',
 }),
 'Fifth graders compare two eyewitness accounts of the same storm and note where they differ. Comparing accounts this way is called': ('Corroboration means comparing sources, such as two eyewitness accounts, to see where they agree and differ. It is a key practice in reading history.', {
  'Phonemic awareness': 'Phonemic awareness is about speech sounds, not comparing sources.',
  'Paraphrasing': "Paraphrasing restates one text in one's own words.",
  'Skimming': 'Skimming is reading quickly for the general idea.',
 }),
 'A first grader has trouble saying several sounds and hearing differences between similar words. Collaboration with a speech-language pathologist is most appropriate when a student shows': ('A speech-language pathologist is a key partner when a student has oral language, articulation or phonological processing difficulties that affect reading.', {
  'Strong vocabulary': 'Strong vocabulary is a strength, not a concern.',
  'Fast reading': 'Fast reading is not a reason to consult an SLP.',
  'Strong spelling': 'Strong spelling is a strength, not a concern.',
 }),
 "A progress-monitoring graph shows a student's scores rising steadily above the aimline for six weeks. The team should consider": ('Steady progress above the aimline means the student is doing better than expected. The team can raise the goal or reduce support while monitoring.', {
  'Ending all support immediately': 'Ending support suddenly risks losing gains.',
  'Lowering expectations': 'Strong progress is a reason to raise expectations.',
  'Changing to a different program': 'The program is working, so switching is not needed.',
 }),
 'Which instructional decision is best supported by the following data: a first grader knows all letter sounds, blends CVC words accurately but slowly, and reads 18 WCPM in midyear (benchmark about 30)?': ('She knows sounds and blends accurately but slowly, so the gap is automaticity. Practice with CVC words and decodable text builds speed, while the phonics sequence continues.', {
  'Teach letter sounds again': 'She already knows all letter sounds.',
  'Teach comprehension strategies only': 'Her issue is word reading speed, not comprehension.',
  'Refer for vision testing': 'Nothing suggests a vision problem.',
 }),
 'A teacher groups students who all need instruction in vowel teams, regardless of their overall reading level. This is': ('Skills-based grouping puts students together by a specific need, such as vowel teams, whatever their overall level. Groups change as needs change.', {
  'Tracking': 'Tracking is fixed grouping by overall level.',
  'Random grouping': 'The groups are formed by need, not chance.',
  'Heterogeneous grouping by interest': 'The grouping is by skill, not interest.',
 }),
 'A teacher builds a text set for a unit on habitats: a read-aloud, a short article, a video and maps. What is the main benefit of this design?': ('A text set on one topic builds knowledge across texts. Each text adds to what students know, which helps them understand the next one.', {
  'Less reading overall': 'The aim is deeper knowledge, not less reading.',
  'Easier grading for teachers': 'The aim is knowledge, not easier grading.',
  'Shorter, quicker units': 'The aim is depth, not shorter units.',
 }),
 'A first grader hears "ship" and says it has two sounds, /sh/ and /ip/. What is the student most likely doing?': ('Splitting "ship" into /sh/ and /ip/ is onset-rime. Full phoneme segmentation would give three sounds: /sh/ /i/ /p/.', {
  'Segmenting all phonemes': 'Full segmentation gives three sounds, not two.',
  'Splitting into syllables': '"Ship" has only one syllable.',
  'Blending phonemes': 'The student is breaking the word apart, not blending.',
 }),
 'A second-grade teacher explains that unstressed vowels often sound like uh. Which word contains a schwa sound?': ('The schwa is the unstressed /uh/ sound. The first syllable of "about" is unstressed and pronounced /uh/.', {
  'Cat': '"Cat" has a short a, not a schwa.',
  'Seed': '"Seed" has a long e.',
  'Ship': '"Ship" has a short i.',
 }),
 'A teacher reviews progress data and sees a whole group stalling on the same skill. The best response is': ('When a whole group stalls, the instruction likely needs changing. Reteach with more modeling and practice, and check that the program is taught as designed (fidelity).', {
  'Blame the students': 'Blaming students does not fix the instruction.',
  'End the group': 'The group still needs the skill.',
  'Skip the skill': 'Skipping the skill leaves a gap for later learning.',
 }),
 'A reading interventionist is writing a goal for a second grader named Jaden. Which is the best example of a SMART goal for a reading intervention?': ('A SMART goal is specific, measurable, achievable, relevant and time-bound, such as "By the end of 10 weeks, Jaden will read 60 WCPM with 95% accuracy on grade 2 passages."', {
  'Read better': '"Read better" cannot be measured.',
  'Improve phonics': '"Improve phonics" names no measure or deadline.',
  'Enjoy reading': '"Enjoy reading" cannot be measured.',
 }),
 "A passage begins, 'Frogs and toads are both amphibians, but they differ in several ways.' Its structure is most likely": ('The words "both" and "differ" signal a compare-and-contrast structure.', {
  'Sequence': 'The sentence sets up a comparison, not steps in order.',
  'Problem and solution': 'No problem is named.',
  'Description': 'The sentence sets up a comparison, not just a description.',
 }),
 'A third grader cannot decode multisyllable words but reads one-syllable words well. The best intervention is': ('He reads one-syllable words well, so he needs explicit teaching of syllable types, syllable division and common affixes to read longer words.', {
  'Phonemic awareness of rhyme': 'Rhyme awareness is too basic for this gap.',
  'Sight word memorization': 'Memorizing sight words does not teach how to divide new words.',
  'Comprehension strategies only': 'The gap is decoding, not comprehension.',
 }),
 'A word sort is most useful for helping students': ('Word sorts have students compare and group words by pattern, such as short a versus long a with silent e, which builds understanding of how spelling works.', {
  'Copy words neatly': 'Sorting is about patterns, not neat copying.',
  'Learn word meanings': 'Pattern sorts focus on spelling, not word meanings.',
  'Read faster aloud': 'Sorting does not aim at reading speed.',
 }),
 'A first-grade teacher is teaching the three sounds of the -ed ending. The -ed ending in played is pronounced': ('After a voiced sound, the -ed ending says /d/, as in "played."', {
  '/t/': '/t/ follows voiceless sounds, as in "jumped."',
  '/id/ with an extra syllable': 'An extra syllable is added only after /t/ or /d/.',
  '/ed/': 'The /ed/ sound follows t or d, as in "wanted."',
 }),
 'Why include diverse literature that reflects many cultures and experiences?': ("Diverse literature lets students see themselves (mirrors) and others (windows), in Rudine Sims Bishop's image of mirrors, windows and sliding glass doors.", {
  "It isn't really needed": 'Diverse literature is important for all students.',
  'It is easier to read': 'Diverse books are not chosen because they are easier.',
  'It shortens lesson time': 'Diverse books are chosen for representation, not to save time.',
 }),
 'A teacher uses a decodable text with a first-grade group, then reads aloud a rich, complex picture book to the whole class. This combination': ("Decodable text builds word recognition, and complex read-alouds build language comprehension. Both strands of Scarborough's reading rope need attention.", {
  'Is contradictory': 'The two activities work together.',
  'Should be avoided': 'Both are needed for skilled reading.',
  'Only develops fluency': 'Together they build more than fluency.',
 }),
 'Why are decodable texts recommended for beginning readers?': ('Decodable texts let beginning readers practice newly taught patterns by decoding in connected text, which helps phonics transfer to real reading.', {
  'They have more pictures': 'Pictures are not the reason they are recommended.',
  'They are always very short': 'Length is not the reason they are recommended.',
  'They avoid all phonics': 'Decodable texts are built around phonics patterns.',
 }),
 'Concepts of print include knowing that': ('Concepts of print include knowing that print carries meaning and is read left to right and top to bottom, and where words begin and end.', {
  'Letters each have one sound': 'Letter-sound knowledge is phonics, not print concepts.',
  'Words rhyme in patterns': 'Rhyming is phonological awareness.',
  'Books are read back to front': 'English books are read front to back.',
 }),
 'Which sentence frame supports academic discussion?': ('"I agree with ___ because ___" models academic language and pushes students to give reasons and evidence.', {
  '"I like this book a lot."': '"I like this book" gives no reason or evidence.',
  '"Yes, I think so, or no."': 'A yes or no answer gives no reasoning.',
  '"It\'s good. I liked it."': '"It\'s good" gives no evidence.',
 }),
 'Why is copying dictionary definitions a weak vocabulary activity?': ('Dictionary definitions are often abstract, and copying them is passive. Students learn words better with student-friendly explanations and active use.', {
  'Dictionaries are often wrong': 'Accuracy of dictionaries is not the problem.',
  'It takes too little time in class': 'The problem is shallow learning, not time.',
  'It teaches spelling instead': 'The issue is weak word learning, not that it teaches spelling.',
 }),
 'A fifth grader rushes into a math word problem and picks an operation from one key word. The teacher wants to teach a better first step. What should the student do first?': ('Key words can mislead. Students should first read the whole problem and restate the question to understand the situation before choosing an operation.', {
  'Look for key words only': 'Key words alone are unreliable.',
  'Guess which operation fits': 'Guessing the operation skips understanding.',
  'Skip straight to the numbers': 'Jumping to the numbers skips understanding.',
 }),
 'A teacher reads, "Maria grabbed her umbrella and boots before leaving." She asks students what they can infer. What does the reader infer?': ('An umbrella and boots are used in rain, so readers infer it is raining or may rain. Inference combines text clues with background knowledge.', {
  'Maria is going swimming': 'Nothing in the text points to swimming.',
  'Maria feels hot': 'Nothing in the text points to feeling hot.',
  'Maria is late': 'Nothing in the text says she is late.',
 }),
 "A teacher reviews a first grader's running record to plan the next phonics lesson. When analyzing oral reading errors, the most useful question for planning phonics instruction is": ('For planning phonics instruction, the key question is which letters or patterns the student misread or skipped. Patterns in these errors show what to teach.', {
  'Did the error make sense?': 'Whether the error made sense does not show the phonics gap.',
  'Did the student look at the picture?': 'Picture use does not show which pattern is missing.',
  'Was the student nervous?': 'Nervousness does not guide phonics instruction.',
 }),
 'A third-grade class reads tongue twisters during a poetry unit. Peter Piper picked a peck of pickled peppers illustrates': ('Alliteration is the repetition of the same beginning consonant sound, as in "Peter Piper picked a peck."', {
  'Personification': 'Personification gives human traits to nonhuman things.',
  'Hyperbole': 'Hyperbole is exaggeration.',
  'Simile': 'A simile compares using "like" or "as."',
 }),
 'A third-grade teacher gives daily time for independent reading at the right level. Why is wide reading valuable for fluency?': ('Wide reading of accurate text increases exposure to words, which builds automatic word recognition. Struggling readers also need structured practice.', {
  'It replaces phonics lessons': 'Independent reading supports phonics; it does not replace it.',
  'It shortens reading time': 'Wide reading adds reading time.',
  'It avoids hard words': 'The benefit is practice, not avoiding hard words.',
 }),
 'Which explains why fluency instruction in grades 2 and 3 often focuses on multisyllable words?': ('As texts in grades 2 and 3 get harder, they contain more multisyllable words, which slow readers who cannot decode them well.', {
  'Long words are easier to read quickly': 'Long words are harder, not easier, to read quickly.',
  'Short words disappear from texts in grade 2': 'Short words still appear in grade 2 texts.',
  'Students stop learning phonics by grade 2': 'Phonics instruction continues past grade 2.',
 }),
 'A third grader decodes poorly, and the teacher wonders whether she also has trouble understanding language. Listening comprehension assessment is useful because it': ('Listening comprehension shows how well a student understands language without decoding. If listening is strong and reading is weak, decoding is likely the problem.', {
  'Measures decoding': 'Listening tasks do not involve decoding.',
  'Measures spelling': 'Listening tasks do not involve spelling.',
  'Is the same as fluency': 'Listening comprehension is not fluency.',
 }),
 'A first-grade teacher is about to read a book about bees. She wants students to call up what they already know. Which activity does that?': ('A KWL chart (Know, Want to know, Learned) or a quick talk activates what students already know before reading.', {
  'A spelling test': 'A spelling test does not activate background knowledge.',
  'Reading the last page': 'Reading the last page spoils the book and does not activate knowledge.',
  'Copying the title': 'Copying the title does not call up prior knowledge.',
 }),
 'Which statement expresses a theme rather than a topic?': ('A theme is a complete statement about life, such as "True friends stand by you." A topic is a word or phrase.', {
  'Friendship and loyalty': '"Friendship and loyalty" is a topic.',
  'A boy and his dog': '"A boy and his dog" is a topic or summary.',
  'A day at the beach': '"A day at the beach" is a topic or setting.',
 }),
 "Beck, McKeown and Kucan's Tier 2 words are": ('Tier 2 words, such as "analyze," appear often in mature language across subjects, so they are worth teaching explicitly.', {
  'Basic everyday words like "dog"': 'Basic everyday words like "dog" are Tier 1.',
  'Rare, subject-specific words': 'Rare, subject-specific words are Tier 3.',
  'Words with silent letters in them': 'Silent letters have nothing to do with the tiers.',
 }),
 'Which is a fix-up strategy when comprehension breaks down?': ('Fix-up strategies repair comprehension: rereading, reading on to see if it becomes clear, or asking for help.', {
  'Keep reading without stopping': 'Reading on without noticing the problem is not a fix-up.',
  'Close the book': 'Closing the book abandons the text.',
  'Skip to the end': 'Skipping to the end does not repair understanding.',
 }),
 'A kindergarten screener asks children to name rows of colors and objects as fast as they can. Rapid automatized naming (RAN) tasks are included in some early screeners because': ('Rapid automatized naming asks children to name familiar items, such as letters or colors, as fast as they can. Slow naming is linked to later fluency problems and dyslexia risk, so RAN helps screeners flag risk early.', {
  'They measure vocabulary': 'RAN measures naming speed, not vocabulary knowledge.',
  'They test handwriting': 'RAN is spoken, so it does not involve handwriting.',
  'They measure comprehension': 'RAN does not measure comprehension.',
 }),
 'A student decodes well but has weak listening and reading comprehension. The likely profile is': ('Good decoding with weak listening and reading comprehension points to a specific comprehension or language difficulty. Instruction should target vocabulary, syntax and background knowledge.', {
  'Dyslexia': 'Dyslexia involves weak decoding, but this student decodes well.',
  'Phonics gap': 'Decoding is fine, so there is no phonics gap.',
  'Fluency problem only': 'The weakness is comprehension, which shows even in listening.',
 }),
 'Scanning is used to': ('Scanning means searching a text quickly for a specific fact, such as a date or name.', {
  'Grasp the main idea': 'Getting the main idea is skimming.',
  'Enjoy a story': 'Reading for enjoyment is not scanning.',
  'Study for a test': 'Studying calls for careful reading, not scanning.',
 }),
 "A teacher rates a third grader's oral reading for prosody on a rubric. What does prosody refer to?": ('Prosody is reading with natural phrasing, expression and intonation. It shows the reader is grouping words into meaningful phrases.', {
  'Reading speed alone': 'Speed alone is reading rate.',
  'Word accuracy alone': 'Word accuracy alone is accuracy.',
  'Spelling correctness': 'Spelling is not part of oral reading fluency.',
 }),
 'A text-dependent question is one that': ('A text-dependent question can only be answered with evidence from the text, so it sends students back into the reading.', {
  'Needs no text at all': 'A question that needs no text is not text-dependent.',
  'Asks only about personal life': 'Questions about personal life can be answered without the text.',
  'Has no right answer': 'Text-dependent questions have answers supported by the text.',
 }),
 'A fourth-grade teacher has students arrange the words warm, hot and scorching on a line. Which word relationship activity asks students to place words on a continuum?': ('A semantic gradient arranges related words along a continuum, such as warm, hot, scorching, to show shades of meaning.', {
  'Phoneme deletion': 'Phoneme deletion is a phonemic awareness task.',
  'Elkonin boxes': 'Elkonin boxes are used to segment sounds.',
  'Word chain': 'Word chains change one letter at a time for phonics practice.',
 }),
 'Which statement about invented or developmental spelling is best supported?': ('Encouraging young children to spell by sounds, with feedback, supports phonemic awareness and the alphabetic principle. Explicit spelling instruction is still needed.', {
  'Early attempts harm later spelling': 'Research does not show that early attempts harm later spelling.',
  'Spelling should not be taught until grade 3': 'Spelling instruction begins in the early grades.',
  'Invented spelling needs no feedback': 'Feedback is what moves children toward correct spelling.',
 }),
 'A first-grade teacher shows that "ai" and "ay" both spell long a, and that "ay" usually comes at the end of a word. What kind of rule is she teaching?': ('Many English spellings depend on position. "Ay" spells long a at the end of a word, and "ai" inside a word, as in "play" and "rain."', {
  'A rule about silent letters': 'Silent letters are not the focus of this rule.',
  'A rule about doubling': 'Doubling rules involve consonants, not ai and ay.',
  'A rule about plurals': 'Plural rules involve -s and -es endings.',
 }),
 'A second grader reads two short texts about frogs and toads. She then writes a paragraph on how they are alike and different. What does the paragraph show?': ('Writing how frogs and toads are alike and different shows that she understands and can use a compare-contrast structure.', {
  'Phonics knowledge': 'The paragraph shows text structure, not phonics knowledge.',
  'Correct letter formation': 'The task is about ideas, not letter formation.',
  'Oral reading fluency': 'Writing does not show oral reading fluency.',
 }),
 'A third-grade teacher asks students to summarize a paragraph about how bees make honey. She shows four student answers. Which is the best summary?': ('A good summary captures the main process concisely and in order: bees gather nectar, store it and fan it into honey.', {
  'Bees are insects, and some people are allergic.': 'Allergies are off topic for how bees make honey.',
  'I love honey on toast every morning.': '"I love honey" is a personal opinion, not a summary.',
  'Bees have six legs, two wings and stingers.': 'Body parts are details that do not explain how honey is made.',
 }),
 'Why are examples and non-examples useful in vocabulary instruction?': ("Examples and non-examples show where a concept's limits are, which clarifies what a word does and does not include.", {
  'They are fun and nothing else': 'They are useful for deep understanding, not just fun.',
  'They replace definitions': 'They support definitions; they do not replace them.',
  'They teach spelling': 'They teach meaning, not spelling.',
 }),
 "A parent asks what it means that her son scored at the 40th percentile on a national reading test. A norm-referenced test compares a student's performance with": ("A norm-referenced test compares a student's score with a representative sample of peers. Results are reported as percentile ranks and standard scores.", {
  'A fixed standard': 'Comparing with a fixed standard is criterion-referenced.',
  "The student's earlier scores only": "Comparing with the student's own earlier scores measures growth.",
  "The teacher's expectations": 'Teacher expectations are not a norm group.',
 }),
 'The National Reading Panel found that systematic phonics instruction': ('The National Reading Panel (2000) found systematic phonics helped readers in grades K-6, with the strongest effects in K-1 and for struggling readers.', {
  'Had no effect on reading': 'The panel found a clear positive effect.',
  'Helped only older readers': 'The strongest effects were in the youngest grades.',
  'Hurt comprehension': 'Phonics did not hurt comprehension; it supported reading growth.',
 }),
 'A kindergartner writes "KT" for "kite" in her journal. The teacher studies the spelling. What does it show about the child?': ('Writing "KT" for "kite" shows she hears and writes the first and last consonant sounds, typical of early partial alphabetic spelling.', {
  'Has no phonemic awareness': 'Hearing and writing the k and t sounds shows phonemic awareness.',
  'Is ready for chapter books': 'Spelling at this stage does not show readiness for chapter books.',
  'Has a vision problem': 'Nothing suggests a vision problem.',
 }),
 'A first grader reads "wanted" as "want" and "jumps" as "jump." He reads the base words well. What is the best focus?': ('He reads base words but drops -ed and -s, so he needs instruction in inflectional endings.', {
  'Vowel team spellings': 'No vowel teams are involved in these errors.',
  'Initial blends': 'His errors are at the end of words, not initial blends.',
  'Silent e': 'Silent e is not involved in these errors.',
 }),
 "Idioms like 'it's raining cats and dogs' are especially challenging for": ('Idioms mean something different from their literal words, so English learners and students with language disorders need them taught explicitly.', {
  'Strong readers who read above grade level': 'Strong readers usually already know common idioms.',
  'Students who prefer reading nonfiction texts': 'Preferring nonfiction does not make idioms harder.',
  'Students who are learning to decode CVC words': 'The challenge is meaning, not decoding.',
 }),
 'An inference is': ('An inference combines clues in the text with background knowledge to understand something the author did not state.', {
  'A fact stated right in the text': 'A fact stated in the text is literal, not inferred.',
  'A short summary of the text': 'A summary restates main ideas.',
  'A new vocabulary word': 'A vocabulary word is not an inference.',
 }),
 'Which statement about dyslexia is accurate?': ("Dyslexia is unexpected relative to a person's other abilities; many people with dyslexia have strong reasoning and listening comprehension.", {
  'Dyslexia means low intelligence': 'Dyslexia occurs at all intelligence levels.',
  'Dyslexia is a vision problem': 'Dyslexia is language-based, not a vision problem.',
  'Dyslexia goes away by itself': 'Dyslexia is lifelong, though instruction helps a great deal.',
 }),
 'A first-grade teacher explains that different letters can spell the same sound. Which word has the same first phoneme as phone?': ('"Phone" begins with /f/, spelled ph. "Fish" also begins with /f/.', {
  'Pig': '"Pig" begins with /p/.',
  'Pony': '"Pony" begins with /p/; ph says /f/, so the sounds differ.',
  'Hope': '"Hope" begins with /h/.',
 }),
 "A student reads a passage with 85% accuracy and answers 40% of questions correctly. The passage is at the student's": ("With 85% accuracy and 40% comprehension, the passage is at the student's frustration level: too hard even with support.", {
  'Instructional level': 'Instructional level needs about 90% to 95% accuracy and adequate comprehension.',
  'Independent level': 'Independent level needs about 98% or more accuracy.',
  'Mastery level': '"Mastery level" is not a reading level category.',
 }),
 'Two teachers score the same running record and get very different accuracy rates. This is a problem of': ('When two scorers get different results on the same running record, the problem is inter-rater reliability: consistency between scorers.', {
  'Validity only': 'The scorers disagree, which is a reliability problem.',
  'Norming': 'Norming is about the comparison sample, not scoring agreement.',
  'Text complexity': 'Text complexity is about the passage, not the scorers.',
 }),
 "Multiple-meaning words such as 'bark,' 'bat' and 'table' are challenging because": ('Words such as "bark," "bat" and "table" have several meanings, so readers must use context to choose the right one.', {
  'They are long words': 'These words are short, so length is not the problem.',
  'They are irregularly spelled': 'These words are regularly spelled.',
  'They have no meaning': 'These words have several meanings, not none.',
 }),
 'A teacher plans small-group instruction from screening and diagnostic data. Which group plan is most appropriate?': ('Data-based groups target specific needs: blending CVC words, vowel teams, fluency with multisyllable words and inference. Each group gets what it needs.', {
  'All students read the same leveled book': 'One leveled book for all ignores different needs.',
  'One group for low readers only': 'All students need targeted instruction, not only low readers.',
  'Random groups': 'Random groups ignore the data.',
 }),
 'A progress-monitoring graph shows four consecutive points below the aimline. The best action is to': ('A common decision rule is that several points in a row below the aimline mean the instruction should change or intensify.', {
  'Continue unchanged': 'Continuing unchanged ignores clear evidence that it is not working.',
  'Stop monitoring': 'Monitoring should continue to check the change.',
  'Lower the goal': 'Lowering the goal widens the gap.',
 }),
 "A fourth-grade teacher distinguishes suffixes that change a word's part of speech from those that don't. Which suffix is derivational?": ('A derivational suffix creates a new word and can change the part of speech. "-ness" turns the adjective "kind" into the noun "kindness."', {
  "-s in 'cats'": 'Plural -s is inflectional.',
  "-ed in 'jumped'": 'Past tense -ed is inflectional.',
  "-ing in 'running'": '-ing for verb form is inflectional.',
 }),
 'A student has strong listening comprehension but weak reading comprehension and poor decoding. The likely profile is': ('Strong listening comprehension with poor decoding and weak reading comprehension points to a word-recognition difficulty, such as dyslexia (the Simple View).', {
  'Specific comprehension deficit': 'Strong listening rules out a specific comprehension deficit.',
  'No difficulty': 'Poor decoding is a real difficulty.',
  'Mixed deficit': 'A mixed deficit would show weak listening too.',
 }),
 'A teacher pre-teaches "erosion" and "sediment" before a fourth-grade science text. She skips other unfamiliar words. Why did she pick these two?': ('Teachers pre-teach words that are key to understanding the text and that the text does not explain well. "Erosion" and "sediment" are central science terms.', {
  'They are Tier 1 words': 'They are Tier 3 science words, not Tier 1.',
  'Students already know them': 'Fourth graders are unlikely to know these terms already.',
  'They are easy to spell': 'Spelling ease is not a reason to pre-teach words.',
 }),
 "A story told by a narrator who uses 'I' and is a character in the story is told in": ('A narrator who is a character and says "I" tells the story in first-person point of view.', {
  'Third-person omniscient': 'Third-person omniscient narrators are outside the story and know everything.',
  'Third-person limited': 'Third-person limited narrators use "he" or "she."',
  'Second person': 'Second person uses "you."',
 }),
 'A second-grade teacher sets up repeated reading for her fluency group. Which feature makes repeated reading most effective?': ('Repeated reading works best with feedback on each reading, such as correcting errors and modeling phrasing. Guided repeated reading has the strongest research support.', {
  'Reading new texts each time': 'Reading new texts each time is not repeated reading.',
  'Reading silently alone': 'Reading silently alone gives no feedback.',
  'Reading very hard texts': 'Very hard texts lead to frustration, not fluency.',
 }),
 'A second-grade teacher builds the concept of mammal using examples and non-examples. Which is a non-example of mammal?': ('A non-example is something that does not fit the concept. A snake is a reptile, so it is a non-example of "mammal."', {
  'Whale': 'A whale is a mammal.',
  'Dog': 'A dog is a mammal.',
  'Bat': 'A bat is a mammal.',
 }),
 'A second grader reads "stamp" as "stomp" and keeps going. The teacher wants to give feedback that builds decoding. What is the most helpful corrective feedback?': ('The best feedback points to the misread part and has the student sound and blend the word. Immediate feedback on the letters builds accurate decoding.', {
  'Tell her the word and keep going': 'Telling her the word gives no decoding practice.',
  'Ask what word would make sense': 'Asking what makes sense encourages guessing.',
  'Have her skip the word for now': 'Skipping the word gives no practice.',
 }),
 'Why can syntax cause comprehension problems even when every word is known?': ('Complex sentences have clauses and pronouns that must be tracked. A reader can know every word but miss who did what if the structure is hard to parse.', {
  "It can't cause problems": 'Syntax can cause real comprehension problems.',
  'Syntax affects spelling only': 'Syntax affects meaning, not just spelling.',
  'Syntax affects fluency only': 'Syntax affects comprehension, not only fluency.',
 }),
 'Visualizing while reading means': ('Visualizing means forming mental images while reading, which supports understanding and memory.', {
  'Looking at pictures only': 'Looking at pictures is not making mental images.',
  'Drawing a single word': 'Drawing a single word is not visualizing the text.',
  'Counting words': 'Counting words has nothing to do with visualizing.',
 }),
 "Which spelling generalization explains 'catch' versus 'coach'?": ('The spelling tch is used right after a short vowel, as in "catch," while ch is used otherwise, as in "coach." This works like ck and k.', {
  'Both spell different sounds': 'Both spell the same /ch/ sound.',
  'Ch always follows a short vowel': 'Tch, not ch, usually follows a short vowel.',
  'Tch appears only at the start': 'Tch appears at the end of a syllable, not the start.',
 }),
 'A second grader reads "unlucky" as "unlocky" but reads "misbehave" correctly. He explains that "mis" means "badly." What does this suggest?': ('He reads "misbehave" correctly and knows "mis" means badly, so his prefix awareness is growing. Reading "lucky" as "locky" shows the base word needs work.', {
  'A decoding problem only': 'He decodes "misbehave" well, so decoding is not the only issue.',
  'A hearing problem': 'Nothing suggests hearing loss.',
  'No morphological awareness': 'Explaining "mis" shows morphological awareness.',
 }),
 "A student reads 'The cat... ran... up... the... tree' word by word, with no expression. The fluency component most in need is": ('Reading word by word without expression is a prosody and phrasing problem. The words are correct, but the student is not grouping them into meaningful phrases.', {
  'Accuracy': 'The words are read correctly, so accuracy is fine.',
  'Letter knowledge': 'The student reads the words, so letters are known.',
  'Vocabulary': 'Nothing points to a vocabulary gap.',
 }),
 "A teacher times a student's one-minute oral reading for a progress report. How is words correct per minute calculated?": ('Words correct per minute = words read in one minute − errors.', {
  'All words read in one minute': 'Counting all words read ignores errors.',
  'Errors divided by total words': 'Errors divided by total words is an error rate.',
  'Words read in two minutes': 'WCPM uses one minute, not two.',
 }),
 'Teaching text structure improves comprehension of informational text because': ("When readers recognize a text's structure, such as cause-effect, they build a matching mental structure, which improves recall and comprehension (Meyer and later research).", {
  'It replaces vocabulary instruction': 'Text structure teaching does not replace vocabulary instruction.',
  'It makes texts shorter': 'Text structure teaching does not shorten texts.',
  'It is required by law': 'It is used because it works, not because a law requires it.',
 }),
 'A first-grade teacher is building a word sort for two vowels that spell one sound. Which word contains a vowel team?': ('A vowel team is two or more letters that together spell one vowel sound. In "boat," oa spells long o.', {
  'Bat': '"Bat" has a single short vowel.',
  'Bake': '"Bake" is a VCe word.',
  'Bark': '"Bark" has an r-controlled vowel.',
 }),
 'A second-grade teacher gives a spelling inventory at the start of the year. A spelling inventory is valuable for reading assessment because': ('Spelling errors show which orthographic features a student knows, uses but confuses, or lacks. This word knowledge also supports reading.', {
  'It measures handwriting': 'A spelling inventory looks at spelling patterns, not handwriting.',
  'It measures vocabulary': 'It measures spelling knowledge, not vocabulary.',
  'It replaces reading tests': 'It adds to reading assessment; it does not replace it.',
 }),
 'A third-grade teacher teaches prefixes with words from a story about getting ready for a trip. The prefix pre- means': ('The prefix pre- means "before," as in preview and preheat.', {
  'Again': '"Again" is re-.',
  'Not': '"Not" is un- or non-.',
  'After': '"After" is post-.',
 }),
 "A first-grade teacher suspects a student has dyslexia. The school's evaluation will take several weeks. What should the teacher do now?": ("Early intervention and evaluation should happen together. The teacher should start explicit intervention now and follow the school's evaluation steps.", {
  'Wait until a formal diagnosis is made': 'Waiting for a diagnosis delays help.',
  'Lower expectations and avoid reading': 'Avoiding reading lowers expectations and slows growth.',
  'Diagnose dyslexia in the classroom': 'Teachers do not diagnose dyslexia; qualified evaluators do.',
 }),
 "A district uses a reading test with a set passing score for each skill. A criterion-referenced test compares a student's performance with": ("A criterion-referenced test compares a student's performance with a set standard, such as reading 90% of CVC words correctly.", {
  'Other students': 'Comparing with other students is norm-referenced.',
  'National norms': 'National norms are norm-referenced.',
  "Last year's class": "Last year's class is not a standard of mastery.",
 }),
 'Which teacher action best builds a classroom culture that supports fluency?': ('Low-risk chances to read aloud, such as rehearsed partner or choral reading, build fluency and confidence.', {
  'Timed readings in front of everyone': 'Timed readings in front of everyone are stressful.',
  'Grades for every oral reading': 'Grading every oral reading raises the stakes.',
  'Silent reading only': 'Silent reading alone gives no oral practice.',
 }),
 'A passage explains that a town flooded every spring until residents built a levee. Its structure is': ('The flooding is the problem and the levee is the solution, so the passage uses problem and solution structure.', {
  'Description': 'The passage tells a problem and its fix, not just features.',
  'Sequence only': 'It is more than steps in time order.',
  'Compare and contrast': 'Nothing is being compared.',
 }),
 'A principal is reviewing several reading intervention programs for purchase. When selecting a reading intervention program, a school should first look for': ('A school should first look for rigorous research showing the program works with students like its own. Evidence of effectiveness matters more than looks or price.', {
  'The most colorful materials': 'Colorful materials do not show that a program works.',
  'The cheapest option': 'Low cost does not show that a program works.',
  'Programs with no assessments': 'Programs need assessments to place students and monitor progress.',
 }),
 'A second grader meets "trumpet" for the first time in a story. The teacher wants the word stored for fast recognition later. Which practice supports orthographic mapping?': ('Orthographic mapping happens when a student decodes a new word successfully and then meets it again. Each successful decoding links sounds to letters, so the word is stored for instant recognition (self-teaching).', {
  'Guess from the pictures': 'Guessing from pictures skips the letters, so no mapping happens.',
  'Skip the unknown word': 'Skipping the word gives no chance to map it.',
  'Ask a peer to say it': "Hearing a peer say it skips the student's own decoding.",
 }),
 'A first-grade teacher has just taught the "sh" pattern. She wants students to transfer it to reading. Which activity helps most?': ('Reading a decodable text that contains "sh" lets students apply the new pattern in connected text, which helps it transfer to real reading.', {
  'Copy the pattern ten times': 'Copying the pattern is not reading practice.',
  'Read a leveled text without it': 'A text without the pattern gives no practice with it.',
  'Memorize a word list': 'Memorizing a list does not show transfer to reading.',
 }),
 'A kindergarten teacher is following a typical phonics scope and sequence. Which of these does it introduce first?': ('A typical phonics sequence starts with short vowels in CVC words, then moves to digraphs, blends, VCe, vowel teams and r-controlled vowels.', {
  'Vowel teams': 'Vowel teams come later in the sequence.',
  'R-controlled vowels': 'R-controlled vowels come later in the sequence.',
  'Multisyllable words': 'Multisyllable words come after one-syllable patterns.',
 }),
 'During a running record, a second grader reads a 110-word passage with 22 errors. Accuracy is': ('Accuracy = words correct ÷ words read. (110 − 22) ÷ 110 = 88 ÷ 110 = 80%, which is frustration level.', {
  '90%': '88 correct out of 110 is 80%, not 90%.',
  '88%': '88 is the number of words correct, not the percentage.',
  '78%': '78% is a miscalculation; the answer is 80%.',
 }),
 'Structured literacy instruction is characterized as': ('The International Dyslexia Association describes structured literacy as explicit, systematic, cumulative and diagnostic.', {
  'Implicit, random, and discovery-based': 'Implicit, random, discovery learning is the opposite of structured literacy.',
  'Literature-based with no sequence': 'Instruction with no sequence is not systematic.',
  'Whole language, focused on context': 'Whole language guessing from context is not structured literacy.',
 }),
 'Before a fourth-grade class reads a chapter, the teacher has them preview the title, headings, pictures and captions. What is the purpose of this preview?': ('Previewing the title, headings, pictures and captions activates background knowledge and helps students set a purpose before reading.', {
  'Avoid reading the text': 'Previewing prepares students to read; it does not replace reading.',
  'Spell the hard words': 'The preview is about content, not spelling.',
  'Memorize the facts': 'Previewing prepares understanding; it is not for memorizing facts.',
 }),
 'A teacher plans a lesson on summarizing. Which assessment shows whether students met the objective?': ('The assessment should match the objective. Writing a summary of a new passage, scored for main ideas, key details and own words, shows whether students can summarize.', {
  'Students list their favorite parts': 'Listing favorite parts is not summarizing.',
  'Students read aloud': 'Reading aloud shows fluency, not summarizing.',
  'Students draw a picture': 'Drawing a picture does not show summarizing skill.',
 }),
 'A fourth-grade class reads a story in which the narrator tells what every character is thinking. A narrator who knows the thoughts of all characters uses': ('A third-person omniscient narrator is all-knowing and can reveal the thoughts of every character.', {
  'First person': 'A first-person narrator knows only their own mind.',
  'Third-person limited': "A third-person limited narrator knows one character's thoughts.",
  'Objective point of view': 'An objective narrator reports only actions and words, not thoughts.',
 }),
 'A preschool teacher wants to build phonological awareness during circle time. Which activity is most appropriate?': ('Rhyming songs and word play are early, accessible ways to build phonological awareness in preschool.', {
  'Formal spelling tests': 'Formal spelling tests are far too advanced for preschool.',
  'Worksheets with letters': 'Letter worksheets involve print, not sounds.',
  'Chapter-book reading': "Chapter books are too advanced for preschoolers' attention and level.",
 }),
 'A fifth-grade teacher teaches a study strategy for reading textbook chapters. SQ3R stands for': ('SQ3R is a study method: Survey, Question, Read, Recite, Review.', {
  'Spell, Question, Read, Rhyme, Repeat': 'These words do not match SQ3R.',
  'Scan, Quote, Read, Rewrite, Report': 'These words do not match SQ3R.',
  'Summarize, Question, Read, Respond, Revise': 'These words do not match SQ3R.',
 }),
 "A second grader's oral reading fluency score is low, but she reads with 98% accuracy. The most likely need is": ('Her accuracy is high (98%) but her rate is low, so she needs fluency practice to build automaticity and speed.', {
  'Phonics instruction on basic patterns': 'High accuracy shows basic phonics is in place.',
  'Comprehension only': 'The data point to slow reading, not only comprehension.',
  'Phonemic awareness': 'Accurate decoding shows phonemic awareness is in place.',
 }),
 'A second-grade teacher reads aloud a story about a grumpy neighbor and chooses words to teach. Which word would be the best choice for robust Tier 2 instruction?': ('Tier 2 words are useful, general words students will meet in many texts. "Reluctant" fits the story and is worth robust teaching.', {
  'House': '"House" is a Tier 1 word students already know.',
  'The': '"The" is a function word that needs no vocabulary teaching.',
  'Lawnmower': '"Lawnmower" is concrete and easy to show, so it needs little teaching.',
 }),
 'A second-grade teacher wants a fluency activity that also builds phrasing. Which activity fits?': ('Phrase drills, reading short meaningful phrases quickly, build both automaticity and the chunking that supports phrasing.', {
  'Reading single letters fast': 'Single letters give no practice with phrasing.',
  'Reading lists of nonsense words': 'Nonsense words give no practice with phrasing.',
  'Copying sentences slowly': 'Copying sentences slowly is writing, not fluency practice.',
 }),
 'A teacher notices a student often guesses at words using the first letter. The best instructional prompt is': ('A student who guesses from the first letter needs to look at all the letters, say each sound and blend, which builds full decoding.', {
  'Look at the picture': 'Pictures are unreliable cues for word reading.',
  'Skip it': 'Skipping the word avoids decoding practice.',
  'What makes sense?': 'Asking what makes sense encourages guessing.',
 }),
 "A reading coach explains Scarborough's Reading Rope to new teachers. Which strands make up word recognition?": ("In Scarborough's Reading Rope, the word recognition strands are phonological awareness, decoding and sight recognition. They become more automatic with practice.", {
  'Background knowledge, vocabulary and verbal reasoning': 'Background knowledge, vocabulary and verbal reasoning are language comprehension strands.',
  'Language structures, literacy knowledge and vocabulary': 'Language structures, literacy knowledge and vocabulary are language comprehension strands.',
  'Fluency, prosody and rate': 'Fluency results from the strands working together; it is not a word recognition strand.',
 }),
 'An administrator asks why the school screens every student instead of only those teachers are worried about. The best answer is': ('Universal screening catches at-risk students that teacher concern alone may miss and allows intervention before problems grow.', {
  'It is cheaper': 'Universal screening is chosen for early identification, not cost.',
  "Teachers can't observe": 'Teachers can observe, but observation alone misses many students.',
  'It replaces instruction': 'Screening identifies needs; it does not replace instruction.',
 }),
 'A kindergartner has trouble telling whether "pen" and "pin" sound different. The teacher notes it in her records. What may the child need?': ('Trouble hearing the difference between "pen" and "pin" points to phoneme discrimination. The teacher should teach the vowel contrast and check hearing as well.', {
  'More letter-name practice': 'Letter names do not help her hear the difference in vowels.',
  'Spelling practice with lists': 'Spelling lists do not teach sound discrimination.',
  'Faster reading of texts': 'Reading speed is unrelated to hearing vowel differences.',
 }),
 'During a read-aloud, a teacher gives a quick definition: "meticulous, that means very careful." She does not return to the word later. Which words fit this approach?': ('A brief gloss suits words needed to understand the story right now but not worth deep teaching. Target words central to the unit get fuller instruction.', {
  'Words central to the unit': 'Words central to the unit need in-depth teaching.',
  'Every unknown word in the book': 'Glossing every unknown word would interrupt the story constantly.',
  'No words at all': 'Some words need quick explanation so the story makes sense.',
 }),
 "A QAR 'Author and Me' question requires": ('In Question-Answer Relationships (QAR), "Author and Me" questions require combining information in the text with the reader\'s own knowledge. They are inferential.', {
  'Copying a sentence': 'Copying a sentence answers a "Right There" question.',
  'Background knowledge only': 'Background knowledge alone answers an "On My Own" question.',
  'Looking at the title': 'Looking at the title does not answer an inferential question.',
 }),
 'A story map graphic organizer helps students': ('A story map helps students organize the parts of a story, such as characters, setting, problem, events and solution, which supports comprehension.', {
  'Decode new words': 'Story maps do not teach decoding.',
  'Spell hard words': 'Story maps do not teach spelling.',
  'Read much faster': 'Story maps support understanding, not speed.',
 }),
 'A second-grade teacher regroups students every few weeks as data change. Flexible grouping in reading means': ('Flexible grouping means students are grouped and regrouped based on current data and needs. Groups change as students grow.', {
  'Groups never change': 'Groups that never change are not flexible.',
  'Random groups': 'Flexible groups are based on data, not chance.',
  'Grouping by ability for the whole year': 'Year-long ability groups are tracking, not flexible grouping.',
 }),
 'A first-grade teacher uses a heart word routine for "said" and "was." How does the heart word approach teach irregular words?': ('Heart word routines mark the irregular part of a word, such as the "ai" in "said," which must be learned "by heart." Students still decode the regular parts.', {
  "Memorizing the whole word's shape": 'Memorizing word shape is not the heart word method.',
  'Skipping irregular words': 'Irregular words are taught, not skipped.',
  'Guessing from context': 'Guessing from context does not teach the word.',
 }),
 'Which data should be considered before concluding an English learner has a reading disability?': ('To separate a reading disability from second-language learning, teams look at English proficiency, home-language skills, response to good instruction and how similar peers perform.', {
  'One English reading test given at the start of the year, compared with grade norms': 'One English test cannot separate language learning from disability.',
  "The classroom teacher's opinion, based on how the student reads aloud in English": "A teacher's opinion alone is not enough evidence.",
  'Attendance records and the number of school changes the student has had': 'Attendance and school changes matter, but they are not enough alone.',
 }),
 'A kindergartner can tell you the first sound in "map" but not the middle sound. Her teacher wonders whether this is a concern. How should she see it?': ('Children usually isolate initial sounds first, then final sounds, then middle (medial) sounds. Trouble with the middle sound is typical for her age.', {
  'A sign of dyslexia': 'This alone is not a sign of dyslexia.',
  'Unusual for age': 'This pattern is typical, not unusual.',
  'A hearing loss': 'Nothing suggests hearing loss.',
 }),
 'A third-grade teacher is planning a lesson on summarizing. Which plan best uses the gradual release of responsibility in a comprehension lesson?': ('The gradual release model moves from "I do" (teacher models with a think-aloud) to "we do" (guided practice) to "you do" (partners, then independent).', {
  'Students work alone first': 'Students need modeling before working alone.',
  'Students only answer worksheets': 'Worksheets alone skip modeling and guided practice.',
  'Teacher lectures only': 'A lecture alone skips student practice.',
 }),
 'Several third graders read far above grade level and finish class texts quickly. Which describes an appropriate challenge for advanced readers in grade 3?': ('Advanced readers need depth and complexity: complex texts, author studies, research projects, in-depth analysis and choice.', {
  'More of the same worksheets': 'More of the same worksheets gives no new challenge.',
  'Reading only easy books': 'Easy books give no challenge.',
  'Skipping reading class': 'Skipping reading class removes instruction instead of challenging them.',
 }),
 'A school gives every third grader the state reading test each spring. A state reading test given in spring to all third graders is an example of': ('A spring state test given to all students measures what they learned over the year, so it is an outcome (summative) assessment.', {
  'Screening': 'Screening identifies risk early in the year.',
  'Diagnostic assessment': 'A diagnostic pinpoints specific skills.',
  'Progress monitoring': 'Progress monitoring is brief and frequent, not once a year.',
 }),
 'A teacher uses sound-spelling cards with a key word and picture (a for apple). These are most useful for': ('Sound-spelling cards with a key word and picture, such as "a" for apple, give students a memory anchor for recalling each sound-spelling.', {
  'Decorating the classroom walls': 'Their purpose is learning, not decoration.',
  'Testing spelling each week': 'The cards support learning sounds, not weekly spelling tests.',
  'Teaching letter names only': 'The cards teach sounds, not just letter names.',
 }),
 "According to Graham and Hebert's Writing to Read, which practice improves reading comprehension?": ("Graham and Hebert's Writing to Read report found that writing about texts read, such as summaries, notes, responses and questions, improves comprehension.", {
  'Copying text': 'Copying text takes little thinking and was not effective.',
  'Handwriting practice only': 'Handwriting practice alone does not improve comprehension.',
  'Reading without writing': 'The finding is that writing about reading helps, beyond reading alone.',
 }),
 'What is the main purpose of cumulative review in phonics lessons?': ('Cumulative review revisits earlier patterns so students do not forget them and they become automatic.', {
  'Introduce new patterns': 'Review revisits old patterns; it does not introduce new ones.',
  'Test spelling only': 'Review is for practice, not only spelling tests.',
  'Shorten the lesson': 'Review is about retention, not shortening the lesson.',
 }),
 'An English learner writes sentences such as Yesterday went I to the store. The component of language that deals with word order and sentence structure is': ('Syntax is the part of language that governs word order and sentence structure.', {
  'Morphology': 'Morphology is the study of word parts.',
  'Phonology': 'Phonology is the study of speech sounds.',
  'Pragmatics': 'Pragmatics is the social use of language.',
 }),
 "A third-grade class spends a week rehearsing a short play to perform for families. Why does readers' theater support fluency?": ("Readers' theater has students reread a script many times for a real performance. Purposeful repeated reading builds rate and prosody.", {
  'Read new scripts once, cold': 'Reading a script once, cold, gives no repeated practice.',
  'Memorize lines, not reading': 'The goal is reading with expression, not memorizing lines.',
  'Read silently, with no audience': "Readers' theater is read aloud to an audience.",
 }),
 'A district wants to identify kindergartners at risk for dyslexia early. Which combination best identifies kindergartners at risk for dyslexia?': ('Common dyslexia screening components for kindergarten are phonological awareness, letter-sound knowledge, rapid automatized naming and family history.', {
  'Height and age': 'Height and age do not predict reading.',
  'Vocabulary only': 'Vocabulary alone is not enough to screen for dyslexia.',
  'Handwriting and art': 'Handwriting and art do not predict reading.',
 }),
 "A teacher checks a student's oral reading fluency every week during an intervention. Why do progress-monitoring measures need many equivalent forms?": ('Equivalent forms let teachers measure progress often without students practicing the same passage, which would inflate the scores.', {
  'So the test is longer': 'More forms do not make the test longer.',
  'To confuse students': 'Forms are not meant to confuse students.',
  'To make grading easier': 'Forms are for valid measurement, not easier grading.',
 }),
 'Which practice best increases reading motivation?': ('Motivation grows with choice, collaboration and real goals for reading.', {
  'Rewards for pages read only': 'Rewards for pages alone have weak effects on motivation.',
  'Taking away recess': 'Taking away recess harms motivation.',
  'Assigning only easy texts': 'Only easy texts give no challenge.',
 }),
 'A preschool teacher wants a phonemic awareness activity that uses no print at all. Which activity fits?': ('Sorting pictures by their first sound is purely oral, so it builds phonemic awareness without print.', {
  'Matching letters to pictures': 'Matching letters to pictures uses print.',
  'Copying letters on paper': 'Copying letters uses print.',
  'Reading a decodable book': 'Reading a decodable book uses print.',
 }),
 'A parent asks whether her struggling reader should repeat first grade. Which statement about retention in grade as a reading intervention is supported by research?': ('Research shows repeating a grade without changing instruction generally does not solve reading problems. Targeted intervention is needed.', {
  'It reliably improves reading': 'Retention does not reliably improve reading.',
  'It is required for all struggling readers': 'Retention is not required for struggling readers.',
  'It improves motivation': 'Retention can harm motivation.',
 }),
 'Recht and Leslie compared good and poor readers who knew a lot or a little about baseball. They all read a passage about a baseball game. What did the poor readers who knew baseball do?': ('Recht and Leslie (1988) found poor readers who knew baseball understood the baseball passage better than good readers who knew little about it. Background knowledge strongly affects comprehension.', {
  'Did worse than all good readers on the passage': 'Poor readers with knowledge did better than good readers without it.',
  'Could not decode the passage at all': 'Decoding was not the issue the study found.',
  'Showed no differences from other groups': 'The study found clear differences linked to knowledge.',
 }),
 'A fourth-grade class reads a story about a girl struggling to overcome her fear of the water. This story shows which conflict?': ('An internal struggle, such as overcoming fear, is a character-versus-self conflict.', {
  'Character vs. nature': 'The fear is inside her, so it is not mainly a conflict with nature.',
  'Character vs. society': 'No conflict with society is described.',
  'Character vs. technology': 'No technology is involved.',
 }),
 'Which sequence best describes the gradual release model in a fluency lesson?': ('The gradual release model in fluency moves from teacher modeling, to choral reading, to partner reading, to reading alone.', {
  'Students alone, then the teacher models': 'Starting alone before modeling is backward.',
  'Teacher models, then a test': 'Going straight to a test skips practice.',
  'Partners, then choral, then alone': 'Starting with partners skips teacher modeling.',
 }),
 'A student wants to find which pages discuss volcanoes in a 100-page earth science book. The best feature to use is the': ('An index lists topics alphabetically with the pages where they appear, so it is best for finding where volcanoes are discussed.', {
  'Glossary': 'A glossary gives word meanings, not page lists.',
  'Caption': 'A caption explains one picture.',
  'Bibliography': 'A bibliography lists sources used.',
 }),
 "'Which word doesn't belong: bus, bun, rug?' assesses": ('Picking the word with a different sound ("rug" starts with /r/) is phoneme categorization, also called an oddity task.', {
  'Print awareness': 'The task is oral and uses no print.',
  'Syllable segmentation': 'The task is about sounds, not syllables.',
  'Phoneme addition': 'Nothing is added to a word.',
 }),
 'A fourth-grade teacher sets up small groups where students take turns leading the discussion. Reciprocal teaching involves which four strategies?': ("Palincsar and Brown's reciprocal teaching uses four strategies: predicting, questioning, clarifying and summarizing, with responsibility gradually released to students.", {
  'Skimming, scanning, copying and drawing': 'Skimming, scanning, copying and drawing are not the four strategies.',
  'Rhyming, blending, segmenting and deleting': 'Rhyming, blending, segmenting and deleting are phonemic awareness skills.',
  'Reading, writing, spelling and speaking': 'Reading, writing, spelling and speaking are not the four strategies.',
 }),
 'A kindergarten teacher has several English learners during whole-class read-alouds. Which instructional support is most appropriate for an English learner during a read-aloud?': ('English learners understand read-alouds better with pictures, gestures, brief explanations of key words and partner talk with sentence frames.', {
  'Reading faster': 'Reading faster reduces understanding.',
  'Avoiding questions': 'Questions and talk help English learners process language.',
  'English-only rule with no visuals': 'Visuals make the language understandable; removing them hurts.',
 }),
 'In a small group, a teacher notices students racing through text to beat their WCPM from last week. Their expression is flat and they skip punctuation. What should she do?': ('Fluency is accurate reading at a natural pace with expression that supports meaning, not speed reading. The teacher should stress natural pace, expression and understanding.', {
  'Reward the fastest readers with prizes': 'Prizes for speed encourage even more racing.',
  'Time them more often': 'More timing puts even more focus on speed.',
  'Stop all fluency assessment': 'Fluency assessment is still useful; the problem is how it is framed.',
 }),
 'According to the National Reading Panel, phonemic awareness instruction is most effective when it': ('The National Reading Panel found phonemic awareness instruction worked best when it focused on one or two skills, especially blending and segmenting, and used letters.', {
  'Covers many skills at once without using letters': 'The Panel found one or two skills at a time worked better than many at once.',
  'Uses rhyming games as the main activity all year': 'Rhyme is an early, limited skill, not the main focus all year.',
  'Begins after students can read connected text': 'Phonemic awareness supports learning to read, so it comes early.',
 }),
 'A district gives a short reading test to every kindergarten through third grade student each fall. The main purpose of universal screening in reading is to': ('Universal screening identifies students who may be at risk for reading difficulty so they can get help early. Screeners flag risk; they do not diagnose.', {
  'Assign grades': 'Screeners are not used for grades.',
  'Diagnose dyslexia': 'A screener alone cannot diagnose dyslexia.',
  'Rank schools': 'Screeners are for students, not school rankings.',
 }),
 'A second grader spells jumped as jumpt and sitting as siting. In developmental spelling stage theory, this child is most likely in the': ('Errors where syllables join (doubling in "sitting") and with inflectional endings ("jumpt") mark the syllables and affixes stage.', {
  'Emergent stage': 'Emergent spellers use few letter-sound matches.',
  'Letter name-alphabetic stage': 'Letter name-alphabetic spellers are still confusing short vowels.',
  'Derivational relations stage': 'Derivational relations errors involve related words and roots.',
 }),
 'Advanced phonemic awareness skills, such as deleting a sound inside a blend, are most closely linked to': ('Advanced phonemic skills, such as deleting a sound inside a blend, are closely linked to orthographic mapping, the process of storing words for instant recognition (Kilpatrick).', {
  'Handwriting fluency': 'Handwriting fluency is a motor skill, not linked to phonemic proficiency.',
  'Listening comprehension': 'Listening comprehension depends on language, not phoneme manipulation.',
  'Letter naming speed': 'Letter naming speed is a separate skill.',
 }),
 'A second grader with an IEP in reading spends most of the day in a general education class. When planning instruction for this student, the classroom teacher should': ('The classroom teacher should work with the special educator to provide accommodations and align instruction with the IEP goals.', {
  'Ignore the IEP': 'The IEP is a legal document and must be followed.',
  'Only the special educator teaches reading': "Both teachers share responsibility for the student's reading.",
  'Lower all expectations': 'Expectations should stay high, with supports.',
 }),
 'A fourth-grade class learns about a character from what she says and does and how others react. Characterization through these clues is': ('Indirect characterization reveals traits through what a character says, does and thinks, and how others react. Readers infer the traits.', {
  'Direct characterization': 'Direct characterization states the trait outright.',
  'Plot': 'Plot is the sequence of events.',
  'Setting': 'Setting is time and place.',
 }),
 'Captions are important because they': ('Captions explain images and often add facts that are not in the main text.', {
  'Decorate the page': 'Captions carry content, not decoration.',
  'List page numbers': 'Page numbers are in the index or table of contents.',
  'Define each new word': 'Definitions are found in the glossary.',
 }),
 'A fourth-grade teacher asks students to compare two versions of Cinderella from different cultures. Which skill does this build?': ('Comparing two cultural versions of Cinderella builds the skill of comparing themes and how stories differ across cultures.', {
  'Decoding new words': 'The task is analysis, not decoding.',
  'Spelling accuracy': 'The task is about stories, not spelling.',
  'Reading fluency': 'The task is comparison, not fluency.',
 }),
 "A second-grade teacher is choosing a text for a student's fluency practice this week. Which text is the best choice?": ('Fluency practice works best with text the student reads with about 95% accuracy or more, so practice builds speed and expression instead of errors.', {
  'A text the student reads at 75% accuracy': '75% accuracy is frustration level.',
  "A text far above the student's grade": 'Text far above grade level is too hard for fluency practice.',
  'A list of nonsense words only': 'Nonsense words are not connected text and give no phrasing practice.',
 }),
 'Paraphrasing a sentence means': ("Paraphrasing means restating an idea in one's own words while keeping the same meaning. It checks understanding.", {
  'Copying it exactly': 'Copying exactly is quoting, not paraphrasing.',
  'Shortening it to one word': 'Shortening to one word loses the meaning.',
  'Adding new information': 'Adding new information changes the meaning.',
 }),
 'A first-grade teacher is choosing high-frequency words her students can sound out. Which is an example of a high-frequency word that is fully decodable for a first grader who knows short vowels?': ('"And" is a regular CVCC word that a first grader who knows short vowels can decode.', {
  'Said': '"Said" has an irregular vowel spelling.',
  'Of': '"Of" is irregular; the f says /v/.',
  'Was': '"Was" has an irregular vowel sound.',
 }),
 'A second grader reads "barn" as "ban" and "storm" as "stom." Which pattern should the teacher teach?': ('The student drops the r in "barn" and "storm," so the teacher should teach r-controlled vowels (ar, or).', {
  'Short vowels': 'Short vowels are not the error.',
  'Silent e': 'Silent e is not involved.',
  'Consonant digraphs': 'No digraphs are being misread.',
 }),
 'A newcomer English learner in grade 2 has strong first-language literacy. The teacher should': ('Many literacy skills, such as phonological awareness and comprehension strategies, transfer across languages. The teacher should build on them while teaching English vocabulary and sound-spelling differences.', {
  'Ignore prior literacy': 'Prior literacy transfers and should be used.',
  'Wait a year to teach reading': 'Waiting delays learning.',
  'Teach only through worksheets': 'Worksheets alone are not enough instruction.',
 }),
 'A false cognate is': ('A false cognate looks like a word in another language but means something different, such as Spanish "embarazada" (pregnant) and English "embarrassed." These need explicit attention.', {
  'A Greek or Latin root': 'A Greek or Latin root is a word part, not a false cognate.',
  'A homophone within one language': 'Homophones sound alike within one language.',
  'A compound word in English': 'A compound word joins two words in English.',
 }),
 'A second-grade teacher marks slashes between phrases in a passage and has students read it in chunks. What does phrase-cued reading help students do?': ('Phrase-cued reading marks phrase boundaries so students learn to group words into meaningful chunks, which builds prosody.', {
  'Spell words correctly': 'Phrase cues are about reading, not spelling.',
  'Decode new words': 'Phrase cues support phrasing, not decoding.',
  'Read single letters': 'Phrase cues work with phrases, not single letters.',
 }),
 'A first grader writes "makeing." The teacher reviews the spelling rule for adding -ing to "make." Which rule applies?': ('Drop the silent e before a suffix that begins with a vowel: make + ing = making.', {
  'Double the final consonant before adding': 'Doubling applies to short-vowel words like "hop," not "make."',
  'Add the suffix with no change': 'Adding -ing with no change gives the misspelling "makeing."',
  'Change the y to i before adding': 'The y-to-i rule applies to words ending in y.',
 }),
 'A Lexile measure is': ('A Lexile measure is a quantitative readability measure based on word frequency and sentence length.', {
  'A qualitative measure': 'Lexile is quantitative, not qualitative.',
  'A comprehension test': 'A Lexile measure describes text, not a comprehension test.',
  'A phonics level': 'Lexile is not a phonics level.',
 }),
 'Comprehension monitoring means': ('Comprehension monitoring means readers notice when they are confused and use fix-up strategies to repair understanding.', {
  'The teacher checks students': "Teacher checking is assessment, not the reader's monitoring.",
  'Reading quickly': 'Reading quickly is not monitoring.',
  'Reading aloud to a partner': 'Reading aloud to a partner is not monitoring.',
 }),
 "Why should teachers avoid teaching letter-sound relationships using letter names only (for example, 'c says see')?": ('Blending requires sounds. "See-ay-tee" does not blend into "cat," but /k/ /a/ /t/ does, so letter-sound links must be taught with sounds.', {
  'Names are too hard to learn': 'Letter names are not too hard to learn.',
  'Names are never useful': 'Letter names are useful, especially as cues to sounds.',
  'Sounds are easier to write': 'Ease of writing is not the reason.',
 }),
 'A third grader reading a science book wants to know what a bolded word means. Which text feature would best help a student find the meaning of a bolded word in a science book?': ('A glossary defines key terms used in the book, such as bolded words.', {
  'Table of contents': 'The table of contents lists chapters, not meanings.',
  'Index': 'The index lists pages, not meanings.',
  'Title page': 'The title page gives the title and author.',
 }),
 'A third grader with dyslexia is in a social studies unit. Which accommodation gives access to content while reading instruction continues?': ('Audio versions or text-to-speech give access to the social studies content while intensive reading instruction continues. Accommodations add access; they do not replace instruction.', {
  'Excusing the student from the unit': 'Excusing the student blocks access to content.',
  'Grading on spelling': 'Spelling is not the content goal of social studies.',
  'Removing reading intervention': 'Reading intervention should continue alongside accommodations.',
 }),
 'In reciprocal teaching, students eventually': ('In reciprocal teaching, responsibility is gradually released until students take turns leading the discussion.', {
  'Watch the teacher only': 'Watching the teacher is the early stage, not the goal.',
  'Read silently alone': 'Reciprocal teaching is a discussion routine, not silent reading.',
  'Take tests': 'The goal is leading discussion, not taking tests.',
 }),
 'A kindergarten teacher says the word cat and asks students to show each sound with a finger. This task is': ('Holding up one finger for each sound in "cat" is phoneme segmentation: /k/ /a/ /t/.', {
  'Rhyme production': 'The task is not about producing rhymes.',
  'Syllable counting': '"Cat" has one syllable; the task counts sounds.',
  'Letter naming': 'The task is oral and uses no letters.',
 }),
 'The main idea of a paragraph is': ('The main idea is the key point of a paragraph. It may be stated or implied; if implied, the reader must put it together from the details.', {
  'Always the first sentence': 'The main idea is not always in the first sentence.',
  'The most interesting detail': 'The most interesting detail may not be the main point.',
  'The topic word': 'The topic word names the subject, not the main idea.',
 }),
 'Homophones are words that': ('Homophones sound alike but differ in spelling and meaning, such as "pair" and "pear."', {
  'Are spelled the same way': 'Words spelled the same are homographs.',
  'Have opposite meanings': 'Words with opposite meanings are antonyms.',
  'Share a common root': 'Words that share a root are related words.',
 }),
 'A first grader is writing about a bunny and needs to add -ed to hop. Which change adds the -ed ending correctly to hop?': ('For a one-syllable word with a short vowel ending in a single consonant, double the final consonant before a vowel suffix: hop → hopped.', {
  'Hoped': '"Hoped" is hope + ed.',
  'Hopd': '"Hopd" is missing letters.',
  'Hopeed': '"Hopeed" is not a standard spelling.',
 }),
 "A fourth-grade class reads an editorial urging readers to recycle at home. The author's purpose in a text like this is to": ('A text that tries to convince readers to recycle has the purpose to persuade.', {
  'Entertain': 'Entertaining is not the main purpose here.',
  'Describe a character': 'No character is described.',
  'Inform only': 'It goes beyond informing; it tries to change behavior.',
 }),
 'Phoneme manipulation tasks, such as deletion and substitution, are typically': ('Deleting and substituting phonemes requires holding sounds in memory and changing them. These are the most advanced phonological awareness tasks.', {
  'The easiest PA tasks': 'Rhyme and syllable tasks are easier.',
  'Only taught in preschool': 'Manipulation is taught in K-1 and beyond.',
  'Not part of PA at all': 'Manipulation is part of phonological awareness.',
 }),
 "In January, a screener shows a kindergartner's phoneme segmentation is far below benchmark. His letter-sound knowledge is on track. What should the teacher do?": ('Screening data show a specific need. The teacher should add small-group phonemic awareness work linked to letters right away and monitor progress.', {
  'Wait until first grade to see if it improves': 'Waiting delays help while the gap grows.',
  'Focus only on handwriting practice': 'Handwriting does not address phonemic segmentation.',
  'Move him to chapter books right away': 'Chapter books are too hard and do not target the need.',
 }),
 'A first-grade teacher reads a sentence with expression and has the class repeat it right after her. What happens in echo reading?': ('In echo reading, the teacher reads a sentence with expression and students repeat it right after. It models prosody for students to copy.', {
  'Students read alone silently': 'Reading silently alone is not echo reading.',
  'Teacher reads; students listen': 'Teacher reading while students only listen is a read-aloud.',
  'Partners take turns cold': 'Partners reading cold is not echo reading.',
 }),
 "A reading specialist plans to estimate a new student's reading levels in the first week. An informal reading inventory (IRI) typically includes": ('An informal reading inventory uses graded word lists and passages with comprehension questions to estimate independent, instructional and frustration levels.', {
  'Only a spelling test': 'An IRI includes reading passages, not only spelling.',
  'A standardized IQ test': 'An IRI is not an IQ test.',
  'A handwriting sample': 'An IRI does not assess handwriting.',
 }),
 'A third-grade teacher has several students reading below grade level. Which instructional practice best supports comprehension for all students, including those reading below grade level?': ('All students need regular exposure to complex grade-level texts with scaffolds, plus targeted skill instruction for any gaps.', {
  'Only leveled texts at independent level': 'Only easy texts limit growth in vocabulary and knowledge.',
  'No read-alouds after grade 1': 'Read-alouds help students of all ages.',
  'Only worksheets': 'Worksheets alone limit learning.',
 }),
 'A fourth-grade teacher teaches students how to find answers using QAR. The Question-Answer Relationship (QAR) strategy teaches students that Right There answers are': ('In QAR, "Right There" answers are stated directly in one place in the text. The other types are Think and Search, Author and Me, and On My Own.', {
  'In their head only': 'Answers in the reader\'s head alone are "On My Own."',
  'Found by combining several parts of the text': 'Combining several parts of the text is "Think and Search."',
  'Based on opinion': 'QAR answers are based on text or knowledge, not opinion.',
 }),
 'A diagram of the water cycle with labeled arrows helps a reader understand': ('A labeled diagram shows how the parts of a process relate, such as how water moves through evaporation, condensation and precipitation.', {
  'Character motivation': 'Character motivation is a story element.',
  "A poem's rhyme scheme": 'Rhyme scheme is a poetry element.',
  "The author's opinion": "A diagram shows a process, not the author's opinion.",
 }),
 'When reading an argument, students should identify': ('When reading an argument, students should find the claim, the reasons and the evidence that support it.', {
  'The title and nothing else': 'The title alone is not enough to analyze an argument.',
  'Rhyming words': 'Rhyming words are not part of argument analysis.',
  'Characters': 'Characters belong to stories, not arguments.',
 }),
 'A school cuts science and social studies time to add generic reading-skills practice. A literacy coach worries about the effect. What may this change do?': ('Background knowledge is essential for comprehension. Cutting science and social studies reduces knowledge, which can hurt comprehension.', {
  'Improve comprehension': 'Losing knowledge-building time is unlikely to improve comprehension.',
  'Have no effect at all': 'Knowledge loss is likely to affect comprehension.',
  'Improve decoding only': 'Generic practice does not target decoding.',
 }),
 'A kindergarten teacher is planning how to teach letter-sound correspondences this year. Which practice best supports learning them?': ('Letter-sound correspondences are best learned through explicit teaching with key pictures and regular review.', {
  'Letter names only, no sounds': 'Letter names alone do not teach the sounds needed to blend.',
  'Copying letters with no sounds': 'Copying letters without sounds is weak practice.',
  'Guessing sounds from pictures': 'Guessing from pictures is not explicit teaching.',
 }),
 'A school uses trained tutors to deliver reading intervention to first graders. Paraprofessionals or tutors delivering reading intervention are most effective when they': ('Paraprofessionals and tutors are effective when they are trained, use a structured evidence-based program and are supervised with data.', {
  'Work without training': 'Untrained tutors are much less effective.',
  'Choose their own methods': 'A structured program works better than individual methods.',
  'Only listen to students read': 'Listening alone gives no instruction or feedback.',
 }),
 'A pediatrician and a preschool teacher are comparing notes on a four-year-old. Which early sign is a risk factor for dyslexia?': ('Trouble learning letters and weak sound awareness, such as trouble with rhyme, are early risk factors for dyslexia.', {
  'Strong rhyming skill at age four': 'Strong rhyming at four is not a risk factor.',
  'Early interest in picture books': 'Interest in picture books is not a risk factor.',
  'Reversing b and d at age five': 'b and d reversals at five are common and typical.',
 }),
 "At the end of a lesson, a teacher asks students to write the main idea of today's text on a card. An exit ticket like this is mainly": ("An exit ticket asking for today's main idea is formative assessment: it shows what students learned so the teacher can plan tomorrow.", {
  'Summative': 'Summative assessment comes at the end of a unit.',
  'Norm-referenced': 'An exit ticket is not compared with national norms.',
  'Diagnostic for dyslexia': 'An exit ticket does not diagnose dyslexia.',
 }),
 'How many new words should typically be taught in depth from one read-aloud?': ('Teaching about 3 to 5 words in depth from one read-aloud works better than teaching many words shallowly.', {
  'All unfamiliar words': 'Teaching every unfamiliar word is too many for depth.',
  'None at all': 'Some words should be taught to build vocabulary.',
  'Twenty or more': 'Twenty or more words cannot be taught in depth.',
 }),
 'A second-grade teacher is teaching the spelling rule for plural nouns that end in y. Which spelling shows the change y to i rule?': ('When a consonant comes before y, change y to i before adding -es: baby → babies.', {
  'Played': '"Played" keeps y because a vowel comes before it.',
  'Plays': '"Plays" keeps y because a vowel comes before it.',
  'Boys': '"Boys" keeps y because a vowel comes before it.',
 }),
 'A first grader asks why "duck" ends in "ck" but "duke" ends in "k." Which spelling rule explains the difference?': ('Use ck right after a short vowel, as in "duck." Use k after a long vowel or a consonant, as in "duke" or "milk."', {
  'Ck follows a long vowel sound': 'This reverses the rule; ck follows a short vowel.',
  "K appears only at a word's start": 'K appears in many positions, not only at the start.',
  'Ck and k spell different sounds': 'Ck and k spell the same /k/ sound.',
 }),
 'In Cornell-style or two-column notes, the left column typically holds': ('In two-column (Cornell) notes, the left column holds main ideas or questions, the right column holds details, and a summary goes at the bottom.', {
  'Drawings and doodles': 'Drawings are not the purpose of the left column.',
  'Page numbers': 'Page numbers are not the purpose of the left column.',
  'Spelling words': 'Spelling words are not the purpose of the left column.',
 }),
 'A fourth-grade class is studying figurative language in a poetry unit. A line such as Her smile was as bright as the sun is an example of': ('A simile compares two things using "like" or "as," as in "as bright as the sun."', {
  'Metaphor': 'A metaphor compares without "like" or "as."',
  'Alliteration': 'Alliteration repeats beginning sounds, which this sentence does not.',
  'Onomatopoeia': 'Onomatopoeia is a word that imitates a sound.',
 }),
 'A parent believes her child will learn to read naturally if surrounded by books. Which statement about reading development is supported by research?': ('Reading is a cultural invention, not natural like speech, so most children need explicit instruction in the alphabetic code.', {
  'Reading develops naturally like speaking, without instruction': 'Reading does not develop naturally without instruction.',
  'Only children with disabilities need phonics': 'Most children benefit from phonics, not only those with disabilities.',
  'Pictures are the best cue for unknown words': 'Pictures are unreliable cues for reading words.',
 }),
 "The 'diagnostic' principle of structured literacy means that": ('The diagnostic principle of structured literacy means teachers check learning continuously and adjust instruction based on what each student needs.', {
  "One test at the year's start": 'One test at the start of the year is not ongoing.',
  'Teaching the same to all': 'Teaching everyone the same ignores what checks show.',
  'Grading every worksheet': 'Grading worksheets is not the same as using checks to plan.',
 }),
 'Integrating information from two texts on the same topic is': ('Synthesizing means combining ideas from two or more texts into a new understanding.', {
  'Copying': 'Copying does not combine ideas.',
  'Decoding': 'Decoding is reading words, not combining ideas.',
  'Skimming text': 'Skimming gets the gist of one text quickly.',
 }),
 'A teacher suspects a second grader is reading many words from memory rather than decoding. Which assessment checks phonics knowledge without memorized words?': ('Nonsense words cannot be memorized, so reading them checks phonics knowledge directly.', {
  'A sight word reading list': 'A sight word list can be read from memory.',
  'A story retell task': 'A retell measures comprehension.',
  'A spelling test of known words': 'Known words may be spelled from memory.',
 }),
 "Which statement about the 'sight words' that skilled readers recognize instantly is most accurate?": ("In Ehri's sense, a sight word is any word a reader recognizes instantly from memory. Any word, regular or irregular, can become a sight word through orthographic mapping.", {
  'Only irregular words are sight words': 'Regular words become sight words too.',
  'Sight words are learned by shape': 'Sight words are stored by linking letters to sounds, not by shape.',
  'Sight words need no decoding': 'Decoding is how words become sight words in the first place.',
 }),
 'The best graphic organizer for a description text about sharks is': ('A description text tells about a topic and its features, so a web with the topic in the center and features around it fits best.', {
  'A timeline': 'A timeline fits sequence texts.',
  'A Venn diagram': 'A Venn diagram fits compare-and-contrast texts.',
  'A cause-effect chain': 'A cause-effect chain fits cause-and-effect texts.',
 }),
 'A teacher receives a new second grader with no reading records. Which tool helps a teacher decide where to start in a phonics scope and sequence?': ('A phonics survey shows which patterns a student has mastered and which are missing, so the teacher knows where to start in the sequence.', {
  'An attitude survey': 'An attitude survey measures motivation, not phonics.',
  'A comprehension test': 'A comprehension test does not show which patterns are known.',
  'A grade-equivalent score': 'A grade-equivalent score does not show specific phonics patterns.',
 }),
 'Headings and subheadings help readers': ('Headings and subheadings show how a text is organized, which helps readers preview content and find information.', {
  'Spell new words': 'Headings do not teach spelling.',
  'Decode new words': 'Headings do not teach decoding.',
  'Pronounce words': 'Headings do not teach pronunciation.',
 }),
 'A first grader is stuck on "branch" in a story about trees. The picture shows a bird on a tree limb. Which prompt best builds decoding?': ('Prompts should direct attention to the letters. Having the student blend "br" and "anch" builds decoding, while the picture only invites a guess like "limb."', {
  'What does the picture show? Say that word.': 'Picture prompts encourage guessing, which may give the wrong word.',
  'What word would make sense here?': 'Asking what makes sense encourages guessing.',
  'Skip it and read to the end of the page.': 'Skipping the word gives no decoding practice.',
 }),
 'For an English learner, which vocabulary support is most effective?': ('English learners learn words faster with visuals, cognates and structured talk that uses the words in context.', {
  'English-only definitions': 'English-only definitions are hard to understand for learners.',
  'Waiting until they are fluent': 'Waiting until fluency delays vocabulary growth.',
  'Copying words from a list': 'Copying words is passive and weak.',
 }),
 'A first-grade teacher wants families to support decoding practice at home. The best suggestion is': ('Home practice should match classroom strategies: reading a decodable book aloud, sounding out unknown words and praising effort.', {
  'Have the child guess words from pictures': 'Guessing from pictures is an unreliable habit.',
  'Avoid reading at home': 'Reading at home gives valuable practice.',
  'Only quiz spelling': 'Spelling quizzes alone do not practice decoding.',
 }),
 "'What is the last sound in 'dog'?' assesses phoneme": ('Naming the sound in a given position, such as the last sound in "dog," is phoneme isolation.', {
  'Deletion': 'Deletion removes a sound from a word.',
  'Blending': 'Blending joins sounds into a word.',
  'Categorization': 'Categorization finds the word with the odd sound.',
 }),
 'A second-grade teacher teaches open syllables with words from a story about machines. Which syllable division is correct for robot?': ('With one consonant between vowels, try V/CV first, which makes an open first syllable with a long vowel: ro/bot.', {
  'rob-ot': '"Rob-ot" closes the first syllable; the usual first try for V/CV is ro-bot.',
  'r-obot': 'A single consonant cannot be a syllable.',
  'robo-t': 'A lone consonant at the end cannot be a syllable.',
 }),
 'Which of the following is the best example of explicit instruction?': ('Explicit instruction follows "I do, we do, you do": the teacher models, students practice with guidance and feedback, then work independently.', {
  'Students discover the skill alone': 'Discovering a skill alone is not explicit instruction.',
  'A lecture with no practice': 'A lecture without practice skips the "we do" and "you do" steps.',
  'A worksheet with no teaching': 'A worksheet without teaching skips modeling.',
 }),
 'A kindergarten teacher pauses a read-aloud and asks, "What do you think will happen next, and why?" Which comprehension skills does this build?': ('Asking what will happen next and why builds predicting and inferring, because students use clues and their knowledge to reason.', {
  'Phonics skills': 'The question does not involve phonics.',
  'Spelling skills': 'The question does not involve spelling.',
  'Letter formation skills': 'The question does not involve letter formation.',
 }),
 'Dyslexia is best described as': ('The International Dyslexia Association defines dyslexia as a neurobiological specific learning disability marked by trouble with accurate or fluent word recognition and poor spelling and decoding.', {
  'A vision problem, treated with colored lenses': 'Dyslexia is not a vision problem, and colored lenses lack evidence.',
  'A sign of low intelligence or poor teaching': 'Dyslexia occurs at all intelligence levels and is not caused by poor teaching.',
  'A problem that children simply outgrow': 'Dyslexia is lifelong, though instruction helps.',
 }),
 'A first-grade teacher is building a word sort for vowels followed by r. Which word contains an r-controlled vowel?': ('In an r-controlled vowel, the r after the vowel changes its sound. In "car," the a and r make /ar/.', {
  'Rain': 'The r in "rain" comes before the vowel, so it does not control it.',
  'Run': 'The r in "run" comes before the vowel.',
  'Ripe': 'The r in "ripe" comes before the vowel.',
 }),
 'A fable is a short story that': ("A fable is a short story, often with animal characters, that teaches a moral, as in Aesop's fables.", {
  'Is always a true story': 'Fables are fiction, not true stories.',
  'Explains a science process': 'Fables teach morals, not science processes.',
  'Is a long rhyming poem': 'Fables are short stories, not long rhyming poems.',
 }),
 'Context clues are': ('Context clues are helpful but sometimes misleading, because many contexts give little information. Students should check meanings with word parts or a reference.', {
  'Always reliable for meaning': 'Context does not always give the meaning.',
  'Useless for readers': 'Context is useful, though not always enough.',
  'Only found in poetry': 'Context clues appear in all kinds of text.',
 }),
 'A first-grade teacher is teaching the three sounds of the -ed ending. The -ed ending in jumped is pronounced': ('After an unvoiced sound such as /p/, the -ed ending says /t/, as in "jumped."', {
  '/ed/': '/ed/ follows t or d, as in "wanted."',
  '/d/': '/d/ follows voiced sounds, as in "played."',
  'Silent': 'The ending is pronounced.',
 }),
 'A school adopts curriculum-based measurement for progress monitoring. Curriculum-based measurement (CBM) is characterized by': ('Curriculum-based measurement uses brief, standardized, timed probes, such as one-minute oral reading, that are sensitive to small gains.', {
  'Long, untimed tests': 'CBM is brief and timed, not long and untimed.',
  'Teacher-made worksheets only': 'CBM uses standardized probes, not only teacher-made worksheets.',
  'Annual administration': 'CBM is given often, not once a year.',
 }),
 "How many phonemes are in 'box'?": ('"Box" has four phonemes: /b/ /o/ /k/ /s/. The letter x represents two sounds.', {
  'Three': 'Three misses that x stands for two sounds.',
  'Two': 'Two is far too few sounds.',
  'Five': 'Five counts more sounds than the word has.',
 }),
 'A preschool teacher plans activities to build early phonological awareness. Which of these is a syllable-level task?': ('Clapping the parts of "dinosaur" (di-no-saur) works at the syllable level.', {
  'Blending /k/ /a/ /t/': 'Blending /k/ /a/ /t/ is phoneme blending.',
  "Deleting /s/ from 'stop'": 'Deleting /s/ from "stop" is phoneme deletion.',
  "Isolating the vowel in 'map'": 'Isolating the vowel in "map" is phoneme isolation.',
 }),
 'A first-grade teacher meets with small reading groups while the rest of the class works on its own. During small-group instruction, what are the other students doing in a well-managed classroom?': ('While the teacher works with a small group, other students should do meaningful practice tied to taught skills, such as decodable reading, word sorts or writing about reading.', {
  'Waiting quietly': 'Waiting quietly wastes learning time.',
  'Unrelated games': 'Unrelated games do not reinforce instruction.',
  'Nothing': 'Doing nothing wastes learning time.',
 }),
 'A teacher pairs each new phonics pattern with a sentence dictation and a decodable passage. This mainly supports': ('Using a new pattern in dictation (writing) and a decodable passage (reading) helps it transfer from isolated words to real text.', {
  'Memorizing words': 'The goal is applying patterns, not memorizing words.',
  'Spelling speed only': 'Dictation supports transfer, not just spelling speed.',
  'Handwriting practice': 'Handwriting is not the main goal.',
 }),
 "The 'Matthew effect' in reading describes how": ('The Matthew effect, described by Stanovich, is the pattern in which strong readers read more and grow faster while weak readers fall further behind.', {
  'All students progress at the same rate': 'The effect describes widening gaps, not equal growth.',
  'Vocabulary is fixed at birth': 'Vocabulary grows with reading; it is not fixed.',
  'Older students read less overall': 'The effect is about widening gaps, not how much older students read.',
 }),
 'A district compares two reading screeners before choosing one. Classification accuracy of a screener refers to': ('Classification accuracy is how well a screener correctly identifies students who are and are not at risk, keeping false positives and false negatives low.', {
  'How quickly it is given': 'Speed of giving the test is not classification accuracy.',
  'Its length': 'Length is not classification accuracy.',
  'Its cost': 'Cost is not classification accuracy.',
 }),
 'The National Reading Panel concluded that encouraging independent silent reading alone': ('The National Reading Panel found too little evidence that encouraging independent silent reading by itself improves fluency. Guided repeated oral reading had strong support.', {
  'Was the best fluency method': 'The Panel did not find silent reading to be the best method.',
  'Replaced repeated reading': 'The Panel did not find it could replace repeated reading.',
  'Harmed fluency badly': 'The Panel did not find it harmful; it found too little evidence.',
 }),
 'A first grader keeps reading "was" as "saw" in every story. What is the best response?': ('A stubborn reversal like "was" for "saw" is fixed by explicitly mapping each sound to its letter in order, then practicing the word in context.', {
  'Tell the student to slow down only': 'Slowing down alone does not fix the mapping.',
  'Ignore it; it will fix itself': 'Ignoring it lets the error become habit.',
  'Refer for a vision exam': 'Reversals like this are not a vision problem.',
 }),
 'Which statement about the relationship between fluency and comprehension is accurate?': ('Fluency is necessary but not sufficient for comprehension. A fluent reader may still lack the vocabulary or knowledge needed to understand.', {
  'Unrelated to comprehension': 'Fluency and comprehension are closely related.',
  'The same as comprehension': 'Fluency is not the same as comprehension.',
  'Sufficient on its own': 'Fluency alone is not enough for comprehension.',
 }),
 'Personification is': ('Personification gives human traits to nonhuman things, as in "the wind whispered."', {
  'Comparing with like or as': 'Comparing with "like" or "as" is a simile.',
  'Exaggeration for effect': 'Exaggeration for effect is hyperbole.',
  'Repeating initial sounds': 'Repeating initial sounds is alliteration.',
 }),
 "A first-grade teacher sorts high-frequency words into those that can be decoded and those that can't. Which word is a permanently irregular word for beginning readers?": ('"Of" is permanently irregular for beginning readers: the o says /u/ and the f says /v/, which phonics rules do not predict.', {
  'Cat': '"Cat" is a decodable CVC word.',
  'Sun': '"Sun" is a decodable CVC word.',
  'Dog': '"Dog" is a decodable CVC word.',
 }),
 'Which describes a think-aloud?': ('In a think-aloud, the teacher says her thinking out loud while reading, which makes invisible comprehension processes visible to students.', {
  'Students read silently': 'Reading silently is not a think-aloud.',
  'A spelling activity': 'A think-aloud is not a spelling activity.',
  'A timed test': 'A think-aloud is not a test.',
 }),
 'Which is a word-learning strategy students can use independently?': ('Students can learn words on their own by using context, word parts (prefixes, roots, suffixes) and references like dictionaries.', {
  'Asking the teacher every time': 'Asking the teacher every time is not independent.',
  'Skipping all unknown words': 'Skipping all unknown words is not a strategy for learning them.',
  'Memorizing word lists': 'Memorizing lists is not a strategy for new words met while reading.',
 }),
 'Expressive vocabulary refers to words a person': ('Expressive vocabulary is the words a person can use in speech or writing. It is usually smaller than receptive vocabulary.', {
  'Understands when heard': 'Words understood when heard are receptive vocabulary.',
  'Can spell correctly': 'Spelling is a different skill.',
  'Can decode': 'Decoding is a different skill.',
 }),
 "A school's reading intervention isn't working, and the coach checks how it is being delivered. Fidelity of implementation means": ('Fidelity of implementation means the intervention is delivered as designed: the right time, frequency and procedures. Without it, a team cannot judge whether a student is responding.', {
  'Teachers change programs daily': 'Changing programs daily breaks fidelity.',
  'Students like the program': 'Student liking is not fidelity.',
  'Testing is skipped': "Skipping tests breaks the program's design.",
 }),
 'Which is an example of historical fiction?': ('Historical fiction places invented characters and events in a real historical setting, such as an invented story set during the Civil War.', {
  'A biography of Lincoln': 'A biography of Lincoln is nonfiction.',
  'A textbook chapter': 'A textbook chapter is nonfiction.',
  'A fairy tale': 'A fairy tale is not set in a real historical period.',
 }),
 'An English learner confuses ship and sheep, and the teacher plans a listening lesson. Which pair is a minimal pair?': ('A minimal pair is two words that differ by only one phoneme. "Ship" and "sheep" differ only in the vowel.', {
  'Cat and dog': '"Cat" and "dog" differ by every sound.',
  'Run and running': '"Run" and "running" differ by a suffix.',
  'Blue and blew': '"Blue" and "blew" are homophones with the same sounds.',
 }),
 'A second-grade teacher is teaching closed syllables with two-syllable words. Which word has two closed syllables?': ('A closed syllable ends in a consonant and has a short vowel. "Rabbit" divides rab-bit, and both syllables are closed.', {
  'Pilot': '"Pi" in "pilot" is an open syllable.',
  'Paper': '"Pa" in "paper" is an open syllable.',
  'Music': '"Mu" in "music" is an open syllable.',
 }),
 "Which syllable division pattern applies to 'napkin'?": ('Two consonants between vowels usually divide between them (VC/CV): nap/kin.', {
  'V/CV (na-pkin)': '"Pk" cannot begin a syllable in English.',
  'VC/V': 'The word has two consonants between vowels, not one.',
  'Consonant-le': 'There is no -le ending.',
 }),
 'Why should phonics and spelling be taught together?': ('Spelling (encoding) and reading (decoding) rely on the same sound-letter knowledge. Spelling needs every link, so practicing it reinforces orthographic mapping.', {
  'Spelling is easier than reading': 'Spelling is usually harder than reading, not easier.',
  'They use different sound systems': 'Phonics and spelling use the same sound system.',
  'It saves time in the day': 'They are taught together because they reinforce each other.',
 }),
 'A school wants to know whether its new reading curriculum is working for all students. The best data source is': ('To judge a curriculum, the school needs system-level data: screening data for all students across the year, compared with earlier years and broken out by group.', {
  "One student's running record": "One student's running record cannot show how a program works for all.",
  'Teacher opinion only': 'Opinion alone is not data.',
  'Attendance': 'Attendance does not measure reading.',
 }),
 'A teacher has 20 minutes for Tier 2 phonics with four students. Which lesson sequence is most effective?': ('An effective Tier 2 phonics lesson includes review, explicit teaching of a pattern, blending and word building, reading words and a decodable text, and dictation.', {
  'Twenty minutes of silent reading': 'Silent reading does not teach phonics patterns.',
  'Worksheet only': 'A worksheet alone gives no explicit teaching.',
  'Game unrelated to the pattern': 'A game unrelated to the pattern wastes the time.',
 }),
 "In Kintsch's construction-integration model, the situation model is": ("In Kintsch's construction-integration model, the situation model is the reader's integrated understanding, built by combining the text with background knowledge.", {
  'The exact words of the text': 'The exact words are the surface code.',
  'The spelling of the text': 'Spelling is not part of the comprehension model.',
  "The author's own outline": "The situation model is the reader's, not the author's outline.",
 }),
 'Word consciousness refers to': ('Word consciousness is an interest in and awareness of words: noticing new words, enjoying word play and using words well. It supports vocabulary growth.', {
  'Knowing all words': 'No one knows all words; word consciousness is about interest.',
  'Phonemic awareness': 'Phonemic awareness is about speech sounds, not word meanings.',
  'Spelling accuracy': 'Spelling accuracy is a different skill.',
 }),
 'A fourth-grade class is studying figurative language in poetry and song lyrics. Which example is figurative language?': ('"Time is a thief" is figurative language: a metaphor comparing time to a thief because it takes things from us.', {
  'The sun rose at six': '"The sun rose at six" is literal.',
  'She has a red hat': '"She has a red hat" is literal.',
  'The dog barked': '"The dog barked" is literal.',
 }),
 'A parent worries because her five-year-old writes "b" for "d." She asks the teacher about letter reversals. Which statement is accurate?': ('Letter reversals such as b and d are common in young children and usually decline as they learn letters. Reversals alone do not diagnose dyslexia.', {
  'A sure sign of dyslexia': 'Reversals alone are not a sure sign of dyslexia.',
  'Caused by vision problems': 'Reversals are not caused by vision problems.',
  'Never seen after age four': 'Reversals are common well after age four.',
 }),
 'When should phonemic awareness instruction generally include letters?': ('Once children know some letter sounds, adding letters to phonemic awareness activities strengthens both phonemic awareness and phonics.', {
  'After students can read fluently': 'Waiting until fluent reading is too late to help.',
  'Kept separate from letters through grade 2': 'Keeping letters out through grade 2 misses the benefit of combining them.',
  'Starting in third grade, with spelling': 'Third grade is too late to start.',
 }),
 'A kindergartner can produce rhymes and clap syllables but cannot segment "sun" into /s/ /u/ /n/. What should the teacher provide?': ('She can rhyme and clap syllables, so she is ready for phoneme-level work. Explicit blending and segmenting of phonemes, starting with continuous sounds like /s/, fits her need.', {
  'More rhyming and syllable clapping': 'She can already rhyme and clap syllables.',
  'Letter-name flashcards': 'Letter names do not teach phoneme segmentation.',
  'Chapter-book read-alouds only': 'Read-alouds alone do not teach segmenting.',
 }),
 'A first grader reads "sop" for "stop" and "fag" for "flag." His vowels and final sounds are correct. What instruction does he need?': ('He drops the second consonant of each blend (st, fl), so he needs instruction in initial consonant blends.', {
  'Vowel teams': 'No vowel teams are involved.',
  'Final digraphs': 'The errors are at the start of words, not final digraphs.',
  'R-controlled vowels': 'No r-controlled vowels are involved.',
 }),
 'A first-grade teacher is teaching two letters that spell one sound. Which word contains a consonant digraph?': ('A consonant digraph is two letters that spell one sound. In "phone," ph spells /f/.', {
  'Stop': 'In "stop," st is a blend; both sounds are heard.',
  'Grin': 'In "grin," gr is a blend; both sounds are heard.',
  'Blast': 'In "blast," bl and st are blends; each sound is heard.',
 }),
 'A first grader has not responded to Tier 2 reading intervention after a full cycle. Tier 3 intervention is characterized by': ('Tier 3 is the most intensive level: smaller groups or one-to-one, more time, more explicit instruction and more frequent progress monitoring.', {
  'Less time than Tier 2': 'Tier 3 has more time than Tier 2, not less.',
  'Only reading for fun': 'Tier 3 is intensive instruction, not leisure reading.',
  'Only computer programs': 'Tier 3 is teacher-led instruction, not only computer programs.',
 }),
 'Assessing prosody is often done with': ('Prosody is usually assessed with a rating scale that describes phrasing, smoothness, pace and expression.', {
  'A spelling test': 'A spelling test does not measure how reading sounds.',
  'A WCPM count alone': 'WCPM measures rate and accuracy, not expression.',
  'A nonsense-word test': 'Nonsense words have no phrasing or expression.',
 }),
 'A dictation routine in phonics lessons typically asks students to': ('In dictation, the teacher says words or sentences and students spell them, applying the new pattern in writing.', {
  'Copy a passage from a book': 'Copying from a book is not dictation.',
  'Draw a picture of words': 'Drawing pictures is not dictation.',
  'Read a story aloud': 'Reading aloud is not dictation.',
 }),
 "A reading specialist uses running records to analyze students' oral reading. Running records were originally developed by": ("Marie Clay developed running records as part of her work on early reading, to record a child's oral reading errors and self-corrections.", {
  'Jean Piaget': 'Piaget studied cognitive development.',
  'Louisa Moats': 'Louisa Moats writes on language and spelling instruction.',
  'Linnea Ehri': 'Linnea Ehri developed the phases of word reading.',
 }),
 'Most vocabulary growth after the early grades comes from': ('Students learn thousands of words a year, far more than can be taught directly. Most growth after the early grades comes from wide reading plus some explicit teaching.', {
  'Explicit instruction alone': 'Explicit teaching alone can cover only a few hundred words a year.',
  'Watching television shows': 'Television is not the main source of academic vocabulary.',
  'Weekly spelling tests': 'Spelling tests do not build vocabulary much.',
 }),
 'A first-grade teacher wants to check during the lesson whether students learned the new vowel pattern. Which is an example of formative assessment in a phonics lesson?': ('Formative assessment happens during learning. Having students read and spell words with the new pattern on whiteboards lets the teacher see errors and adjust right away.', {
  'A state test': 'A state test is summative.',
  'A report card grade': 'A report card grade summarizes, not informs, the lesson.',
  'A yearly screener': 'A yearly screener is not a lesson check.',
 }),
 'A kindergarten teacher hands out cards with Elkonin boxes and counters. What are Elkonin boxes mainly used for?': ('Elkonin boxes help students segment words into phonemes: they push a marker into a box for each sound, making sounds concrete.', {
  'Count syllables in words': 'Elkonin boxes are mainly for phonemes, not syllables.',
  'Learn letter names': 'They do not teach letter names.',
  'Copy words neatly': 'They are not for copying words.',
 }),
 "An advanced first-grade reader has mastered the grade's phonics patterns. The teacher should": ('An advanced reader should be assessed to confirm mastery, then moved faster through the sequence with complex texts and deeper discussion.', {
  'Keep the student on the same lessons': 'Repeating mastered lessons wastes learning time.',
  'Give busywork': 'Busywork gives no real challenge.',
  'Have the student tutor others all day': 'Tutoring others all day is not instruction for the advanced student.',
 }),
 'Dyslexia typically results from a deficit in': ("The International Dyslexia Association's definition says dyslexia typically results from a deficit in the phonological component of language.", {
  'Vision': 'Dyslexia is not a vision problem.',
  'Intelligence': 'Dyslexia occurs at all intelligence levels.',
  'Motivation': 'Dyslexia is not caused by low motivation.',
 }),
 'A literature circle typically involves': ('In a literature circle, a small group reads one book and holds student-led discussions, often with rotating roles.', {
  'A whole-class lecture': 'A whole-class lecture is not a literature circle.',
  'Silent reading alone': 'Silent reading alone has no discussion.',
  'Phonics drills in pairs': 'Phonics drills are not literature circles.',
 }),
 'A first grader reads cap for cape and pin for pine during a running record. The pattern to teach is': ('The student ignores the final e that makes the vowel long, so the pattern to teach is VCe (silent e).', {
  'R-controlled vowels': 'No r follows the vowel.',
  'Consonant blends': 'No consonant blends are involved.',
  'Diphthongs': 'No diphthongs are involved.',
 }),
 'A second-grade teacher is teaching letter groups that spell one sound. Which word contains a three-letter grapheme?': ('A grapheme is a letter or group of letters that spells one phoneme. In "night," igh is a three-letter grapheme for long i.', {
  'Stop': 'Each letter in "stop" is its own grapheme.',
  'Chip': '"Ch" in "chip" is a two-letter grapheme.',
  'Bed': 'Each letter in "bed" is its own grapheme.',
 }),
 "A second grader retells a story's beginning, middle and end. She leaves out the problem the characters had to solve. What should the teacher teach next?": ("The problem drives a story's plot, so the teacher should teach students to identify the central problem. A story map can help.", {
  'Decoding': 'Nothing suggests a decoding problem.',
  'Spelling': 'Spelling is unrelated to her retell.',
  'Reading fluency': 'Fluency is unrelated to missing the problem.',
 }),
 'A school schedules extra reading time for students below benchmark. Tier 2 reading instruction is': ('Tier 2 is supplemental, targeted small-group instruction given in addition to core (Tier 1) instruction.', {
  'A replacement for core instruction': 'Tier 2 adds to core instruction; it does not replace it.',
  'Whole-class instruction': 'Whole-class teaching is Tier 1.',
  'Always special education': 'Tier 2 is not special education.',
 }),
 'A third-grade class finishes a novel. The teacher wants to check whether students understood how the main character changed. Which question does that best?': ('Asking how and why the character changed requires students to synthesize events across the whole story.', {
  "What is the character's favorite food?": 'A favorite food is a trivial detail.',
  "What color is the character's coat?": 'A coat color is a trivial detail.',
  'How many pages long is the book?': 'Page count does not check comprehension.',
 }),
 "A teacher wants to know if her whole class understood today's lesson on text structure. The most efficient check is": ("An exit ticket asking students to name a passage's structure and a signal word gives quick data on the whole class.", {
  'A standardized test': 'A standardized test takes too long for a daily check.',
  'Waiting for the state test': "The state test comes too late to guide tomorrow's lesson.",
  'Individual IRIs': 'Individual IRIs take far too long for a whole class.',
 }),
 "Which sentence uses 'table' in its academic meaning?": ('In content areas, a table is an organized display of data, as in "Look at the data in the table on page 4."', {
  'Please set the table for dinner tonight.': 'Setting the table uses the everyday meaning.',
  'We sat together at the big table.': 'Sitting at a table uses the everyday meaning.',
  'The table in the kitchen is wooden.': 'A kitchen table uses the everyday meaning.',
 }),
 'Fifth graders reading a primary source about a historical event first ask who wrote it, when and why. This is': ('Sourcing means asking who wrote a document, when and why before reading it. It is a key practice for reading history.', {
  'Predicting': 'Predicting is guessing what will happen next.',
  'Summarizing': 'Summarizing is restating main ideas.',
  'Visualizing': 'Visualizing is making mental images.',
 }),
 "A teacher meets with families of English learners about supporting literacy at home. Which home-school practice best supports English learners' literacy?": ('Reading and talking with children in the home language builds language and knowledge that transfer to English literacy.', {
  'Telling families to speak only English': 'Home language use supports, not hinders, English learning.',
  'Sending only English worksheets': 'Home-language materials and talk help.',
  'Discouraging family involvement': "Family involvement helps children's literacy.",
 }),
 "A student's phonics survey shows mastery through digraphs, gaps beginning at blends. Instruction should start with": ('The survey shows mastery through digraphs and gaps beginning at blends, so instruction should start at the first unmastered category: consonant blends.', {
  'Short vowels': 'Short vowels are already mastered.',
  'Vowel teams': 'Vowel teams come after blends.',
  'Multisyllable words': 'Multisyllable words are too advanced for now.',
 }),
 'A kindergartner points to each word while the teacher reads, but runs out of words before the sentence ends. What skill is still developing?': ('Pointing to each word as it is read, and staying matched, is the concept of word in print. Running out of words means she is not yet matching spoken words to printed ones.', {
  'Phoneme blending': 'Phoneme blending is a different skill.',
  'Reading fluency': 'She is not reading yet, so fluency is not the issue.',
  'Letter-name knowledge': 'Letter names are not the issue.',
 }),
 "A reading coach explains how the strands of Scarborough's Reading Rope develop over time. In the rope, the language comprehension strands become increasingly": ("In Scarborough's Reading Rope, word recognition strands become increasingly automatic, while language comprehension strands become increasingly strategic.", {
  'Automatic': 'Word recognition strands become automatic; language comprehension strands become strategic.',
  'Phonological': 'Phonological awareness is a word recognition strand.',
  'Irrelevant': 'All the strands stay important.',
 }),
 "A school's reading team compares a second grader's winter WCPM to published oral reading fluency norms. What are these norms used for?": ('Published oral reading fluency norms, such as Hasbrouck and Tindal, show percentiles by grade and season, so teachers can compare a student with peers.', {
  'Diagnose dyslexia': 'Fluency norms cannot diagnose dyslexia.',
  'Measure vocabulary': 'Fluency norms do not measure vocabulary.',
  'Grade report cards': 'Fluency norms are not for report card grades.',
 }),
 'Semantic mapping helps students': ('Semantic mapping links a word to related ideas and words, building networks of meaning.', {
  'Decode the word faster': 'Mapping is about meaning, not decoding speed.',
  'Spell the word': 'Mapping is about meaning, not spelling.',
  'Read it faster': 'Mapping is about meaning, not reading speed.',
 }),
 'Phonological awareness instruction for English learners should': ('Phonological awareness transfers across languages. With English learners, use familiar words and explicitly teach English sounds that differ from the home language.', {
  'Use only English-only nonsense words': 'Nonsense words alone give learners less to connect to.',
  'Wait until they are fluent': 'Waiting delays learning.',
  'Skip phonological work entirely': 'Phonological awareness work is still needed.',
 }),
 'A third grader identified as gifted in reading makes many spelling errors in her writing. The teacher should': ('An uneven profile needs both challenge and support: assess spelling patterns, teach to the gaps and keep challenge in comprehension.', {
  'Ignore spelling because the student is gifted': 'Spelling still matters for gifted readers.',
  'Lower comprehension expectations': 'Comprehension challenge should stay high.',
  'Remove the student from reading class': 'Removing the student is not help.',
 }),
 'A first-grade teacher asks students which word ends with the same sound as "laugh." Which word should they choose?': ('"Laugh" ends with /f/, spelled gh. "Calf" also ends with /f/.', {
  'Lamp': '"Lamp" ends with /p/.',
  'Light': '"Light" ends with /t/.',
  'Lamb': '"Lamb" ends with /m/; the b is silent.',
 }),
 'A first grader spells "boat" as "bot" and "rain" as "ran." The teacher looks at the pattern. What does it show?': ('Spelling long vowels with single letters ("bot," "ran") is typical before children learn vowel team spellings like oa and ai.', {
  'Cannot hear any sounds': 'He hears the sounds; he just lacks the vowel team spellings.',
  'Has a vision problem': 'Nothing suggests a vision problem.',
  'Needs letter-name work': 'Letter names are not the issue.',
 }),
 'A school adopts a multi-tiered system of support for reading in kindergarten through grade 3. In MTSS, Tier 1 refers to': ('In MTSS, Tier 1 is high-quality core instruction that all students receive.', {
  'Special education': 'Special education is not Tier 1.',
  'Intensive one-to-one tutoring': 'One-to-one tutoring is intensive Tier 3 support.',
  'Summer school': 'Summer school is not a tier.',
 }),
 'A second-grade teacher is teaching the two sounds of g with a word sort. Which word contains a soft g?': ('The letter g often says /j/ (soft g) before e, i or y, as in "giant."', {
  'Gate': '"Gate" has a hard g before a.',
  'Go': '"Go" has a hard g before o.',
  'Gum': '"Gum" has a hard g before u.',
 }),
 'A kindergartner spells ship as sip and bed as bad in his journal. Which spelling stage is most likely?': ('Letter name-alphabetic spellers spell sounds with single letters and confuse short vowels and digraphs, as in "sip" for "ship" and "bad" for "bed."', {
  'Emergent': 'Emergent spellers represent few sounds correctly.',
  'Within word pattern': 'Within word pattern spellers have mastered short vowels and digraphs.',
  'Derivational relations': 'Derivational relations is a much later stage.',
 }),
 "Turning headings into questions before reading (for example, 'How Do Owls Hunt?') helps students": ('Turning headings into questions sets a purpose for reading the section, a step in SQ3R-type study strategies.', {
  'Skip the section': 'The question guides reading; it does not skip the section.',
  'Memorize the heading': 'The goal is to read for an answer, not memorize the heading.',
  'Decode faster': 'The strategy supports comprehension, not decoding speed.',
 }),
 "Which practice best develops young children's oral language?": ("Read-alouds with rich talk, such as dialogic reading and back-and-forth conversation, build young children's vocabulary and language structures.", {
  'Worksheets on letters': 'Letter worksheets do not build oral language.',
  'Silent independent work': 'Silent work involves no talk.',
  'Flashcards of words': 'Flashcards give limited language practice.',
 }),
 'A student has not progressed in an intervention, and the team plans a more individualized approach. Data-based individualization means': ("Data-based individualization uses progress-monitoring and diagnostic data to adjust a student's intervention step by step.", {
  'Giving everyone the same program': 'Giving everyone the same program is not individualized.',
  'Grading individually': 'It is about instruction, not grading.',
  'Choosing books by interest only': 'Interest alone is not data for adjusting intervention.',
 }),
 'A fourth-grade teacher plans lessons on prefixes, roots and suffixes. Morphology is the study of': ('Morphology is the study of meaningful word parts: roots, prefixes and suffixes.', {
  'Sounds': 'The study of sounds is phonology.',
  'Social language use': 'Social language use is pragmatics.',
  'Sentence structure': 'Sentence structure is syntax.',
 }),
 'A first-grade teacher is about to introduce the irregular high-frequency word "said." Which is the best way to introduce it?': ('Even irregular words should be mapped: say "said," segment its sounds and link each to letters, noting the irregular "ai" for /e/.', {
  'Flash it until it is memorized by shape': 'Memorizing by shape is weak and unreliable.',
  'Have students guess it from pictures': 'Guessing from pictures is not mapping.',
  "Tell students it can't be sounded out": 'Most of "said" can be sounded out; only one part is irregular.',
 }),
 'A grapheme is': ('A grapheme is a letter or group of letters that represents one phoneme, such as t, sh or igh.', {
  'A syllable with one vowel': 'A syllable is a unit with one vowel sound.',
  'A unit of meaning': 'A unit of meaning is a morpheme.',
  'A single speech sound': 'A single speech sound is a phoneme.',
 }),
 'A school asks teachers to plan reading lessons that all students can access from the start. Universal Design for Learning (UDL) in reading instruction means': ('Universal Design for Learning plans lessons from the start with multiple means of engagement, representation and expression, so they work for a wide range of learners.', {
  'Lowering standards': 'UDL keeps standards high.',
  'Teaching only one way': 'UDL offers many ways to learn, not one.',
  'Only using technology': 'UDL uses many tools, not only technology.',
 }),
 'Oral language is foundational for reading because': ('Oral language skills, such as vocabulary and understanding sentences, carry over to reading. In the Simple View, language comprehension is half of reading comprehension.', {
  'It replaces phonics lessons': 'Oral language supports reading; it does not replace phonics.',
  'It speeds handwriting': 'Oral language is not linked to handwriting speed.',
  'It has no link to reading': 'Oral language is closely linked to reading comprehension.',
 }),
 'The National Reading Panel found that comprehension strategy instruction is most effective when': ('The National Reading Panel found strong support for teaching several comprehension strategies that students learn to use flexibly, such as in reciprocal teaching.', {
  'One strategy taught at a time only': 'Multiple-strategy instruction was more effective than one strategy at a time.',
  'Strategies never named for students': 'Strategies should be named and explicitly taught.',
  'Students pick strategies with no teaching': 'Students need explicit teaching, not free choice without instruction.',
 }),
 "Why is the 'g' in 'sign' silent but pronounced in 'signal'?": ('English spelling is morphophonemic: it keeps related words looking alike to show meaning. The g in "sign" is kept because it is heard in "signal" and "signature."', {
  'The g is a printing error': 'The g is not an error; it shows the meaning link.',
  "All g's are silent at the end": 'Many words end in a pronounced g, such as "dog."',
  'Sign comes from French only': 'Word origin alone does not explain it; the meaning link does.',
 }),
 'A kindergarten teacher plans a short screener for the first weeks of school. Which skill is most appropriate to screen at the beginning of kindergarten?': ('At kindergarten entry, screeners measure early precursors such as letter naming and phonological awareness, like naming the first sound in a word.', {
  'Oral reading fluency in passages': 'Passage fluency is too advanced at kindergarten entry.',
  'Reading comprehension of chapter books': 'Chapter book comprehension is far too advanced.',
  'Spelling multisyllable words': 'Multisyllable spelling is far too advanced.',
 }),
 'A first-grade teacher tells students, "If you can read \'cake,\' you can read \'lake\' and \'snake.\'" What does analogy-based phonics teach students to do?': ('Analogy-based phonics teaches students to use known word parts, such as -ake, to read new words like "lake" and "snake." It works best once students can decode letter by letter.', {
  'Memorize each word as a whole': 'Analogy phonics uses shared parts, not whole-word memory.',
  'Sound out letter by letter': 'Sounding out letter by letter is synthetic phonics.',
  'Guess from pictures': 'Guessing from pictures is not phonics.',
 }),
 'A fifth grader can find facts in an informational text. He cannot explain how the facts connect. What does he most need?': ('He finds facts but cannot connect them, so he needs to learn text structure and how to identify main ideas.', {
  'Decoding words': 'Finding facts shows he can decode.',
  'Handwriting skills': 'Handwriting is unrelated.',
  'Spelling words': 'Spelling is unrelated.',
 }),
 'A second grader reads unhappy as happy and rewrite as write. The student needs instruction in': ('He drops "un-" and "re-," so he needs instruction in prefixes and their meanings.', {
  'Short vowels': 'His vowels are read correctly.',
  'Suffixes': 'The missing parts are at the start of the word, not the end.',
  'Digraphs': 'No digraphs are misread.',
 }),
 'Robust vocabulary instruction includes': ('Robust vocabulary instruction (Beck and colleagues) uses student-friendly explanations, examples and many varied uses of each word over time.', {
  'Looking up words in a dictionary': 'Looking up dictionary definitions is weak alone.',
  'A single exposure to each new word': 'One exposure is far too few.',
  'Memorizing spellings and nothing else': 'Spelling alone does not build meaning.',
 }),
 'A fourth grader looks up "bank" in a dictionary and copies the first meaning, which doesn\'t fit the sentence. What is the best way to teach dictionary use?': ('Many words have several meanings. Students should be taught to read all the meanings and pick the one that fits the sentence.', {
  'Copy the first definition listed': 'The first definition is often not the right one.',
  'Avoid dictionaries entirely': 'Dictionaries are useful tools when used well.',
  'Use picture dictionaries only': 'Picture dictionaries are too limited for fourth grade.',
 }),
 'Story grammar instruction is particularly helpful for': ('Story grammar instruction teaches the parts of a story (characters, setting, problem, events, resolution). It especially helps students whose retells are random lists of events.', {
  'Fluent, advanced readers only': 'The main target is students who struggle to organize stories.',
  'Informational texts': 'Story grammar is for narratives, not informational texts.',
  'Spelling practice': 'Story grammar is about comprehension, not spelling.',
 }),
 'Encoding refers to': ('Encoding is spelling: turning sounds into letters. Decoding is reading: turning letters into sounds.', {
  'Reading letters as sounds': 'Reading letters as sounds is decoding.',
  'Writing neatly': 'Neat writing is handwriting, not encoding.',
  'Learning meanings': 'Learning meanings is vocabulary.',
 }),
 'A second-grade teacher has many English learners in her class. For English learners, oral language development should be': ('Oral language for English learners should be built every day, with structured chances to talk about texts using academic language. The What Works Clearinghouse guide recommends integrating oral and written language.', {
  'Delayed until reading is mastered': 'Talk supports reading from the start; it should not wait.',
  'Taught only by ESL teachers': 'All teachers share responsibility for language development.',
  'Avoided': 'Oral language practice is essential.',
 }),
 'A third grader reads "pumpkin" slowly: "pump... pumpk... pumpkin." He reads one-syllable words easily. What support fits best?': ('He reads one-syllable words easily, so he needs a strategy for longer words: teach VC/CV division (pump/kin), read each syllable, then blend.', {
  'Teach him to guess long words from the pictures': 'Guessing from pictures does not build decoding.',
  'Have him memorize long words as whole shapes': 'Memorizing whole shapes does not work for new long words.',
  'Give him only one-syllable texts to read': 'Avoiding long words leaves the gap.',
 }),
 "Writing frames such as 'One similarity is ___. One difference is ___.' are most helpful for": ('Writing frames give struggling writers the structure of a response. They are faded as students become more independent.', {
  'Advanced writers only': 'Frames mainly help students who need support, not advanced writers.',
  'Replacing reading': 'Frames support writing; they do not replace reading.',
  'Spelling practice': 'Frames are for organizing ideas, not spelling.',
 }),
 'A fifth grader with dyslexia is taking a classroom science test that measures science knowledge, not reading. Which accommodation is appropriate?': ('When reading is not the skill being tested, a read-aloud accommodation lets a student with dyslexia show what they know about science.', {
  'No accommodation': 'Accommodations are allowed and appropriate here.',
  'Removing the test': 'The student still needs to be tested on science.',
  'Giving a reading test instead': 'The test measures science, not reading.',
 }),
 'A fourth grader reads, "The arid desert received almost no rain all year." The teacher asks which kind of context clue defines "arid." What is the answer?': ('The rest of the sentence explains "arid": a place that received almost no rain. This is an explanation clue.', {
  'Antonym clue': 'No opposite word is given.',
  'Example clue': 'No examples are listed.',
  'Synonym in parentheses': 'No synonym appears in parentheses.',
 }),
 'Which signal words most often indicate cause and effect?': ('Words like "because," "so" and "as a result" connect causes to effects.', {
  'First, next, finally': '"First, next, finally" signal sequence.',
  'Similarly, likewise': '"Similarly, likewise" signal comparison.',
  'For example, such as': '"For example, such as" signal examples.',
 }),
 'Letter-name knowledge at kindergarten entry is': ('Letter-name knowledge at kindergarten entry is one of the strongest early predictors of later reading success.', {
  'Unrelated to later reading': 'Letter knowledge is closely linked to later reading.',
  'Not worth measuring': 'It is worth measuring as an early screener.',
  'Only useful for spelling': 'It predicts reading, not only spelling.',
 }),
 'A teacher asks a second grader to retell a story she just read and scores the retelling. A retelling assessment of a story is scored for': ('A story retell is scored for including the story elements (characters, setting, problem, events, resolution) in a logical order.', {
  'Speed': 'Retells are not scored for speed.',
  'Handwriting': 'Oral retells do not involve handwriting.',
  'Pronunciation': 'Retells are scored for content, not pronunciation.',
 }),
 'A parent asks what it means that her daughter scored at the 60th percentile on a reading test. This means the student': ('A percentile rank shows how a student compares with the norm group. The 60th percentile means the student scored as well as or better than about 60% of peers.', {
  'Got 60% correct': 'A percentile is not the percent of items correct.',
  'Is in grade 6': 'A percentile has nothing to do with grade level.',
  'Failed': 'The 60th percentile is in the average range.',
 }),
 'Text talk, developed by Beck and McKeown, involves': ('Text talk (Beck and McKeown) uses read-alouds with open-ended questions and rich vocabulary to build comprehension and word knowledge.', {
  'Silent reading with no talk afterward': 'Text talk is built on discussion.',
  'Phonics drills before reading': 'Text talk is about comprehension and vocabulary, not phonics drills.',
  'Weekly spelling lists and tests': 'Text talk is not spelling practice.',
 }),
 'When is it appropriate to introduce multisyllable decoding?': ('Multisyllable decoding is introduced once students read single-syllable patterns securely, usually in first and second grade.', {
  'On the first day of kindergarten': 'The first day of kindergarten is far too early.',
  'Before letter sounds are known': 'Students need letter sounds first.',
  'Only in middle school': 'Middle school is too late; students meet long words much earlier.',
 }),
 'A first grader reads "ship" correctly in a word list but misreads it in a story. What should the teacher provide?': ('Connected text places more demands on the reader. He needs practice reading "ship" in sentences and stories to transfer the skill.', {
  'Drill the word list again': 'He already reads the word in a list.',
  'Teach a new pattern next': 'He has not yet transferred this pattern.',
  'Skip connected text for now': 'Skipping connected text prevents transfer.',
 }),
 'A first-grade teacher sorts words that begin with blends and digraphs. Which word begins with a consonant blend rather than a digraph?': ('In a blend, each consonant sound is heard. "Frog" begins with /f/ and /r/. In a digraph, two letters make one sound.', {
  'Thin': '"Th" in "thin" is a digraph with one sound.',
  'Shop': '"Sh" in "shop" is a digraph with one sound.',
  'Chat': '"Ch" in "chat" is a digraph with one sound.',
 }),
 "Teaching students that 'sign,' 'signal' and 'signature' share a root mainly supports": ('"Sign," "signal" and "signature" share the root "sign." Seeing this builds morphological awareness, which helps with spelling and meaning.', {
  'Phonemic awareness': 'Phonemic awareness is about sounds, not roots.',
  'Letter naming': 'Letter naming is unrelated.',
  'Fluency rate': 'The lesson is about meaning and spelling, not reading rate.',
 }),
 'A primary source is': ('A primary source is a firsthand record made at the time by a participant or witness, such as a diary.', {
  'A textbook summary': 'A textbook summary is a secondary source.',
  'An encyclopedia article': 'An encyclopedia article is a secondary source.',
  'A review of a book': 'A book review is a secondary source.',
 }),
 'A second grader has received Tier 2 reading intervention for a full cycle with good fidelity but has not improved. The student should': ('A student who does not respond to well-delivered Tier 2 instruction should get more intensive Tier 3 instruction and may be referred for a special education evaluation.', {
  'Continue unchanged indefinitely': 'Unchanged support is not working.',
  'Be retained': 'Retention is not an intervention.',
  'Be removed from intervention': 'Removing support is harmful.',
 }),
 'Most high-frequency words': ('Most high-frequency words are fully decodable or have only one irregular part (the "heart" part) to learn.', {
  'Are completely irregular': 'Most are partly or fully regular.',
  'Cannot be taught': 'They can be taught with mapping.',
  'Should be learned only by shape': 'Shape is an unreliable cue.',
 }),
 'A fifth-grade teacher shows four sentences and asks which one is most syntactically complex. Which sentence should students choose?': ('Embedded clauses ("which lasted all night") and introductory phrases ("After the storm") make a sentence syntactically complex.', {
  'The dog ran across the big yard very quickly.': 'This is a simple sentence.',
  'I see a cat sitting on the front porch now.': 'This is a simple sentence.',
  'It is very hot outside today in late June.': 'This is a simple sentence.',
 }),
 'A student in Tier 2 for phonics makes good progress on taught patterns but still reads slowly. The team should': ('He has learned the patterns but still reads slowly, so the team should add fluency work, such as repeated reading of decodable or instructional-level text.', {
  'Stop all support': 'Stopping support may lose the gains.',
  'Teach comprehension only': 'His remaining need is fluency, not only comprehension.',
  'Move the student to special education': 'Good progress shows he is responding to intervention.',
 }),
 "Share's self-teaching hypothesis proposes that": ("Share's self-teaching hypothesis says each successful decoding of a word helps the reader store its spelling, building sight vocabulary.", {
  'Words are learned by sight alone': 'Share argued that decoding, not sight alone, builds word memory.',
  'Context replaces decoding': "Share's idea centers on decoding, not context.",
  'Teachers must teach every word': 'Self-teaching means students learn many words on their own.',
 }),
 'A teacher listens to a third grader read aloud. Which feature of oral reading most suggests the student is comprehending?': ('Reading with expression and self-correcting errors that change meaning show the reader is tracking meaning.', {
  'Very fast reading with no pauses': 'Very fast reading without pauses can mask poor comprehension.',
  'Reading in a monotone voice': 'A monotone voice suggests the reader may not be tracking meaning.',
  'Pointing to every word slowly': 'Slow pointing shows effort with words, not comprehension.',
 }),
 'Disciplinary literacy means': ('Disciplinary literacy (Shanahan and Shanahan) teaches the specific ways experts in a field, such as historians or scientists, read and write.', {
  'General reading strategies': 'General strategies are content-area literacy, not disciplinary literacy.',
  'Phonics in content areas': 'Disciplinary literacy is not phonics.',
  'Reading literature only': 'Disciplinary literacy covers all subjects, not just literature.',
 }),
 "A student reads a passage with 99% accuracy and answers 95% of comprehension questions correctly. The passage is at the student's": ("With 99% accuracy and 95% comprehension, the passage is at the student's independent level.", {
  'Frustration level': 'Frustration level is below about 90% accuracy.',
  'Instructional level': 'Instructional level is about 90% to 98% accuracy.',
  'Listening level only': 'Listening level is measured by reading aloud to the student.',
 }),
 'Systematic phonics instruction is best described as': ('Systematic phonics follows a planned scope and sequence from simple to complex patterns.', {
  'Teaching patterns as they come up': 'Teaching patterns as they come up is incidental, not systematic.',
  'Random order of sounds': 'A random order is not systematic.',
  'Reading only leveled books': 'Leveled books are not a phonics sequence.',
 }),
 "Which word follows the 'open syllable' pattern at the end, making the vowel long?": ('An open syllable ends in a vowel, which is usually long, as in "me."', {
  'Mess': '"Mess" is a closed syllable with a short e.',
  'Met': '"Met" is a closed syllable with a short e.',
  'Melt': '"Melt" is a closed syllable with a short e.',
 }),
 'A student with ADHD struggles to sustain attention during reading lessons. A helpful adaptation is': ('Students with ADHD attend better with shorter, active lesson segments, many chances to respond and clear routines.', {
  'Longer lessons': 'Longer lessons strain attention.',
  'More silent reading': 'Silent reading is passive and hard to sustain.',
  'Removing reading instruction': 'The student still needs reading instruction.',
 }),
 'Under IDEA, a school may not use MTSS or RTI to': ('Federal guidance says schools may not use MTSS or RTI to delay or deny an evaluation when a disability is suspected.', {
  'Help students': 'Helping students is the purpose of MTSS.',
  'Monitor progress': 'Monitoring progress is part of MTSS.',
  'Group students': 'Grouping students by need is part of MTSS.',
 }),
 'A fourth-grade class has several struggling readers. The teacher wants them to learn the same science content as their peers. Which practice gives them access to it?': ('Read-alouds, audio and texts at different levels let struggling readers learn the same science content, which keeps knowledge and vocabulary growing.', {
  'Waiting until they decode well': 'Waiting delays access to content.',
  'Excluding them from science': 'Excluding them from science is harmful.',
  'Worksheets and nothing else': 'Worksheets alone do not give access to content.',
 }),
 'Orthographic mapping is best described as': ("Orthographic mapping bonds a word's letters to its sounds in memory, creating sight words that are read automatically.", {
  "Memorizing a word's shape": 'Mapping is not memorizing shape.',
  'Copying words neatly': 'Copying is handwriting practice.',
  'Guessing from pictures': 'Guessing from pictures is not mapping.',
 }),
 'When an English learner shows weak phonological awareness and letter-sound knowledge in first grade, the teacher should': ('English learners benefit from early reading intervention, with language support, as soon as needs appear. Waiting is harmful.', {
  'Wait until English proficiency improves': 'Waiting for English proficiency delays help.',
  'Retain the student': 'Retention is not an intervention.',
  'Assume a disability': 'It is too early to assume a disability.',
 }),
 'Which word could be taught as temporarily irregular, becoming decodable once vowel teams are taught?': ('"Rain" is temporarily irregular: once the ai vowel team is taught, it becomes decodable.', {
  'Was': '"Was" has a permanently irregular part.',
  'Said': '"Said" has a permanently irregular part.',
  'One': '"One" has a permanently irregular part.',
 }),
 'A first-grade teacher writes cat, then cap, map, mop and top, changing one letter each time. What is this word chain used for?': ('A word chain changes one letter at a time, so students must notice each sound change and attend to every letter.', {
  'Practice handwriting': 'Word chains are about sounds, not handwriting.',
  'Learn letter names': 'Word chains are about sounds, not letter names.',
  'Teach word meanings': 'Word chains focus on decoding, not meaning.',
 }),
 'A fourth-grade teacher wants to introduce "ominous" before a read-aloud. She plans a student-friendly definition. Which definition fits best?': ('A student-friendly explanation uses everyday words and shows how the word is used: "Something ominous makes you feel trouble is coming."', {
  'Something ominous is very large and takes up space.': '"Very large" is the meaning of "enormous."',
  'Something ominous is bright and full of color.': 'Bright and colorful is not the meaning.',
  'Something ominous makes you laugh out loud.': 'Making you laugh is not the meaning.',
 }),
 'A false negative on a reading screener means': ('A false negative is when a screener misses a student who is truly at risk, so the student does not get help.', {
  'A student who is not at risk is flagged': 'Flagging a student who is not at risk is a false positive.',
  'The test was not given': 'Not giving the test produces no result.',
  'The student scored perfectly': 'A perfect score is not a false negative.',
 }),
 'Reading fluency is usually defined as reading with': ('Reading fluency means reading with accuracy, a suitable rate (automaticity) and prosody (expression). Fluency supports comprehension.', {
  'Speed alone': 'Speed alone leaves out accuracy and expression.',
  'Silent reading only': 'Fluency is usually measured in oral reading.',
  'Spelling and handwriting': 'Spelling and handwriting are not part of reading fluency.',
 }),
 'Print referencing during read-alouds means': ("Print referencing means pointing out print features during read-alouds, such as words, letters and where to start reading. Justice and colleagues found it improves preschoolers' print knowledge.", {
  'Reading with no pauses': 'Reading without pauses gives no attention to print.',
  'Hiding the text': 'Hiding the text prevents print referencing.',
  'Showing only pictures': 'Showing only pictures gives no attention to print.',
 }),
 'If most students in a classroom score below benchmark, the first priority is to': ('When most students score below benchmark, the problem is in core instruction, so the first priority is strengthening Tier 1.', {
  'Refer all of them for evaluation': 'Referring everyone ignores the core instruction problem.',
  'Retain them': 'Retention does not fix core instruction.',
  'Place them all in Tier 3': 'Tier 3 cannot serve most of a class; core teaching must improve.',
 }),
 'Repeated reading as a fluency intervention involves': ('Repeated reading means rereading the same passage several times with feedback. The National Reading Panel found guided repeated oral reading improves fluency, word recognition and comprehension.', {
  'Reading a new passage each day': 'A new passage each day is not repeated reading.',
  'Reading silently once': 'Reading once silently is not repeated reading.',
  'Copying a passage': 'Copying a passage is writing, not reading practice.',
 }),
 'Which word is best classified as Tier 3?': ('Tier 3 words are domain-specific, such as "isotope" in science. They are usually taught when the content requires them.', {
  'Happy': '"Happy" is a basic Tier 1 word.',
  'Enormous': '"Enormous" is a Tier 2 word used across many texts.',
  'Walk': '"Walk" is a basic Tier 1 word.',
 }),
 "Which suffix turns 'teach' into a noun meaning a person?": ('The suffix -er can mean "one who," so "teacher" is one who teaches.', {
  '-ing': '-ing makes a verb form, as in "teaching."',
  '-ed': '-ed makes the past tense.',
  '-ly': '-ly makes an adverb.',
 }),
 'Reliability refers to': ('Reliability is consistency: a reliable test gives similar results across time, forms and scorers.', {
  'Whether a test measures what it should': 'Whether a test measures what it should is validity.',
  'How long a test takes': 'Test length is not reliability.',
  'Test difficulty': 'Difficulty is not reliability.',
 }),
 'When sharing assessment results with families, a teacher should': ('When sharing results with families, teachers should explain in plain language, share strengths and next steps, and suggest ways to help at home.', {
  'Use technical jargon': 'Technical jargon confuses families.',
  'Only send scores': 'Scores alone are hard for families to use.',
  'Avoid discussing results': 'Families have a right to know and can help.',
 }),
 'Which practice supports students who speak a nonstandard English dialect?': ('Dialects are rule-governed. Teachers should not count dialect pronunciations as reading errors and can teach school English by comparing it with the home dialect (contrastive analysis).', {
  'Correcting every dialect feature as an error': 'Treating every dialect feature as an error disrespects a rule-governed system.',
  'Requiring silence': 'Students need to talk to learn.',
  'Avoiding reading instruction': 'Students still need reading instruction.',
 }),
 'A first-grade teacher replaces her alphabetical word wall with a sound wall. A colleague asks how the two differ. Which description fits a sound wall?': ('A sound wall groups speech sounds by how they are made, such as stops, fricatives and a vowel valley, and lists the spellings for each sound.', {
  'Words grouped by first letter, A to Z': 'Words grouped A to Z is a word wall.',
  'Pictures grouped by topic': 'Pictures grouped by topic is not a sound wall.',
  'Words grouped by their length': 'Grouping by word length is not a sound wall.',
 }),
 "Knowing that 'bio' means life and 'logy' means study of helps a student understand": ('"Bio" means life and "logy" means study of, so "biology" is the study of life.', {
  'Biography only': '"Biography" means life writing, not study of life.',
  'Geology': '"Geology" is the study of the earth.',
  'Photograph': '"Photograph" means light writing.',
 }),
 "Teaching the prefix 'un-', 're-', 'in-/im-' and 'dis-' is especially valuable because": ('White and colleagues found that a few prefixes, including un-, re-, in-/im- and dis-, account for most prefixed words in school texts, so teaching them pays off widely.', {
  'They are the longest prefixes': 'They are taught because they are common, not because they are long.',
  'They never change meaning': 'Prefixes do change word meaning.',
  'They appear only in science': 'These prefixes appear in all subjects.',
 }),
 'Which progress-monitoring measure is most appropriate for a second grader in a decoding and fluency intervention?': ('Oral reading fluency (WCPM) on grade-level passages is a sensitive general outcome measure for students in grades 1 to 3.', {
  'Letter naming fluency': 'Letter naming is too basic for second grade.',
  'A spelling bee': 'A spelling bee is not a progress-monitoring measure.',
  'A yearly state test': 'A yearly test is too infrequent.',
 }),
 'A first-grade teacher explains why "cat" and "nap" have short vowels. Which describes a closed syllable?': ('A closed syllable ends in a consonant and usually has a short vowel, as in "cat" and "nap."', {
  'Ends in a vowel; long vowel': 'Ending in a vowel with a long vowel is an open syllable.',
  'Has a vowel team inside': 'A syllable with a vowel team is a vowel team syllable.',
  'Ends in silent e': 'A syllable ending in silent e is VCe.',
 }),
 "A reader recognizes chunks such as -ight and -tion as units when reading new words. This is Ehri's": ("In Ehri's consolidated alphabetic phase, readers recognize larger letter chunks, such as -ight, -tion, syllables and morphemes, as units.", {
  'Pre-alphabetic phase': 'Pre-alphabetic readers use visual cues, not spelling chunks.',
  'Partial alphabetic phase': 'Partial alphabetic readers use only some letters.',
  'Full alphabetic phase': 'Full alphabetic readers decode letter by letter; chunking marks the consolidated phase.',
 }),
 'The plot element in which the main conflict reaches its turning point is the': ('The climax is the turning point, where the main conflict reaches its highest tension.', {
  'Rising action': 'Rising action builds toward the climax.',
  'Exposition': 'Exposition introduces characters and setting.',
  'Resolution': 'Resolution comes after the climax.',
 }),
 'A second grader clearly understands "enormous" when he hears it. He never uses it in his own talk or writing. What is the best support?': ('He understands "enormous" but does not use it, so he needs prompts and chances to use it in talk and writing, which moves words from receptive to expressive vocabulary.', {
  'Have them copy its definition': 'Copying a definition is passive.',
  'Test the spelling of the word': 'Spelling tests do not build use.',
  'Move on to new words instead': 'Moving on gives no practice using the word.',
 }),
 'Formative assessment is': ('Formative assessment happens during learning, like quick checks and observations, so the teacher can adjust instruction right away.', {
  'An end-of-year test that measures what students learned': 'An end-of-year test is summative.',
  'A standardized test that compares students nationally': 'A national standardized test is not formative.',
  'A grading tool that records scores for the report card': 'Recording scores for the report card is not its purpose.',
 }),
 'Rapid automatized naming (RAN) measures': ('Rapid automatized naming measures how fast a child names familiar items, such as letters, colors or objects. Slow RAN is a risk factor for reading difficulties, including dyslexia.', {
  'Spelling of irregular words': 'RAN does not measure spelling.',
  'Vocabulary depth': 'RAN does not measure vocabulary depth.',
  'Reading comprehension': 'RAN does not measure comprehension.',
 }),
 'Exposition in a story': ('The exposition introduces the characters and setting at the start of a story.', {
  "Resolves the story's conflict": 'Resolving the conflict is the resolution.',
  'Builds to the turning point': 'Building to the turning point is the rising action.',
  "States the story's moral": "A story's moral is not the exposition.",
 }),
 'Why does fluency matter for comprehension?': ("LaBerge and Samuels' automaticity theory says attention spent on decoding is not available for meaning. Fluent reading frees attention for comprehension.", {
  'It makes texts shorter': 'Fluency does not change text length.',
  'It replaces vocabulary': 'Fluency does not replace vocabulary.',
  'It speeds handwriting': 'Fluency is unrelated to handwriting.',
 }),
 'Reading like a scientist involves': ('Reading like a scientist means attending to precise terms and connecting claims with evidence.', {
  'Reading for the plot and characters': 'Plot and characters belong to literary reading.',
  'Skimming for the main idea only': 'Skimming alone is too shallow for science texts.',
  'Reading every text the same way': 'Disciplinary reading changes with each subject.',
 }),
 'A fourth grader stops at "unbelievable" in a story. The teacher wants to teach a strategy for long words. Which approach helps best?': ('Breaking a long word into prefix, base and suffix (un-believe-able), reading each part and blending makes it decodable.', {
  'Guess from the first letter': 'Guessing from the first letter is unreliable.',
  'Memorize the whole shape': 'Memorizing shapes does not work for new words.',
  'Skip long words': 'Skipping long words gives no strategy.',
 }),
 'A fourth-grade math teacher notices students misreading word problems. She lists words that mean something different in math. Which word has a special math meaning?': ('In math, "product" means the result of multiplication, a special meaning that differs from everyday use.', {
  'Quickly': '"Quickly" has no special math meaning.',
  'Garden': '"Garden" has no special math meaning.',
  'Happy': '"Happy" has no special math meaning.',
 }),
 'Why might a text with a low Lexile still be complex?': ('A low Lexile only reflects word and sentence measures. A text can still be complex because of deep themes, figurative language or an unusual structure.', {
  'Its words are always very long': 'A low Lexile means words are mostly common, not long.',
  'Its sentences are very long ones': 'A low Lexile means sentences are short.',
  'It has too many pictures in it': 'Pictures do not make a text complex.',
 }),
 "A second grader's ORF is low with 85% accuracy. The first step is": ('85% accuracy suggests decoding gaps, so the first step is a diagnostic phonics assessment to find which patterns are missing.', {
  'Timed repeated reading at frustration level': 'Timed practice at frustration level reinforces errors.',
  'Silent reading': 'Silent reading hides errors.',
  'Vocabulary instruction': 'Decoding comes first when accuracy is this low.',
 }),
 'Why are grade-equivalent scores easily misinterpreted?': ('A grade equivalent of 4.5 for a second grader means he scored like an average 4.5 grader on second-grade material, not that he can read fourth-grade text. Grade equivalents are often misread.', {
  'They are always accurate': 'Grade equivalents are not always accurate; they are estimates.',
  'They measure only fluency': 'They can come from many kinds of tests, not only fluency.',
  'They are criterion-referenced': 'Grade equivalents are norm-referenced.',
 }),
 'Which word is an example of the VCe (silent e) pattern?': ('In the VCe pattern, the final e makes the vowel say its name, as in "tape."', {
  'Tap': '"Tap" is a CVC word.',
  'Tapped': '"Tapped" is CVC plus a suffix.',
  'Tarp': '"Tarp" has an r-controlled vowel.',
 }),
 'Morphological instruction is especially helpful in the upper elementary grades because': ('Upper elementary texts contain many derived, multisyllable words. Morphology helps students read and understand them.', {
  'Students stop learning phonics then': 'Phonics knowledge continues to matter.',
  'Morphology replaces comprehension work': 'Morphology supports comprehension; it does not replace it.',
  "Younger students can't learn it at all": 'Younger students can learn basic morphology too.',
 }),
 'A phoneme is': ('A phoneme is the smallest sound that can change meaning. Changing /b/ to /p/ turns "bat" into "pat."', {
  'A letter of the alphabet': 'A letter is a grapheme.',
  'A unit of word meaning': 'A unit of meaning is a morpheme.',
  'A part with one vowel': 'A part with one vowel sound is a syllable.',
 }),
 'A teacher wants to know how deeply her third graders know the word "fragile." She is choosing an assessment task. Which is the best measure of depth of word knowledge?': ('Depth of word knowledge is shown when students can explain a word, use it correctly and relate it to other words and situations.', {
  'Spelling the word correctly on a test': 'Spelling shows form, not depth of meaning.',
  'Matching it to a single definition': 'Matching one definition is shallow knowledge.',
  'Saying the word aloud clearly': 'Saying the word shows pronunciation, not meaning.',
 }),
 'The best reason to use multiple measures when making instructional decisions is that': ('No single test gives a complete or perfectly accurate picture. Using several measures reduces error in decisions.', {
  'More tests mean better grades': 'Multiple measures are about better decisions, not grades.',
  'It saves time': 'More measures take more time.',
  'It is required for every lesson': 'Multiple measures are needed for important decisions, not every lesson.',
 }),
 'Which genre includes stories passed down orally that often explain natural phenomena or include gods and heroes?': ('Myths are traditional stories passed down orally that often explain natural events and include gods and heroes.', {
  'Realistic fiction': 'Realistic fiction is set in the real world.',
  'Biography': 'A biography is a true life story.',
  'Science fiction': 'Science fiction is about imagined science.',
 }),
 'Why is the three-cueing system criticized by reading researchers?': ('The three-cueing system prompts students to use pictures, context and the first letter to identify words, which encourages guessing and can undermine decoding.', {
  'It teaches phonics too explicitly': 'It teaches phonics too little, not too explicitly.',
  'It relies on nonsense words': 'It does not rely on nonsense words.',
  'It is too hard for teachers': 'The criticism is about how it affects students, not teacher difficulty.',
 }),
 'A second-grade teacher pairs each less fluent reader with a stronger reader. Partners take turns reading a page and the stronger reader helps with missed words. Why is this effective?': ('Partner reading gives modeling from a stronger reader, more practice time and quick feedback on errors.', {
  'The stronger reader does all the reading': 'Partners take turns, so both read.',
  'It replaces all teacher-led fluency work': 'Partner reading adds to teacher-led fluency work.',
  'It lets the teacher skip assessment': 'The teacher still needs to assess.',
 }),
 'Pragmatics refers to': ('Pragmatics is the social use of language, such as taking turns, adjusting to listeners and understanding indirect requests.', {
  'The sound system of a language': 'The sound system is phonology.',
  'The meaning of individual words': 'Word meaning is semantics.',
  'The order of words in sentences': 'Word order is syntax.',
 }),
 'A fifth grader reads, "Unlike his talkative sister, Ben was taciturn." The teacher asks which clue helps define "taciturn." What kind of clue is it?': ('"Unlike his talkative sister" signals that "taciturn" means the opposite of talkative. This is a contrast clue.', {
  'A definition clue': 'No definition is given directly.',
  'An example clue': 'No examples are listed.',
  'A synonym clue nearby': '"Unlike" signals contrast, not a synonym.',
 }),
 "In Ehri's phases of word reading, a child who reads 'stop' on a sign by its shape and color but not in a book is in the": ("Ehri's pre-alphabetic readers recognize words by visual cues such as shape and color, not by letter-sound connections.", {
  'Partial alphabetic phase': 'Partial alphabetic readers use some letter sounds, not shape and color.',
  'Full alphabetic phase': 'Full alphabetic readers decode all the letters.',
  'Consolidated alphabetic phase': 'Consolidated readers use letter chunks; this child uses no letters.',
 }),
 'A student reads 250 words with 15 errors and 5 self-corrections. Accuracy is': ('Accuracy = (words − errors) ÷ words. Self-corrections are not errors: (250 − 15) ÷ 250 = 94%.', {
  '92%': '92% counts self-corrections as errors.',
  '96%': '96% subtracts only 10 errors.',
  '90%': '90% counts 25 errors.',
 }),
 'Background knowledge affects comprehension because': ('Readers use background knowledge to make inferences and connect ideas. The Recht and Leslie baseball study showed knowledge can outweigh general reading skill.', {
  'It replaces reading the text': 'Knowledge helps understanding; it does not replace reading.',
  'It speeds up decoding words': 'Knowledge supports comprehension, not decoding speed.',
  'It matters only for fiction': 'Knowledge matters for informational text as well as fiction.',
 }),
 'Progress monitoring is': ('Progress monitoring is frequent, brief assessment of students in intervention, graphed against a goal, to judge whether they are improving fast enough.', {
  'An annual state test': 'An annual test is too infrequent.',
  'A one-time diagnostic': 'A one-time test cannot show growth.',
  'A teacher observation only': 'Observation alone lacks brief, repeated measures.',
 }),
 'A teacher notices that a student does well on phonics checks but misreads the same patterns in stories. The teacher should': ('Mastery on isolated checks must transfer to real reading. The teacher should give more practice with the patterns in connected text and monitor transfer.', {
  'Assume mastery': 'Errors in stories show the pattern is not yet secure.',
  'Stop phonics': 'Phonics instruction should continue.',
  'Give only lists': 'Lists alone do not build transfer to text.',
 }),
 'The six common syllable types are closed, open, VCe, vowel team, r-controlled and': ('The six syllable types are closed, open, VCe, vowel team, r-controlled and consonant-le.', {
  'Silent consonant': '"Silent consonant" is not a syllable type.',
  'Double vowel': '"Double vowel" is not a syllable type.',
  'Prefix syllable': '"Prefix syllable" is not a syllable type.',
 }),
 "A kindergartner names 10 letters in January (benchmark about 40) and can't identify first sounds. The best plan is": ('She is far below benchmark on letters and first sounds, so she needs daily small-group work on letter names and sounds and initial-sound isolation, with progress monitoring.', {
  'Wait until first grade': 'Waiting widens the gap.',
  'Teach vowel teams': 'Vowel teams are far too advanced.',
  'Assign independent reading': 'Independent reading is too advanced without letter knowledge.',
 }),
 "The Greek root 'graph' in 'autograph' and 'photograph' means": ('The Greek root "graph" means write or draw. "Autograph" is self-writing and "photograph" is light-drawing.', {
  'See or look': '"See or look" is the meaning of "vis."',
  'Far away': '"Far away" is the meaning of "tele."',
  'Sound': '"Sound" is the meaning of "phon."',
 }),
 'Choral reading is': ('Choral reading is the group reading aloud together in unison. Less fluent readers are supported by the voices around them.', {
  'One student reading to the class': 'One student reading to the class is round-robin or solo reading.',
  'Reading silently, alone': 'Reading silently alone is not choral reading.',
  'The teacher reading, students listening': 'The teacher reading while students listen is a read-aloud.',
 }),
 'Differentiated instruction in reading involves adjusting': ("Differentiation adjusts content, process, product or environment to students' needs while keeping the same learning goals.", {
  'The grading scale, so some students earn points more easily': 'Making points easier to earn changes grading, not instruction.',
  'The amount of homework, with less for struggling readers': 'Less homework is not the core idea of differentiation.',
  'The seating chart, grouping students by reading level': 'Seating by level is only one small part, if used at all.',
 }),
 'A kindergarten teacher models the sounds /b/ and /t/ for blending. A coach notices she says "buh" and "tuh." How should stop sounds be modeled?': ('Stop sounds such as /b/ and /t/ should be said crisply with no added vowel. Saying "buh" adds a sound, so "buh-a-tuh" does not blend into "bat."', {
  'Stretch them out for several seconds': 'Stop sounds cannot be stretched; only continuous sounds can.',
  'Add "uh" so students hear them': 'Adding "uh" distorts the sound and makes blending harder.',
  'Whisper them so they sound soft': 'Whispering is not the point; the sound must be accurate.',
 }),
 'When writing an open-response plan for a student who struggles with a skill, a strong response': ("A strong open response names the student's specific need from the data, describes an explicit strategy and explains why it addresses that need.", {
  'Gives general advice to read more': '"Read more" is too general to address a specific need.',
  'Lists every possible strategy': 'Listing every strategy shows no focused plan.',
  "Focuses on the student's personality": 'The plan should rest on data, not personality.',
 }),
 "A kindergarten teacher is reviewing her class's fall data. She wants to flag early warning signs of dyslexia. Which sign should concern her?": ('Trouble learning letter sounds, along with weak phonological skills, is a common early warning sign of dyslexia.', {
  'Strong interest in being read to': 'Interest in being read to is a positive sign.',
  'Reversing b and d at age five': 'Reversing b and d at five is common and typical.',
  'Preferring picture books to text': 'Preferring picture books is typical for kindergartners.',
 }),
 "The Latin root 'rupt' in 'interrupt' and 'erupt' means": ('The Latin root "rupt" means to break, as in "interrupt" (break into) and "erupt" (break out).', {
  'To carry': '"To carry" is the meaning of "port."',
  'To write': '"To write" is the meaning of "scrib."',
  'To see': '"To see" is the meaning of "vis."',
 }),
 'Reading fluency is commonly defined as': ('Fluency is reading with accuracy, a suitable rate and prosody (expression).', {
  'Reading as fast as possible': 'Reading as fast as possible leaves out accuracy and expression.',
  'Reading only sight words quickly': 'Fluency involves all words in connected text, not only sight words.',
  'Reading silently without errors': 'Fluency is usually measured orally and includes rate and expression.',
 }),
 'In an MTSS model, progress monitoring for a student in Tier 2 is best described as': ('Progress monitoring in Tier 2 uses brief, frequent assessments to check whether the intervention is working.', {
  'Given once a year': 'Once a year is too infrequent.',
  'A placement interview': 'A placement interview is not progress monitoring.',
  'Only a state test': 'A state test is not frequent enough.',
 }),
 'When a whole small group is not progressing, a teacher should first examine': ("When a whole group stalls, the teacher should first look at the instruction itself: whether it was delivered as designed, with enough intensity, and whether it fits the group's needs.", {
  "Students' motivation only": 'Motivation may matter, but the instruction should be checked first.',
  'The school calendar': 'The school calendar is not the first thing to examine.',
  "Parents' schedules": "Parents' schedules do not explain a group-wide stall.",
 }),
 'For an English learner who decodes well but has limited English vocabulary, the priority is': ('This English learner decodes well, so the need is language comprehension: explicit vocabulary and oral language development with comprehension support.', {
  'Phonemic awareness drills only': 'Decoding is already strong, so phonemic drills miss the need.',
  'Only silent reading': 'Silent reading alone gives no language practice.',
  'Retention': 'Retention does not build vocabulary.',
 }),
 'Reciprocal teaching involves four strategies:': ("Palincsar and Brown's reciprocal teaching uses four strategies: predict, question, clarify and summarize.", {
  'Decode, spell, read and write': 'Decoding and spelling are not the four strategies.',
  'Preview, read, test and grade': 'Testing and grading are not reciprocal teaching strategies.',
  'Skim, scan, copy and recite': 'Skimming and copying are not the four strategies.',
 }),
 "Which informational text structure is signaled by words such as 'because,' 'as a result' and 'therefore'?": ('Words like "because," "as a result" and "therefore" signal cause and effect.', {
  'Sequence': 'Sequence uses words like first and next.',
  'Description': 'Description lists features.',
  'Compare and contrast': 'Compare and contrast uses words like similarly and unlike.',
 }),
 'Inflectional suffixes such as -s, -ed and -ing': ('Inflectional suffixes (-s, -ed, -ing) mark grammar such as tense or number. Derivational suffixes often change the part of speech.', {
  "Change a word's part of speech": 'Changing part of speech is what derivational suffixes do.',
  "Change a word's meaning completely": 'Inflections add grammar, not a whole new meaning.',
  'Always come before the base word': 'Parts that come before the base are prefixes.',
 }),
 "A teacher says, 'Say /s/ /t/ /o/ /p/ fast.' This is a task in": ('Joining separate sounds into a word, such as /s/ /t/ /o/ /p/ into "stop," is phoneme blending.', {
  'Phoneme segmentation': 'Segmentation breaks a word into sounds; here the sounds are joined.',
  'Rhyme production': 'No rhyme is produced.',
  'Syllable deletion': 'No syllable is removed.',
 }),
 'Gradual release of responsibility for a comprehension strategy follows the sequence': ('Gradual release moves from "I do" (teacher models) to "we do" (guided practice) to "you do" (independent use).', {
  'You do, we do, I do': 'This order is reversed.',
  'Test, teach, test': 'Test, teach, test is not gradual release.',
  'Read, write, discuss': 'Read, write, discuss is not gradual release.',
 }),
 'Orthographic mapping refers to': ("Orthographic mapping, Ehri's term, is linking a word's spelling to its pronunciation and meaning in memory so it becomes a sight word.", {
  'Memorizing a word by its overall shape': 'Memorizing shape is not mapping.',
  "Drawing a map of a story's setting": 'A story map is a different tool.',
  'Guessing a word from the picture': 'Guessing from pictures is not mapping.',
 }),
 'A phonics screener shows a student knows short vowels and digraphs but not vowel teams. The next instruction should target': ('The student knows short vowels and digraphs but not vowel teams, so instruction should target vowel teams, with decodable text for practice.', {
  'Letter names': 'Letter names are already known.',
  'Rhyming': 'Rhyming is phonological awareness, not the next phonics step.',
  'Multisyllabic Greek roots': 'Greek roots are far too advanced.',
 }),
 "A teacher models stopping to say, 'Wait, that doesn't make sense,' while reading aloud. She is teaching comprehension monitoring, which means": ('Comprehension monitoring means readers track their own understanding and notice when something does not make sense, as the teacher models.', {
  'Decoding practice': 'The think-aloud is about meaning, not decoding.',
  'Fluency building': 'The think-aloud is about understanding, not fluency.',
  'Spelling review of words': 'Spelling is not involved.',
 }),
 'An oral reading fluency score combined with an accuracy rate below 90 percent suggests the student most needs': ('Accuracy below 90% points to decoding problems. The first priority is decoding instruction at the point of difficulty.', {
  'Speed drills': 'Speed drills add errors.',
  'Only prosody work': 'Accuracy must come before prosody.',
  'Silent reading': 'Silent reading hides errors.',
 }),
 "The vowel sound in 'bird,' 'her' and 'turn' is an example of": ('When r follows a vowel, it changes the vowel\'s sound. "Bird," "her" and "turn" have the r-controlled /er/ sound.', {
  'A short vowel': 'The r changes the vowel, so it is not short.',
  'A schwa in an unstressed syllable': 'The vowel is stressed, so it is not a schwa.',
  'A diphthong': 'A diphthong glides between sounds, like oi.',
 }),
 'A curriculum-based measure (CBM) is useful for progress monitoring because it': ('CBM is useful for progress monitoring because it has many equivalent short forms that can be given often and graphed to show growth.', {
  'Is long and given once a year': 'CBM is short and frequent, not long and yearly.',
  'Has no scoring rules': 'CBM has clear, standardized scoring rules.',
  'Only measures attitudes': 'CBM measures academic skills, not attitudes.',
 }),
 'A kindergartner points to the m in "map" and in "mom" and says, "That\'s /m/, like my name, Maya." What understanding is she showing?': ('She links the letter m to the /m/ sound in several words. This is the alphabetic principle: letters stand for spoken sounds.', {
  'Words rhyme when endings match': 'She is matching a letter to a sound, not rhyming.',
  'Print goes from top to bottom': 'She is not showing print direction.',
  'Syllables can be clapped': 'She is not clapping syllables.',
 }),
 "Knowing that 'tele' means far and 'graph' means write helps students read 'telegraph.' This is": ('Using the meanings of word parts, "tele" (far) and "graph" (write), to understand "telegraph" is morphological analysis.', {
  'Phonemic segmentation': 'Phonemic segmentation is about sounds, not meanings.',
  'Context clue use': 'Context clues come from surrounding text, not word parts.',
  'Sight word recall': 'Sight word recall is instant recognition, not analysis.',
 }),
 'Story grammar elements include': ('Story grammar elements are the parts of a narrative: characters, setting, problem, events and resolution.', {
  'Headings, captions, glossary and index': 'Headings and captions are text features.',
  'Claim, reasons, evidence and rebuttal': 'Claim and evidence are argument elements.',
  'Rhyme, rhythm and meter in poems': 'Rhyme and meter are poetry elements.',
 }),
 'A student reads with good speed but many decoding errors. The first instructional priority is': ('Fluency rests on accuracy. A fast reader with many decoding errors needs targeted decoding instruction first.', {
  'Increasing speed further': 'More speed adds more errors.',
  'Prosody': 'Accuracy must come before prosody.',
  'Silent reading': 'Silent reading hides the errors.',
 }),
 "In Ehri's phases, a child who reads 'bed' as 'bad,' using the first and last letter sounds but not the vowel, and cannot yet fully decode new words, is in the": ('Ehri\'s partial alphabetic readers use some letter cues, often the first and last letters, without decoding the vowel. Reading "bed" as "bad" fits.', {
  'Full alphabetic phase': 'Full alphabetic readers decode every letter, including the vowel.',
  'Pre-alphabetic phase': 'Pre-alphabetic readers use no letter sounds.',
  'Consolidated alphabetic phase': 'Consolidated readers read in letter chunks.',
 }),
 'A student reads 112 words in one minute with 8 errors. The WCPM is': ('Words correct per minute = words read − errors. 112 − 8 = 104.', {
  '120': '120 adds the errors.',
  '112': '112 ignores the errors.',
  '96': '96 subtracts the errors twice.',
 }),
 'A kindergarten teacher gives each child a card with three Elkonin boxes and a pile of markers. How do Elkonin boxes support phonemic awareness?': ('In Elkonin boxes, each box stands for one sound. Children move a marker into a box for each phoneme, which makes the sounds concrete.', {
  'Copying words into boxes neatly': 'The boxes are for sounds, not copying words.',
  'Sorting words by their meaning': 'Sorting by meaning is a vocabulary task.',
  'Counting letters, not sounds': 'The boxes count sounds, not letters.',
 }),
 'A first grader stops at an unfamiliar word in a decodable book. The teacher wants to reinforce evidence-based decoding. Which approach should she prompt?': ('Evidence-based decoding means sounding out the word first, then checking that it makes sense. This builds orthographic mapping.', {
  'Guess from the first letter and picture': 'Guessing from the first letter and picture skips decoding.',
  'Skip it and read on': 'Skipping the word gives no decoding practice.',
  'Ask a classmate to say it': 'Having a classmate say it skips her own decoding.',
 }),
 'A third grader decodes well. She struggles to understand both texts read aloud to her and texts she reads herself. What is the likely area of need?': ('She decodes well but struggles even when texts are read aloud, so the need is language comprehension, such as vocabulary, background knowledge and syntax.', {
  'Decoding skill': 'She decodes well.',
  'Phonemic awareness': 'Nothing suggests a phonemic awareness problem.',
  'Handwriting skill': 'Handwriting is unrelated.',
 }),
 "The word 'unhappiness' contains": ('"Unhappiness" has a prefix (un-), a base (happy) and a derivational suffix (-ness) that turns the word into a noun.', {
  'Two base words joined': 'A compound joins two base words; this word has affixes.',
  'A base and an inflectional ending': '-ness is derivational, not an inflectional ending.',
  'A root with no affixes': 'The word has both a prefix and a suffix.',
 }),
 "On a running record, a student reads 'house' as 'home.' This miscue is": ('Reading "house" as "home" uses similar letters and a close meaning, so the miscue is visually and semantically similar. Teachers note what the reader attended to.', {
  'A self-correction': 'The student did not correct the error.',
  'Unrelated': 'The words share letters and meaning, so they are related.',
  'An insertion': 'Nothing was added; one word replaced another.',
 }),
 'A fourth-grade teacher plans a close reading of a complex article. This typically involves': ('Close reading means rereading a complex text several times, guided by text-dependent questions that build deeper understanding.', {
  'One silent reading followed by a quiz': 'One silent reading and a quiz is not close reading.',
  'A summary of the article read aloud': 'Students read the text itself, not a summary.',
  'Personal opinion questions about the topic': 'Opinion questions are not text-dependent.',
 }),
 'A universal screener in reading is given to': ('A universal screener is brief and given to all students to find those who may be at risk.', {
  'Only students with IEPs': 'Screening is for all students, not only those with IEPs.',
  'Only gifted students': 'Screening is for all students, not only gifted ones.',
  'Only grade 12': 'Screening is for all students, especially in the early grades.',
 }),
 'Which of these words contains a diphthong, a vowel sound that glides from one position to another?': ('A diphthong glides from one vowel position to another in the same syllable. The oi in "coin" is a diphthong.', {
  'Cat': '"Cat" has a short a, a steady sound.',
  'Seat': '"Seat" has a steady long e spelled with a vowel team.',
  'Ship': '"Ship" has a short i, a steady sound.',
 }),
 "The final stable syllable in 'table' and 'puzzle' is": ('In "table" and "puzzle," the final consonant-le (-ble, -zle) forms its own stable syllable.', {
  'A vowel team syllable': 'These syllables have no vowel team.',
  'A closed syllable': 'The final syllables end in -le, not in a closed pattern.',
  'An r-controlled syllable': 'There is no r.',
 }),
 "Signal words such as 'similarly,' 'however' and 'unlike' point to which text structure?": ('"Similarly," "however" and "unlike" show likenesses and differences, so they signal compare and contrast.', {
  'Problem and solution': 'Problem and solution uses words like problem and solve.',
  'Chronological sequence': 'Sequence uses words like first and then.',
  'Description': 'Description lists features.',
 }),
 "Which word follows the pattern of using 'ck' after a short vowel?": ('The spelling ck is used right after a short vowel at the end of a one-syllable word, as in "duck."', {
  'Lake': '"Lake" has a long vowel, so it uses k.',
  'Book': '"Book" has a vowel team, so it uses k.',
  'Milk': '"Milk" has a consonant before the k sound, so it uses k.',
 }),
 'A spelling inventory helps reading instruction because it': ('A spelling inventory shows which orthographic patterns a student knows and which are still developing, which guides reading and spelling instruction.', {
  'Measures only handwriting': 'It analyzes spelling patterns, not handwriting.',
  'Replaces phonics': 'It guides phonics instruction; it does not replace it.',
  'Measures comprehension': 'It does not measure comprehension.',
 }),
 'A child points to each word while reciting a memorized line and runs out of words before the line ends. This shows a need to develop': ('Running out of words before the line ends shows the child is not yet matching spoken words to printed words: the concept of word in text (voice-print match).', {
  'Phoneme deletion': 'Phoneme deletion is a sound task.',
  'Morphology': 'Morphology is about word parts.',
  'Prosody': 'Prosody is reading with expression.',
 }),
 "A nonsense word fluency task (reading made-up words like 'vop') measures": ('Nonsense words cannot be read from memory, so a nonsense word fluency task measures decoding by itself.', {
  'Vocabulary': 'Nonsense words have no meaning, so vocabulary is not tested.',
  'Comprehension': 'Nonsense words cannot measure comprehension.',
  'Prosody': 'Single nonsense words do not show prosody.',
 }),
 'Teaching text structure improves comprehension because it': ("Knowing a text's structure gives readers a framework to organize and remember ideas.", {
  'It shortens the text': 'Text structure does not change text length.',
  'It replaces vocabulary work': 'Text structure does not replace vocabulary work.',
  'It speeds up decoding': 'Text structure supports comprehension, not decoding speed.',
 }),
 'After a screener flags a second grader as at risk, the teacher gives a diagnostic assessment. Its main purpose is to': ('After a screener flags risk, a diagnostic assessment pinpoints the specific skill gaps so the teacher knows what to teach.', {
  'Rank schools': 'Diagnostics are not used to rank schools.',
  'Measure state accountability': 'Diagnostics are not for state accountability.',
  'Assign report card grades only': 'Diagnostics guide instruction, not report card grades.',
 }),
 "In 'The arid desert, which gets almost no rain, ...,' the clue to 'arid' is a": ('The clause "which gets almost no rain" directly explains what "arid" means, so it is a definition clue.', {
  'Contrast clue': 'No contrast is given.',
  'Example clue': 'No examples are listed.',
  'Inference from the mood': 'The meaning is stated directly, not inferred from mood.',
 }),
 'Background knowledge supports comprehension because it': ('Background knowledge helps readers make inferences and connect ideas, filling gaps the text leaves unstated.', {
  'It replaces the need to read': 'Knowledge supports reading; it does not replace it.',
  'It speeds decoding of words': 'Knowledge supports comprehension, not decoding speed.',
  'It matters only for poems': 'Knowledge matters for all texts, not only poems.',
 }),
 'A teacher wants her fourth graders to process "reluctant" deeply, not just memorize it. She plans a short activity. Which activity provides deep processing?': ('Deep processing means thinking about a word\'s meaning in context. Explaining why "reluctant" fits a situation makes students reason with the word, not just recall it.', {
  'Copying the word five times each': 'Copying the word is shallow repetition.',
  'Spelling it on a weekly quiz': 'A spelling quiz checks form, not meaning.',
  'Looking it up once in a dictionary': 'One dictionary lookup is a single, shallow exposure.',
 }),
 'A kindergarten teacher is planning the order for teaching letter sounds this fall. How should beginning letter-sound instruction generally proceed?': ('Beginning letter-sound instruction starts with high-utility letters, such as s, a, t, p, i and n, that quickly form many words, so children can read words right away.', {
  'Follow strict alphabetical order, A to Z': 'Alphabetical order delays useful letters and word reading.',
  'Teach all vowels before any consonants': 'Teaching all vowels first delays reading real words.',
  'Begin with rare letters like q and x': 'Rare letters like q and x have low utility early on.',
 }),
 'During a shared reading of a big book, a preschool teacher checks concepts of print. These include knowing that': ('Concepts of print include knowing that spaces separate words and that English is read left to right, top to bottom.', {
  'Vowels are always short': 'Vowels can have many sounds, and this is phonics, not print concepts.',
  'Every word has two syllables': 'Words have different numbers of syllables.',
  'Books have no title pages': 'Books do have title pages, and knowing parts of a book is a print concept.',
 }),
 'Syntax affects comprehension because': ('How a sentence is built, such as clauses, passive voice and pronoun reference, changes meaning, so complex syntax can block comprehension even when every word is known.', {
  'Syntax mainly affects spelling accuracy': 'Syntax mainly affects meaning, not spelling.',
  'Long words are the main cause of confusion': 'Words matter, but structure matters too.',
  'Syntax mainly affects reading speed': 'The main link is to meaning, not speed.',
 }),
 "Which statement correctly describes a closed syllable, as in the first syllable of 'napkin'?": ('A closed syllable ends in a consonant and usually has a short vowel, as in "nap" in "napkin."', {
  'Ends in a vowel; long vowel': 'Ending in a vowel with a long vowel is an open syllable.',
  'Has a silent e at the end': 'A silent e at the end is the VCe pattern.',
  'Has two vowels side by side': 'Two vowels side by side form a vowel team.',
 }),
 'Summarizing a text requires students to': ("Summarizing requires choosing the key ideas and stating them briefly in one's own words.", {
  'Copy the first sentence of each part': 'Copying first sentences is not summarizing.',
  'Add their own opinions': 'Summaries leave out personal opinions.',
  'Retell every detail in order': 'Retelling every detail is retelling, not summarizing.',
 }),
 'A first grader writes "JUMPT" in her journal for "jumped." The teacher studies the spelling. What does it show?': ('"JUMPT" shows she hears the /t/ sound at the end and maps it to a letter. She has not yet learned that past tense is spelled -ed whatever it sounds like.', {
  'No phonemic awareness at all': 'Spelling every sound shows good phonemic awareness.',
  'A vision problem with letters': 'Nothing suggests a vision problem.',
  'Mastery of the -ed ending': 'She has not mastered the -ed spelling yet.',
 }),
 'A district asks whether a new reading test actually measures comprehension. This is a question about validity, which refers to': ('Validity is whether an assessment measures what it is intended to measure, such as comprehension, so its scores can be trusted for that purpose.', {
  'Consistency over time': 'Consistency over time is reliability.',
  'Test length': 'Test length is not validity.',
  'Number of items': 'Number of items is not validity.',
 }),
 'Which task requires phoneme substitution?': ('Phoneme substitution replaces one sound with another to make a new word: "map" with /t/ for /m/ becomes "tap."', {
  "Clap the syllables in 'rabbit.'": 'Clapping syllables is a syllable task.',
  "Do 'cat' and 'hat' rhyme?": 'Judging rhyme is an onset-rime task.',
  "What is the first sound in 'sun'?": 'Naming the first sound is phoneme isolation.',
 }),
 'Prosody includes': ('Prosody is the expression and phrasing of oral reading: the "music" of reading aloud.', {
  'Speed and accuracy only': 'Speed and accuracy are other fluency parts, not prosody.',
  'Decoding of new words': 'Decoding new words is word reading, not prosody.',
  'Spelling and handwriting': 'Spelling and handwriting are not part of reading fluency.',
 }),
 'Reliability of an assessment refers to': ("Reliability is the consistency of an assessment's results across time, forms or scorers.", {
  'Whether it measures what it claims to': 'Whether a test measures what it claims is validity.',
  'How long it takes': 'Time to give a test is not reliability.',
  'Its cost': 'Cost is not reliability.',
 }),
 "A teacher is scoring a second grader's one-minute oral reading for a progress chart. How is words correct per minute calculated?": ('Words correct per minute = words read in one minute − errors.', {
  'Adding errors to words read': 'Adding errors inflates the score.',
  'Dividing words by minutes': 'Dividing words by minutes ignores errors.',
  'Counting only the errors': 'Counting only errors gives an error count.',
 }),
 'Context clues are most helpful when': ('Context clues help most when nearby text defines the word or contrasts it with a known word.', {
  'The word is printed in bold type': 'Bold type marks a word but does not explain it.',
  'The word is very long and hard': 'Length is unrelated to whether context helps.',
  'The text has no pictures at all': 'Pictures are not the issue; the text must give a clue.',
 }),
 "Tier 2 vocabulary words, in Beck, McKeown and Kucan's framework, are": ('Tier 2 words, such as "analyze," are useful across many texts and subjects, so they are worth explicit teaching.', {
  'Basic everyday words like "cat"': 'Basic everyday words like "cat" are Tier 1.',
  'Rare subject words like "isotope"': 'Rare subject-specific words like "isotope" are Tier 3.',
  'Words that have silent letters': 'Silent letters are not part of the tier framework.',
 }),
 "In the word 'about,' the first vowel sound is a": ('The first syllable of "about" is unstressed, so its vowel is reduced to a schwa (/uh/).', {
  'Long a': 'The a is not long.',
  'Short a': 'The a is not short; it is reduced.',
  'R-controlled vowel': 'No r follows the vowel.',
 }),
 'A teacher plans a lesson with modeling, guided practice with feedback, and independent practice. This reflects': ('Modeling, guided practice with feedback and independent practice are the steps of explicit instruction.', {
  'Discovery learning only': 'Discovery learning does not start with modeling.',
  'Unstructured play': 'Unstructured play has no planned steps.',
  'Test preparation only': 'The lesson teaches a skill, not just test preparation.',
 }),
 "Figurative language such as 'time is a thief' is an example of a": ('"Time is a thief" compares time to a thief without "like" or "as," so it is a metaphor.', {
  'Simile': 'A simile uses "like" or "as."',
  'Alliteration': 'Alliteration repeats beginning sounds.',
  'Onomatopoeia': 'Onomatopoeia is a sound word.',
 }),
 'A second-grade class reads a fable. The teacher asks students to state its theme. What should they identify?': ('The theme is the central message about life, such as "Slow and steady wins the race."', {
  'The topic in a single word': 'A one-word topic is not a theme.',
  'The main animal character': 'The main character is not the theme.',
  'The setting of the story': 'The setting is not the theme.',
 }),
 "Point of view in a narrative told by 'I' who is a character is": ('A narrator who is a character and says "I" uses first-person point of view.', {
  'Third-person omniscient': 'Omniscient narrators are outside the story.',
  'Second person': 'Second person uses "you."',
  'Third-person limited': 'Third-person limited uses "he" or "she."',
 }),
 "A student's progress-monitoring data points are below the aim line for several consecutive checks. The teacher should": ('Several data points in a row below the aim line mean the intervention is not working well enough, so it should be changed or intensified.', {
  'Wait until the end of the year': "Waiting until year's end loses valuable time.",
  'Stop monitoring': 'Monitoring should continue.',
  'Move the student to harder text': 'Harder text adds struggle without fixing the gap.',
 }),
 'Which pair of letters is often separated in instruction because they are easily confused visually?': ('Visually similar letters like b and d are often taught apart, with memory aids, to reduce confusion.', {
  'a and t': 'a and t look very different.',
  'm and s': 'm and s look very different.',
  'f and r': 'f and r look very different.',
 }),
 'A thematic text set on one topic, such as ecosystems, supports comprehension by': ('A text set on one topic builds knowledge across texts, and that knowledge transfers to understanding each new text.', {
  'Making each text shorter': 'Text sets are about connected knowledge, not shorter texts.',
  'Avoiding vocabulary work': 'Text sets support vocabulary work through repetition.',
  'Replacing all phonics lessons': 'Text sets do not replace phonics lessons.',
 }),
 'In the Simple View of Reading, reading comprehension is the product of': ("Gough and Tunmer's Simple View: reading comprehension = decoding × language comprehension.", {
  'Fluency and handwriting': 'Fluency and handwriting are not the two parts.',
  'Motivation and reading speed': 'Motivation and speed are not the two parts.',
  'Spelling and phonics': 'Spelling and phonics are not the two parts.',
 }),
 'A consonant digraph is': ('A consonant digraph is two letters that represent one sound, as in "th" or "ch."', {
  "Two consonants that each keep their sound, as in 'bl'": 'Two consonants that each keep their sound, like "bl," form a blend.',
  'A vowel followed by r': 'A vowel followed by r is an r-controlled vowel.',
  'A silent e pattern': 'A silent e pattern is VCe.',
 }),
 "How many phonemes are in the word 'box'?": ('"Box" has four phonemes: /b/ /o/ /k/ /s/. The letter x stands for two sounds.', {
  'Three': 'Three misses that x stands for two sounds.',
  'Five': 'Five counts more sounds than the word has.',
  'Two': 'Two is far too few.',
 }),
 'A first-grade teacher is introducing the high-frequency word "said," which has an irregular spelling. What is the best way to teach it?': ('Heart-word teaching maps the regular parts of "said" (s and d) and flags the irregular part (ai saying /e/) to learn by heart.', {
  "Memorizing the word's shape": 'Memorizing shape is weak and unreliable.',
  'Guessing from pictures': 'Guessing from pictures is not mapping.',
  'Skipping it in reading': 'Skipping the word leaves it untaught.',
 }),
 'A fourth grader reads a grade-level passage with 97% accuracy, but at 62 words correct per minute and word by word. Which support is most direct?': ('She reads accurately (97%) but slowly and word by word, so repeated reading with feedback is the most direct support for automaticity and phrasing.', {
  'More phonics lessons on CVC words': 'Her accuracy shows CVC phonics is not the need.',
  'Silent reading with no support': 'Silent reading gives no feedback or modeling.',
  'Harder texts to raise challenge': 'Harder texts would add errors, not fluency.',
 }),
 "Polysemous words such as 'run' or 'table' are challenging because they": ('Polysemous words like "run" and "table" have many meanings, and context decides which one fits.', {
  'Are always very long': 'These words are short.',
  'Have no meaning alone': 'They have meanings, often several.',
  'Are spelled irregularly': 'Their spelling is regular.',
 }),
 'Text-dependent questions require students to': ('Text-dependent questions require students to use evidence from the text to answer.', {
  'Rely only on personal experience': 'Personal experience alone is not text evidence.',
  'Guess': 'Guessing is not evidence.',
  'Draw pictures': 'Drawing pictures is not text evidence.',
 }),
 "A teacher combines two short sentences with 'although' and discusses how the meaning changes. This builds": ('Combining sentences with "although" and discussing the change in meaning builds syntactic awareness: how sentence structure shapes meaning.', {
  'Phonemic awareness': 'Phonemic awareness is about sounds.',
  'Fluency rate': 'The activity is not about reading rate.',
  'Letter knowledge': 'The activity is not about letters.',
 }),
 'Quantitative measures of text complexity, such as Lexile levels, should be': ('Quantitative measures like Lexile should be combined with qualitative judgment and reader and task factors, the three-part model of text complexity.', {
  'Used alone to place texts': 'Used alone, they miss themes, structure and reader needs.',
  'Ignored completely': 'They are still useful as one part of the picture.',
  'Used only for fiction': 'They apply to informational texts as well as fiction.',
 }),
 'An outcome assessment is': ('An outcome assessment is given at the end of a period, such as the end of the year, to measure overall achievement.', {
  'Given daily': 'Daily checks are formative.',
  'A spelling inventory only': 'A spelling inventory is a diagnostic tool.',
  'A phonics lesson': 'A phonics lesson is instruction, not assessment.',
 }),
 'A text a student reads with about 98 percent word accuracy or higher is generally considered': ('Text read with about 98% accuracy or higher is generally at the independent level.', {
  'Frustration level': 'Frustration level is below about 90%.',
  'Unreadable': 'Text at 98% accuracy is very readable.',
  'Instructional level': 'Instructional level is about 90% to 97%.',
 }),
 "Dividing 'napkin' as nap-kin follows which syllable division pattern?": ('With two consonants between vowels, divide between them: VC/CV, as in nap/kin.', {
  'V/CV': 'V/CV puts one consonant with the second syllable.',
  'VC/V': 'VC/V applies when one consonant is between vowels.',
  'V/V': 'V/V applies when two vowels are side by side.',
 }),
 'The International Dyslexia Association describes dyslexia as typically resulting from a deficit in': ('The International Dyslexia Association says dyslexia typically results from a deficit in the phonological component of language.', {
  'Vision problems': 'Dyslexia is not a vision problem.',
  'Low intelligence': 'Dyslexia occurs at all intelligence levels.',
  'Poor motivation': 'Dyslexia is not caused by low motivation.',
 }),
 'In a lesson that pairs decoding with encoding, the encoding part refers to': ('Encoding is spelling: turning sounds into letters. Decoding is reading.', {
  'Reading letters as sounds': 'Reading letters as sounds is decoding.',
  'Writing neatly': 'Neat writing is handwriting.',
  'Learning meanings': 'Learning meanings is vocabulary.',
 }),
 'A kindergarten teacher starts blending lessons with words like "mat," "sun" and "fan." Why are continuous sounds like /m/, /s/ and /f/ taught early?': ('Continuous sounds like /m/, /s/ and /f/ can be stretched ("mmmaaat") so students can hold them together while blending.', {
  'They are always vowels': 'These sounds are consonants, not vowels.',
  'They are the quietest sounds': 'They are chosen because they stretch, not because they are quiet.',
  'They are used only at word ends': 'They appear at the start, middle and end of words.',
 }),
 'Which word has an open first syllable?': ('An open syllable ends in a vowel, which is usually long. "Robot" divides ro-bot, so its first syllable is open.', {
  'Rabbit': '"Rab" in "rabbit" is closed.',
  'Basket': '"Bas" in "basket" is closed.',
  'Napkin': '"Nap" in "napkin" is closed.',
 }),
 'A question whose answer is stated directly in one sentence of the text is a': ('A literal question has an answer stated directly in the text.', {
  'Evaluative question': 'Evaluative questions ask for judgment.',
  'Inferential question': 'Inferential questions have answers that are implied.',
  'Critical question': 'Critical questions ask readers to judge or analyze.',
 }),
 'Formative assessment during a lesson, such as having students hold up letter cards, is used to': ('Formative checks during a lesson, like letter cards, show the teacher right away who understands so instruction can be adjusted on the spot.', {
  'Assign final grades': 'Formative checks are not final grades.',
  'Rank students': 'They are not used to rank students.',
  'Report to the state': 'They are not state reports.',
 }),
 'Text features in informational texts include': ('Informational text features include headings, captions, diagrams, bold words, glossaries and indexes. They help readers find and understand information.', {
  'Characters, plot and setting': 'Characters, plot and setting are story elements.',
  'Rhyme, rhythm and meter': 'Rhyme, rhythm and meter are poetry elements.',
  'Claims, reasons and evidence': 'Claims, reasons and evidence are argument elements.',
 }),
 'Research suggests phonemic awareness instruction is most effective when it': ('The National Reading Panel found phonemic awareness instruction had larger effects when it was connected to letters as soon as appropriate.', {
  'Is taught only orally for a full year before letters': 'Waiting a full year to add letters is not supported.',
  'Is taught only in grade 3': 'Grade 3 is far too late to start.',
  'Replaces phonics': 'Phonemic awareness supports phonics; it does not replace it.',
 }),
 'Advanced readers in a grade-level class are best supported by': ('Advanced readers need appropriate challenge: more complex texts, deeper analysis and independent inquiry.', {
  'Repeating material they mastered': 'Repeating mastered material gives no challenge.',
  'Extra worksheets of the same level': 'More worksheets at the same level give no challenge.',
  'Being made class tutors all the time': 'Constant tutoring of others replaces their own learning.',
 }),
 'A fix-up strategy a reader might use when confused is': ('Fix-up strategies repair comprehension: reread, read on to see if it becomes clear, or look up a word.', {
  'Keep reading and ignore it': 'Ignoring confusion is not a fix-up.',
  'Close the book and stop': 'Stopping does not repair understanding.',
  'Skip to the very end': 'Skipping to the end does not repair understanding.',
 }),
 'Semantic mapping helps vocabulary by': ("Semantic mapping builds vocabulary by mapping a word's links to related ideas, examples and other words.", {
  'Testing spelling': 'Mapping is about meaning, not spelling.',
  'Copying definitions': 'Copying definitions is passive.',
  'Timing reading rate': 'Mapping does not measure reading rate.',
 }),
 'Making an inference means': ('Making an inference means combining clues in the text with what you already know to understand something the author did not state.', {
  'Finding a fact stated directly': 'Finding a stated fact is literal comprehension.',
  'Copying a sentence word for word': 'Copying a sentence is not inferring.',
  'Guessing with no evidence': 'An inference uses evidence; guessing with none is not inferring.',
 }),
 "The 'floss rule' explains why words like 'cliff,' 'miss' and 'bell'": ('The floss rule: after a short vowel in a one-syllable word, f, l, s (and z) are usually doubled, as in cliff, miss and bell.', {
  'End with a silent letter e': 'Silent e is the VCe pattern.',
  'Use a vowel team inside': 'Vowel teams are a different pattern.',
  'Start with a blend': 'Beginning blends are a different pattern.',
 }),
 "How many phonemes are in the word 'ship'?": ('"Ship" has three phonemes: /sh/ /i/ /p/. The digraph sh is one sound.', {
  'Four': '"Sh" is one sound, so there are three phonemes, not four.',
  'Two': 'Two is too few; the word has /sh/, /i/ and /p/.',
  'Five': 'Five counts more sounds than the word has.',
 }),
 'A first-grade teacher chooses a decodable text for a small group. A parent asks why. Why is a decodable text most useful for beginning readers?': ('In a decodable text, most words use phonics patterns already taught, so beginning readers can practice decoding in connected text.', {
  'It has a repeated sentence pattern': 'A repeated sentence pattern describes a predictable text.',
  'It has a picture for every word': 'Pictures for every word do not make a text decodable.',
  'It uses only long, rare words': 'Decodable texts use simple, taught patterns, not long rare words.',
 }),
 'A student-friendly definition of a word': ("A student-friendly definition explains a word in plain, everyday language, as in Beck's approach.", {
  'Copies the dictionary entry': 'Dictionary entries are often abstract and hard for students.',
  'Uses the word to define itself': 'Using the word to define itself is circular.',
  'Gives only the spelling': 'Spelling is not a definition.',
 }),
 'Which word contains a consonant blend?': ('In a consonant blend, each sound is heard. "Stop" begins with /s/ and /t/.', {
  'Chin': '"Ch" in "chin" is a digraph with one sound.',
  'Phone': '"Ph" in "phone" is a digraph with one sound.',
  'Shell': '"Sh" in "shell" is a digraph with one sound.',
 }),
 'After reading an op-ed for kids, a teacher asks, "Is the author\'s argument convincing? Why or why not?" What level of comprehension does this target?': ('Asking whether an argument is convincing and why requires readers to judge quality and evidence, which is critical (evaluative) comprehension.', {
  'Literal comprehension': 'Literal comprehension recalls stated information.',
  'Decoding skill': 'The question is about judgment, not decoding.',
  'Recall of details': 'Recalling details is literal, not critical.',
 }),
 'A student can say whether two spoken words rhyme but cannot yet blend onset and rime. On a typical phonological awareness continuum, the next skill to teach is': ('On the phonological awareness continuum, onset-rime blending follows rhyme recognition and comes before full phoneme-level work.', {
  'Writing whole sentences': 'Writing sentences is far beyond this step.',
  'Naming the alphabet': 'Naming the alphabet is letter knowledge, not the next phonological skill.',
  'Reading chapter books': 'Chapter books are far too advanced.',
 }),
 'A first grader spells "boat" as BOT in a journal entry. The teacher wants to understand the error. What does the spelling show?': ('Writing "BOT" for "boat" shows she hears the sounds but has not learned the oa vowel team for long o.', {
  'Cannot hear any sounds': 'She hears and spells three sounds correctly.',
  'Has mastered vowel teams': 'She has not yet mastered vowel teams.',
  'Has a vision problem': 'Nothing suggests a vision problem.',
 }),
 "A question such as 'Why do you think the character hid the letter?' requires": ('"Why do you think the character hid the letter?" has no stated answer, so it requires inferential thinking.', {
  'Literal recall': 'The answer is not stated, so it is not literal recall.',
  'Alphabetizing': 'The question has nothing to do with alphabetizing.',
  'Phonemic awareness': 'The question is about meaning, not sounds.',
 }),
 "Cognates such as 'family' and 'familia' help Spanish-speaking English learners by": ('Cognates such as "family" and "familia" let Spanish speakers use first-language knowledge to understand English words.', {
  'Confusing them': 'Cognates usually help, though false cognates need attention.',
  'Replacing all instruction': 'Cognates support instruction; they do not replace it.',
  'Teaching phonics only': 'Cognates help with meaning, not only phonics.',
 }),
 'Cumulative review in phonics means': ('Cumulative review means regularly practicing earlier skills along with new ones, which supports retention.', {
  'Teaching each skill once': 'Teaching each skill once does not build lasting mastery.',
  'Skipping review': 'Skipping review leads to forgetting.',
  'Testing only at year end': 'Testing only at year end is too late.',
 }),
 'Wide independent reading builds vocabulary mainly because': ('Books contain many words rarely heard in conversation, so wide reading exposes students to new vocabulary.', {
  'Reading aloud is always faster': 'Reading aloud is not the reason.',
  'Books use only simple words': 'Books use richer, not simpler, words than speech.',
  'Speech has more rare words': 'It is the reverse: books have more rare words than speech.',
 }),
 'The double-deficit hypothesis proposes that the most severe reading difficulties occur in students with weaknesses in': ("Wolf and Bowers' double-deficit hypothesis proposes that students with weaknesses in both phonological awareness and naming speed have the most severe reading difficulties.", {
  'Vocabulary and background knowledge': 'Vocabulary and background knowledge are language comprehension skills.',
  'Handwriting and spelling': 'Handwriting and spelling are not the two deficits.',
  'Math and reading': 'Math is not part of the hypothesis.',
 }),
 'Teaching the six syllable types helps students mainly because': ('Each syllable type signals how to pronounce the vowel, such as short in a closed syllable and long in an open one.', {
  'Types make words shorter': 'Syllable types do not make words shorter.',
  'Types replace phonics': 'Syllable types are part of phonics.',
  'Types show meaning': 'Syllable types show pronunciation, not meaning.',
 }),
 'Which statement about three-cueing (meaning, structure, visual) is most consistent with reading research?': ('Research supports decoding as the main route for identifying words. Three-cueing encourages guessing from meaning, structure and partial visual cues instead.', {
  'It is the strongest evidence-based method': 'Three-cueing is not the strongest evidence-based method.',
  'It relies only on nonsense words': 'Three-cueing does not rely on nonsense words.',
  'It teaches decoding too explicitly': 'Three-cueing underteaches decoding.',
 }),
 "A literal question about 'Charlotte's Web' would be": ('A literal question has its answer stated in the text, such as the first word Charlotte wrote in her web ("Some Pig").', {
  'Why do you think Charlotte helped Wilbur?': 'Why Charlotte helped Wilbur requires inference.',
  'Was Charlotte a good friend? Explain.': 'Judging whether she was a good friend is evaluative.',
  'What is the theme of the story?': 'Theme requires inference about the whole story.',
 }),
 'Instruction in morphology is especially helpful for older students because': ('Many academic words are built from prefixes, roots and suffixes, so morphology helps older students read and understand them.', {
  'Older students no longer need phonics': 'Older students may still need phonics.',
  'Morphology is easier than vocabulary': 'Morphology is part of vocabulary, not easier than it.',
  'Most texts avoid long words': 'Academic texts contain many long words.',
 }),
 "Pronoun references such as 'they' and 'it' can confuse readers. Teaching students to identify what each pronoun refers to supports": ('Tracking what pronouns refer to keeps meaning connected across sentences. This is cohesion.', {
  'Spelling accuracy': 'Pronoun tracking is about meaning, not spelling.',
  'Reading rate': 'It does not affect reading rate.',
  'Decoding skill': 'It is not a decoding skill.',
 }),
 "An informal reading inventory (IRI) is used to estimate a student's": ('An informal reading inventory uses graded passages and questions to estimate independent, instructional and frustration reading levels.', {
  'IQ': 'An IRI does not measure IQ.',
  'Spelling stage only': 'An IRI is about reading levels, not only spelling.',
  'Math level': 'An IRI does not measure math.',
 }),
 'A teacher introduces the letter s by saying its sound, showing a picture of a snake, and having students trace the letter while saying /s/. This multisensory routine connects': ("Saying the sound, showing a snake picture and tracing the letter while saying /s/ connects the letter's sound, shape and formation.", {
  'Phonemic awareness to fluency': 'The routine does not involve fluency.',
  'Syllables to morphemes': 'The routine does not involve syllables or morphemes.',
  'Vocabulary to comprehension': 'The routine is about letters, not vocabulary.',
 }),
 "A teacher has students read 'the,' 'of' and 'was' in phrases like 'the top of the box' many times. This builds": ('Reading "the," "of" and "was" in phrases many times builds automatic recognition of high-frequency words in context.', {
  'Phonemic awareness': 'The task is about reading words, not sounds alone.',
  'Spelling of rare words': 'These are common words, not rare ones.',
  'Syllable types': 'The task does not teach syllable types.',
 }),
 'A third-grade teacher teaches "drought," "irrigation" and "reservoir" together in one lesson about farming. Why does this help?': ('Teaching related words together builds a network of meaning, so each word helps students learn and recall the others.', {
  'They are easier to spell': 'Spelling ease is not the reason.',
  'They are all short words': 'These words are not short.',
  'They replace the reading': 'The words support reading; they do not replace it.',
 }),
 'Before reading a challenging text on the water cycle, a teacher shows a diagram and discusses evaporation and condensation. This is': ('Showing a diagram and discussing key terms before reading builds the words and knowledge students need to understand the text.', {
  'A spelling lesson on water words': 'The goal is understanding, not spelling.',
  'A fluency check on the text': 'Building knowledge is not a fluency check.',
  'A phonics review before reading': 'Discussing concepts is not phonics review.',
 }),
 "Which assessment best measures a student's vocabulary breadth?": ('Vocabulary breadth is how many words a student knows. A standardized receptive vocabulary measure estimates it.', {
  'A nonsense word test': 'A nonsense word test measures phonics.',
  'A spelling inventory': 'A spelling inventory measures spelling.',
  'A letter-naming test': 'A letter-naming test measures letter knowledge.',
 }),
 'Which pair shows that the same letter can represent different sounds?': ('The same letter can stand for different sounds: g is /j/ in "gem" and /g/ in "goat."', {
  'Goat and boat': '"Goat" and "boat" have different first letters.',
  'Gem and gym': '"Gem" and "gym" both have /j/, so they show the same sound.',
  'Go and no': '"Go" and "no" have different letters.',
 }),
 "In the word 'knight,' how many phonemes are there?": ('"Knight" has three phonemes: /n/ /ī/ /t/. The k and gh are silent.', {
  'Six': 'Six counts letters; k and gh are silent.',
  'Four': '"Igh" is one sound, so there are three phonemes.',
  'Five': 'Five counts too many sounds.',
 }),
 "Ms. Ruiz asks her kindergartners, 'What word do you get if you put /f/ in front of 'ox'?' This is a task in": ('Adding /f/ to "ox" to make "fox" is phoneme addition.', {
  'Rhyme recognition': 'No rhyme is judged.',
  'Phoneme deletion': 'Deletion removes a sound; here a sound is added.',
  'Syllable segmentation': 'The task works with phonemes, not syllables.',
 }),
 "A teacher explains 'reluctant' as 'not wanting to do something' and asks students when they have felt reluctant. This practice": ('Giving a student-friendly definition and asking students when they felt reluctant connects the word to their lives, which deepens word knowledge.', {
  'A spelling test on the word': 'The practice is about meaning, not spelling.',
  'A dictionary copying task': 'The explanation is friendly, not copied from a dictionary.',
  'Phonics practice with the word': 'The practice is about meaning, not phonics.',
 }),
 'An assessment that is given to the same student multiple times and gives very different results without any change in skill has low': ('Very different results with no change in skill mean the test is inconsistent, so it has low reliability.', {
  'Validity only': 'Validity is a separate question about what the test measures.',
  'Length': 'Length is not the problem.',
  'Difficulty': 'Difficulty is not the problem.',
 }),
 'A first grader reads "sat," "mat" and "fat" easily but cannot read "stamp." What does she most likely need?': ('She reads CVC words, so the next step is blends in closed syllables, such as CCVCC words like "stamp."', {
  'Short vowels in CVC words': 'She already reads short vowels in CVC words.',
  'Vowel teams for long sounds': '"Stamp" has no vowel team.',
  'Silent e in VCe words': '"Stamp" has no silent e.',
 }),
 "A first-grade student's data show weak phoneme segmentation and difficulty spelling CVC words. A strong instructional plan would include": ('The data show weak segmentation and CVC spelling, so the plan should use sound boxes for segmentation and move to letters and spelling.', {
  'Only comprehension questions': 'Comprehension questions do not address the need.',
  'Silent reading': 'Silent reading hides the gaps.',
  'Vocabulary lists': 'Vocabulary lists do not address segmentation.',
 }),
 'A teacher explains that an argument text includes a claim, reasons and evidence. Teaching this structure helps students': ('Knowing that arguments have a claim, reasons and evidence helps students analyze and judge persuasive texts.', {
  'Decode longer words': 'Argument structure does not teach decoding.',
  'Read faster aloud': 'Argument structure does not build reading speed.',
  'Spell argument terms': 'The goal is analysis, not spelling terms.',
 }),
 "A student reads a passage with 89 percent accuracy. For instruction, this text is likely at the student's": ("Below about 90% accuracy, a text is typically at the student's frustration level.", {
  'Independent level': 'Independent level needs about 98% accuracy.',
  'Instructional level': 'Instructional level needs about 90% or more.',
  'Listening level': 'Listening level is not measured with oral reading accuracy.',
 }),
 'Grouping students for Tier 2 instruction is most effective when groups are formed by': ('Tier 2 groups work best when formed by common skill needs found in diagnostic data, so teaching can be targeted.', {
  'Friendship': 'Friendship groups do not share skill needs.',
  'Age only': 'Age alone does not show skill needs.',
  'Alphabetical order': 'Alphabetical order has nothing to do with skill needs.',
 }),
 "A student in Ehri's consolidated alphabetic phase is most likely to": ('Readers in Ehri\'s consolidated alphabetic phase read multi-letter chunks, such as "-ing," as single units.', {
  'Read only by letter names': 'Relying on letter names comes from earlier phases.',
  'Guess from pictures only': 'Guessing from pictures is pre-alphabetic.',
  'Not yet know letter sounds': 'Not knowing letter sounds is pre-alphabetic.',
 }),
 "In a running record, the student says 'horse' for 'house' and then rereads correctly. The teacher records": ('When a student misreads a word and then fixes it without help, the teacher records a self-correction.', {
  'An omission': 'An omission is a skipped word.',
  'An insertion': 'An insertion is an added word.',
  'An appeal': 'An appeal is asking for help.',
 }),
 "A teacher wants to know whether a student's comprehension problem is due to decoding. A useful comparison is": ('Comparing reading comprehension with listening comprehension on similar passages shows whether decoding is the barrier. Much stronger listening points to decoding.', {
  'Spelling and handwriting': 'Spelling and handwriting do not separate decoding from comprehension.',
  'Math and science scores': 'Math and science scores do not answer the question.',
  'Attendance and grades': 'Attendance and grades do not answer the question.',
 }),
 'Discussion-based approaches such as accountable talk improve comprehension when students': ('Accountable talk improves comprehension when students explain their thinking and cite the text.', {
  'Listen quietly only': 'Listening only is not accountable talk.',
  'Answer yes or no': 'Yes or no answers give no reasoning.',
  "Repeat the teacher's words": 'Repeating the teacher gives no thinking of their own.',
 }),
 'A kindergarten teacher sees that a child can recite the alphabet song but cannot point to the letters. The child needs instruction in': ('Reciting the alphabet song is not the same as recognizing letters. The child needs letter recognition linked to letter names.', {
  'Phoneme deletion': 'Phoneme deletion is far too advanced.',
  'Fluency': 'Fluency is far too advanced.',
  'Morphology': 'Morphology is far too advanced.',
 }),
 'Assessment bias against English learners can be reduced by': ('To reduce bias against English learners, consider language proficiency, use multiple measures and, when appropriate, assess in the home language.', {
  'Using only timed tests': 'Timed tests alone can add language bias.',
  'Ignoring language background': 'Ignoring language background adds bias.',
  'Using only one test': 'One test alone is not enough.',
 }),
 "A child writes 'I lik mi dg' for 'I like my dog.' According to developmental spelling stages, the child is most likely in the": ('Spelling "I lik mi dg" shows most consonant sounds and some vowels, typical of the letter name-alphabetic stage.', {
  'Emergent stage': 'Emergent spellers show very few sounds.',
  'Syllables and affixes stage': 'Syllables and affixes is much more advanced.',
  'Derivational relations stage': 'Derivational relations is much more advanced.',
 }),
 'A second grader spells "hoped" as HOPPED and "hopping" as HOPING. What should instruction target?': ('The child mixes up two suffix rules: drop the silent e before a vowel suffix (hope → hoped) and double the final consonant after a short vowel (hop → hopping).', {
  'Vowel teams in one-syllable words': 'No vowel teams are involved.',
  'Letter names of vowels': 'The child knows vowel letter names.',
  'Initial consonant blends': 'No initial blends are involved.',
 }),
 "'I've told you a million times!' is an example of": ('"I\'ve told you a million times" is an exaggeration for effect, so it is hyperbole.', {
  'Simile': 'A simile uses "like" or "as."',
  'Alliteration': 'Alliteration repeats beginning sounds.',
  'Personification': 'Personification gives human traits to things.',
 }),
 'A teacher asks fourth graders a "think and search" question about an article. What does this kind of question require?': ('A "Think and Search" question has its answer in the text but spread across several parts, so students must combine information.', {
  'Finding one sentence with the answer': 'One sentence with the answer is "Right There."',
  'Using only personal experience': 'Personal experience alone is "On My Own."',
  'Guessing with no text at all': 'QAR questions always use the text or knowledge, not guessing.',
 }),
 'A fifth-grade class is working out the theme of a short story. The teacher gives a tip for finding it. What should students do?': ("Theme grows from what characters learn and how events turn out. Weighing what characters learn helps students state the story's message.", {
  "Count the story's pages": 'Page count says nothing about theme.',
  "List the setting's details": 'Setting details describe place and time, not the message.',
  'Name the main character': 'Naming the main character does not state a message.',
 }),
 'A progress-monitoring graph shows a trend line steeper than the goal line. The teacher should consider': ('A trend line steeper than the goal line shows faster growth than planned. The team can raise the goal or plan to fade support if progress continues.', {
  'Ending all support immediately': 'Ending all support suddenly risks losing gains.',
  'Changing nothing ever': 'Data should guide changes; strong growth is a reason to adjust.',
  'Lowering the goal': 'Lowering the goal makes no sense when progress is strong.',
 }),
 'Uppercase and lowercase letter forms should be taught': ('Uppercase and lowercase forms should be linked, with extra attention to pairs that look different, such as A/a and G/g.', {
  'In separate years, uppercase first': 'Waiting a year for lowercase delays reading, since most text is lowercase.',
  'Only uppercase, all kindergarten': 'Teaching only uppercase ignores most of the print children see.',
  'Only lowercase, never uppercase': 'Children need both forms.',
 }),
 'In an article about animals, the word "habitat" appears in bold print. A first grader asks why. What does bold print signal?': ('Bold print marks a key term, such as "habitat," that is important to the topic and often defined in a glossary.', {
  'A misspelled word': 'Bold print does not mark misspellings.',
  'A word to skip': 'Bold words are important, not to be skipped.',
  "The book's title": 'The title appears on the cover and title page.',
 }),
 'A teacher wants an activity that builds phonemic awareness rather than phonics. She is choosing among four options. Which one fits?': ('Phonemic awareness works with spoken sounds only. Saying the sounds in "mop" while tapping uses no print.', {
  'Matching letters to their sounds': 'Matching letters to sounds is phonics.',
  'Writing "mop" on a whiteboard': 'Writing the word uses print.',
  'Reading words on flashcards': 'Reading flashcards uses print.',
 }),
 "A first grader segments 'jump' as /j/ /u/ /m/ and leaves out /p/. The child needs support with": ('The child drops the /p/ in the final blend -mp. Final blends are often simplified, so the child needs practice segmenting them.', {
  'Initial sounds': 'The initial sound /j/ is correct.',
  'Vowel teams': '"Jump" has no vowel team.',
  'Syllables': '"Jump" has one syllable.',
 }),
 'A teacher gives every student the same independent worksheet regardless of skill level. This fails to apply': ("Giving everyone the same worksheet ignores data on different needs. Differentiated instruction matches tasks to each student's level.", {
  'Explicit instruction': 'Explicit instruction is about how a skill is taught, not task matching.',
  'Phonics': 'Phonics is content, not the missing principle.',
  'Read-alouds': 'Read-alouds are a separate practice.',
 }),
 'Morphological awareness supports spelling because': ('Related words keep their spelling even when pronunciation changes, as in "sign" and "signal." Morphological awareness helps students spell these words.', {
  'Spelling is always phonetic': 'English spelling is not always phonetic.',
  'Morphology replaces phonics': 'Morphology supports phonics; it does not replace it.',
  'It makes words shorter': 'Morphology does not make words shorter.',
 }),
 "The Latin root 'spect' in 'inspect' and 'spectator' means": ('The Latin root "spect" means to look, as in "inspect" (look into) and "spectator" (one who watches).', {
  'To carry': '"To carry" is the meaning of "port."',
  'To build': '"To build" is the meaning of "struct."',
  'To write': '"To write" is the meaning of "scrib."',
 }),
 'A fable typically includes': ('A fable is a short story, often with animal characters, that ends with a moral or lesson.', {
  'A true historical event': 'Fables are fiction, not true historical events.',
  'Rhyming lines in stanzas': 'Rhyming stanzas describe poetry.',
  'A lab report and data': 'Lab reports are scientific writing.',
 }),
 "After reading, a student writes, 'The author wanted us to understand that recycling saves resources.' The student has identified": ('"The author wanted us to understand that recycling saves resources" names the author\'s purpose and message.', {
  'Decoding of words': 'The statement is about meaning, not decoding.',
  'Spelling of terms': 'The statement is about meaning, not spelling.',
  'Rate of reading': 'The statement is about meaning, not reading rate.',
 }),
 "When reading a poem, a teacher asks students to notice repeated sounds at the beginning of words, such as 'silly snakes slither.' This is": ('Repeated beginning consonant sounds, as in "silly snakes slither," are alliteration.', {
  'Onomatopoeia': 'Onomatopoeia is a word that imitates a sound.',
  'Metaphor': 'A metaphor makes a comparison.',
  'Hyperbole': 'Hyperbole is exaggeration.',
 }),
 'A teacher marks a slash at natural phrase breaks in a passage before students read it. This supports': ('Marking natural phrase breaks with slashes teaches students to read in meaningful phrases.', {
  'Phonemic awareness': 'Phrase cues are about reading phrases, not sounds.',
  'Spelling': 'Phrase cues do not teach spelling.',
  'Letter identification': 'Phrase cues do not teach letters.',
 }),
 'A fifth-grade teacher has a new cause-and-effect organizer. She wants to pair it with the right text. Which text topic fits it best?': ('A text about why the Dust Bowl happened and what followed explains causes and effects, so it fits a cause-and-effect organizer.', {
  'The life cycle of a frog, step by step': 'A frog life cycle is a sequence text.',
  'The features of the planet Mars': 'Features of Mars is a description text.',
  'Two kinds of bears compared': 'Comparing two kinds of bears is a compare-contrast text.',
 }),
 'A teacher wants to deepen her second graders\' knowledge of "generous." She is choosing a discussion question. Which question builds depth best?': ("Asking whether sharing lunch would be generous, and why, makes students apply the word's meaning to a situation, which builds depth.", {
  'How do you spell "generous" aloud?': 'Spelling aloud checks form, not meaning.',
  'What letter does it start with?': 'The first letter says nothing about meaning.',
  'How many syllables does it have?': 'Counting syllables is a sound task.',
 }),
 'Which word would a student most likely divide using the VC/V pattern after first trying V/CV?': ('With one consonant between vowels, students try V/CV first. "Ca-mel" gives a nonword, so they flex to VC/V: "cam-el," with a short a.', {
  'Robot': '"Ro-bot" works with V/CV.',
  'Music': '"Mu-sic" works with V/CV.',
  'Tiger': '"Ti-ger" works with V/CV.',
 }),
 "Which word contains a Greek combining form meaning 'sound'?": ('The Greek combining form "phon" means sound, as in "phonics" and "telephone."', {
  'Geography': '"Geo" means earth.',
  'Biology': '"Bio" means life.',
  'Thermometer': '"Therm" means heat.',
 }),
 "A fourth grader can't answer questions about a passage on baseball. He answers similar questions about a passage on soccer, a sport he plays. What does this show?": ("He understands the soccer passage but not the baseball one, which shows background knowledge affects comprehension, as in Recht and Leslie's baseball study.", {
  'Decoding skill varies by topic': 'Decoding skill does not change by topic.',
  'Fluency varies with text length': 'Text length is not the difference here.',
  'Baseball texts are always harder to read': 'The point is his knowledge, not that baseball texts are harder.',
 }),
 'A first grader reading a decodable sentence stops at an unknown word. Which prompt from the teacher is most helpful?': ("Prompting the student to look at each letter's sound leads to full decoding, which supports orthographic mapping.", {
  '"What word would make sense here?"': 'Asking what makes sense encourages guessing.',
  '"Look at the picture for a clue."': 'Looking at the picture encourages guessing.',
  '"Skip it and come back later."': 'Skipping the word avoids decoding.',
 }),
 'A third grader reads along with an audio recording of a book, following the text with his finger. What does this assisted reading provide?': ('Reading along with an audio recording gives a fluent model while the student follows the print, building phrasing and rate.', {
  'No reading at all': 'He is reading along with the text, not avoiding reading.',
  'Spelling practice': 'Assisted reading is not spelling practice.',
  'A vocabulary test': 'Assisted reading is not a vocabulary test.',
 }),
 "A teacher pushes a chip into a box for each sound as children say 'f-i-sh.' How many chips should be used?": ('"Fish" has three phonemes, /f/ /i/ /sh/, so three chips are used.', {
  'Four': '"Sh" is one sound, so there are three, not four.',
  'Two': 'Two is too few.',
  'Five': 'Five counts more sounds than the word has.',
 }),
 'A teacher is reviewing her fluency routines for a group of struggling readers. Which practice is least likely to build fluency?': ('Round-robin reading gives each student little practice and no preparation, so it is least likely to build fluency.', {
  'Repeated reading with feedback': 'Repeated reading with feedback builds fluency.',
  'Partner reading with a model': 'Partner reading with a model builds fluency.',
  "Readers' theater with rehearsal": "Readers' theater with rehearsal builds fluency.",
 }),
 "The suffix '-tion' in 'action' and 'nation' is usually pronounced": ('The suffix -tion is usually pronounced /shun/, as in "action" and "nation."', {
  '/tee-on/': '"Tee-on" is not how -tion sounds.',
  '/tie-on/': '"Tie-on" is not how -tion sounds.',
  '/ton/': '"Ton" is not how -tion sounds.',
 }),
 "In the word 'rainbow,' the two syllables are both": ('"Rain" has the ai vowel team and "bow" has the ow vowel team, so both syllables are vowel team syllables.', {
  'Closed syllables': 'Both syllables have vowel teams, not single short vowels.',
  'Open syllables': 'Open syllables end in a single vowel.',
  'Consonant-le syllables': 'Neither syllable ends in consonant-le.',
 }),
 "A narrative told by an outside narrator who knows all characters' thoughts uses": ("An outside narrator who knows all characters' thoughts uses third-person omniscient point of view.", {
  'First-person point of view': 'First person uses an "I" narrator inside the story.',
  'Second-person point of view': 'Second person uses "you."',
  'Third-person limited point of view': "Third-person limited knows one character's thoughts.",
 }),
 "'Right there,' 'think and search,' 'author and you' and 'on my own' are categories in": ('"Right There," "Think and Search," "Author and You" and "On My Own" are Raphael\'s Question-Answer Relationships, which teach where answers come from.', {
  'Reciprocal teaching roles': 'Reciprocal teaching uses predict, question, clarify, summarize.',
  'Story grammar elements': 'Story grammar elements are characters, setting, problem and so on.',
  'Literature circle job roles': 'Literature circle roles are jobs like discussion director.',
 }),
 'Questioning strategies in which students generate their own questions while reading improve comprehension because': ('When students make their own questions while reading, they must process the text actively. Self-questioning is a well-supported comprehension strategy.', {
  'They make reading faster': 'Self-questioning slows reading down; speed is not the goal.',
  'They avoid hard texts': 'It works with hard texts, not by avoiding them.',
  'They replace discussion': 'It supports discussion; it does not replace it.',
 }),
 'A first grader reads "went" as "want." She reads the first and last sounds correctly. What should she practice?': ('She reads the first and last sounds correctly and misreads only the short e, so she needs practice with the middle vowel.', {
  'Initial consonants': 'Her initial consonants are correct.',
  'Final consonants': 'Her final consonants are correct.',
  'Letter names': 'Letter names are not the need.',
 }),
 "A student reads 'unlocked' correctly by covering the prefix and suffix, reading the base, and then putting it together. This shows": ('Covering the prefix and suffix, reading the base and then putting the parts together is morphemic analysis used to decode.', {
  'Phonemic awareness': 'Phonemic awareness is about sounds, not word parts.',
  'Picture cue use': 'No pictures were used.',
  'Prosody': 'Prosody is reading with expression.',
 }),
 "Scarborough's reading rope shows that skilled reading requires": ("Scarborough's rope shows skilled reading weaves automatic word recognition with strategic language comprehension.", {
  'Phonics alone, practiced until it is automatic': 'Phonics alone is only part of word recognition.',
  'Speed reading of easy texts every day': 'Speed reading easy text is not part of the model.',
  'Vocabulary alone, with no word recognition': 'Vocabulary alone leaves out word recognition.',
 }),
 "The 'somebody, wanted, but, so, then' strategy helps students": ('"Somebody, Wanted, But, So, Then" gives a frame for a brief narrative summary: who, what they wanted, the problem, how it was solved and the ending.', {
  'Decode words': 'The strategy is for summarizing, not decoding.',
  'Read with expression': 'The strategy is not about expression.',
  'Spell words': 'The strategy is not about spelling.',
 }),
 'Which word contains a vowel-consonant-e (VCe) syllable?': ('"Hope" has the VCe pattern: the final e makes the o long.', {
  'Hopping': '"Hopping" is a closed syllable plus a suffix.',
  'Hoop': '"Hoop" has a vowel team.',
  'Hop': '"Hop" is a closed syllable.',
 }),
 'A student with dyslexia has strong listening comprehension but weak word reading. An appropriate accommodation during content-area learning is': ('Audio texts let the student learn grade-level content through listening, while decoding instruction continues.', {
  'Easier texts only, no grade-level work': 'Easier texts only limit access to grade-level content.',
  'More silent reading time alone': 'More silent reading does not help a weak decoder.',
  'Waiting until decoding is fluent': 'Waiting for fluent decoding delays access to content.',
 }),
 "Which word has the same number of phonemes as 'thick'?": ('"Thick" has three phonemes (/th/ /i/ /k/), and so does "sit" (/s/ /i/ /t/).', {
  'Truck': '"Truck" has four phonemes: /t/ /r/ /u/ /k/.',
  'Stripe': '"Stripe" has five: /s/ /t/ /r/ /ī/ /p/.',
  'Shelves': '"Shelves" has five: /sh/ /e/ /l/ /v/ /z/.',
 }),
 "'The wind whispered through the trees' is an example of": ('"The wind whispered" gives the wind a human action, so it is personification.', {
  'Simile': 'A simile uses "like" or "as."',
  'Onomatopoeia': '"Whisper" here is a human action, not a sound word imitating a noise.',
  'Hyperbole': 'There is no exaggeration.',
 }),
 "Which word is spelled with the '-dge' pattern because it follows a short vowel?": ('The spelling -dge follows a short vowel, as in "badge." The spelling -ge follows a long vowel, as in "cage."', {
  'Cage': '"Cage" has a long a, so it uses -ge.',
  'Huge': '"Huge" has a long u, so it uses -ge.',
  'Page': '"Page" has a long a, so it uses -ge.',
 }),
 'Which data source is best for deciding whether a classwide phonics lesson worked that day?': ('A quick formative check, such as having each student read five target words, shows that day whether the lesson worked.', {
  'An end-of-year test': 'An end-of-year test comes far too late.',
  'A parent survey': 'A parent survey is not reading data.',
  "Last year's scores": "Last year's scores are for different students.",
 }),
 "A teacher stops during a read-aloud to model, 'I'm wondering why the character said that. Let me reread.' The teacher is modeling": ('Saying her wondering and her choice to reread aloud is a think-aloud, which makes comprehension strategies visible.', {
  'A spelling lesson': 'The teacher is modeling comprehension, not spelling.',
  'Fluency practice': 'The teacher is modeling thinking, not fluency.',
  'A phonics review': 'The teacher is modeling comprehension, not phonics.',
 }),
 'A third grader reads grade-level text at 45 words correct per minute in fall. Compared with typical norms, this rate suggests': ('Fall grade 3 median ORF is roughly 80 to 90 words correct per minute (Hasbrouck and Tindal), so 45 is far below typical and needs follow-up.', {
  'Typical fluency for a third grader': '45 is well below typical for third grade.',
  'Advanced fluency for the grade': '45 is far below, not advanced.',
  'A result needing no action': 'A rate this low calls for diagnostic follow-up.',
 }),
 'A school uses screening data and finds 45 percent of first graders below benchmark. The data most strongly suggest a need to': ('When nearly half of students are below benchmark, the problem is core instruction. The school should examine and strengthen Tier 1.', {
  'Refer all of them for special education': 'Referring this many students ignores the core problem.',
  'Ignore the results': 'The data should be used, not ignored.',
  'Move them to second grade': 'Moving students ahead does not fix the gaps.',
 }),
 "A child is asked to say 'cat' without the /k/ and answers 'at.' The child has completed": ('Saying "cat" without /k/ to get "at" is initial phoneme deletion.', {
  'Final phoneme substitution': 'Substitution swaps a sound; here a sound is removed.',
  'Phoneme blending': 'Blending joins sounds.',
  'Onset-rime blending': 'Onset-rime blending joins parts; here a sound is removed.',
 }),
 'A kindergarten screener in the fall most appropriately includes': ('A fall kindergarten screener checks early predictors: letter naming, phonemic awareness and letter-sound knowledge.', {
  'Oral reading fluency of grade 3 passages': 'Grade 3 passage fluency is far too advanced.',
  'Essay writing': 'Essay writing is far too advanced.',
  'Silent reading comprehension': 'Silent reading comprehension is far too advanced.',
 }),
 'A school is choosing a reading program for students at risk for dyslexia. What kind of instruction benefits them most?': ('Students at risk for dyslexia benefit most from structured literacy: explicit, systematic and cumulative instruction.', {
  'Implicit and discovery-based': 'Implicit, discovery-based teaching is not effective for them.',
  'Random and literature-only': 'Random, literature-only teaching is not systematic.',
  'Visual-memory focused': 'Visual memory approaches are not effective for dyslexia.',
 }),
 'For an English learner, front-loading key vocabulary before reading a science text helps because it': ('Pre-teaching key vocabulary lowers the language load, so the English learner can focus on the science content.', {
  'Replaces reading': 'Front-loading prepares students to read; it does not replace reading.',
  'Is a test': 'Front-loading is teaching, not a test.',
  'Avoids discussion': 'Discussion still happens; front-loading supports it.',
 }),
 'A student reads 150 words in two minutes with 6 errors. What is the WCPM?': ('150 − 6 = 144 words correct in two minutes. Divide by 2 for one minute: 72 WCPM.', {
  '144': '144 is the two-minute total, not per minute.',
  '78': '78 does not subtract the errors correctly.',
  '75': '75 ignores the errors (150 ÷ 2).',
 }),
 "Which genre presents a true account of a person's life written by someone else?": ("A biography is a true account of a person's life written by someone else.", {
  'Autobiography': 'An autobiography is written by the person about their own life.',
  'Fantasy': 'Fantasy is fiction with magical or impossible elements.',
  'Fable': 'A fable is a short fictional story with a moral.',
 }),
 "To support comprehension of a complex sentence such as 'The scientist, who had studied bats for years, was surprised,' a teacher might": ('To unpack a complex sentence, find the main clause first ("The scientist was surprised"), then see how the inner clause ("who had studied bats for years") adds information.', {
  'Skip the sentence and read on': 'Skipping the sentence avoids building the skill.',
  'Read the sentence again faster': 'Reading faster does not clarify the structure.',
  'Spell each word in the sentence': 'Spelling words does not help with meaning.',
 }),
 "Students who know the word 'predict' and the prefix 'un-' can infer the meaning of 'unpredictable.' This demonstrates": ('Combining known parts, "un-" (not) + "predict" + "-able," to work out "unpredictable" is morphological analysis.', {
  'Phonemic awareness': 'Phonemic awareness is about sounds, not meaning.',
  'Context clues only': 'The meaning comes from word parts, not context.',
  'Sight word recall': 'Sight word recall is instant recognition, not analysis.',
 }),
 'A first-grade class looks at a photo of a frog with a caption below it. The teacher asks how the caption helps. What does a caption do for readers?': ('A caption explains an image and connects it to the content, often adding information.', {
  'Decorating the page': 'Captions carry information, not decoration.',
  'Listing page numbers': 'Page numbers are in the index or table of contents.',
  'Defining every word': 'Definitions are in the glossary.',
 }),
 'Sixth graders read an article and then write a summary of no more than 20 words. This task most directly builds': ('A summary limited to 20 words forces students to find the key ideas and condense them.', {
  'Copying sentences word for word': 'Copying sentences would not fit in 20 words or show understanding.',
  'Reading the article aloud': 'Reading aloud is not part of the task.',
  'Spelling the key vocabulary': 'The task is about ideas, not spelling.',
 }),
 'A student scores well on a decoding test but poorly on oral reading fluency. A reasonable hypothesis is that the student': ('Scoring well on decoding but poorly on fluency suggests the student decodes accurately but not yet automatically.', {
  'Cannot decode': 'The decoding test shows the student can decode.',
  'Has strong fluency': 'The fluency score is weak.',
  'Needs only comprehension work': 'Fluency is the clear need, not only comprehension.',
 }),
 "'Garden' contains which syllable types?": ('"Garden" divides gar-den. "Gar" is r-controlled and "den" is closed.', {
  'Open and closed': '"Gar" has an r after the vowel, so it is not open.',
  'Vowel team and VCe': 'There is no vowel team or silent e.',
  'Consonant-le and open': 'There is no -le ending.',
 }),
 'A first grader can say each sound in a four-sound word but forgets the first sound by the time she reaches the end. What may weak phonological memory make hard?': ('Phonological memory holds sounds in mind. When it is weak, children forget the first sounds before they can blend the whole word.', {
  'Naming colors quickly': 'Naming colors quickly is rapid naming (RAN).',
  'Writing letters neatly': 'Writing neatly is a motor skill.',
  'Seeing printed words': 'Seeing print is vision, not phonological memory.',
 }),
 'Rapid automatized naming (RAN) of letters or colors is often assessed because slow RAN': ('Slow rapid automatized naming predicts later reading fluency difficulties, so it is included in early screeners.', {
  'It measures vocabulary depth': 'RAN does not measure vocabulary.',
  'It measures spelling skill': 'RAN does not measure spelling.',
  'It predicts handwriting speed': 'RAN predicts reading fluency, not handwriting speed.',
 }),
 'Which pair of words shows that one phoneme can be spelled in different ways?': ('The /k/ sound is spelled c in "cat" and k in "kit," showing one phoneme can be spelled different ways.', {
  'Cat and bat': '"Cat" and "bat" have different first sounds.',
  'Kit and kite': '"Kit" and "kite" differ in vowel sound, not in how one phoneme is spelled.',
  'Sit and sat': '"Sit" and "sat" differ in their vowels.',
 }),
 "A teacher uses sentence frames such as 'I think ___ because ___' during discussion. This supports English learners by": ('Sentence frames like "I think ___ because ___" give English learners language structures to express their ideas and reasons.', {
  'Limiting thinking': 'Frames support thinking by giving words to express it.',
  'Replacing vocabulary': 'Frames give sentence structure, not vocabulary alone.',
  'Testing grammar': 'Frames are a support, not a grammar test.',
 }),
 'A diagnostic phonics survey shows a student knows short vowels, blends and digraphs but misses VCe words. Instruction should begin with': ('The student knows short vowels, blends and digraphs but misses VCe words, so instruction should start with the VCe pattern.', {
  'Letter names': 'Letter names are already known.',
  'Comprehension strategies': 'The gap is decoding, not comprehension.',
  'Prefixes': 'Prefixes come later in the sequence.',
 }),
 'An advanced second-grade reader finishes grade-level texts easily. The teacher should': ('An advanced reader needs more complex texts and deeper response tasks, while skill instruction continues where needed.', {
  'Have the student read the same books again': 'Rereading easy books gives no challenge.',
  'Assign extra worksheets': 'Extra worksheets add work, not challenge.',
  'Remove reading time': 'Reading time is needed for growth.',
 }),
 'A teacher uses a text with familiar vocabulary but complex ideas for a close reading lesson. Qualitative complexity factors include': ('Qualitative complexity factors include meaning (levels of ideas) and structure, which need human judgment.', {
  'Word frequency only': 'Word frequency is a quantitative factor.',
  'Sentence length only': 'Sentence length is a quantitative factor.',
  'The Lexile number alone': 'A Lexile number is quantitative.',
 }),
 'A teacher pairs a short story with a nonfiction article on the same topic. This practice supports': ('Pairing a story with a nonfiction article on the same topic supports comparing genres and integrating knowledge across texts.', {
  'Decoding new words': 'The goal is integration, not decoding.',
  'Practicing spelling': 'The goal is integration, not spelling.',
  'Reading faster aloud': 'The goal is integration, not speed.',
 }),
 'A first grader reads "stop" as "spot" and "was" as "saw." What does this error most likely reflect?': ('He reads all the letters but not in order ("spot" for "stop," "saw" for "was"), so he needs help tracking letter order from left to right.', {
  'A hearing problem': 'Nothing suggests hearing loss.',
  'Slow reading rate': 'Speed is not the issue.',
  'Weak vocabulary': 'Vocabulary is not the issue.',
 }),
 'Sharing assessment results with families is most helpful when teachers': ('Families are best helped when teachers explain results clearly, describe next steps and suggest ways to support reading at home.', {
  'Use only technical terms': 'Technical terms confuse families.',
  'Share only scores': 'Scores alone do not tell families what to do.',
  'Avoid discussing weaknesses': 'Weaknesses should be shared honestly, with a plan.',
 }),
 "A student's Tier 2 data show no progress after eight weeks of well-delivered intervention. Under MTSS, the team should": ('No progress after eight weeks of well-delivered Tier 2 calls for more intensive Tier 3 support and, if a disability is suspected, a referral for evaluation.', {
  'Continue unchanged for a year': 'Continuing an intervention that is not working wastes time.',
  'Stop all support': 'Stopping support is harmful.',
  'Retain the student': 'Retention is not an intervention.',
 }),
 "A teacher reads aloud an informational book above students' independent reading level. This mainly builds": ("Reading aloud a book above students' reading level builds vocabulary and knowledge through listening, since listening comprehension exceeds reading level in the early grades.", {
  'Decoding practice for each student': 'Students listen, so they do not practice decoding.',
  'Spelling of science words': 'The read-aloud is not a spelling lesson.',
  'Silent reading stamina': 'Listening does not build silent reading stamina.',
 }),
 'In an open-response assignment, a strong rationale for an instructional strategy': ('A strong rationale explains how the strategy addresses the specific need shown in the data.', {
  "Restates the student's name": 'Restating the name adds nothing.',
  'Lists unrelated strategies': 'Unrelated strategies do not support the choice.',
  'Summarizes the test': 'Summarizing the test is not a rationale.',
 }),
 'A teacher asks students to read a short article and its headings and then predict what each section will explain. This teaches students to use': ('Using headings to predict what each section explains teaches students to use text features to preview content.', {
  'Phonics to decode words': 'The task is about structure, not phonics.',
  'Spelling of headings': 'The task is not about spelling headings.',
  'Reading rate goals': 'The task is not about reading rate.',
 }),
 'A second grader reads "magnet" correctly as "mag-net" but reads "basket" as "ba-sket." What should the teacher teach?': ('"Basket" has two consonants between vowels, so it divides between them (VC/CV): bas-ket, not ba-sket.', {
  'Dividing before a single consonant': 'Dividing before a single consonant is V/CV, which does not fit "basket."',
  'Dividing after a vowel team': '"Basket" has no vowel team.',
  'Keeping the word as one syllable': '"Basket" has two syllables.',
 }),
 'A fourth grader reads words accurately but cannot explain what a science paragraph was about, and her listening comprehension of the same paragraph is also weak. The teacher should focus on': ('She reads accurately, but her listening comprehension is also weak, so the need is language and knowledge: build vocabulary and background knowledge.', {
  'More phonics and decoding drills': 'She decodes well.',
  'Timed fluency practice each day': 'She reads accurately, so fluency drills miss the need.',
  'Handwriting practice': 'Handwriting is unrelated.',
 }),
 "A teacher says each sound of 'lamp' with a short pause and students say the word. To increase difficulty, the teacher could": ('Longer pauses between sounds make students hold the sounds in memory longer, which makes blending harder.', {
  'Use two-phoneme words': 'Words with fewer sounds are easier, not harder.',
  'Use pictures': 'Pictures give clues and make it easier.',
  'Say the whole word first': 'Saying the whole word first gives away the answer.',
 }),
 'A teacher uses a retell rubric after a student reads a passage. This informal measure assesses': ('A retell rubric assesses comprehension of key ideas and their sequence.', {
  'Decoding only': 'A retell does not measure decoding.',
  'Rate only': 'A retell does not measure rate.',
  'Spelling': 'A retell does not measure spelling.',
 }),
 'For a group of students who need help with vowel teams, an appropriate lesson includes': ('A vowel team lesson should include explicit modeling of the pattern, guided word reading, decodable text practice and spelling.', {
  'Silent reading of any book': 'Silent reading of any book is not targeted.',
  'Spelling tests without teaching': 'Testing without teaching gives no instruction.',
  'Only comprehension questions': 'Comprehension questions do not teach decoding.',
 }),
 'Teaching students to preview headings and subheadings before reading helps them': ('Previewing headings and subheadings helps students predict content and see how the text is organized.', {
  'Spell new words': 'Previewing does not teach spelling.',
  'Decode new words': 'Previewing does not teach decoding.',
  'Read much faster': 'Previewing supports understanding, not speed.',
 }),
 'Which word contains an inflectional ending that adds a syllable?': ('After t or d, the -ed ending is pronounced /ed/ and adds a syllable: want-ed.', {
  'Jumped': 'In "jumped," -ed says /t/ and adds no syllable.',
  'Played': 'In "played," -ed says /d/ and adds no syllable.',
  'Hopped': 'In "hopped," -ed says /t/ and adds no syllable.',
 }),
 'Structured literacy instruction for students with dyslexia includes': ('The International Dyslexia Association describes structured literacy as explicit teaching of phonology, sound-symbol links, syllables, morphology, syntax and semantics.', {
  'Colored overlays and vision training': 'Colored overlays and vision training lack evidence.',
  'Guessing from context and pictures': 'Guessing from context and pictures is not structured literacy.',
  'Memorizing words by their shapes': 'Memorizing shapes is not structured literacy.',
 }),
 "The plural -s in 'dogs' is pronounced": ('After a voiced sound like /g/, plural -s is pronounced /z/: "dogs."', {
  '/s/': '/s/ follows voiceless sounds, as in "cats."',
  'Silent': 'The ending is pronounced.',
  '/iz/': '/iz/ follows s, x, z, sh and ch, as in "boxes."',
 }),
 'A kindergarten teacher is planning how to introduce a new letter sound. Which sequence best follows research?': ('Research supports explicit instruction: model the sound, practice with feedback, then apply it in words and text.', {
  'Apply in text, then model the sound': 'Applying before modeling is backward.',
  'Test first, then teach the sound': 'Testing first is not the best way to introduce a sound.',
  'Show a picture with no modeling': 'A picture without modeling is not explicit teaching.',
 }),
 "The word 'transportation' contains": ('"Transportation" has a prefix (trans-, across), a root (port, carry) and suffixes (-ate, -ion, often taught together as -ation).', {
  'Two base words joined': 'It is not two base words joined.',
  'One root and no affixes': 'It has several affixes, not none.',
  'A base and one inflection': 'Its suffixes are derivational, not one inflection.',
 }),
 'A teacher gives a phonemic awareness screener to all kindergartners in the fall. The main purpose is to': ('A fall phonemic awareness screener identifies kindergartners who may need extra support early.', {
  'Assign grades': 'Screeners are not for grades.',
  'Diagnose dyslexia': 'A screener alone cannot diagnose dyslexia.',
  'Group students permanently': 'Groups should change as students grow.',
 }),
 "A reader who recognizes 'stop' on a red sign but not in a book is in Ehri's": ('Recognizing "stop" only on a red sign means the child uses visual and context cues, not letters. This is Ehri\'s pre-alphabetic phase.', {
  'Full alphabetic phase': 'A full alphabetic reader would decode the word anywhere.',
  'Consolidated phase': 'Consolidated readers use letter chunks.',
  'Automatic phase': '"Automatic phase" is not one of Ehri\'s phases.',
 }),
 'A student decodes poorly but understands texts well when they are read aloud. In the Simple View, this profile suggests': ('Poor decoding with strong understanding of texts read aloud points to a word recognition (decoding) weakness in the Simple View.', {
  'A language comprehension weakness': 'Language comprehension is strong.',
  'No difficulty': 'Weak decoding is a real difficulty.',
  'A vision problem': 'Nothing suggests a vision problem.',
 }),
 'Transferable skills from Spanish to English literacy include': ('Many consonant sounds and the alphabetic principle transfer from Spanish to English literacy.', {
  'Silent e and vowel teams': 'Silent e and most vowel teams do not exist in Spanish.',
  'Irregular English spellings': 'Irregular English spellings are not shared with Spanish.',
  'The English vowel system as a whole': 'The English vowel system differs greatly from Spanish.',
 }),
 "A student explains that a story's setting during a drought makes the characters' choices harder. The student is analyzing": ("Explaining how a drought makes characters' choices harder analyzes how the setting shapes the plot.", {
  "The story's rhyme scheme": 'Rhyme scheme is a poetry element.',
  "The author's biography": "The author's biography is outside the text.",
  "The book's page count": 'Page count is not analysis.',
 }),
 "A student spells 'chimney' as CHIMNY. This error involves": ('"Chimney" is spelled correctly except for the unstressed final syllable, -ey, which is the tricky part.', {
  'A consonant blend': 'There is no blend error.',
  'A vowel team in the first syllable': 'The first syllable is spelled correctly.',
  'A prefix': 'The word has no prefix.',
 }),
 "Which response shows a student can segment onset and rime in 'clap'?": ('The onset is the consonants before the vowel (cl), and the rime is the vowel and what follows (ap): /cl/ /ap/.', {
  '/c/ /l/ /a/ /p/': 'Saying every sound is full phoneme segmentation.',
  '/cla/ /p/': 'The rime is the vowel and what follows, /ap/, not /p/.',
  'clap': 'Saying the whole word is not segmenting.',
 }),
 "A student reads 'chair' correctly but spells it CHAR. The teacher should teach the spelling pattern": ('The /air/ sound in "chair" is spelled -air, so the student needs to learn that pattern.', {
  '-ar': '"-ar" says /ar/ as in "car."',
  '-ir': '"-ir" says /er/ as in "bird."',
  '-ear': '"-ear" usually says /ear/ as in "hear."',
 }),
 'The three pronunciations of -ed are': ('The -ed ending has three pronunciations: /t/ (jumped), /d/ (played) and /ed/ (wanted).', {
  '/a/, /e/, /i/': 'These are vowel sounds, not -ed endings.',
  '/s/, /z/, /iz/': 'These are the plural -s pronunciations.',
  'Only /ed/': '-ed has three pronunciations, not one.',
 }),
 'A third-grade class has read a fable and now a new story. The teacher wants students to connect the two. Which question does that?': ("Asking how this story's theme compares with last week's fable connects the two texts.", {
  "What color was the main character's hat?": 'A hat color is a detail from one text.',
  'What happens first in this story?': 'The first event concerns only one text.',
  'How many pages long is this story?': 'Page count is not comprehension.',
 }),
 "A teacher asks students to choose which sentence uses 'brittle' correctly. This is a": ('Choosing which sentence uses "brittle" correctly asks students to apply the word\'s meaning in context.', {
  'Phonics task': 'The task is about meaning, not phonics.',
  'Fluency task': 'The task is not about reading rate.',
  'Spelling task': 'The task is not about spelling.',
 }),
 'A first grader can blend three phonemes orally but not four. The teacher is planning practice words. Which word will be hardest for him?': ('"Stop" has four phonemes (/s/ /t/ /o/ /p/), so it will be hardest for a child who can blend only three.', {
  'Ship': '"Ship" has three phonemes: /sh/ /i/ /p/.',
  'Rain': '"Rain" has three phonemes: /r/ /ā/ /n/.',
  'Back': '"Back" has three phonemes: /b/ /a/ /k/.',
 }),
 "A teacher asks, 'Which word has the /ŏ/ sound in the middle: pot, pit, pat?' Students must": ('Students must isolate the middle sound in each word and compare them to find /ŏ/ in "pot."', {
  'Blend syllables into words': 'The task does not blend syllables.',
  'Name the letters in order': 'The task is oral and does not name letters.',
  'Count the words in a sentence': 'The task does not count words.',
 }),
 'Tier 1 reading instruction should be': ('Tier 1 is evidence-based core reading instruction for all students, with differentiation. Strong core teaching prevents many reading difficulties.', {
  'Only for struggling readers': 'Tier 1 is for all students, not only those who struggle.',
  'Optional': 'Core instruction is required, not optional.',
  'Only independent reading': 'Independent reading alone is not instruction.',
 }),
 "Asking students 'What does the author want you to believe, and how do they try to convince you?' addresses": ("Asking what the author wants readers to believe and how they try to convince them addresses the author's purpose and persuasive techniques.", {
  'Decoding skill': 'The question is about meaning, not decoding.',
  'Rate of reading': 'The question is not about reading rate.',
  'Spelling skill': 'The question is not about spelling.',
 }),
 'Which suffix changes a verb into a noun?': ('The suffix -ment changes a verb into a noun: "enjoy" becomes "enjoyment."', {
  '-ly': '-ly makes adverbs.',
  '-ed': '-ed marks past tense, an inflection.',
  '-est': '-est makes superlative adjectives.',
 }),
 'In the Simple View of Reading, a student with strong decoding and strong language comprehension is most likely to be': ('In the Simple View, strong decoding and strong language comprehension together produce a good reader.', {
  'A poor reader': 'With both parts strong, the student is not a poor reader.',
  'A hyperlexic reader': 'Hyperlexia is strong decoding with weak comprehension.',
  'A dyslexic reader': 'Dyslexia involves weak decoding, but decoding is strong here.',
 }),
 "A student identifies that a poem's repeated line emphasizes the speaker's loneliness. The student is analyzing": ('Explaining that a repeated line emphasizes loneliness analyzes how repetition adds meaning to a poem.', {
  'Spelling of the poem': 'The analysis is about meaning, not spelling.',
  'Decoding of words': 'The analysis is about meaning, not decoding.',
  'Counting the rhymes': 'Counting rhymes is not analyzing meaning.',
 }),
 'A first-grade teacher asks students how the plural ending in "boxes" is pronounced. What is the answer?': ('After s, x, z, ch and sh, the plural ending is pronounced /iz/ and adds a syllable: "box-es."', {
  '/z/': '/z/ is used after voiced sounds, as in "dogs."',
  '/s/': '/s/ is used after voiceless sounds, as in "cats."',
  '/ed/ (or /id/)': '/ed/ is a past-tense ending, not a plural.',
 }),
 "A teacher asks students to explain how a biography's chronological structure helps readers understand the subject's life. This addresses": ("Explaining how chronological order helps readers follow a subject's life connects text structure to meaning.", {
  'Spelling of dates': 'The question is about structure, not spelling dates.',
  'Decoding names': 'The question is about structure, not decoding names.',
  'Reading speed': 'The question is not about reading speed.',
 }),
 'An informational paragraph begins with a general statement followed by examples. The structure is': ('A general statement followed by examples is a main idea with supporting details.', {
  'Compare and contrast': 'Nothing is being compared.',
  'Problem and solution': 'No problem is presented.',
  'Cause and effect': 'No causes and effects are described.',
 }),
 'A science text explains how a seed becomes a plant in stages. The text structure is': ('A text that explains how a seed becomes a plant in stages uses sequence structure.', {
  'Compare and contrast': 'Nothing is being compared.',
  'Problem and solution': 'No problem is presented.',
  'Description only': 'The stages are in order, so it is sequence, not only description.',
 }),
 'Story elements are most useful to teach because they': ('Story elements give students a frame for stories, which supports comprehension and recall.', {
  'They make stories shorter': 'Teaching story elements does not shorten stories.',
  'They replace reading': 'Story elements support reading; they do not replace it.',
  'They teach spelling': 'Story elements are about comprehension, not spelling.',
 }),
 'A second-grade teacher works with Spanish-speaking students learning to read in English. Which English spelling feature is not found in Spanish and needs explicit teaching?': ('Spanish vowels are spelled consistently. English silent e and its many vowel spellings are not found in Spanish and need explicit teaching.', {
  'Letters that stand for consonants': 'Letters for consonants are shared by both languages.',
  'Reading left to right': 'Both languages are read left to right.',
  'Using an alphabet': 'Both languages use an alphabet.',
 }),
 "A teacher uses a think-aloud to show how she figures out the meaning of 'reluctant' from surrounding sentences. This models": ('The teacher\'s think-aloud models using context from surrounding sentences to infer what "reluctant" means.', {
  'Spelling the word aloud': 'Spelling the word aloud is not using context.',
  'Sounding out each letter': 'Sounding out letters is decoding, not meaning.',
  'Copying a dictionary entry': 'Copying a dictionary entry is not using context.',
 }),
 'A student reads a passage and summarizes it by copying the first sentence of each paragraph. The teacher should teach': ('Copying first sentences is not summarizing. The student needs to learn to find the main ideas and restate them briefly.', {
  'Spell the first words': 'Spelling is not the need.',
  'Read the passage faster': 'Speed is not the need.',
  'Decode longer words': 'Decoding is not the need.',
 }),
 "A teacher teaches 'precipitation,' 'condensation' and 'evaporation' during a weather unit. These are": ('"Precipitation," "condensation" and "evaporation" are domain-specific science terms, so they are Tier 3 words.', {
  'Tier 1 words': 'Tier 1 words are everyday words.',
  'Tier 2 words': 'Tier 2 words are general academic words used across subjects.',
  'High-frequency words': 'These are not high-frequency words.',
 }),
 'A teacher has students write a brief response after each section of a text. This practice': ('Writing a brief response after each section helps students monitor their understanding and deepens comprehension.', {
  'Replaces reading the text': 'Writing about the text does not replace reading it.',
  'Tests spelling only': 'The purpose is understanding, not spelling.',
  'Wastes reading time': 'Writing about reading is a good use of time.',
 }),
 'Retelling a story with a beginning, middle and end supports': ('Retelling a story with a beginning, middle and end builds story comprehension and oral language.', {
  'Spelling and handwriting': 'Retelling is oral and not about spelling or handwriting.',
  'Decoding of new words': 'Retelling does not teach decoding.',
  'Speed of silent reading': 'Retelling is not about silent reading speed.',
 }),
 "Teaching students to read 'dis-cuss,' 'dis-like' and 'dis-ap-pear' by first locating the prefix helps them": ('Finding the prefix first lets students decode long words in chunks, since prefixes are reliable units.', {
  'Memorize them by shape': 'Chunking is decoding, not memorizing shapes.',
  'Guess from context': 'Chunking uses the letters, not context guessing.',
  'Skip long words': 'The strategy helps students read long words, not skip them.',
 }),
 'Fifth graders are judging a website about climate for a report. The teacher gives them a checklist question. Which question best supports evaluating the text?': ('Evaluating a website means checking whether it is current and whether its claims are supported by evidence.', {
  'How many pages does the text have?': 'Page count does not show reliability.',
  "What color is the book's cover?": 'Cover color is irrelevant.',
  'Who is your favorite character?': 'A favorite character is not evaluation of an informational site.',
 }),
 'Fluency instruction that combines a teacher model, repeated reading and performance is most similar to': ("Readers' theater combines a teacher model, repeated reading and a performance.", {
  'Round-robin reading of the chapter': 'Round-robin reading has no rehearsal or performance.',
  'Silent sustained reading alone': 'Silent reading alone has no model or performance.',
  'Phonics worksheets with no reading': 'Worksheets involve no reading practice.',
 }),
 'A first grader reads "dig" correctly but reads "big" as "dig." He makes this error often. What should the teacher provide?': ('A frequent b/d confusion calls for explicit discrimination practice, such as linking each letter to a key word and mouth movement.', {
  'Ignoring it until it fades': 'Ignoring it lets the error become a habit.',
  'More silent reading': 'Silent reading does not target the confusion.',
  'A vision referral at once': 'Letter confusions like this are not a vision problem.',
 }),
 'A sidebar in an informational text usually provides': ('A sidebar is a box beside the main text that gives extra related information.', {
  'The main idea of the whole book': 'The main idea is in the main text.',
  'The table of contents': 'The table of contents is at the front of the book.',
  'The index': 'The index is at the back of the book.',
 }),
 'A teacher uses a one-minute timed reading every week and graphs the results with the student. This mainly helps': ('Weekly timed readings graphed with the student monitor progress and motivate by showing growth.', {
  'Replace instruction': 'Monitoring supports instruction; it does not replace it.',
  'Teach vocabulary': 'Timed readings do not teach vocabulary.',
  'Assess spelling': 'Timed readings do not assess spelling.',
 }),
 'An open-response assignment asks for one strength, one need, an instructional strategy and a rationale. A response that names the need without citing data would be weak because': ("An open response must support its claims with evidence from the student's work. Naming a need without data leaves the claim unsupported.", {
  'It is too short': 'Length is not the main problem.',
  'It uses vocabulary': 'Using vocabulary is fine.',
  'It is organized': 'Organization is fine; the missing evidence is the problem.',
 }),
 'Which accommodation supports a student with dyslexia on a science test without changing what is measured?': ('Reading a science test aloud removes the decoding barrier without changing what is measured, since the test measures science, not reading.', {
  'Removing questions': 'Removing questions changes the test.',
  'Lowering the passing score': 'Lowering the passing score changes the standard.',
  'Giving the answers': 'Giving answers invalidates the test.',
 }),
 'When reading a persuasive text, students should be taught to distinguish': ('When reading persuasive texts, students should separate facts, which can be checked, from opinions.', {
  'Vowels from consonants': 'Vowels and consonants are about sounds, not persuasion.',
  'Rhymes from non-rhymes': 'Rhyme is not relevant to persuasion.',
  'Nouns from verbs only': 'Grammar alone does not reveal persuasion.',
 }),
 'Which words share the same vowel sound spelled three ways?': ('"Her," "bird" and "turn" share the same r-controlled /er/ sound, spelled er, ir and ur.', {
  'Hat, hate, heat': '"Hat," "hate" and "heat" have different vowel sounds.',
  'Pin, pine, pen': '"Pin," "pine" and "pen" have different vowel sounds.',
  'Cup, cap, cop': '"Cup," "cap" and "cop" have different vowel sounds.',
 }),
 "A teacher says 'sunshine' and asks students to say it without 'shine.' Which level of phonological awareness does this target?": ('Removing "shine" from "sunshine" deletes a whole word part, an early compound word or syllable-level task.', {
  'Phoneme level': '"Shine" is a word part, not a single phoneme.',
  'Word-in-sentence level': 'The task works within one word, not a sentence.',
  'Onset-rime level': 'Onset-rime splits within one syllable at the vowel.',
 }),
 "A child correctly reads 'frog' by blending /f/ /r/ /o/ /g/. Ehri would place this reader in at least the": ('Blending every sound in "frog" shows the reader uses all letter-sounds, which places him in at least Ehri\'s full alphabetic phase.', {
  'Pre-alphabetic phase': 'Pre-alphabetic readers do not blend sounds.',
  'Logographic phase only': 'The logographic stage is pre-alphabetic.',
  'Partial alphabetic phase only': 'Partial alphabetic readers do not decode every letter.',
 }),
 'Which is a characteristic of academic language?': ('Academic language uses precise words and complex sentence structures.', {
  'Slang and short phrases': 'Slang is informal.',
  'Simple, everyday words': 'Simple everyday words are informal.',
  'Text-message spellings': 'Text-message spellings are informal.',
 }),
 'Hirsch and others argue that knowledge-rich curricula improve comprehension because': ('Hirsch and others argue that comprehension depends heavily on background knowledge of the topic, so knowledge-rich curricula improve comprehension.', {
  "Reading skills are general and content doesn't matter": 'They argue content matters greatly, not that skills are general.',
  'Knowledge replaces decoding': 'Knowledge does not replace decoding.',
  'They are shorter': 'Length is not the reason.',
 }),
 'A teacher notices that an English learner confuses /b/ and /v/ when reading aloud. This is most likely due to': ('In Spanish, b and v often represent the same sound, so confusing them in English reflects differences between sound systems.', {
  'A reading disability': 'A sound difference from the home language is not a disability.',
  'Lack of effort': 'The confusion is not about effort.',
  'Vision problems': 'The confusion is not a vision problem.',
 }),
 "When decoding 'nevertheless,' a student breaks it into 'nev-er-the-less.' This shows": ('Breaking "nevertheless" into nev-er-the-less shows syllabication, which makes long words manageable.', {
  'Guessing': 'The student is using a plan, not guessing.',
  'Picture cue use': 'No picture is involved.',
  'Phoneme deletion': 'Nothing is deleted.',
 }),
 'Data from a classwide spelling inventory show most students are in the within-word pattern stage. Instruction should focus on': ('When most students are in the within word pattern stage, instruction should focus on long vowel patterns and other within-word spellings.', {
  'Letter names': 'Letter names are too basic for this stage.',
  'Greek and Latin roots': 'Greek and Latin roots are too advanced.',
  'Prefixes only': 'Prefixes alone are too narrow and come later.',
 }),
 'A spelling program that sorts words by pattern (for example, -ck versus -k endings) supports': ('Sorting words by pattern helps students discover and apply orthographic patterns, such as -ck after a short vowel.', {
  'Rote memorization': 'Sorting builds understanding, not rote memory.',
  'Handwriting': 'Sorting is not handwriting practice.',
  'Comprehension': 'Sorting is about spelling, not comprehension.',
 }),
 "An assessment shows a student's reading comprehension is low but oral reading fluency is at benchmark. A next step is to assess": ('A student with benchmark fluency but low comprehension should be assessed for vocabulary, background knowledge and comprehension strategies.', {
  'Letter names': 'Letter names are clearly known.',
  'Phonemic awareness only': 'Fluency is fine, so phonemic awareness is unlikely to be the issue.',
  'Handwriting': 'Handwriting is unrelated.',
 }),
 'A teacher selects a high-quality picture book to read aloud to fifth graders to introduce a historical period. This mainly builds': ('A quality picture book read aloud to introduce a historical period builds background knowledge at any age.', {
  'Phonics skills': 'A read-aloud does not build phonics skills.',
  'Spelling accuracy': 'A read-aloud does not teach spelling.',
  'Handwriting skills': 'A read-aloud does not teach handwriting.',
 }),
 "A student's progress monitoring scores are flat for six weeks. The first question the team should ask is": ("When scores stay flat, the team should first check fidelity and fit: was the intervention delivered as planned, and does it match the student's need?", {
  'Is the student lazy?': 'Blaming the student does not help.',
  'Should we stop monitoring?': 'Monitoring should continue.',
  'Can we change the goal to fit?': 'The goal should fit the data, not be changed to hide a problem.',
 }),
 'A diagnostic decoding survey that moves from CVC words to multisyllabic words helps the teacher': ("A survey that moves from CVC to multisyllable words finds the point in the phonics sequence where a student's skills break down, which is where instruction starts.", {
  'Rank students': 'It is not used to rank students.',
  'Assign grades': 'It is not used for grades.',
  'Measure comprehension': 'It measures decoding, not comprehension.',
 }),
 'A parent asks why her child is in a reading intervention group. The teacher should': ('The teacher should share the screening and diagnostic data, the skills being targeted and how progress will be monitored.', {
  'Refuse to explain': 'Families deserve a clear explanation.',
  'Use technical jargon only': 'Jargon confuses families.',
  "Say it's random": 'Placement is based on data, not chance.',
 }),
 'Students are reading an article that describes how two kinds of frogs are alike and different. The most helpful organizer is': ('A Venn diagram shows likenesses and differences, so it fits a compare-and-contrast article.', {
  'A timeline': 'A timeline shows sequence.',
  'A flowchart of steps': 'A flowchart of steps shows sequence.',
  'A story map': 'A story map shows narrative elements.',
 }),
 'A teacher uses a sound wall organized by phonemes rather than a word wall organized by letters. A benefit is that students': ('A sound wall is organized by speech sounds, so students can find the different spellings for a sound they hear.', {
  'Learn alphabetical order': 'A sound wall is not alphabetical.',
  'Avoid spelling': 'A sound wall supports spelling.',
  'Memorize shapes': 'A sound wall links sounds to spellings, not shapes.',
 }),
 "Assimilated prefixes, such as 'il-' in 'illegal' and 'im-' in 'impossible,' are forms of": ('Assimilated prefixes like il- and im- are forms of in- (meaning not). The n changes to match the next letter.', {
  'Re-': '"Re-" means again.',
  'Sub-': '"Sub-" means under.',
  'Pre-': '"Pre-" means before.',
 }),
 'Which is an example of an outcome assessment in reading?': ('An end-of-year state reading test summarizes achievement, so it is an outcome assessment.', {
  'A weekly one-minute fluency probe': 'A weekly fluency probe is progress monitoring.',
  'A phonics survey': 'A phonics survey is diagnostic.',
  'An exit ticket': 'An exit ticket is formative.',
 }),
 'When choosing a progress-monitoring tool, a teacher should look for': ('A good progress-monitoring tool is brief, reliable and valid, with equivalent forms so growth can be tracked often.', {
  'Long tests given once a year': 'Long yearly tests are too infrequent.',
  'Fun activities': 'Fun activities are not measures.',
  'Unscored tasks': 'Unscored tasks give no data.',
 }),
 "A reading assessment that is given in English to a newcomer English learner may underestimate the student's": ("A reading test in English may underestimate a newcomer's reading ability and knowledge, because language proficiency affects test performance.", {
  'Height': 'Height is not measured.',
  'Attendance': 'Attendance is not measured.',
  'Age': 'Age is not measured.',
 }),
 'An effective intervention plan specifies': ('A strong intervention plan names the target skill, the approach, how often and in what group size, and how progress will be monitored.', {
  "The student's name, grade and the reading program the class uses": 'Name, grade and class program leave out the skill, schedule and monitoring.',
  'The grade-level standard and the date of the next report card': "A standard and report card date leave out the plan's key parts.",
  'The title of the book the student will read during the group': 'A book title alone is not a plan.',
 }),
 'A teacher asks students to identify what the author implies about a character through dialogue. Students are': ('Working out what dialogue implies about a character is inferring character traits.', {
  'Decoding dialogue': 'The task is about meaning, not decoding dialogue.',
  'Spelling names': 'Spelling names is not the task.',
  'Counting the lines': 'Counting lines is not analysis.',
 }),
 "A student's family history includes reading difficulties, and the student struggles with rhyming in preschool. The best action is to": ('A family history of reading difficulty plus weak rhyming are early risk signs. The best action is early phonological awareness support with progress monitoring.', {
  'Wait until grade 3': 'Waiting until grade 3 loses valuable time.',
  'Diagnose dyslexia immediately': 'It is too early to diagnose dyslexia from these signs.',
  'Avoid reading': 'Reading should continue; avoiding it does not help.',
 }),
 "A student reads 'The cat sat on the mat' fluently but reads a science passage slowly with many pauses. The most likely reason is": ('Fluency varies with how familiar the words and topic are. Slow reading of a science passage most likely reflects less familiar vocabulary.', {
  'Poor vision': 'Nothing suggests a vision problem.',
  'Lack of interest only': 'Interest may matter, but unfamiliar words are the likely cause.',
  'Poor handwriting': 'Handwriting is unrelated to reading speed.',
 }),
 'Which practice best supports comprehension in content-area classes such as science?': ('In content classes, comprehension improves when teachers teach key words, text structure and discussion along with the content.', {
  'Skipping texts and lecturing only': 'Skipping texts leaves students with little reading.',
  'Phonics drills in place of science': 'Phonics drills do not teach science content.',
  'Silent reading with no support at all': 'Silent reading with no support is weak for hard texts.',
 }),
 'Which suffix changes an adjective into an adverb?': ('The suffix -ly changes an adjective into an adverb: "quick" becomes "quickly."', {
  '-ness': '-ness makes nouns.',
  '-er': '-er compares or names a person who does something.',
  '-ful': '-ful makes adjectives.',
 }),
 'A second grader says a character is "mean" but can\'t point to anything in the story. The teacher wants to build evidence-based thinking. What should she ask him to do?': ('To build evidence-based thinking, the teacher should ask him to find words or actions in the story that back up "mean."', {
  'Accept the answer without evidence': 'Accepting an unsupported answer does not build evidence use.',
  'Move on to the next question': 'Moving on skips the teaching moment.',
  'Give the student the right answer': 'Giving the answer does not build his own thinking.',
 }),
 'A teacher provides an English learner with a bilingual glossary during a science reading assignment. This is': ('A bilingual glossary is a support that gives an English learner access to the science content while keeping the same expectations.', {
  'A modification that lowers expectations': 'A glossary does not lower expectations.',
  'Unnecessary': 'It helps the student understand key words.',
  'A test': 'A glossary is a support, not a test.',
 }),
 'Which result would most likely trigger a diagnostic assessment?': ('A student who scores below benchmark on a screener should get a diagnostic assessment to find the specific skill gaps.', {
  'A student scoring well above benchmark': 'Scoring well above benchmark does not signal risk.',
  'A student with perfect attendance': 'Attendance does not indicate a reading need.',
  'A student who likes reading': 'Liking reading is not a risk sign.',
 }),
 "Interactive vocabulary activities such as 'Would you rather be considered frugal or extravagant?' promote": ('Questions like "Would you rather be frugal or extravagant?" make students reason with word meanings, which promotes deep processing.', {
  'Spelling practice': 'The activity is about meaning, not spelling.',
  'Decoding practice': 'The activity is about meaning, not decoding.',
  'Fluency timing': 'The activity is not timed.',
 }),
 'Which word would be most appropriate in a first-grade decodable text early in the year?': ('Early first-grade decodable texts use regular CVC words such as "map."', {
  'Thought': '"Thought" has the complex ough spelling.',
  'Through': '"Through" has the complex ough spelling.',
  'Laugh': '"Laugh" has the complex augh spelling.',
 }),
 "Before reading 'The Tortoise and the Hare,' a teacher asks students what they know about tortoises and hares. This activates": ('Asking what students know about tortoises and hares before reading activates prior knowledge, which prepares them to understand the story.', {
  'Decoding': 'The question is about knowledge, not decoding.',
  'Fluency': 'The question is not fluency practice.',
  'Spelling rules': 'The question is not about spelling.',
 }),
 'Letter-sound correspondences that are taught first should usually include': ('Teaching a few high-use consonants plus a short vowel early lets students blend and read real words like "sat" and "map" quickly.', {
  'Consonants first, with vowels added in the second year': 'Without vowels, students cannot build words.',
  'Long vowel patterns, since they say their names': 'Long vowel patterns are usually taught later.',
  'Consonant digraphs like sh, ch and th first': 'Digraphs are usually taught after single consonants.',
 }),
 'Differentiated small-group instruction in a reading block works best when': ('Small groups work best when formed and adjusted using current data, so each group gets what it needs.', {
  'Groups are fixed all year': 'Fixed groups ignore growth.',
  'Groups are chosen by friendship': 'Friendship groups do not share skill needs.',
  'Every group does the same lesson': 'The same lesson for all groups ignores different needs.',
 }),
 'Students with dyslexia often show strengths in': ('Dyslexia is specific to word-level reading and spelling. Many people with dyslexia have strengths in reasoning, listening comprehension or creativity.', {
  'Decoding': 'Decoding is the core weakness in dyslexia.',
  'Spelling': 'Spelling is often weak in dyslexia.',
  'Rapid naming': 'Rapid naming is often slow in dyslexia.',
 }),
 'Wide reading at an independent level mainly supports fluency by': ('Wide reading at an independent level gives many exposures to words, which builds automatic recognition.', {
  'Teaching new phonics patterns': 'Wide reading does not teach new phonics patterns.',
  'Testing comprehension': 'Wide reading is practice, not testing.',
  'Reducing practice': 'Wide reading increases practice.',
 }),
 "A student's running record shows many meaning-based substitutions that don't match the letters, such as 'pony' for 'horse.' Instruction should emphasize": ('Substituting "pony" for "horse" shows the student is using meaning but not the letters. Instruction should emphasize attending to the print and decoding.', {
  'Guessing from pictures': 'Guessing from pictures is the source of the problem.',
  'Skipping words': 'Skipping words avoids decoding.',
  'Reading faster': 'Reading faster does not fix attention to print.',
 }),
 "A school's Tier 2 group meets three times a week for 20 minutes. If students are not progressing, one way to intensify is to": ('Tier 2 can be intensified by adding time or frequency, making groups smaller or making instruction more explicit.', {
  'Reduce time': 'Less time weakens support.',
  'Stop progress monitoring': 'Monitoring should continue.',
  'Change to silent reading': 'Silent reading is less intensive, not more.',
 }),
 "A student's oral reading lacks expression even though rate and accuracy are good. An effective activity is": ("Readers' theater with modeling of how characters would sound builds expression (prosody).", {
  'Nonsense word drills': 'Nonsense word drills do not build expression.',
  'Letter-name practice': 'Letter-name practice does not build expression.',
  'Copying sentences': 'Copying sentences does not build expression.',
 }),
 "When a word has several meanings, the reader's best strategy is to": ('When a word has several meanings, the reader should use context to decide which meaning fits.', {
  'Choose the first dictionary definition': 'The first dictionary definition may not fit the sentence.',
  'Skip it': 'Skipping the word loses meaning.',
  'Ask a friend to spell it': 'Spelling does not reveal meaning.',
 }),
 'To challenge advanced readers, a teacher could': ('Advanced readers are challenged by complex texts, analysis tasks and independent research.', {
  'Assign more of the same worksheets': 'More of the same worksheets is not challenge.',
  'Have them only help peers': 'Only helping peers replaces their own learning.',
  'Skip their reading time': 'Reading time is needed for growth.',
 }),
 'Reading complex texts aloud to students who cannot yet read them independently allows students to': ('Reading complex texts aloud lets students meet grade-level words and ideas they cannot yet read on their own, since listening comprehension outpaces reading in the early grades.', {
  'Skip all reading practice': 'Read-alouds add to reading practice; they do not replace it.',
  'Learn to decode faster': 'Listening does not teach decoding.',
  'Avoid hard vocabulary': 'Read-alouds expose students to hard vocabulary.',
 }),
 "A third grader can tell what happened in a story. She can't explain why it matters or what it shows about the characters. What should the teacher focus on?": ('She can retell events but not explain their meaning, so she needs work on inferential comprehension: why events matter and what they show about characters.', {
  'Decoding of multisyllable words': 'Retelling shows decoding is not the need.',
  'Spelling of story vocabulary': 'Spelling is not the need.',
  'Oral reading rate and accuracy': 'Rate and accuracy are not the need.',
 }),
 'Which word begins with a consonant digraph rather than a blend?': ('"Wh" in "whale" is a digraph: two letters that make one sound. "Br," "gl" and "sn" are blends.', {
  'Bring': '"Br" in "bring" is a blend.',
  'Glad': '"Gl" in "glad" is a blend.',
  'Snap': '"Sn" in "snap" is a blend.',
 }),
 'Which statement about oral reading rate is accurate?': ('Oral reading rate should suit the text and purpose and support comprehension.', {
  'Faster is always better': 'Reading too fast hurts understanding.',
  'Rate should never be measured': 'Rate is commonly measured, such as with WCPM.',
  'Rate is unrelated to comprehension': 'Rate is linked to comprehension.',
 }),
 "Which word is an example of a 'bossy r' (r-controlled) syllable?": ('In "corn," the r after the vowel makes the r-controlled /or/ sound.', {
  'Coin': '"Coin" has a diphthong.',
  'Cone': '"Cone" is VCe.',
  'Con': '"Con" is a closed syllable.',
 }),
 'Which word has a short vowel sound in a closed syllable?': ('"Shed" is a closed syllable: it ends in a consonant and has a short e.', {
  'She': '"She" is an open syllable with a long vowel.',
  'Shade': '"Shade" is VCe.',
  'Sheep': '"Sheep" has a vowel team.',
 }),
 "Students who spell 'competition' correctly by remembering 'compete' are using": ('Remembering "compete" to spell "competition" uses morphological knowledge, since related words share spellings.', {
  'Phonics only': 'Sounds alone do not give the spelling of the unstressed vowel.',
  'Guessing': 'The student is using a strategy, not guessing.',
  'Visual memory only': 'The student is using meaning, not visual memory alone.',
 }),
 'A teacher records which students can identify the main idea during a lesson using a checklist. This is': ('A checklist of who can identify the main idea during a lesson is a formative observation.', {
  'Summative': 'Summative assessment comes at the end of a unit.',
  'Standardized': 'A checklist is not a standardized test.',
  'Norm-referenced': 'A checklist is not compared with norms.',
 }),
 "A teacher shows a picture of a 'tundra' and discusses its features before reading. This builds": ('Showing a picture of a tundra and discussing its features builds concept knowledge before reading.', {
  'Spelling skills': 'The activity is about concepts, not spelling.',
  'Decoding skills': 'The activity is about concepts, not decoding.',
  'Phonics skills': 'The activity is about concepts, not phonics.',
 }),
 'A cloze or maze task, in which students choose the correct word for blanks in a passage, measures': ('A maze or cloze task has students choose words for blanks in a passage, which measures sentence- and passage-level comprehension.', {
  'Phonemic awareness': 'A maze task is about meaning, not sounds.',
  'Handwriting': 'A maze task does not involve handwriting.',
  'Letter knowledge': 'A maze task does not test letters.',
 }),
 'Teaching students to use a glossary when reading a social studies text supports': ('Using a glossary in a social studies text gives meanings specific to the subject, which supports word learning.', {
  'Spelling accuracy': 'Glossaries give meanings, not spelling practice.',
  'Handwriting': 'Glossaries do not teach handwriting.',
  'Reading speed': 'Glossaries do not build reading speed.',
 }),
 "A first grader can read 'cap' and 'cape.' This shows understanding of": ('Reading both "cap" and "cape" shows the student understands that silent e makes the vowel long.', {
  'Vowel teams': '"Cape" has no vowel team.',
  'R-controlled vowels': 'There is no r.',
  'Diphthongs': 'There is no diphthong.',
 }),
 'A student reads accurately but at 40 words per minute in second grade. The main concern is': ('Accurate reading at 40 words per minute in second grade is slow, so the main concern is automaticity (fluency).', {
  'Phonemic awareness': 'Accurate reading shows phonemic awareness is in place.',
  'Letter naming': 'Accurate reading shows letters are known.',
  'Print concepts': 'Accurate reading shows print concepts are in place.',
 }),
 'A second grader uses the index of a science book to find the pages on magnets. What is the student doing?': ('Using the index to find pages on magnets is using a text feature.', {
  'Summarizing the book': 'Using the index is not summarizing.',
  'Decoding a new word': 'Using the index is not decoding.',
  'Making an inference': 'Using the index is not inferring.',
 }),
 'Close reading of a short complex text usually involves': ('Close reading means reading a short complex text several times with focused questions.', {
  'One fast, silent reading': 'One fast reading is not close reading.',
  'Reading only the summary': 'Reading a summary skips the text.',
  'Opinion questions only': 'Opinion questions alone are not text-dependent.',
 }),
 'A first-person narrator who misunderstands events is': ('A first-person narrator who misunderstands events is an unreliable narrator; readers cannot fully trust the account.', {
  'An omniscient narrator': 'An omniscient narrator knows all and is outside the story.',
  'A second-person narrator': 'A second-person narrator uses "you."',
  'The author': 'The author is not the same as the narrator.',
 }),
 'A teacher asks students to find two sources that disagree about recess length and explain why. This builds': ('Finding sources that disagree and explaining why builds critical analysis of viewpoints and evidence.', {
  'Fluency practice': 'The task is not fluency practice.',
  'Decoding practice': 'The task is not decoding practice.',
  'Spelling practice': 'The task is not spelling practice.',
 }),
 'A teacher holds up four picture cards. Which word has an r-controlled vowel?': ('In "corn," the r after the vowel makes an r-controlled vowel.', {
  'Cone': '"Cone" is VCe.',
  'Con': '"Con" is a closed syllable.',
  'Coin': '"Coin" has a diphthong.',
 }),
 'A phonics test that actually measures vocabulary has poor': ('A phonics test that measures vocabulary does not measure what it claims, so it has poor validity.', {
  'Fluency': 'Fluency is not a property of a test.',
  'Reliability': 'Reliability is about consistency, a separate question.',
  'Length': 'Length is not the issue.',
 }),
 "A student reading 'cabin' first tries 'ca-bin' (long a), then corrects to 'cab-in.' The student is": ('Trying "ca-bin" (V/CV) and then switching to "cab-in" (VC/V) shows flexible syllable division, a strong decoding habit.', {
  'Guessing randomly': 'The switch is a planned strategy, not random guessing.',
  'Using picture cues': 'No picture was used.',
  'Skipping the word': 'The student read the word, not skipped it.',
 }),
 'A teacher uses data to set a goal that a student will read 70 words correct per minute by spring. This goal should be': ('A fluency goal should be specific, measurable and monitored, such as 70 words correct per minute by spring.', {
  'Unrelated to instruction': 'Goals should guide instruction.',
  'Kept secret': 'Goals should be shared with the student and family.',
  'Changed weekly': 'Changing the goal weekly breaks monitoring.',
 }),
 "A teacher dictates 'shed, ship, shop' and students write them. This encoding practice reinforces": ('Dictating "shed, ship, shop" has students spell the sh digraph, which reinforces the pattern.', {
  'R-controlled vowels': 'These words have no r-controlled vowels.',
  'Silent e': 'These words have no silent e.',
  'Vowel teams': 'These words have no vowel teams.',
 }),
 'Which practice best builds automatic word recognition?': ('Repeated practice reading words with taught patterns builds automatic word recognition.', {
  'Guessing from pictures': 'Guessing from pictures does not build recognition.',
  'Copying sentences': 'Copying is passive.',
  'Silent reading of hard texts': 'Hard texts lead to frustration and errors.',
 }),
 "A child segments 'stop' as /st/ /op/. To move toward full phonemic segmentation, the teacher should next help the child": ('Splitting "stop" as /st/ /op/ is onset-rime. The next step is to separate the blend into /s/ /t/ for full phoneme segmentation.', {
  'Learn letter names': 'Letter names are print knowledge, not segmentation.',
  'Read a chapter book': 'A chapter book is far beyond the need.',
  'Count syllables': '"Stop" has one syllable.',
 }),
 'A teacher gives a brief screener to all kindergartners in the fall. The main purpose is to': ('A fall screener given to all kindergartners identifies students who may be at risk of reading difficulty so they can get help early.', {
  'Assign final grades': 'Screeners are not used for final grades.',
  'Diagnose specific disabilities': 'Screeners flag risk; they do not diagnose disabilities.',
  'Rank schools': 'Screeners are for students, not ranking schools.',
 }),
 "A figurative phrase like 'her heart was a drum' is an example of": ('"Her heart was a drum" compares directly without "like" or "as," so it is a metaphor.', {
  'Alliteration': 'Alliteration repeats beginning sounds.',
  'Simile': 'A simile uses "like" or "as."',
  'Onomatopoeia': 'Onomatopoeia is a sound word.',
 }),
 'Before using a new assessment with English learners, a teacher should consider': ('For English learners, a test can end up measuring English instead of the target skill, so teachers should check its language demands first.', {
  'How long the assessment takes to give in class': 'Length is a minor issue compared with validity for learners.',
  'How much the assessment costs for each student': 'Cost is a minor issue compared with validity for learners.',
  'Whether it matches the textbook series in use': 'Matching a textbook is not the key concern.',
 }),
 'A student draws a picture of a scene while reading. The student is': ('Drawing a scene while reading shows the student is visualizing: creating images of the text.', {
  'Decoding': 'Drawing is not decoding.',
  'Summarizing': 'Drawing one scene is not summarizing.',
  'Retelling': 'Drawing is not an oral retell.',
 }),
 'A fourth grader reads a passage fluently but answers few questions about it correctly. What should the teacher explore next?': ('Fluent reading with poor answers points to comprehension factors, so the teacher should explore vocabulary and background knowledge.', {
  'Reading rate': 'He already reads fluently.',
  'Decoding and phonics': 'Fluent reading shows decoding is in place.',
  'Handwriting skills': 'Handwriting is unrelated.',
 }),
 "A teacher has students tap out each sound and then sweep a finger to blend: /m/ /a/ /p/, 'map.' This routine is": ('Tapping each sound and sweeping a finger to say the word is a blending routine that helps students join sounds smoothly.', {
  'Echo reading': "Echo reading repeats the teacher's reading of text.",
  'Choral reading': 'Choral reading is reading text together.',
  'Shared writing': 'Shared writing is a writing activity.',
 }),
 "In 'hopping,' the final consonant is doubled because": ('In a one-syllable word with a short vowel ending in one consonant, double the consonant before a vowel suffix: hop → hopping. The doubling keeps the vowel short.', {
  'It is irregular': 'The spelling follows a regular rule.',
  'It has a long vowel': '"Hop" has a short vowel.',
  'It ends in e': '"Hop" does not end in e.',
 }),
 'A test gives similar results when the same student takes it twice. The test has good': ('Similar results when a student takes a test twice show the test is consistent, so it has good reliability.', {
  'Bias': 'Bias is unfair scoring for some groups.',
  'Validity': 'Validity is whether it measures the right thing.',
  'Difficulty': 'Difficulty is not consistency.',
 }),
 'An end-of-year state reading test is an example of a': ('An end-of-year state test measures learning at the end of a period, so it is summative.', {
  'Formative assessment': 'Formative assessment happens during learning.',
  'Diagnostic assessment': 'Diagnostic assessment pinpoints specific skills.',
  'Screener': 'A screener identifies risk, usually early in the year.',
 }),
 "In a kindergarten lesson, a teacher says 'rain' and 'train' and asks students to thumbs-up if they rhyme. The skill is": ('Judging whether "rain" and "train" rhyme is rhyme recognition, an oral phonological task.', {
  'Syllable division': 'The task is about rhyme, not syllables.',
  'Phoneme deletion': 'Nothing is removed.',
  'Letter-sound correspondence': 'No letters are used.',
 }),
 "A student reads 'said' as /s/ /a/ /i/ /d/. 'Said' should be taught as": ('"Said" is an irregular high-frequency word. Teach it by mapping the regular sounds (s, d) and flagging the irregular "ai" that says /e/.', {
  'A blend': '"Said" does not start with a blend.',
  'A closed syllable word': 'Its vowel is irregular, so it is not a regular closed syllable word.',
  'A compound word': '"Said" is not a compound word.',
 }),
 'An English learner in third grade reads, "Let\'s break the ice." She looks puzzled. Why might this idiom confuse her?': ('"Break the ice" is an idiom with a figurative meaning (start a conversation), not a literal one, which can confuse English learners.', {
  'It is spelled oddly': 'The words are spelled regularly.',
  'It is a long phrase': 'The phrase is short.',
  'It has no meaning': 'The idiom has a meaning, just not a literal one.',
 }),
 'A teacher reads a story in which a boy hides a letter from his mother. She wants an inference question. Which question asks for an inference?': ('"Why did the boy hide the letter?" asks readers to infer his reason from clues.', {
  "What is the boy's name in the story?": "The boy's name is stated in the text.",
  'Where does the story take place?': 'The setting is stated in the text.',
  'How many letters did he write?': 'The number of letters is a literal detail.',
 }),
 'A passage describes pollution in a river, then explains a cleanup plan. The structure is': ('The passage presents pollution (problem) and then a cleanup plan (solution), so it uses problem and solution structure.', {
  'Chronological': 'It is organized by problem and fix, not just time.',
  'Compare and contrast': 'Nothing is compared.',
  'Description': 'It goes beyond description by offering a solution.',
 }),
 'Which pair of letters is most often confused by beginning readers because of reversal?': ('b and d are mirror images, so beginning readers often reverse them.', {
  'm and t': 'm and t look very different.',
  's and r': 's and r look very different.',
  'a and k': 'a and k look very different.',
 }),
 'Which word contains a closed syllable?': ('A closed syllable ends in a consonant and has a short vowel, as in "hat."', {
  'Me': '"Me" is an open syllable.',
  'Go': '"Go" is an open syllable.',
  'Hi': '"Hi" is an open syllable.',
 }),
 "A student writes 'bakeing.' The teacher should reteach": ('Drop the silent e before adding a suffix that begins with a vowel: bake → baking.', {
  'Doubling consonants': 'Doubling applies to short-vowel words like "hop."',
  'Changing y to i': 'There is no y in "bake."',
  'Plurals': 'The error is not about plurals.',
 }),
 'Informal reading inventories typically assess': ('Informal reading inventories use word lists and graded passages to measure word recognition, oral reading accuracy and comprehension.', {
  'Spelling of grade-level words from a list': 'Spelling lists are not part of an IRI.',
  'Handwriting, letter formation and neatness': 'Handwriting is not part of an IRI.',
  'Math facts and two-step computation': 'Math is not part of an IRI.',
 }),
 'A criterion-referenced test reports whether a student': ('A criterion-referenced test reports whether a student met specific learning standards or criteria.', {
  'Ranked above peers': 'Ranking against peers is norm-referenced.',
  'Is gifted': 'The test is not designed to identify giftedness.',
  'Read fast': 'The test reports mastery, not speed.',
 }),
 "A student reads a poem and notices the repeated line 'and still the river runs.' The repetition most likely": ('Repeating "and still the river runs" emphasizes a key idea in the poem.', {
  'Fills space on the page': 'Repetition in poetry is purposeful, not filler.',
  'Shows a spelling rule': 'The line does not show a spelling rule.',
  "Marks the poem's end": 'Repetition can appear anywhere, not only at the end.',
 }),
 'In first grade, a teacher reviews previously taught patterns every day. This supports': ('Reviewing earlier patterns every day gives cumulative practice, which supports retention.', {
  'Only new learning': 'Daily review covers old patterns as well as new ones.',
  'Fluency tests': 'Review is practice, not fluency testing.',
  'Comprehension only': 'Pattern review supports decoding, not only comprehension.',
 }),
 "In a literature circle, the 'connector' role asks students to": ('In literature circles, the connector links the text to life or to other texts.', {
  'Lead the whole discussion': "Leading the discussion is the discussion director's role.",
  'Find interesting words': "Finding interesting words is the word wizard's role.",
  'Draw a scene from it': "Drawing a scene is the illustrator's role.",
 }),
 'Question-Answer Relationships (QAR) teach students that answers can be': ('QAR teaches that answers can be Right There, Think and Search, Author and You, or On My Own.', {
  'Literal, inferential, critical and creative levels': 'Literal, inferential, critical and creative are comprehension levels, not QAR terms.',
  'Predict, question, clarify and summarize in a group': 'Predict, question, clarify and summarize are reciprocal teaching strategies.',
  'Characters, setting, problem and resolution of a story': 'Characters, setting, problem and resolution are story grammar.',
 }),
 "A child spells 'bed' as 'BD.' According to developmental spelling stages, the child is most likely in the": ('Spelling "bed" as "BD" shows the child represents consonant sounds with letters, typical of the early letter name-alphabetic stage.', {
  'Syllables and affixes stage': 'Syllables and affixes is much more advanced.',
  'Derivational relations stage': 'Derivational relations is much more advanced.',
  'Pre-communicative stage with no letter-sound use': 'The child uses letter sounds, so it is past the pre-communicative stage.',
 }),
 "A student says that a character 'is brave' and points to the part where she rescues a puppy. The student is": ('Supporting "brave" with the part where she rescues a puppy is citing text evidence for a character trait.', {
  'Decoding a hard word': 'The student is not decoding a word.',
  'Summarizing the plot': 'The student is not summarizing the plot.',
  'Predicting the ending': 'The student is not predicting.',
 }),
 "A running record shows a student substituted 'pony' for 'horse.' This miscue is": ('"Pony" for "horse" keeps the meaning, but the letters do not match. The miscue is meaningful but not visually accurate.', {
  'A self-correction': 'The student did not correct it.',
  'Visually accurate only': 'The letters differ, so it is not visually accurate.',
  'An omission': 'Nothing was left out; a word was substituted.',
 }),
 "A second grader finds 'the wind whispered through the trees' in a poem. The line uses": ('"The wind whispered" gives wind a human action, so it is personification.', {
  'Hyperbole': 'There is no exaggeration.',
  'Simile': 'There is no "like" or "as."',
  'Alliteration': 'There is no repeated beginning sound.',
 }),
 'A teacher asks students to stop at a chapter break and guess what will happen next using clues. This strategy is': ('Guessing what will happen next using clues is predicting.', {
  'Summarizing': 'Summarizing restates what already happened.',
  'Visualizing': 'Visualizing is making mental images.',
  'Questioning only': 'Questioning means asking about the text, not forecasting events.',
 }),
 "A student reads a biography and lists the subject's major accomplishments in time order. The student is using": ('Listing major accomplishments in time order uses chronological structure, common in biographies.', {
  'Problem and solution': 'The list is not organized by problem and solution.',
  'Compare and contrast': 'Nothing is compared.',
  'Description only': 'The list is ordered by time, not just described.',
 }),
 'Which is a nonsense word used to test decoding?': ('"Vop" is a nonsense word, so reading it shows decoding without help from sight memory.', {
  'Dog': '"Dog" is a real word that can be memorized.',
  'Cup': '"Cup" is a real word that can be memorized.',
  'Hat': '"Hat" is a real word that can be memorized.',
 }),
 "In 'judge,' 'dge' is used because it follows": ('The spelling -dge follows a short vowel, as in "judge."', {
  'An r-controlled vowel': 'R-controlled vowels use -ge, as in "large."',
  'A long vowel': 'Long vowels use -ge, as in "page."',
  'A consonant': 'Consonants use -ge, as in "hinge."',
 }),
 "A student identifies that a story's problem is solved when the friends work together. The student has identified the": ("The resolution is where the story's problem is solved, here when the friends work together.", {
  'Rising action': 'Rising action builds toward the climax.',
  'Exposition': 'Exposition introduces characters and setting.',
  'Setting': 'Setting is time and place.',
 }),
 "A student's assessment shows strong decoding but weak vocabulary. Instruction should prioritize": ('Strong decoding with weak vocabulary calls for instruction in vocabulary and oral language.', {
  'More phonics': 'Decoding is already strong.',
  'Letter naming': 'Letter naming is fine.',
  'Print concepts': 'Print concepts are fine.',
 }),
 'In a multi-tiered system of supports (MTSS), Tier 2 instruction is': ('In MTSS, Tier 2 is targeted small-group intervention given in addition to core instruction.', {
  'Core instruction for all': 'Core instruction for all is Tier 1.',
  'Special education only': 'Tier 2 is not special education.',
  'Instead of core instruction': 'Tier 2 adds to core; it does not replace it.',
 }),
 "In 'tiger,' the syllable 'ti' is open, so the vowel says its": ('"Ti" in "tiger" is an open syllable, so the vowel says its long sound.', {
  'Short sound': 'Short vowels occur in closed syllables.',
  'Schwa sound': 'The syllable is stressed, so it is not a schwa.',
  'R-controlled sound': 'There is no r after the vowel.',
 }),
 "A story's theme is best described as": ("A story's theme is its central message or lesson about life.", {
  "The main character's name": "The main character's name is not the theme.",
  'Where the story takes place': 'Where the story takes place is the setting.',
  'What happens first': 'What happens first is part of the plot.',
 }),
 'Before reading a story about a county fair, a teacher shows photos of fairs. This builds': ('Showing photos of fairs before reading builds background knowledge, which helps students understand the story.', {
  'Spelling accuracy': 'Photos do not teach spelling.',
  'Phonics skill': 'Photos do not teach phonics.',
  'Reading rate': 'Photos do not build reading rate.',
 }),
 'Phonics instruction is most effective when it is': ('Research supports systematic, explicit phonics instruction in the early grades.', {
  'Optional': 'Phonics is an essential part of early reading instruction.',
  'Incidental': 'Incidental phonics is less effective.',
  'Only in kindergarten': 'Phonics continues beyond kindergarten.',
 }),
 "The 'c' in 'cent' makes /s/ because": ('The c in "cent" says /s/ because it is followed by e. C is soft before e, i and y.', {
  'It is at the start': 'Position at the start does not decide the sound.',
  'It is doubled': 'The c is not doubled.',
  'It follows a vowel': 'The letter after c decides the sound, not the letter before.',
 }),
 'Which practice best supports vocabulary growth for English learners?': ('English learners build vocabulary best with explicit teaching using visuals and cognates.', {
  'English-only word lists and quizzes': 'English-only lists and quizzes are weak support.',
  'Waiting until they are fully fluent': 'Waiting for fluency delays learning.',
  'Copying dictionary definitions daily': 'Copying definitions is passive.',
 }),
 "Which word follows the 'ck' after a short vowel rule?": ('The spelling ck follows a short vowel at the end of a one-syllable word, as in "duck."', {
  'Peek': '"Peek" has a vowel team, so it uses k.',
  'Lake': '"Lake" has a long vowel, so it uses k.',
  'Book': '"Book" has a vowel team, so it uses k.',
 }),
 "A text says, 'Unlike frogs, toads have dry, bumpy skin.' The structure signaled is": ('"Unlike" signals a contrast, so the structure is compare and contrast.', {
  'Sequence': 'There is no time order.',
  'Problem and solution': 'There is no problem.',
  'Description only': '"Unlike" sets up a comparison, not just a description.',
 }),
 'Flexible grouping is effective because groups': ("Flexible grouping works because groups change as students' needs change, based on current data.", {
  'Are random': 'Groups are based on data, not chance.',
  'Stay the same all year': 'Groups that stay the same all year are not flexible.',
  'Are based only on behavior': 'Groups are based on skill needs, not behavior.',
 }),
 'A text-dependent question requires students to': ('A text-dependent question requires students to use evidence from the text to answer.', {
  'Guess': 'Guessing is not using evidence.',
  'Answer from personal opinion only': 'Opinion alone is not text evidence.',
  'Use only pictures': 'Pictures alone are not text evidence.',
 }),
 'Which word is a Tier 2 word in a third-grade text?': ('"Cautious" is a Tier 2 word: a general academic word students will meet across many texts.', {
  'Dog': '"Dog" is a Tier 1 everyday word.',
  'Photosynthesis': '"Photosynthesis" is a Tier 3 science term.',
  'Run': '"Run" is a Tier 1 everyday word.',
 }),
 "A teacher shares a student's reading progress graph with parents and suggests reading aloud at home. This supports": ('Sharing a progress graph with parents and suggesting read-alouds at home builds a family partnership in literacy, extending learning beyond school.', {
  'Behavior plans': 'The focus is reading, not a behavior plan.',
  'Testing only': 'The focus is partnership, not testing.',
  'Grading': 'The focus is support at home, not grading.',
 }),
 "A norm-referenced test compares a student's score to": ("A norm-referenced test compares a student's score with a national sample of peers.", {
  'A fixed standard': 'Comparing with a fixed standard is criterion-referenced.',
  "The student's past score": "Comparing with the student's past score measures growth.",
  "The teacher's goal": "The teacher's goal is not a norm group.",
 }),
 'A student in Tier 2 intervention shows little growth after several weeks of progress monitoring. The team should': ('Little growth in Tier 2 calls for adjusting the intervention or moving to more intensive support, based on the data.', {
  'Stop all support': 'Stopping support is harmful.',
  'Wait a year': 'Waiting a year loses valuable time.',
  'Lower the goal permanently': 'Lowering the goal widens the gap.',
 }),
 'Which word has a schwa sound?': ('The first syllable of "about" is unstressed, so its a is reduced to a schwa (/ə/).', {
  'Bike': '"Bike" has a long i.',
  'Cat': '"Cat" has a short a.',
  'Moon': '"Moon" has an oo vowel team.',
 }),
 "The vowel team 'ai' in 'rain' usually spells": ('The vowel team ai usually spells long a, as in "rain."', {
  'Long i': 'Ai does not spell long i.',
  'Short a': 'Ai does not spell short a.',
  'Schwa': 'Ai is not a schwa.',
 }),
 "A teacher shows how 'bio' in 'biology' and 'biography' relates to life. This teaches": ('Showing that "bio" means life in "biology" and "biography" teaches Greek roots, which unlock meaning across many words.', {
  'Prosody': 'Prosody is reading with expression.',
  'Phonemic awareness': 'Phonemic awareness is about speech sounds.',
  'Print concepts': 'Print concepts are about how print works.',
 }),
 'Differentiated reading instruction means': ("Differentiated reading instruction adjusts materials, methods and grouping to students' needs while keeping goals high.", {
  'Giving each student the same grade-level text': 'The same text for everyone is not differentiation.',
  'Grading struggling readers on an easier scale': 'An easier grading scale is not differentiation.',
  'Teaching one skill to the whole class each day': 'One skill for the whole class every day ignores different needs.',
 }),
 'A dyslexia screener most often includes tasks in': ('Dyslexia screeners most often include phonological awareness, rapid naming and decoding tasks, which predict word-reading difficulty.', {
  'Math facts': 'Math facts are not dyslexia predictors.',
  'Handwriting only': 'Handwriting alone is not a dyslexia screener.',
  'Art': 'Art is not a dyslexia predictor.',
 }),
 'A teacher asks, \'What word do you get if you say "snail" without /s/?\' The answer is': ('Deleting the first sound /s/ from "snail" leaves "nail."', {
  'Sail': '"Sail" removes /n/, not /s/.',
  'Snap': '"Snap" changes the end of the word.',
  'Ail': '"Ail" removes both /s/ and /n/.',
 }),
 "To spell the plural of 'baby,' a student should": ('When a consonant comes before y, change y to i and add -es: baby → babies.', {
  'Add -es': 'Adding -es without changing y gives "babyes."',
  'Add -s': 'Adding -s alone works only when a vowel comes before y.',
  'Double the y': 'Doubling the y is not a spelling rule.',
 }),
 'Which word has three phonemes?': ('"Shop" has three phonemes: /sh/ /o/ /p/.', {
  'Strip': '"Strip" has five: /s/ /t/ /r/ /i/ /p/.',
  'Stamp': '"Stamp" has five: /s/ /t/ /a/ /m/ /p/.',
  'Black': '"Black" has four: /b/ /l/ /a/ /k/.',
 }),
 'Explicit phonics instruction is best described as': ('Explicit phonics directly teaches letter-sound relationships in a planned sequence.', {
  'Memorizing whole books': 'Memorizing books is not phonics.',
  'Hoping students discover patterns': 'Waiting for students to discover patterns is implicit, not explicit.',
  'Guessing words from pictures': 'Guessing from pictures is not phonics.',
 }),
 "A student who speaks Spanish at home reads 'ship' as 'chip.' The most likely reason is": ('Spanish does not have /sh/ as a separate phoneme, so a Spanish speaker may say /ch/ instead.', {
  'The student lacks vocabulary': 'The error is about sounds, not vocabulary.',
  'The student cannot decode': 'The student is decoding; only one sound differs.',
  'The student is guessing': 'The substitution comes from the home language sound system, not guessing.',
 }),
 'A third grader says the main idea of a paragraph is "dolphins." The teacher explains how main idea differs from topic. What does the main idea do?': ('The topic is the subject ("dolphins"). The main idea states the author\'s point about it, such as "Dolphins communicate in many ways."', {
  'Is the most fun detail': 'The most fun detail is not the main idea.',
  'Is always one word long': 'A one-word answer is the topic.',
  'Is found in the title only': 'The main idea can appear anywhere or be implied.',
 }),
 "A teacher introduces 'reluctant' with a student-friendly definition, examples and a quick turn-and-talk. This reflects": ('A student-friendly definition, examples and a turn-and-talk reflect robust vocabulary instruction.', {
  'A fluency drill': 'The lesson is not a fluency drill.',
  'A phonics lesson': 'The lesson is not a phonics lesson.',
  'A spelling test': 'The lesson is not a spelling test.',
 }),
 'A teacher uses a pocket chart sentence and cuts it into separate word cards for children to rebuild. This builds': ('Cutting a sentence into word cards for children to rebuild shows that words are separate units, building concept of word in print.', {
  'Phoneme deletion': 'The task is not about sounds.',
  'Syllable types': 'The task is not about syllables.',
  'Spelling rules': 'The task is not about spelling rules.',
 }),
 "A student compares a book's description of a storm with a video of the same storm. This addresses": ("Comparing a book's description of a storm with a video of it integrates information across formats.", {
  'Spelling practice': 'The task is not spelling practice.',
  'Decoding practice': 'The task is not decoding practice.',
  'Fluency practice': 'The task is not fluency practice.',
 }),
 'Text features such as bold words, captions and a glossary mainly help readers': ('Bold words, captions and glossaries help readers find and understand key information.', {
  'Slow down reading': 'Text features support reading, not slow it down.',
  'Decorate the page': 'Text features carry meaning, not decoration.',
  'Replace the main text': 'Text features support the main text; they do not replace it.',
 }),
 "A student reads 'was' as 'saw.' The teacher should": ('To fix reading "was" as "saw," have the student track the letters left to right and check the first sound.', {
  'Skip the word': 'Skipping the word avoids the problem.',
  'Ignore it': 'Ignoring it lets the error continue.',
  'Give a spelling test': 'A spelling test does not fix the reading error.',
 }),
 "When adding '-ing' to 'make,' the spelling is": ('Drop the final e before a suffix that begins with a vowel: make + ing = making.', {
  'Makeing': '"Makeing" keeps the e, which should be dropped.',
  'Makking': '"Makking" doubles a consonant, which applies to short vowels only.',
  'Makeng': '"Makeng" is not a standard spelling.',
 }),
 "A teacher asks students to retell a story using 'somebody, wanted, but, so, then.' This supports": ('The "Somebody, Wanted, But, So, Then" frame guides students to a concise narrative summary.', {
  'Spelling': 'The frame is not about spelling.',
  'Decoding words': 'The frame is not about decoding.',
  'Fluency': 'The frame is not about fluency.',
 }),
 "A student reads 'hop' correctly but reads 'hope' as 'hop.' The best next lesson is": ('The student reads "hop" but misses that final e makes the vowel long in "hope," so the next lesson is the VCe pattern.', {
  'R-controlled vowels': 'There is no r.',
  'Consonant blends': 'There is no blend.',
  'Prefixes': 'There is no prefix.',
 }),
 "A student sounds out 'night' as /n/ /i/ /g/ /h/ /t/. The student needs instruction in": ('The student sounds out every letter in "night," so he needs to learn that igh spells long i.', {
  'Short vowels': 'He already knows short vowels.',
  'Consonant blends': 'There is no blend involved.',
  'Prefixes': 'There is no prefix.',
 }),
 'A teacher selects an informational text with charts and graphs to teach students how to': ('An informational text with charts and graphs teaches students to combine information from visuals with the main text.', {
  'Decode faster': 'The goal is integrating visuals, not speed.',
  'Spell terms': 'The goal is not spelling.',
  'Read aloud': 'The goal is not reading aloud.',
 }),
 "The prefix 'pre-' in 'preview' means": ('The prefix pre- means before, so "preview" means to view before.', {
  'After': '"After" is post-.',
  'Not': '"Not" is un-.',
  'Again': '"Again" is re-.',
 }),
 "A teacher checks students' oral reading fluency every two weeks and graphs the scores. This is": ('Checking fluency every two weeks and graphing scores is progress monitoring.', {
  'A placement test': 'Placement tests are given once to decide a placement.',
  'A summative test': 'Summative tests come at the end of a unit or year.',
  'A screener': 'Screeners are given to all students a few times a year.',
 }),
 'A teacher notices most students missed the same comprehension question. The best response is to': ('When most students miss the same question, the teacher should reteach that skill to the whole class.', {
  'Ignore it': 'Ignoring it leaves a gap.',
  'Give a harder test': 'A harder test does not teach the skill.',
  'Move on': 'Moving on leaves a gap.',
 }),
 "A student reads 92 of 100 words correctly. The text is most likely at the student's": ('Reading 92 of 100 words correctly (92%) usually puts a text at the instructional level, about 90% to 95%.', {
  'Above frustration': '"Above frustration" is not a reading level.',
  'Independent level': 'Independent level needs about 98% accuracy.',
  'Frustration level': 'Frustration level is below about 90%.',
 }),
 'A teacher uses a sound wall organized by how sounds are made in the mouth. This supports': ('A sound wall organized by how sounds are made links each phoneme to its mouth position and its spellings.', {
  'Memorizing words by shape': 'Sound walls are not about word shapes.',
  'Handwriting': 'Sound walls are not about handwriting.',
  'Vocabulary only': 'Sound walls focus on sounds and spellings, not vocabulary.',
 }),
 "A student reads 'The arid desert got almost no rain all year.' The context clue for 'arid' is": ('The rest of the sentence ("got almost no rain all year") restates what "arid" means, so it is a restatement clue.', {
  'A contrast clue': 'There is no contrast.',
  'An example clue': 'There are no examples.',
  'A synonym in a list': 'There is no list of synonyms.',
 }),
 "A word sort with 'cat, cake, hat, lake' helps students contrast": ('Sorting "cat, cake, hat, lake" contrasts short a (CVC) with long a (VCe).', {
  'Blends and digraphs': 'These words have no blends or digraphs.',
  'Prefixes and suffixes': 'These words have no affixes.',
  'Syllable counts': 'All the words have one syllable.',
 }),
 'A preschooler points to the first word on each line and moves left to right. The child shows understanding of': ('Pointing to the first word on each line and moving left to right shows understanding of the directionality of print.', {
  'Fluency rates': 'The child is not reading for fluency.',
  'Phonics patterns': 'The child is not using phonics patterns.',
  'Morphology': 'The child is not analyzing word parts.',
 }),
 'A decodable reader is chosen for a student because it': ('A decodable reader is chosen because it mostly uses phonics patterns the student has been taught.', {
  'Uses only sight words': 'Decodable readers use taught patterns, not only sight words.',
  'Has the most pictures': 'Pictures are not the reason for choosing it.',
  'Is the longest book': 'Length is not the reason for choosing it.',
 }),
 "'Rab-bit' is divided between the double consonants. This follows the pattern": ('Two consonants between vowels are usually divided between them (VC/CV): rab-bit.', {
  'Consonant-le': 'There is no -le ending.',
  'V/CV': 'V/CV has one consonant between vowels.',
  'VC/V': 'VC/V has one consonant between vowels.',
 }),
 "A teacher uses exit tickets to adjust tomorrow's lesson. This is": ("Using exit tickets to adjust tomorrow's lesson is formative assessment.", {
  'Summative assessment': 'Summative assessment comes at the end.',
  'Norm-referenced testing': 'Exit tickets are not compared with norms.',
  'A screener': 'A screener is given to all students to find risk.',
 }),
 "The suffix '-less' in 'careless' means": ('The suffix -less means without, so "careless" means without care.', {
  'Again': '"Again" is re-.',
  'Full of': '"Full of" is -ful.',
  'One who': '"One who" is -er.',
 }),
 "In 'chair,' the letters 'ch' represent": ('In "chair," ch is a digraph: two letters that make one sound.', {
  'Two blended sounds': 'A blend keeps two separate sounds.',
  'A silent letter': 'Both letters work together to make one sound.',
  'A vowel': 'Ch is a consonant digraph, not a vowel.',
 }),
 "In 'cloud,' the 'ou' is": ('The ou in "cloud" is a diphthong: the sound glides from one vowel position to another.', {
  'Silent': 'The ou is pronounced.',
  'A short vowel': 'It is not a short vowel.',
  'A digraph for long o': 'It does not spell long o here.',
 }),
 'Heart word instruction teaches students to': ('Heart word instruction marks the irregular part of a word to learn "by heart" while students decode the rest.', {
  'Guess from pictures': 'Heart words are not guessed from pictures.',
  'Memorize word shapes': 'Heart words are not memorized by shape.',
  'Skip hard words': 'Heart words are taught, not skipped.',
 }),
 'A diagnostic assessment differs from a screener because it': ('A diagnostic assessment pinpoints specific skill gaps. A screener is quick, given to all and only flags risk.', {
  'Measures only fluency': 'Diagnostics measure many skills, not only fluency.',
  'Is given to all students quickly': 'Quick testing of all students describes a screener.',
  'Replaces instruction': 'Diagnostics guide instruction; they do not replace it.',
 }),
 'A semantic map helps students': ('A semantic map shows how words link to related ideas, organizing vocabulary.', {
  'Read much faster': 'The map does not build reading speed.',
  'Spell new words': 'The map does not teach spelling.',
  'Decode new words': 'The map does not teach decoding.',
 }),
 "A student can read single-syllable words but struggles with 'unhelpful.' The best strategy is to teach": ('Breaking "unhelpful" into prefix (un-), root (help) and suffix (-ful) helps students read long words.', {
  'Guessing from context only': 'Context alone is unreliable for reading the word.',
  'Reading faster': 'Speed does not help with an unknown word.',
  'Skipping it': 'Skipping loses meaning.',
 }),
 "An author's purpose for a recipe is most likely to": ('A recipe is a procedural text whose purpose is to explain how to do something.', {
  'Describe a feeling': "Describing a feeling is not a recipe's aim.",
  'Entertain with a story': "Entertaining with a story is not a recipe's aim.",
  'Persuade you to buy food': "Persuading you to buy food is not a recipe's aim.",
 }),
 'Alliteration is used in': ('"Silly snakes slither slowly" repeats the beginning /s/ sound, so it is alliteration.', {
  "'I'm so hungry I could eat a horse'": '"Eat a horse" is hyperbole.',
  "'The sun smiled'": '"The sun smiled" is personification.',
  "'Quick as a fox'": '"Quick as a fox" is a simile.',
 }),
 "The suffix '-ed' in 'played' is pronounced": ('After a voiced sound, -ed says /d/, as in "played."', {
  '/id/': '/id/ follows t or d, as in "wanted."',
  '/t/': '/t/ follows voiceless sounds, as in "jumped."',
  'Silent': 'The ending is pronounced.',
 }),
 "A kindergartner cannot tell whether 'pin' and 'pen' sound the same. The best activity is": ('Listening to minimal pairs like "pin" and "pen" and saying whether they match builds the ability to hear close vowel differences.', {
  'Copying words': 'Copying words needs letters and does not train listening.',
  'Reading a chapter book': 'A chapter book does not train hearing vowel differences.',
  'Spelling tests': 'Spelling tests need letters and do not train listening.',
 }),
 'Which high-frequency word is fully decodable?': ('"Can" follows the regular CVC pattern, so it is fully decodable.', {
  'Said': '"Said" has an irregular vowel spelling.',
  'Was': '"Was" has an irregular vowel sound.',
  'Of': '"Of" is irregular; the f says /v/.',
 }),
 'A fourth grader is about to read a grade-level text on the water cycle. She lacks background knowledge on the topic. What is the best first step?': ('Building background knowledge first, such as with a video or pictures, gives her access to the grade-level text.', {
  'Assign the text with no support given': 'Assigning the text without support leaves her without access.',
  'Replace it with an easier, off-topic text': 'An easier off-topic text loses the content.',
  'Skip the topic entirely for now': 'Skipping the topic loses the content.',
 }),
 "A poem with the rhyme pattern 'cat, hat, dog, log' has a rhyme scheme of": ('Lines ending cat, hat, dog, log rhyme in pairs, so the scheme is AABB.', {
  'ABCD': 'ABCD means no lines rhyme.',
  'ABAB': 'ABAB alternates rhymes.',
  'ABBA': 'ABBA encloses one rhyming pair inside another.',
 }),
 "A child hears 'flag' and identifies the onset as /fl/. The rime is": ('The rime is the vowel and everything after it. In "flag," the onset is /fl/ and the rime is /ag/.', {
  '/f/': '/f/ is part of the onset /fl/.',
  '/la/': '/la/ splits the onset from its vowel incorrectly.',
  '/g/': '/g/ is only the final sound.',
 }),
 'A grade-equivalent score of 4.2 for a second grader means': ('A grade equivalent of 4.2 means the student scored like an average fourth grader in the second month on that test. It does not mean the student can do fourth-grade work.', {
  'The student should be in fourth grade': 'Grade equivalents are not placement recommendations.',
  'The student failed': 'A score above grade level is not a failure.',
  'The student is at second-grade level': '4.2 is above, not at, second-grade level.',
 }),
 'A second-grade teacher is teaching the difference between a summary and a retelling. What makes a summary different?': ('A summary keeps only the key ideas and states them briefly. A retelling includes events in order with more detail.', {
  'Lists every event in order': 'Listing every event is a retelling.',
  "Adds the reader's opinion": 'A summary leaves out opinions.',
  'Copies the first paragraph': 'Copying the first paragraph is not summarizing.',
 }),
 'A student reads text with 98% accuracy but very slowly. The best support is': ('With 98% accuracy, decoding is fine. Slow reading calls for repeated reading to build automaticity.', {
  'Harder phonics': 'Harder phonics is not needed when accuracy is high.',
  'Letter-naming drills': 'Letters are already known.',
  'Silent reading only': 'Silent reading gives no model or feedback.',
 }),
 "A student says the main idea of a paragraph about bees is 'bees.' The student has named the": ('"Bees" names the topic: what the paragraph is about. The main idea is the author\'s point about bees.', {
  'Theme': 'A theme is a life lesson, usually in fiction.',
  'Main idea': '"Bees" is a topic, not a point about it.',
  'Conclusion': 'A conclusion is a closing statement or judgment.',
 }),
 "A student says a poem's mood is 'peaceful' because of words like 'gentle' and 'calm.' The student is": ('Explaining that words like "gentle" and "calm" create a peaceful mood shows the student is using word choice to identify mood.', {
  'Finding rhyming pairs': 'The student is not finding rhymes.',
  'Counting the syllables': 'The student is not counting syllables.',
  'Decoding long words': 'The student is not decoding.',
 }),
 "An intervention's fidelity refers to": ('Fidelity means delivering an intervention as designed: the right content, time, frequency and procedures.', {
  'Its length': 'Length alone is not fidelity.',
  'Its cost': 'Cost is not fidelity.',
  'Its popularity': 'Popularity is not fidelity.',
 }),
 'Which word has a vowel-consonant-e syllable?': ('"Mistake" has the VCe syllable "take": the final e makes the a long.', {
  'Mixer': '"Mixer" has a closed first syllable and r-controlled second syllable.',
  'Mitten': '"Mitten" has closed syllables.',
  'Mister': '"Mister" has a closed syllable and an r-controlled syllable.',
 }),
 'A text compares life in cities and rural areas. A useful graphic organizer is': ('A Venn diagram shows similarities and differences, so it fits a text comparing city and rural life.', {
  'A flowchart': 'A flowchart shows a process.',
  'A timeline': 'A timeline shows sequence.',
  'A story map': 'A story map shows narrative elements.',
 }),
 "A child spells 'jumped' as 'jumpt.' This shows the child": ('Writing "jumpt" shows the child spells by sound and needs to learn that past tense is spelled -ed even when it sounds like /t/.', {
  'Has no phonemic awareness': 'The child hears and spells every sound.',
  'Is at the derivational stage': 'Derivational relations is far more advanced.',
  'Cannot hear the word': 'The child clearly hears the word.',
 }),
 "A student often reads 'from' as 'form.' This error involves": ('Reading "from" as "form" swaps the order of letters, a transposition error.', {
  'Prefixes': 'There is no prefix.',
  'Vowel teams': 'There is no vowel team.',
  'Silent e': 'There is no silent e.',
 }),
 'A timeline best supports understanding of': ('A timeline shows events in chronological order.', {
  'Comparison': 'A Venn diagram supports comparison.',
  'Character traits': 'A character web supports traits.',
  'Cause and effect only': 'Cause-and-effect charts show causes; a timeline shows time order.',
 }),
 'A teacher keeps anecdotal notes during guided reading. These notes are a form of': ('Anecdotal notes from observing students during guided reading are informal assessment.', {
  'Norm-referenced testing': 'Notes are not compared with norms.',
  'Standardized testing': 'Notes are not standardized.',
  'Summative assessment': 'Notes are ongoing, not end-of-unit.',
 }),
 'A kindergarten teacher wants every child to grasp the alphabetic principle by spring. That principle is the understanding that': ('The alphabetic principle is understanding that letters and letter combinations represent the sounds in spoken words.', {
  'Spelling is random': 'Spelling follows patterns; it is not random.',
  'Words are memorized by shape': 'Word shape is an unreliable cue.',
  'Pictures tell the story': 'Pictures are not the alphabetic principle.',
 }),
 "When adding '-ed' to 'stop,' the correct spelling is": ('For a one-syllable word with a short vowel and one final consonant, double the consonant before -ed: stop → stopped.', {
  'Stopt': 'The past tense is spelled -ed, not t.',
  'Stoped': '"Stoped" does not double the p.',
  'Stopd': 'The past tense is spelled -ed, not d.',
 }),
 "A student reads 'bread' with a long e. The teacher should explain that 'ea' can also spell": ('The vowel team ea usually spells long e but can also spell short e, as in "bread" and "head."', {
  'Long a only': 'Ea spells long a only in a few words like "steak."',
  'Long i': 'Ea does not spell long i.',
  'Schwa only': 'Ea is not only a schwa.',
 }),
 'The six syllable types include closed, open, VCe, vowel team, r-controlled and': ('The six syllable types are closed, open, VCe, vowel team, r-controlled and consonant-le.', {
  'Digraph': 'A digraph is a letter pattern, not a syllable type.',
  'Blend': 'A blend is a letter pattern, not a syllable type.',
  'Schwa only': 'A schwa is a sound, not a syllable type.',
 }),
 'A teacher models how to use a sticky note to mark a confusing part. This supports': ('Marking a confusing part with a sticky note helps students monitor their understanding and come back to fix it.', {
  'Fluency timing': 'The note is not about fluency timing.',
  'Spelling review': 'The note is not about spelling.',
  'Decoding practice': 'The note is not about decoding.',
 }),
 'Foreshadowing is': ('Foreshadowing is a hint or clue about what will happen later in a story.', {
  'A scene from the past': 'A scene from the past is a flashback.',
  "The story's last line": 'The last line is not foreshadowing.',
  'A list of characters': 'A list of characters is not foreshadowing.',
 }),
 'A teacher explains a strategy, models it, guides practice and then has students use it alone. This is': ('Explaining, modeling, guiding practice and then having students work alone is gradual release: I do, we do, you do.', {
  'Worksheets with no teaching': 'Worksheets without teaching skip modeling.',
  'Discovery with no modeling': 'Discovery without modeling skips the "I do" step.',
  'Lecture with no practice': 'A lecture without practice skips the "we do" and "you do" steps.',
 }),
 'The Simple View of Reading states that reading comprehension is the product of': ('The Simple View: reading comprehension = decoding × language comprehension.', {
  'Vocabulary and grammar only': 'Vocabulary and grammar are only parts of language comprehension.',
  'Speed and spelling': 'Speed and spelling are not the two factors.',
  'Phonics and handwriting': 'Phonics and handwriting are not the two factors.',
 }),
 "The suffix '-ly' in 'quickly' usually forms": ('The suffix -ly usually forms an adverb, as in "quickly."', {
  'A verb': '-ly does not form verbs.',
  'A noun': '-ly does not form nouns.',
  'A plural': 'Plurals use -s or -es.',
 }),
 "A teacher maps 'come' and marks the 'o' and 'e' as irregular. This reflects": ('Mapping "come" and marking only the irregular o and e reflects heart word instruction.', {
  'Guessing': 'Mapping is not guessing.',
  'Whole-word memorization only': 'The regular parts are still decoded.',
  'Phonemic deletion': 'The task is not phoneme deletion.',
 }),
 "According to Ehri's phases of word reading, a child who reads words using only a few letter cues is in the": ("Ehri's partial alphabetic readers read words using only a few letter cues, often the first and last letters.", {
  'Pre-alphabetic phase': 'Pre-alphabetic readers use no letter sounds.',
  'Consolidated alphabetic phase': 'Consolidated readers use letter chunks.',
  'Full alphabetic phase': 'Full alphabetic readers decode all the letters.',
 }),
 "A teacher uses a 'my turn, our turn, your turn' routine in phonics. This is": ('"My turn, our turn, your turn" shifts responsibility from teacher to students, the gradual release model.', {
  'Testing': 'The routine is teaching, not testing.',
  'Random practice': 'The routine is planned, not random.',
  'Silent reading': 'The routine is oral and guided, not silent reading.',
 }),
 "A child who recognizes 'McDonald's' only by its logo is in Ehri's": ('Recognizing "McDonald\'s" only by its logo uses visual cues, not letter sounds, which is Ehri\'s pre-alphabetic phase.', {
  'Full alphabetic phase': 'Full alphabetic readers decode the letters.',
  'Consolidated phase': 'Consolidated readers use letter chunks.',
  'Automatic phase': '"Automatic phase" is not one of Ehri\'s phases.',
 }),
 "A student reads 'gentle' with a hard g. The teacher should review": ('The letter g is often soft (/j/) before e, i or y, as in "gentle."', {
  'Silent e': 'The issue is the g sound, not silent e.',
  'Vowel teams': 'There is no vowel team.',
  'Prefixes': 'There is no prefix.',
 }),
 'Corrective feedback in phonics should be': ('Corrective feedback in phonics should be immediate and specific, so errors are fixed before they become habits.', {
  'Avoided': 'Feedback is needed to fix errors.',
  'Delayed a week': 'A week later is too late.',
  'General praise': 'General praise does not correct the error.',
 }),
 "A student meets 'drenched' in 'He was drenched, as if he'd jumped into a pool.' The context clue type is": ('"As if he\'d jumped into a pool" compares his state to being in a pool, so it is a comparison clue for "drenched."', {
  'Antonym': 'No opposite is given.',
  'Definition': 'No direct definition is given.',
  'Picture': 'No picture is involved.',
 }),
 'A teacher who wants to check vocabulary knowledge quickly could use': ('A matching or picture-identification task quickly checks whether students know word meanings.', {
  'A running record': 'A running record measures oral reading, not vocabulary.',
  'A spelling inventory only': 'A spelling inventory measures spelling.',
  'A fluency probe': 'A fluency probe measures rate and accuracy.',
 }),
 'Interactive read-alouds benefit comprehension by': ('Interactive read-alouds model complex language and comprehension strategies, which supports comprehension.', {
  'Saving reading time': 'The benefit is learning, not saving time.',
  'Replacing phonics lessons': 'Read-alouds do not replace phonics lessons.',
  'Testing spelling': 'Read-alouds do not test spelling.',
 }),
 'Text complexity is determined by': ('Text complexity is judged with three parts: quantitative measures, qualitative traits, and reader and task considerations.', {
  'How many pictures it has': 'The number of pictures does not set complexity.',
  'Word count and nothing more': 'Word count alone is too narrow.',
  'The size of the print used': 'Print size does not set complexity.',
 }),
 "The prefix 'mis-' in 'misread' means": ('The prefix mis- means wrongly, so "misread" means read wrongly.', {
  'Again': '"Again" is re-.',
  'Before': '"Before" is pre-.',
  'Not': '"Not" is un-.',
 }),
 'A spelling inventory helps teachers': ("A spelling inventory identifies a student's developmental spelling stage from the kinds of errors they make.", {
  'Test comprehension': 'It does not test comprehension.',
  'Measure fluency': 'It does not measure fluency.',
  'Assess handwriting': 'It does not assess handwriting.',
 }),
 "In 'nurse,' 'ur' makes the same sound as": ('The ur in "nurse" makes the same /er/ sound as ir in "bird" (and er in "her").', {
  "'or' in corn": '"Or" in "corn" says /or/.',
  "'ar' in car": '"Ar" in "car" says /ar/.',
  "'air' in hair": '"Air" in "hair" says /air/.',
 }),
 'In a story, the main conflict between a character and a storm is': ('A conflict between a character and a storm is character versus nature.', {
  'Character versus self': 'Character versus self is an inner struggle.',
  'Character versus society': 'Character versus society is a struggle with rules or groups.',
  'Character versus character': 'Character versus character is a struggle with another person.',
 }),
 'A teacher asks students to write questions they have before reading a science article. This strategy is': ('Writing questions before reading is the questioning strategy, which sets a purpose and keeps readers engaged.', {
  'Decoding words': 'The strategy is about meaning, not decoding.',
  'Spelling words': 'The strategy is not about spelling.',
  'Reading faster': 'The strategy is not about speed.',
 }),
 "A teacher pauses during a read-aloud and asks, 'What does this word tell us about how the character feels?' This builds": ("Asking what a word shows about a character's feelings builds vocabulary and inference together.", {
  'Phonics patterns': 'The question is not about phonics.',
  'Spelling rules': 'The question is not about spelling.',
  'Reading rate': 'The question is not about reading rate.',
 }),
 "In 'knee,' the 'k' is": ('In words beginning with kn, the k is silent, as in "knee."', {
  'Hard /k/': 'The k is not pronounced.',
  'Soft /s/': 'K never says /s/.',
  'Part of a blend': 'The k is silent, so it is not part of a blend.',
 }),
 'Independent reading time is most effective when students': ('Independent reading works best when students read texts at an appropriate level with some accountability, such as conferring with the teacher.', {
  'Read anything with no support': 'Reading anything with no support has little effect.',
  'Read only above their level': 'Texts far above their level are too hard.',
  'Only look at pictures': 'Looking only at pictures is not reading.',
 }),
 'A student with dyslexia benefits most from': ('Students with dyslexia benefit most from explicit, systematic, multisensory structured literacy instruction.', {
  'Guessing strategies': 'Guessing strategies are unreliable.',
  'Only audiobooks': 'Audiobooks help access but do not teach reading.',
  'Fewer reading opportunities': 'Students need more reading practice, not less.',
 }),
 'Progress monitoring for a student in intervention typically happens': ('Progress monitoring for a student in intervention usually happens every one to two weeks, so the team can see whether the student is responding.', {
  'Only at report cards': 'Report card periods are too far apart.',
  'Once a year': 'Once a year is far too infrequent.',
  'Never': 'Students in intervention need regular monitoring.',
 }),
 'A teacher reviews state test data and notices many students struggle with informational text. A schoolwide response is to': ('State data showing weak informational reading should lead to more informational text instruction across grades. Data should inform curriculum decisions.', {
  'Ignore the data': 'Ignoring the data wastes useful information.',
  'Remove informational texts': 'Removing informational texts would make the problem worse.',
  'Test more often': 'More testing does not teach the skill.',
 }),
 'A child reads a big book along with the teacher and points under each word. This activity builds': ('Pointing under each word while reading along builds voice-print match: matching each spoken word to its printed word.', {
  'Morphology': 'The activity is not about word parts.',
  'Phoneme deletion': 'The activity is not a sound task.',
  'Prosody only': 'The activity builds more than expression.',
 }),
 'The exposition of a story mainly': ('The exposition introduces the characters and setting and sets the scene.', {
  'States the moral plainly': 'A moral is not the purpose of exposition.',
  'Resolves the main conflict': 'Resolving the conflict is the resolution.',
  'Reaches the turning point': 'The turning point is the climax.',
 }),
 'Why are nonsense words used in some decoding assessments?': ('Nonsense words cannot be memorized, so they show whether a student can decode without relying on memorized words.', {
  'They are funny': 'They are used to measure decoding, not for fun.',
  'They test vocabulary': 'They have no meaning, so they cannot test vocabulary.',
  'They test spelling only': 'They test reading, not spelling.',
 }),
 "A student divides 'robot' as 'ro-bot.' This follows": ('With one consonant between vowels, try V/CV first, making an open first syllable with a long vowel: ro-bot.', {
  'Consonant-le': 'There is no -le ending.',
  'VC/CV': 'VC/CV needs two consonants between vowels.',
  'VC/V': 'VC/V is used in words like lem-on, when V/CV does not work.',
 }),
 "A teacher uses a student's interest in dinosaurs to choose texts. This supports": ("Choosing texts on a student's interest, such as dinosaurs, supports motivation and engagement.", {
  'Phonics accuracy only': 'Interest affects engagement more than phonics accuracy.',
  'Testing': 'The goal is engagement, not testing.',
  'Handwriting': 'Interest-based texts do not target handwriting.',
 }),
 'Which question asks students to synthesize?': ('Asking how both articles explain climate change requires combining ideas from two texts, which is synthesis.', {
  'Who wrote the second article?': 'Naming the author is literal recall.',
  'What is the title of the first article?': 'Naming the title is literal recall.',
  'How many paragraphs does it have?': 'Counting paragraphs is not synthesis.',
 }),
 'Students read a primary source letter from a soldier and a textbook account. Comparing them helps students': ("Comparing a soldier's letter with a textbook account helps students see different views of the same event.", {
  'Practice decoding old words': 'The aim is perspective, not decoding old words.',
  'Learn to spell names': 'The aim is perspective, not spelling names.',
  'Read more quickly': 'The aim is perspective, not speed.',
 }),
 'A compound word is made of': ('A compound word joins two smaller words, as in "sunflower" (sun + flower).', {
  'Two syllables only': 'Compounds are defined by joined words, not syllable count.',
  'A prefix and root': 'A prefix and root form a derived word.',
  'A root and suffix': 'A root and suffix form a derived word.',
 }),
 'A fourth grader stops and says, "Wait, I don\'t get how the boat floated." The teacher wants to build independence. What should she encourage?': ('Fix-up strategies, such as rereading and using text features or context, help students repair confusion independently.', {
  'Skip that part and keep going': 'Skipping the confusing part leaves it unresolved.',
  'Stop reading the text entirely': 'Stopping the text does not repair understanding.',
  'Guess and move to the next page': 'Guessing and moving on leaves the confusion.',
 }),
 'Explicit instruction includes': ('Explicit instruction includes clear modeling, guided practice and feedback.', {
  'Only independent work': 'Independent work alone is not explicit teaching.',
  'Discovery only': 'Discovery alone is not explicit teaching.',
  'No feedback': 'Feedback is a key part of explicit instruction.',
 }),
 "A first-grade teacher teaches 'sh' on Monday and includes 'sh' words in a decodable story by Wednesday. This shows": ('Teaching sh on Monday and reading sh words in a decodable story by Wednesday applies the new pattern in connected text right away.', {
  'Guessing practice': 'The practice is decoding, not guessing.',
  'Random reading': 'The reading is planned around the pattern.',
  'Testing only': 'The story is practice, not a test.',
 }),
 'Which word has a vowel-r syllable?': ('In "garden," the first syllable "gar" is a vowel-r (r-controlled) syllable.', {
  'Gather': 'In "gather," the first syllable has no r after the vowel.',
  'Gave': '"Gave" is VCe.',
  'Gift': '"Gift" is a closed syllable.',
 }),
 "A teacher selects texts that reflect students' cultures and experiences. This mainly": ("Texts that reflect students' cultures and experiences raise engagement and connection.", {
  'Lowers the reading level': 'Cultural relevance does not lower the reading level.',
  'Removes the need for skills': 'Students still need reading skills.',
  'Shortens every lesson': 'Relevant texts do not shorten lessons.',
 }),
 "A student reads 'circus' with /k/ at the start. The teacher should review": ('The letter c says /s/ before e, i or y. In "circus," the first c comes before i, so it says /s/.', {
  'Blends': 'The issue is the c sound, not blends.',
  'Digraphs': 'The issue is the c sound, not digraphs.',
  'Closed syllables': 'The issue is the c sound, not syllable type.',
 }),
 "In Scarborough's Reading Rope, word recognition strands become increasingly": ("In Scarborough's Reading Rope, word recognition strands become increasingly automatic, while language comprehension strands become strategic.", {
  'Strategic only': 'Language comprehension strands become strategic; word recognition becomes automatic.',
  'Optional': 'Word recognition is required for reading.',
  'Visual': 'The strands become automatic, not visual.',
 }),
 "A teacher has children stretch 'sun' like a rubber band: /sss/ /uuu/ /nnn/. This supports": ('Stretching "sun" into /sss/ /uuu/ /nnn/ isolates each phoneme, which supports phoneme segmentation.', {
  'Rhyme': 'The task is not about rhyme.',
  'Syllable counting': '"Sun" has one syllable.',
  'Letter naming': 'The task is oral and uses no letter names.',
 }),
 "A preschool teacher labels classroom objects such as 'door' and 'sink.' This creates": ('Labeling objects such as "door" and "sink" creates a print-rich environment that shows print carries meaning.', {
  'A vocabulary quiz': 'Labels are not a quiz.',
  'A phonics test': 'Labels are not a phonics test.',
  'A fluency program': 'Labels are not a fluency program.',
 }),
 'Phonological awareness includes all of the following EXCEPT': ('Phonological awareness is about sounds in speech. Knowing letter names involves print, so it is the exception.', {
  'Rhyming': 'Rhyming is a phonological skill.',
  'Counting syllables': 'Counting syllables is a phonological skill.',
  'Blending onsets and rimes': 'Blending onsets and rimes is a phonological skill.',
 }),
 'A flashback in a story': ('A flashback interrupts the story to show an event from the past.', {
  'Hints at the future': 'Hinting at the future is foreshadowing.',
  'Ends the story': 'A flashback does not end the story.',
  'Names the theme': 'A flashback does not name the theme.',
 }),
 'A character struggles with fear before a performance. The conflict is': ("A character's struggle with fear is an inner conflict: character versus self.", {
  'Character versus society': "There is no conflict with society's rules.",
  'Character versus nature': 'There is no conflict with nature.',
  'Character versus technology': 'There is no conflict with technology.',
 }),
 'A fourth grader sees a heading that reads "How Volcanoes Form." The teacher asks what structure the section probably has. What is the likely structure?': ('A heading like "How Volcanoes Form" suggests a section explaining steps and causes, so sequence or cause and effect is likely.', {
  'Compare and contrast': 'Compare and contrast is less likely for a formation process.',
  'Opinion and reasons': 'Opinion and reasons is less likely in a science section.',
  'Character and setting': 'Character and setting belong to narratives.',
 }),
 "A teacher graphs a student's progress and sees the trend line is below the goal line for several points. The teacher should": ('A trend line below the goal line for several points shows the plan is not working, so the intervention should be changed.', {
  'Lower expectations permanently': 'Lowering expectations widens gaps.',
  'Keep everything the same': 'Keeping the same plan ignores the data.',
  'Stop monitoring': 'Monitoring should continue.',
 }),
 "The root 'spect' in 'inspect' and 'spectator' means": ('The root "spect" means look, as in "inspect" and "spectator."', {
  'Write': '"Write" is scrib.',
  'Carry': '"Carry" is port.',
  'Hear': '"Hear" is aud.',
 }),
 'Onomatopoeia is used in': ('"Buzzed" imitates the sound bees make, so it is onomatopoeia.', {
  "'He ran like the wind'": '"Ran like the wind" is a simile.',
  "'Her hair was gold'": '"Her hair was gold" is a metaphor.',
  "'The stars danced'": '"The stars danced" is personification.',
 }),
 "The suffix '-ness' in 'kindness' changes an adjective into a": ('The suffix -ness changes an adjective into a noun: "kind" becomes "kindness."', {
  'Verb': '-ness does not form verbs.',
  'Adverb': 'Adverbs are usually formed with -ly.',
  'Preposition': '-ness does not form prepositions.',
 }),
 "The root 'graph' in 'autograph' and 'paragraph' means": ('The root "graph" means write, as in "autograph" (self-writing) and "paragraph."', {
  'Look': '"Look" is spect.',
  'Hear': '"Hear" is aud.',
  'Carry': '"Carry" is port.',
 }),
 "A student reads at 80% accuracy. The text is at the student's": ('Reading with 80% accuracy places a text at the frustration level, below about 90%.', {
  'Independent level': 'Independent level needs about 98% accuracy.',
  'Instructional level': 'Instructional level needs about 90% or more.',
  'Mastery level': '"Mastery level" is not a reading level.',
 }),
 "In 'phone,' 'ph' represents": ('In "phone," ph is a digraph that spells one sound, /f/.', {
  '/ph/ as two sounds': 'Ph makes one sound, not two.',
  '/p/': 'Ph does not say /p/.',
  '/h/': 'Ph does not say /h/.',
 }),
 'A student identifies that a character lies to protect a friend and calls him loyal. The student is': ('Calling a character loyal because he lies to protect a friend is inferring a trait from actions.', {
  'Decoding a word': 'The student is not decoding.',
  'Retelling the plot': 'The student is not retelling events.',
  'Naming the setting': 'The student is not naming the setting.',
 }),
 'Reading instruction for students with reading difficulties should be': ('Students with reading difficulties need more explicit and intensive instruction with more practice.', {
  'Only through audiobooks': 'Audiobooks alone do not teach reading.',
  'Slower with less practice': 'Less practice slows progress.',
  'The same as for everyone': 'The same instruction as everyone is not enough for them.',
 }),
 'In MTSS, Tier 1 refers to': ('In MTSS, Tier 1 is high-quality core instruction for all students.', {
  'Special education only': 'Special education is not Tier 1.',
  'Individual intervention': 'Individual intervention is Tier 3.',
  'Testing': 'Tier 1 is instruction, not testing.',
 }),
 "A teacher says, 'A pebble is a small, smooth stone. Can you find a pebble in this picture?' This reflects": ('Giving a student-friendly definition of "pebble" and asking students to find one in a picture is explicit vocabulary instruction with application.', {
  'Spelling instruction': 'The lesson is about meaning, not spelling.',
  'Phonics instruction': 'The lesson is about meaning, not phonics.',
  'Fluency instruction': 'The lesson is about meaning, not fluency.',
 }),
 'A second-grade teacher is planning to teach "bank," a word with several meanings. Her class will meet it in a story and a science text. How should she teach it?': ('"Bank" has several meanings, so she should teach each meaning in context, showing how the story and science text use it.', {
  'Giving one meaning only': 'Giving one meaning only leaves students confused when the other appears.',
  'Copying a definition': 'Copying a definition is passive.',
  'Spelling it each day': 'Spelling it does not teach meaning.',
 }),
 'A student self-corrects frequently during a running record. This suggests the student': ('Frequent self-correction shows the student is monitoring for meaning and checking the print.', {
  'Needs glasses': 'Self-correction does not suggest a vision problem.',
  'Cannot read': 'Self-correction is a strength of a reader.',
  'Is guessing': 'Self-correction shows checking, not guessing.',
 }),
 'Knowledge-building curricula support comprehension because': ('Knowledge-building curricula help because what students learn helps them understand related texts later.', {
  'It replaces phonics': 'Knowledge building does not replace phonics.',
  'It makes texts shorter': 'Knowledge building does not shorten texts.',
  'It speeds decoding': 'Knowledge supports comprehension, not decoding speed.',
 }),
 "The prefix 'dis-' in 'disagree' means": ('The prefix dis- means not or the opposite of, so "disagree" means not agree.', {
  'Under': '"Under" is sub-.',
  'Again': '"Again" is re-.',
  'Before': '"Before" is pre-.',
 }),
 'In MTSS, Tier 3 support is': ('Tier 3 is the most intensive level, often individualized intervention.', {
  'Core instruction': 'Core instruction is Tier 1.',
  'Whole-class review': 'Whole-class review is part of Tier 1.',
  'Optional homework': 'Tier 3 is instruction, not optional homework.',
 }),
 "The suffix '-ed' in 'wanted' is pronounced": ('After t or d, the -ed ending says /id/ and adds a syllable, as in "wanted."', {
  '/t/': '/t/ follows voiceless sounds.',
  '/d/': '/d/ follows voiced sounds.',
  'Silent': 'The ending is pronounced.',
 }),
 'A student claims that an advertisement is trying to persuade by showing happy, popular kids. The student recognizes': ('Showing happy, popular kids to sell a product appeals to emotions and belonging. The student recognizes persuasion.', {
  'A text structure': 'The student is not naming a text structure.',
  'A story element': 'The student is not naming a story element.',
  'A spelling rule': 'The student is not using a spelling rule.',
 }),
 "A child writes 'I lk my dg' for 'I like my dog.' The child is in which spelling stage?": ('Writing "I lk my dg" shows most consonants with some vowels missing, typical of the letter name-alphabetic stage.', {
  'Derivational relations': 'Derivational relations is far more advanced.',
  'Syllables and affixes': 'Syllables and affixes is far more advanced.',
  'Pre-communicative': 'The child uses letter sounds, so it is past the pre-communicative stage.',
 }),
 "When adding '-s' to 'box,' the correct plural is": ('Add -es after s, x, z, ch or sh: box → boxes.', {
  'Boxs': '"Boxs" does not add the needed -es.',
  'Boxies': 'There is no y to change.',
  'Boxen': '"Boxen" is not standard English.',
 }),
 'Which word has four phonemes?': ('"Frog" has four phonemes: /f/ /r/ /o/ /g/.', {
  'Cheek': '"Cheek" has three: /ch/ /ē/ /k/.',
  'Ship': '"Ship" has three: /sh/ /i/ /p/.',
  'Thin': '"Thin" has three: /th/ /i/ /n/.',
 }),
 'English learners often benefit when teachers provide': ('Sentence frames give English learners the language structures they need for academic talk.', {
  'English-only word lists': 'English-only word lists give little support.',
  'Silence until fluent': 'Waiting in silence delays learning.',
  'Longer worksheets': 'Longer worksheets do not build language.',
 }),
 'Which word contains a vowel team spelling long a?': ('The vowel team ay spells long a, as in "play."', {
  'Plot': '"Plot" has a short o.',
  'Plan': '"Plan" has a short a.',
  'Plum': '"Plum" has a short u.',
 }),
 'A kindergarten universal screener typically measures': ('A kindergarten screener measures early predictors: letter naming, phonemic awareness and early decoding.', {
  'Reading novels': 'Reading novels is far too advanced.',
  'Essay writing': 'Essay writing is far too advanced.',
  'Spelling tests only': 'Spelling tests alone are too narrow.',
 }),
 'Oral language development supports reading comprehension because': ('Oral language skills such as vocabulary and sentence understanding transfer to reading. In the Simple View, language comprehension is half of reading comprehension.', {
  'It speeds handwriting': 'Oral language is not linked to handwriting speed.',
  'It replaces phonics': 'Oral language supports reading; it does not replace phonics.',
  'It has no link to reading': 'Oral language is closely linked to reading comprehension.',
 }),
 "A teacher's guided reading groups should be formed based on": ("Guided reading groups should be formed from current assessment data and students' specific needs.", {
  'Friendships': 'Friendship groups do not share skill needs.',
  'Seating chart': 'A seating chart says nothing about reading needs.',
  "Last year's groups": "Last year's groups do not reflect current needs.",
 }),
 "A student reads 'Unlike her timid sister, Rosa was bold.' The clue for 'timid' is": ('"Unlike" signals that "timid" is the opposite of "bold," so it is a contrast clue.', {
  'Definition': '"Unlike" signals contrast, not a definition.',
  'Example': 'No example is given.',
  'Synonym': 'Timid and bold are opposites, not synonyms.',
 }),
 'A phonics diagnostic shows a student knows short vowels but not vowel teams. Instruction should target': ('The student knows short vowels but not vowel teams, so instruction should target vowel teams.', {
  'Short vowels': 'Short vowels are already known.',
  'Letter names': 'Letter names are already known.',
  'Print concepts': 'Print concepts are already known.',
 }),
 'A teacher asks, \'Say "clap." Now say it without /l/.\' The expected answer is': ('Removing /l/ from the blend in "clap" leaves "cap."', {
  'Lap': '"Lap" removes /k/ instead of /l/.',
  'Clam': '"Clam" changes the final sound.',
  'Lip': '"Lip" changes the vowel.',
 }),
 "In 'write,' the 'w' is": ('In words beginning with wr, the w is silent, as in "write."', {
  'Pronounced /w/': 'The w is not pronounced.',
  'Part of a blend': 'Wr is not a blend; only the r is heard.',
  'A vowel': 'W is a consonant here.',
 }),
 'A teacher gives an English learner a reading assessment in English only. The results may': ("An English-only test may underestimate an English learner's literacy knowledge, because limited English can hide what the student knows.", {
  'Be unrelated': 'Language proficiency affects the results.',
  'Be perfectly accurate': 'The results may not accurately show what the student knows.',
  'Overestimate skills': 'Language barriers usually lower, not raise, scores.',
 }),
 "A teacher says 'mouse' and 'house' and asks children to name the part that sounds the same. The answer is the": ('Rhyming words share the same rime. "Mouse" and "house" share /ouse/.', {
  'Final letter': 'The task is about sounds, not letters.',
  'Onset /m/': 'The onsets /m/ and /h/ are different.',
  'First syllable': 'Both words have one syllable, and the shared part is the rime.',
 }),
 "Which word has an 'er' r-controlled vowel?": ('"Fern" has the r-controlled er sound.', {
  'Fan': '"Fan" has a short a.',
  'Fine': '"Fine" is VCe.',
  'Fun': '"Fun" has a short u.',
 }),
 "The root 'dict' in 'predict' and 'dictionary' means": ('The root "dict" means say or speak, as in "predict" (say before) and "dictionary."', {
  'To carry': '"To carry" is port.',
  'To see or look': '"To see" is vid or vis.',
  'To write': '"To write" is scrib or script.',
 }),
 "When adding '-er' to 'happy,' the correct spelling is": ('When a consonant comes before y, change y to i before adding -er: happy → happier.', {
  'Happyier': '"Happyier" keeps the y and adds extra letters.',
  'Happyer': '"Happyer" does not change y to i.',
  'Happer': '"Happer" drops the y entirely.',
 }),
 'An author writes an article to convince readers to adopt shelter pets. The purpose is to': ('An article that tries to convince readers to adopt shelter pets has the purpose to persuade.', {
  'Entertain': 'Entertaining is not the main purpose.',
  'Inform only': 'It goes beyond informing; it tries to change behavior.',
  'Describe a setting': 'It does not describe a setting.',
 }),
 "A child who reads by recognizing chunks like '-ing' and '-ight' is in Ehri's": ("Reading chunks like -ing and -ight as units marks Ehri's consolidated alphabetic phase.", {
  'Partial alphabetic phase': 'Partial alphabetic readers use only a few letters.',
  'Pre-alphabetic phase': 'Pre-alphabetic readers use no letter sounds.',
  'Emergent phase': '"Emergent phase" is not one of Ehri\'s phases.',
 }),
 "How many syllables are in 'invitation'?": ('"Invitation" has four vowel sounds, so four syllables: in-vi-ta-tion.', {
  'Five': 'Five counts too many.',
  'Three': 'Three misses a syllable.',
  'Two': 'Two is far too few.',
 }),
 "Which word contains the vowel team 'ow' as a diphthong?": ('In "cow," ow is a diphthong that says /ou/. In "show," "snow" and "grow," ow spells long o.', {
  'Show': 'In "show," ow spells long o.',
  'Snow': 'In "snow," ow spells long o.',
  'Grow': 'In "grow," ow spells long o.',
 }),
 "A student divides 'lemon' as 'lem-on.' This follows": ('When V/CV gives a nonword, divide VC/V so the first syllable is closed with a short vowel: lem-on.', {
  'V/CV': 'V/CV is the ro-bot pattern, with a long first vowel.',
  'VC/CV': 'VC/CV needs two consonants between vowels.',
  'Consonant-le': 'There is no -le ending.',
 }),
 'In the within-word pattern stage, students typically learn': ('In the within word pattern stage, students learn long vowel patterns and vowel teams.', {
  'Greek and Latin roots': 'Greek and Latin roots belong to the derivational relations stage.',
  'Letter names': 'Letter-sound basics belong to the letter name stage.',
  'Print concepts': 'Print concepts belong to the emergent stage.',
 }),
 'Assessment results should be shared with families in a way that': ('Assessment results should be shared with families clearly, without jargon, and with next steps.', {
  'Is hidden': 'Results should be shared, not hidden.',
  'Uses technical terms only': 'Technical terms confuse families.',
  'Compares children by name': 'Children should never be compared by name.',
 }),
 'During a book club, students discuss why the author chose to end the story without solving the mystery. This discussion addresses': ("Discussing why the author left the mystery unsolved analyzes the author's craft: the choices a writer makes.", {
  'Spelling names': 'The discussion is not about spelling.',
  'Decoding words': 'The discussion is not about decoding.',
  'Reading rate': 'The discussion is not about reading rate.',
 }),
 'A third-grade teacher introduces five new words each week. Students forget most of them by the next month. Which practice best helps students remember new words?': ('Students remember new words when they use them often in talk, reading and writing over time.', {
  'Looking them up once': 'One lookup is too little exposure.',
  'Copying them once': 'Copying once is too little exposure.',
  'A single test on them': 'One test is too little exposure.',
 }),
 "A running record shows a student reads 'pony' as 'horse.' The cue used is mainly": ('Reading "horse" for "pony" uses meaning: the word makes sense, but the letters do not match.', {
  'Structural': 'The substitution is not mainly about grammar.',
  'Visual': 'The letters differ, so the visual cue was not used.',
  'Phonics': 'The letters do not match, so phonics was not used.',
 }),
 'A teacher spends 10 minutes on phonemic awareness, 20 on phonics and 15 on read-aloud with vocabulary. This shows': ('Time for phonemic awareness, phonics and a read-aloud with vocabulary shows a balanced structured literacy block with both foundational skills and language.', {
  'Only phonics': 'The block includes more than phonics.',
  'No planning': 'The time split shows a planned block.',
  'Testing': 'The block is instruction, not testing.',
 }),
 'A student scores below benchmark on a fluency screener. The next step is': ('A below-benchmark fluency score should be followed by a diagnostic assessment to find the specific skill gap before intervening.', {
  'Retention': 'Retention is not an intervention.',
  'A summative test': 'A summative test does not diagnose skills.',
  'Ignoring it': 'Ignoring the score leaves the student without help.',
 }),
 "In a sixth-grade social studies class, students annotate a primary source by marking the author's claim, the evidence and words that show the author's point of view. This routine mainly supports": ("Annotating a primary source's claim, evidence and point of view is disciplinary close reading of a history text.", {
  'Spelling practice of terms': 'The routine is about analysis, not spelling.',
  'Phonics review of old words': 'The routine is about analysis, not phonics.',
  'Fluency practice aloud': 'The routine is about analysis, not fluency.',
 }),
 'A math teacher notices students misread word problems because terms like "product" and "difference" mean something else in daily life. What should the teacher do?': ('Words like "product" and "difference" have special math meanings. The teacher should teach those meanings and contrast them with everyday uses.', {
  'Have students reread silently': 'Rereading silently does not teach the terms.',
  'Tell students to skip the hard words': 'Skipping the words avoids the problem.',
  'Give only easier word problems': 'Easier problems avoid the problem.',
 }),
 "An English learner understands the word 'table' as furniture but is confused when a science text says 'Refer to the table.' This is an example of": ('"Table" has an everyday meaning and an academic one (a data display). Multiple-meaning words need explicit teaching, especially for English learners.', {
  'A word to skip in science': 'Skipping the word avoids the need.',
  "A word the student can't decode": 'The student decodes the word fine; the meaning is the issue.',
  'A sign of a hearing problem': 'Nothing suggests a hearing problem.',
 }),
 "A fourth-grade teacher plans a three-week unit on weather. She wants students to use the unit's academic words and sentence patterns, not just recognize them. Which practice best supports academic language across the unit?": ('Students build academic language by producing it. Structured talk using target words and sentence frames gives repeated, supported practice across the unit.', {
  'A word list sent home on the first day': 'A word list sent home gives little use.',
  'A vocabulary quiz at the end of the unit': 'A quiz assesses words but does not build them.',
  'Silent reading of the unit texts only': 'Silent reading alone gives no talk practice.',
 }),
 "Students read an article about volcanoes. The teacher asks, 'What does the author want readers to understand about predicting eruptions, and how do the diagram and the text work together to show it?' This question asks students to": ("The question asks students to combine the diagram with the text and identify the author's purpose, an informational-text comprehension skill.", {
  'Spelling the science terms': 'The question is not about spelling.',
  'Decoding the volcano words': 'The question is not about decoding.',
  'Reading the article faster': 'The question is not about speed.',
 }),
 'Which text feature is most characteristic of scientific informational text that students must learn to read closely?': ('Science texts often present key information only in graphs, tables and diagrams, so students must learn to read them closely as part of the text.', {
  'Rhyming lines and repeated stanzas': 'Rhyming lines belong to poetry.',
  'Dialogue between story characters': 'Dialogue between characters belongs to narratives.',
  'A table of contents and a dedication': 'A table of contents and dedication are not distinctive of science texts.',
 }),
 'Fifth graders can name the causes of the American Revolution but write only short lists when asked to explain them. Which activity best builds the academic language they need for cause and effect?': ('Sentence frames like "As a result of ___, ___" give students the academic structures for explaining cause and effect, with practice using them.', {
  'Give a spelling test on history terms': 'A spelling test does not build sentence structure.',
  "Have them copy the textbook's summary": 'Copying a summary is passive.',
  'Assign more silent reading only': 'Silent reading alone gives no explicit teaching.',
 }),
 "A teacher writes 'Although the storm weakened, it still caused flooding' and asks students what 'although' signals. The teacher is building knowledge of": ('"Although" is a connective that signals contrast. Teaching such words builds academic language and comprehension.', {
  'Words that signal time order': '"Although" signals contrast, not time order.',
  'Words that signal an example': '"Although" does not introduce an example.',
  'Words that signal addition': '"Although" does not signal addition.',
 }),
 'A seventh-grade science teacher wants students to read lab reports the way scientists do. Which instructional focus best reflects disciplinary literacy?': ('Disciplinary literacy in science means reading like a scientist: checking how methods and data support the claims.', {
  "Read only the report's title and summary": 'Reading only the title and summary is too shallow.',
  'Read reports the way they read stories': 'Lab reports are not read like stories.',
  'Skip the data tables to save time': 'Skipping data tables misses the evidence.',
 }),
}
