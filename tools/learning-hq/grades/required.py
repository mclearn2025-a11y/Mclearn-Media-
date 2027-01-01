"""What each grade is asked to take. High school credits: Mississippi traditional diploma, 24 Carnegie units (Miss. Admin. Code, Title 7, Part 24, Appendix A-6,
read January 1, 2027). The YEAR a class is taken is a common plan, not a state rule: each school decides. Row: (name, credits, named by the state?, subject on this page or None, link or None, note)."""
A = 'academy.html#course/academy-'; H = 'academy.html#course/'
CORE = lambda *x: [(n, '', 1, s, None, t) for n, s, t in x]
LOW = CORE(('Reading and English', 'English and Reading', 'Every day'), ('Math', 'Math', 'Every day'), ('Science', 'Science', 'All year'), ('Social studies', 'Social Studies', 'All year'), ('Spelling and handwriting', 'Spelling', 'A few minutes a day')) + [('Art, music, P.E. and health', '', 0, None, './#schoolday', 'Most schools give these every week. School Day has an activity for each one.')]
MID = {
 '6': ('English Language Arts', 'Math', 'Earth and Space Science', 'Ancient Civilizations'),
 '7': ('English Language Arts', 'Math', 'Life Science', 'World History'),
 '8': ('English Language Arts', 'Math', 'Physical Science', 'U.S. History to 1877')}
SUBJ = ('English and Reading', 'Math', 'Science', 'Social Studies')
def mid(g):
    r = [(n, '', 1, s, None, 'All year') for n, s in zip(MID[g], SUBJ)]
    r += [('P.E. and health', '', 0, None, './#schoolday', 'Your school sets how often.'), ('Art, music or band', '', 0, None, './#schoolday', 'Most schools ask for some arts.')]
    if g == '8': r += [('Ready for more? Algebra I', '1', 0, None, A + 'algebra-i', 'Some 8th graders take it for high school credit. Ask the counselor.'), ('Ready for more? Mississippi Studies', '½', 0, None, H + 'mississippi-history', 'Some Mississippi schools give this credit before 9th grade.')]
    return r
HIGH = {
 '9': [('English I', '1', 1, 'English and Reading', H + 'english-i', ''), ('Algebra I', '1', 1, 'Math', A + 'algebra-i', ''), ('Biology', '1', 1, 'Science', H + 'biology', ''), ('World History', '1', 1, None, H + 'world-history', 'This page also has World Geography.'), ('State studies (Mississippi Studies)', '½', 1, None, H + 'mississippi-history', 'Other states have their own class.'), ('Physical education', '½', 1, None, H + 'physical-education', 'Band, sports or JROTC can count in Mississippi.'), ('Technology or computer science', '1', 1, None, H + 'computer-science', '')],
 '10': [('English II', '1', 1, 'English and Reading', H + 'english-ii', 'English I comes first.'), ('Geometry', '1', 0, 'Math', A + 'geometry', 'Counts as one of your math credits.'), ('Chemistry or another science', '1', 0, 'Science', H + 'chemistry', 'Counts as one of your science credits.'), ('U.S. History', '1', 1, 'Social Studies', H + 'us-history', ''), ('Health', '½', 1, None, H + 'health-wellness', ''), ('The arts', '1', 1, None, H + 'visual-arts', 'Art, music, theatre, dance or media arts.')],
 '11': [('English III', '1', 0, 'English and Reading', H + 'english-iii', 'Counts as one of your four English credits.'), ('Algebra II or another math', '1', 0, 'Math', A + 'algebra-ii', 'Counts as one of your math credits.'), ('Physics or another science', '1', 0, 'Science', H + 'physics', 'Counts as one of your science credits.'), ('U.S. Government', '½', 1, 'Social Studies', H + 'civics', ''), ('College and career readiness', '1', 1, None, H + 'college-career-readiness', 'Some schools give this in 12th grade or spread it out.')],
 '12': [('English IV', '1', 0, 'English and Reading', H + 'english-iv', 'Counts as one of your four English credits.'), ('A fourth math class', '1', 0, 'Math', A + 'statistics', 'Statistics, precalculus or another math.'), ('Economics', '½', 1, 'Social Studies', H + 'economics', ''), ('Electives you still need', '', 0, None, './#explore', 'Mississippi asks for 5½ elective credits over four years.')]}
ELECT = [('Spanish I', H + 'spanish-intro'), ('Personal Finance', H + 'personal-finance-hs'), ('Digital Citizenship and Media', H + 'digital-citizenship'), ('Career classes', 'electives.html'), ('All courses', './#explore')]
YEAR = {'9': 'Freshman year', '10': 'Sophomore year', '11': 'Junior year', '12': 'Senior year'}
def rows(g): return HIGH[g] if g in HIGH else mid(g) if g in MID else LOW
if __name__ == '__main__':
    v = {'½': .5, '1': 1, '': 0}; t = sum(v[r[1]] for g in HIGH for r in HIGH[g]); assert t + 5.5 == 24, t; print('credits', t, '+ 5.5 electives = 24')
