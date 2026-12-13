# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Pastoral care and counseling basics'
Q = [
('Which is an open question?', ['What has been the hardest part?', 'Are you doing okay?', 'Did you sleep last night?', 'Is the pain bad?'], 0, 'Open questions invite more than yes or no.'),
('A grieving member hears "Everything happens for a reason." Why is that unhelpful?', ['It can dismiss their pain', 'It is too short to say', 'It quotes Scripture directly', 'It refers them to counseling'], 0, 'Clichés rush past pain and claim answers the minister cannot know.'),
("Most pastors' counseling should usually be:", ['Short-term support with referral', 'Long-term trauma therapy sessions', 'Psychiatric diagnosis and testing', 'Prescribing medication for anxiety'], 0, 'Most ministers are not licensed therapists and should refer ongoing needs.'),
('Under HIPAA, what can a hospital directory share with clergy?', ['Name, location, general condition, religion', 'Full medical records and test results', "The patient's billing history", "Doctors' private notes"], 0, 'Directory information may go to clergy unless the patient objects.'),
('What should a minister do before and after every hospital visit?', ['Clean their hands', 'Read the chart', 'Ask nurses for test results', 'Bring flowers'], 0, 'Hand hygiene protects patients and visitors.'),
('What is hospice?', ['Comfort care for terminal illness', 'Surgery to cure illness', 'Rehab after an injury', 'A type of health insurance'], 0, 'Hospice gives comfort care, usually with six months or less expected.'),
('Do most grief researchers think grief follows five fixed stages?', ['No, grief usually comes in waves', 'Yes, in the same fixed order', 'Yes, but for adults alone', 'Yes, starting after the funeral'], 0, 'The stages came from work with dying patients; grief varies.'),
('How should you explain death to a young child?', ['Use simple, honest words like "died"', 'Say the person went to sleep', 'Avoid the subject entirely', 'Tell them not to be sad'], 0, 'Euphemisms can confuse or frighten children.'),
('Jordan hints at suicide after Bible study. What should the minister do first?', ['Ask directly if he is thinking of suicide', 'Change the subject gently and move on', 'Promise him to keep it a secret', 'Tell him to pray about it alone tonight'], 0, 'Asking directly opens the door to help and does not plant the idea.'),
('What number reaches the U.S. Suicide and Crisis Lifeline?', ['988', '411', '311', '611'], 0, '988 connects people to crisis counselors.'),
('A member discloses domestic abuse. What should the pastor avoid?', ['Recommending couples counseling', 'Believing and supporting her', 'Connecting her with advocates', 'Talking with her alone'], 0, 'Abuse experts warn couples counseling can increase danger.'),
('What should an officiant confirm before a wedding?', ['A valid license for that date and place', 'The color scheme of the flowers', "The photographer's fee and schedule", 'The reception menu and seating'], 0, 'The license must be valid for the ceremony.'),
]
CAT2 = 'Leading worship and a congregation'
Q2 = [
('Which season prepares for Christmas?', ['Advent', 'Lent', 'Pentecost', 'Ordinary Time'], 0, 'Advent is the season of preparation before Christmas.'),
('How many sacraments do Catholic and Orthodox churches recognize?', ['Seven', 'Two', 'Three', 'Twelve'], 0, 'They recognize seven sacraments or holy mysteries.'),
('Churches that baptize only those who profess faith practice:', ["Believer's baptism", 'Infant baptism', 'Confirmation only', 'Chrismation'], 0, "Baptist and many other churches practice believer's baptism."),
('Why offer gluten-free communion bread where allowed?', ['To include people with celiac disease', 'Because it is cheaper', 'Because tradition requires it', 'To shorten the service'], 0, 'It welcomes people who cannot eat wheat.'),
('In which polity do bishops often appoint pastors?', ['Episcopal', 'Congregational', 'Independent', 'Presbyterian'], 0, 'In Methodist and other episcopal systems, bishops appoint pastors.'),
('Who governs a church with congregational polity?', ['The local congregation', 'A national bishop', 'A regional presbytery', 'The state government'], 0, 'Members govern themselves through votes and elected leaders.'),
('Talking about people instead of to them in a conflict is:', ['Triangulation', 'Mediation', 'Delegation', 'Exposition'], 0, 'Triangulation spreads conflict; go directly to the person.'),
('Which volunteer roles need screening?', ['Roles with children, vulnerable adults or money', 'Singers in the choir and the band', 'Volunteers on the parking team', 'Greeters who welcome new members'], 0, 'Screening protects people and church funds.'),
('Why should two unrelated people count offerings?', ['To protect money and the people involved', 'Because counting coins is hard work', 'To finish the counting job faster', 'Because federal law requires it'], 0, 'Shared counting prevents errors and suspicion.'),
('For Social Security and Medicare, ministers are usually treated as:', ['Self-employed on ministry earnings', 'Exempt from all taxes', 'Church employees with FICA withheld', 'Independent contractors for income tax'], 0, "Publication 517 describes ministers' dual status."),
("What limits a minister's housing allowance exclusion?", ['The least of designated, used and rental value', 'The largest of the three housing amounts', 'Whatever amount the minister chooses', "A share of the church's total budget"], 0, 'The exclusion is the least of the three amounts.'),
('Good outreach planning starts with:', ['Listening to the community', "The pastor's favorite idea", 'Buying supplies in bulk', 'A fundraising banquet'], 0, 'Listening reveals real needs and existing efforts.'),
]
CAT3 = 'Ethics, safety, the law and your capstone'
Q3 = [
('Who is responsible for boundaries in a pastoral relationship?', ['The minister', 'The church member', "The member's family", 'Both equally'], 0, 'Because of the power difference, the minister is always responsible.'),
('Clergy sexual misconduct is best described as:', ['An abuse of power', 'A private affair between equals', 'A minor personal mistake', 'Acceptable if both agree'], 0, 'The pastoral power difference makes it an abuse of the role.'),
('Which is a sign of spiritual abuse?', ['Punishing people for asking questions', 'Welcoming honest feedback', 'Sharing leadership with others', 'Admitting mistakes openly'], 0, 'Abusive leaders silence questions; healthy leaders welcome them.'),
('Do you need proof before reporting suspected child abuse?', ['No, reasonable suspicion is enough', 'Yes, a signed confession', 'Yes, photos of injuries', 'Only after asking the parents'], 0, 'Investigators determine what happened; reporters need reasonable suspicion.'),
('A child discloses abuse to a volunteer. What should the volunteer do?', ['Listen, reassure and report promptly', 'Promise to keep it a secret', 'Confront the suspected abuser', 'Question the child in detail'], 0, 'Calm listening and prompt reporting protect the child.'),
('About how many states specifically name clergy as mandated reporters?', ['About 28', 'About 5', 'All 50 by name', 'None'], 0, 'The Child Welfare Information Gateway reports roughly 28 states and Guam.'),
('What is the two-adult rule?', ['Two screened adults with children at all times', 'Two parents must sign every permission form', 'Two pastors must share preaching each week', 'Two adults must count heads at each event'], 0, 'It prevents any adult being alone with a child out of sight.'),
('Which is a protective practice against burnout?', ['A protected weekly sabbath', 'Answering calls at every hour', 'Skipping vacations', 'Doing every task alone'], 0, 'Regular rest is essential for sustainable ministry.'),
('What is compassion fatigue?', ['Reduced capacity to care after repeated suffering', "A sign that a minister's faith is weak", 'Proof that a minister was not called', 'A contagious infection caught in hospitals'], 0, 'It is a normal response to repeated exposure that needs attention.'),
('Before officiating in another state, a minister should:', ['Check with the clerk issuing the license', 'Assume home-state rules apply', 'Skip the license if family agrees', 'Ask the wedding guests'], 0, 'Officiant rules vary by state and sometimes by county.'),
('What does the worship copyright exemption allow without a license?', ['Performing music during a service', 'Streaming the service online', 'Copying lyrics into handouts', 'Selling recordings of worship'], 0, 'Section 110(3) covers performance at a place of worship during services.'),
('What does finishing this course earn?', ['A McLearn Course Completion Record', 'Ordination as a pastor or priest', 'An accredited Master of Divinity', "A state-issued minister's license"], 0, 'Only churches ordain; McLearn gives a study record.'),
]
