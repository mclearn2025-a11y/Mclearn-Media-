# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = "The call, ordination and the minister's life"
Q = [
('Who has the authority to ordain a minister?', ['A church or religious body', 'A state licensing board', 'Any online course provider', 'The federal government'], 0, 'Ordination is a church act; governments and courses do not ordain.'),
('Marcus feels called to preach. Which step best tests that call?', ['Serving and asking mentors for honest feedback', 'Announcing it and starting a new church', 'Waiting quietly for a single strong feeling', 'Buying an ordination certificate online'], 0, 'Calls are tested through service, character, gifts and community confirmation.'),
('In many Baptist churches, what usually comes before ordination?', ['A local license to preach', "A bishop's appointment", 'A state exam', 'A military endorsement'], 0, 'Many congregational churches license a person to preach first, then ordain later.'),
('What do military chaplain positions require from a religious body?', ['An ecclesiastical endorsement', 'A yearly Form 990 tax filing', 'A state business license', 'A signed housing allowance'], 0, 'Military and many hospital chaplain jobs require endorsement from a recognized religious body.'),
('What is the standard professional degree for pastors in many denominations?', ['Master of Divinity', 'Bachelor of Fine Arts', 'Doctor of Medicine', 'Associate of Applied Science'], 0, 'The MDiv is the usual professional degree for pastoral ministry and chaplaincy.'),
('About how many hours is one unit of clinical pastoral education?', ['About 400 hours', 'About 40 hours', 'About 4 hours', 'About 4,000 hours'], 0, 'A CPE unit typically involves about 400 hours of care, reflection and supervision.'),
('Why does seminary accreditation matter?', ['Degrees are more likely to be accepted', 'Accredited schools charge no tuition', 'It guarantees ordination', 'It replaces church approval'], 0, 'Recognized accreditation helps degrees count with churches, boards and employers.'),
('Pastor Ruth wants to stay healthy in ministry. Which is a rule of life?', ['A written plan of regular practices', "Her church's constitution and bylaws", 'A yearly list of sermon titles', "The denomination's annual budget"], 0, 'A rule of life sets realistic daily to yearly rhythms.'),
('What is a sign of "professional religion" in a minister?', ['Praying only when leading in public', 'Taking a weekly sabbath', 'Meeting with a mentor', 'Reading Scripture for personal growth'], 0, 'When private faith fades and only public duties remain, ministry becomes routine.'),
('A chaplain visits a Muslim patient before surgery. What is best?', ["Support the patient's own faith and wishes", 'Urge the patient to convert first', 'Decline to visit the patient', 'Read only Christian prayers aloud'], 0, 'Professional chaplaincy meets people within their own beliefs and needs.'),
('Which is a historically Black denomination?', ['Church of God in Christ', 'Church of England', 'Russian Orthodox Church', 'Lutheran Church of Sweden'], 0, 'COGIC is one of the historically Black churches in the U.S.'),
('What is a fair way to describe another tradition?', ['As its own members would recognize', "By its harshest critics' claims", 'By a single bad example', 'By guessing its beliefs'], 0, "Fair description uses official sources and members' own words."),
]
CAT2 = 'Reading and interpreting Scripture'
Q2 = [
('How many books are in most Protestant Bibles?', ['66', '73', '27', '39'], 0, 'Most Protestant Bibles have 39 Old Testament and 27 New Testament books.'),
('Why do Catholic Bibles include more books?', ['They include the deuterocanonical books', "They add the church's canon laws", 'They contain modern papal letters', 'They repeat the four Gospels twice'], 0, 'Catholic Bibles include seven additional Old Testament books.'),
('What is the Septuagint?', ['An ancient Greek translation of Hebrew Scripture', 'A medieval Latin commentary on the Psalms', 'A modern English paraphrase of the Bible', 'A Dead Sea Scroll copy of Revelation'], 0, 'Early Christians widely used this Greek translation.'),
('A preacher bases a point on a verse break. Why is that risky?', ['Verse numbers were added much later', 'Verse numbers are inspired text', 'Verses never split thoughts', 'Every verse is a separate book'], 0, 'Chapter and verse numbers were added centuries later and can break thoughts.'),
('Which tool lists every place a word appears in the Bible?', ['A concordance', 'An atlas', 'A hymnal', 'A lectionary'], 0, 'Concordances index word occurrences.'),
('Assuming a word always carries the meaning of its root is called:', ['The root fallacy', 'Typology', 'Hebrew parallelism', 'Exposition'], 0, 'Context, not the root, decides meaning.'),
('When should you read commentaries in your study?', ['After your own careful reading', 'Before opening the Bible', 'Not at all, they mislead', 'Instead of reading the text'], 0, 'Your own observations come first; commentaries are conversation partners.'),
('Reading your own ideas into a passage is called:', ['Eisegesis', 'Exegesis', 'Homiletics', 'Catechesis'], 0, 'Eisegesis reads in; exegesis draws out.'),
('A youth leader quotes Philippians 4:13 for winning games. What does context show?', ['Christ gives strength to be content in hardship', 'Paul promises victory in every contest', 'Paul is writing to coach young athletes', 'Paul says believers avoid hardship'], 0, 'Verses 11-12 show Paul speaking of contentment in need and plenty.'),
('How should Proverbs 22:6 be read?', ['As general wisdom, not a guarantee', 'As a binding legal contract', 'As a prophecy about one family', 'As a command for priests'], 0, 'Proverbs give general truths, not promises.'),
('What are the usual parts of a lament psalm?', ['Complaint, request and trust', 'Law, sacrifice and feast', 'Genealogy, census and battle', 'Greeting, thanks and farewell'], 0, 'Laments move from complaint through request to trust or praise.'),
('What is the best way to read most parables?', ['For one main point or a few points', 'For a hidden meaning in every detail', 'As literal historical reports', 'As predictions of modern events'], 0, 'Parables usually make one central point.'),
]
CAT3 = 'Preaching: from study to sermon'
Q3 = [
('A sermon whose structure comes from one passage is called:', ['Expository', 'Topical', 'Motivational', 'Biographical'], 0, 'Expository sermons take their main idea and shape from the text.'),
('What is a lectionary?', ['A schedule of readings for worship', 'A collection of sermon jokes', 'A roll of church members', 'A list of favorite hymn tunes'], 0, 'Lectionaries assign readings through the church year.'),
('What is the main risk of topical preaching?', ["Proof-texting the preacher's agenda", 'Spending too long on one text', 'Following the church year', 'Using too many illustrations'], 0, 'Topical sermons must still read each passage in context.'),
("The central idea restated for today's listeners is the:", ['Homiletical idea', 'Exegetical idea', 'Canonical idea', 'Liturgical idea'], 0, "The homiletical idea speaks the passage's meaning to today."),
("What does a sermon's purpose statement describe?", ['What listeners should know, feel and do', 'How many minutes the sermon will last', 'Which Bible translation will be used', 'Who will lead the music that morning'], 0, 'The purpose gives the sermon direction and aim.'),
('Pastor Lee found far more in study than fits. What should he do?', ['Save extra material for another time', 'Include everything he found anyway', 'Speak faster so it all fits in', 'Add the rest to the conclusion'], 0, 'Cutting material keeps the sermon focused.'),
("A church member's story may be used in a sermon only:", ['With their permission', 'If their name is changed slightly', 'When they are out of town', 'If the story is very moving'], 0, 'Protect privacy and trust by asking first.'),
('Which application is the most specific?', ["Pray the Lord's Prayer before checking your phone", 'Try harder to be a better person this year', 'Pray more often in general from now on', 'Think about God sometimes during the day'], 0, 'Specific application names a concrete action.'),
('How can a preacher give weight to an important sentence?', ['Pause before or after it', 'Say it as fast as possible', 'Look down at the notes', 'Lower the microphone'], 0, 'A pause signals importance and lets the idea land.'),
('Preaching online, where should the preacher look?', ['At the camera lens', 'At the preview screen', 'At the floor', 'At the lights'], 0, 'Looking at the lens creates eye contact with viewers.'),
('In call and response, the congregation:', ['Answers the preacher aloud', 'Leaves during the sermon', 'Votes on each point', 'Writes questions on cards'], 0, 'Call and response makes the sermon a shared event.'),
('Under current law, what may a 501(c)(3) church not do?', ['Endorse a candidate for office', 'Preach on moral issues', 'Hold a nonpartisan voter drive', 'Pray for public leaders'], 0, 'The campaign intervention prohibition applies; issue speech is allowed.'),
]
