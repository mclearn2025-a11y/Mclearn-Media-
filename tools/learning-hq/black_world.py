"""Makes the Black history course worldwide. Reads source/black-world.txt (new units) and adds them to the END of learn/courses/black_history.json,
so finished lessons and scores keep their place. Also renames and widens the lessons that leaned on one state. Safe to run again.
Lines: U unit|summary; L title; G goal; O opener; C text (" / " splits paragraphs); E example; X second example; W words; T task; H think|answer;
N done list; F reflect; V search words; D decide|4 choices|answer|why; Q question|4 choices|answer|why; R source|link."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, '../../learn/courses/black_history.json')
TITLES = {'Resistance, Reconstruction and Mississippi': 'Resistance, Reconstruction and Black towns', 'Pan-Africanism, Mississippi frontlines and today': 'Pan-Africanism, the fight for the vote and today'}
LESSONS = {22: 'Writing slavery into law: Barbados, Virginia and the Black Codes', 33: 'Reconstruction and the first Black members of Congress', 37: 'The fight for the vote: Till, Evers, Hamer, Freedom Summer and Black Power'}
EDITS = {
16: [("Mississippi connection.", "Places you can visit."), ("The Mississippian world reached across today's state of Mississippi.", "You can still stand at many of these places: Cahokia in Illinois, Moundville in Alabama, Etowah in Georgia, Serpent Mound in Ohio and Poverty Point in Louisiana."), ("apply", "(in Mississippi, Emerald Mound or Winterville)", "(Cahokia in Illinois, Etowah in Georgia or Serpent Mound in Ohio, for example)")],
22: [("Mississippi's slave laws. Mississippi, a territory from 1798 and a state from 1817, wrote its own slave codes, which banned teaching enslaved people to read in practice and restricted gatherings, travel and gun ownership. By 1860, about 437,000 enslaved people lived in Mississippi, more than its free population, and the state's cotton economy depended on them.", "From colony to colony. These ideas spread. Massachusetts had made slavery legal in 1641. South Carolina wrote a harsh code in 1740, after the Stono Rebellion, that banned teaching enslaved people to write. French Louisiana had its own Code Noir, or Black Code, from 1724. New York passed strict laws after a revolt in 1712. By 1860 about 4 million people were enslaved in the United States."),
     ("When the Civil War ended and the 13th Amendment abolished slavery, Mississippi's legislature moved quickly. In November 1865 it passed the first Black Code in the South.", "When the Civil War ended, Southern states moved quickly to keep control. Mississippi passed the first Black Code in November 1865. South Carolina, Alabama, Louisiana, Florida and others followed."),
     ("It required Black workers", "Mississippi's code required Black workers")],
32: [("Mississippi in the war.", "Land and self-rule."), ("At Davis Bend, the plantations", "At Davis Bend, Mississippi, the plantations"), ("Mississippi did not formally ratify it until 1995 and filed the paperwork only in 2013.", "Some states took a very long time to agree: Delaware in 1901, Kentucky in 1976 and Mississippi in 1995, with the paperwork filed in 2013.")],
33: [("Mississippi was at the center of this story, both its achievements and its violent end.", "Historians have counted about 2,000 Black men who held office across the South, from sheriff to U.S. senator. Joseph Rainey of South Carolina became the first Black member of the House in December 1870. South Carolina's lower house had a Black majority. P. B. S. Pinchback served as governor of Louisiana for about five weeks in 1872 and 1873. This lesson looks closely at one state, Mississippi, because it sent the first two Black senators to Washington and then wrote the plan that other states copied to take the vote away."),
     ("Mississippi led in both.", "It happened across the South, and its effects lasted for about 90 years."), ("objective", "Explain what Reconstruction achieved in Mississippi, describe", "Explain what Reconstruction achieved across the South, describe"), ("apply", "What Reconstruction built in Mississippi", "What Reconstruction built")],
36: [("Many Mississippians took the Illinois Central Railroad to Chicago, carrying Delta blues with them; musicians such as Muddy Waters helped create Chicago blues.", "People followed the train lines: from Mississippi and Arkansas to Chicago, from Georgia and the Carolinas to New York and Philadelphia, and from Texas and Louisiana to Los Angeles and Oakland. They carried their music with them; Muddy Waters helped create Chicago blues."), ("apply", "research a Mississippi migrant musician or writer instead", "research a musician or writer who moved during the Great Migration instead"), ("teach.done", "or researched a Mississippi migrant musician or writer", "or researched a musician or writer who moved during the Great Migration")],
37: [("some of the most dangerous and decisive work of the civil rights movement happened in Mississippi, the state", "the movement was won in many places by people whose names are less known. Unit 12 follows it across the whole country. This lesson looks closely at one place, Mississippi, the state"), ("apply", "Visit (in person or online) one Mississippi civil rights site:", "Visit (in person or online) one civil rights site in your own state, or one of these:")]}
def aid(t, rows, anchors, videos): return {'table': {'title': t, 'head': ['Person, place or date', 'Key fact'], 'rows': rows}, 'anchors': anchors, 'videos': videos}
AIDS = [
 aid('Erased and forgotten', [['1513', 'Juan Garrido, a free African, in Florida'], ['1526', 'Revolt at San Miguel de Gualdape'], ['1738', 'Fort Mose, a free Black town'], ['John Hanson', 'Two men: a white Marylander who led Congress, and a Black senator in Liberia'], ['1829', 'Vicente Guerrero, president of Mexico'], ['2009', 'Barack Obama, first Black U.S. president']], [['1513 before 1619', 'A free man came first.'], ['Check the camera', 'No one could sit for a photo in 1781.']], ['Juan Garrido first African in Florida', 'Claudette Colvin Montgomery']),
 aid('Freedom across the country and the world', [['1857 to 1926', 'Words barring Black people in the Oregon constitution'], ['1951', 'Barbara Johns leads a school strike in Virginia'], ['February 3, 1964', 'New York City school boycott'], ['1888', 'Brazil ends slavery'], ['1994', 'First election open to everyone in South Africa'], ['April 29, 2026', 'Louisiana v. Callais']], [['North, South, Midwest, West', 'Every region had harm and strength.'], ['Two sides', 'State each one in words its own people would accept.']], ['Barbara Johns Farmville school strike', 'Soweto uprising 1976 history']),
 aid('Health, death and remembrance', [['4 years', 'Drop in life expectancy for Black people, 2019 to 2021'], ['2.4 years', 'Drop for white people in the same years'], ['1793', 'Jones and Allen lead care in the yellow fever'], ['About 15,000', 'People buried at the African Burial Ground in New York'], ['About 200', 'Pyramids in Sudan']], [['Not biology', 'Look at jobs, homes and care.'], ['Say the name', 'Libation, programs and stones all keep names alive.']], ['African Burial Ground New York history', 'Kizzmekia Corbett vaccine scientist']),
 aid('All the centuries, and the place you live', [['BC', 'Before Christ. The years count down.'], ['AD', 'From year 1 on. The years count up.'], ['16th century', 'The 1500s'], ['21st century', 'The 2000s, where we live'], ['22nd and 23rd', 'Not history yet']], [['Add one', 'The 1300s are the 14th century.'], ['Two sources', 'Two that did not copy each other.']], ['How to interview an elder oral history', 'Timbuktu manuscripts saved'])]
BANK = {  # question number: (question or None to keep it, choices, answer): situations to think through, choices about the same length
 81: ('A friend says, "Black history in America began in 1619." You have read the Spanish records from Florida. What is the best reply?', ['That is right, because nobody of African family came here before that year', 'It began before that: a free African, Juan Garrido, was in Florida in 1513', 'Nobody can know when it began, because no records from that time were kept', 'It began when Columbus sailed in 1492, since his crew settled in Florida'], 1),
 82: ('A post shows a photo of a Black man named John Hanson. It says he led Congress in 1781. Who was the man in the photo?', ['A senator in Liberia in the 1850s', 'The first president of Congress', 'A general in the Union army', 'A mayor of Annapolis, Maryland'], 0),
 83: ('Someone shows you a photo with the words "the first president, 1781" under it. What should you check first?', ['How many people have liked it', 'Whether the photo looks old', 'When photography was invented', 'Whether a famous person shared it'], 2),
 85: ('A cousin shares the Willie Lynch letter and says it is real. You know that historians have found it was made up. What do you do?', ['Share it too, since the message in it feels true', 'Tell them it is a fake, and show a real slave law', 'Say that slavery was not as bad as people think', 'Say nothing at all, so there is no argument'], 1),
 87: ('A movie shows the Old West with no Black cowboys. Your little brother asks if that is how it was. What is a fair thing to say?', ['That is how it was, because movies check the facts', 'Many cowboys were Black, so the movie left them out', 'There were no real cowboys, so it does not matter', 'Black people lived in the North and not in the West'], 1),
 89: ('Someone says, "My state never had any Black history." You have this course open on your phone. What do you say?', ['Some states really do not have any to find', "Let's look it up, because each state has some", 'You have to live in the South to have any', 'It matters in February, so ask again then'], 1),
 90: ('In 1951 a 16-year-old was tired of her crowded school with leaking roofs. Her name was Barbara Johns. What did she do?', ['Led a strike at her school in Virginia', 'Started the bus boycott in Montgomery', 'Led the long march from Selma in 1965', 'Wrote the first Voting Rights Act law'], 0),
 91: ('A classmate says, "The movement was just Dr. King in the South." What is the best reply, from what you read in this lesson?', ['That is correct, and it ended when he died', 'Dr. King did very little, and others did it all', 'It was thousands of people, in the North and West too', 'The movement began in 1968, after he had died'], 2),
 93: ('Someone says, "Black history is an American subject." You have just read about Brazil, Haiti and Britain. What do you say?', ['Yes, it is about the United States and nowhere else', 'It is world history, with Africa, Brazil, Britain and more', 'It belongs to Africa, so Americans should not study it', 'It ended in 1865, when slavery ended in this country'], 1),
 95: ('You must write about the 2026 voting map case. Your family disagrees about it. What is the fairest way to write it?', ['Tell the side you agree with, and skip the other', 'Leave it out, because people argue about it', 'State both sides in words each side would accept', 'Say that nobody really cares about it anymore'], 2),
 97: ('Someone says, "COVID killed more Black people because of their genes." You have read what health researchers found. What is the best reply?', ['That is proven, and there was no way to change it', 'The evidence points to jobs, housing, insurance and care', 'Nobody has studied it, so any guess is as good', 'Black people could not catch it, so that is wrong'], 1),
 99: ('Builders find old graves at a work site. The boss wants to keep going. What should happen first?', ['Keep building and say nothing to anyone about it', 'Move the bones to a storage room for the winter', 'Stop work, call the officials and find the families', 'Sell the land fast, before the news gets around'], 2),
 103: ('You find one website with an amazing story about your town. You want to put it in your report. What comes next?', ['Share it right away, before someone else does', 'Find a second source that did not copy the first', 'Add a few details to make the story better', 'Forget about it, because websites are wrong'], 1)}
def text(d): return json.dumps(d, ensure_ascii=False)
def read():
    U, l = [], None
    for n, ln in enumerate(open(H + '/source/black-world.txt', encoding='utf-8'), 1):
        ln = ln.rstrip('\n')
        if ln.startswith(' ') or not ln: l['E'] += '\n' + ln.strip(); continue
        k, v = ln[0], ln[2:].strip()
        if k == 'U': t, s = v.split('|'); U.append({'title': t, 'summary': s, 'L': []})
        elif k == 'L': l = {'L': v, 'H': [], 'Q': [], 'R': []}; U[-1]['L'].append(l)
        elif k in 'HR': a, b = v.split('|'); l[k].append([a, b])
        elif k in 'QD':
            x = v.split('|'); assert len(x) == 7, (n, len(x)); q = {'q': x[0], 'choices': x[1:5], 'answer': int(x[5]), ('why' if k == 'D' else 'explanation'): x[6]}
            assert len(set(x[1:5])) == 4, n
            if k == 'D': l['D'] = q
            else: l['Q'].append(q)
        else: assert k in 'GOCEXWTNFV' and k not in l, (n, k); l[k] = v
    return U
def main():
    raw = open(P, encoding='utf-8').read(); d = json.loads(raw); U = read(); names = {u['title'] for u in U}
    d['units'] = [u for u in d['units'] if u['title'] not in names]; d['questions'] = [q for q in d['questions'] if q.get('category') not in names]
    assert len(d['units']) == 10 and len(d['questions']) == 80
    L = [l for u in d['units'] for l in u['lessons']]; assert len(L) == 40
    for i, t in LESSONS.items(): L[i]['title'] = t
    for i, E in EDITS.items():
        for e in E:
            path, a, b = ('content', *e) if len(e) == 2 else e; o = L[i]
            *h, k = path.split('.')
            for x in h: o = o[x]
            s = o[k] if isinstance(o[k], str) else text(o[k])
            if b in s: continue
            assert s.count(a) == 1, (i, path, a[:60], s.count(a)); s = s.replace(a, b); o[k] = s if isinstance(o[k], str) else json.loads(s)
    for u in d['units']:
        u['title'] = TITLES.get(u['title'], u['title']); u['summary'] = u['summary'].replace("Mississippi's first Black senators", 'the first Black members of Congress').replace('the civil rights movement and Black Power in Mississippi', 'the fight for the vote and Black Power').replace('the slave codes of Barbados, Virginia and Mississippi', 'the slave codes of Barbados, Virginia and other colonies')
        if u.get('aids', {}).get('table'): u['aids']['table']['title'] = TITLES.get(u['aids']['table']['title'], u['aids']['table']['title'])
    for q in d['questions']: q['category'] = TITLES.get(q['category'], q['category'])
    goals = []; deep = dict(x.rstrip('\n').split('|', 1) for x in open(H + '/source/black-deeper.txt', encoding='utf-8')); num = 39
    for u in U:
        out = []
        for l in u['L']:
            num += 1; goal = l['G']; goal = goal[0].upper() + goal[1:]; goals.append(goal.rstrip('.'))
            out.append({'title': l['L'], 'objective': goal, 'content': l['C'].replace(' / ', '\n\n'), 'example': l['E'].strip(), 'deeper': deep[str(num)].replace(' / ', '\n\n'), 'terms': [dict(zip('td', w.split(': ', 1))) for w in l['W'].split('|')], 'apply': l['T'], 'quiz': l['Q'], 'sources': l['R'],
                'teach': {'talk': l['O'], 'example2': l['X'], 'think': l['H'], 'done': l['N'].split('|'), 'reflect': l['F'], 'watch': l['V'], 'decide': l['D']}})
            assert len(l['Q']) == 3 and len(l['H']) == 2 and len(l['R']) >= 3, l['L']
            D = l['D']; assert len(out[-1]['content'].split()) + len(out[-1]['deeper'].split()) >= 600, (num, len(out[-1]['content'].split()) + len(out[-1]['deeper'].split()))
            for q in (l['Q'][0], {'q': D['q'], 'choices': D['choices'], 'answer': D['answer'], 'explanation': D['why']}): d['questions'].append({**q, 'category': u['title'], 'whyNot': [[c, 'Not this one. ' + q['explanation']] for n, c in enumerate(q['choices']) if n != q['answer']]})
        d['units'].append({'title': u['title'], 'summary': u['summary'], 'lessons': out, 'aids': AIDS[len(d['units']) - 10]})
    d['tagline'] = 'Worldwide Black history, from the first humans to today.'
    d['description'] = 'A worldwide course on Black history, from before Christ to the present, with a look ahead. It grew from the book Before Adam, Beyond the Chains by Michael Shun McLaurin. Fourteen units cover human origins, African science and kingdoms, the Bible, Africans in Europe, the Americas before and after 1492, the slave trade and the laws behind it, Haiti and Ethiopia, Reconstruction, Black people in North America before 1619, the first Black presidents, people who were left out, freedom in every region and around the world, COVID-19, how we honor the dead, and a timeline of every century. It does not belong to one state: you can choose your own state or country to see its history. Big claims carry a label, from documented to not proven, so you can tell what we know from what people say. It covers a great deal. It cannot cover everything.'
    d['objectives'] = [o.replace('the civil rights movement in Mississippi', 'the civil rights movement across the country') for o in d['objectives'][:6]] + ['Name Black people who were in North America before 1619, and tell proven claims from unproven ones', 'Correct common mistakes about Black history with facts, dates and sources', 'Compare freedom movements in at least five countries', 'Explain how COVID-19 affected Black families and how Black communities honor their dead', 'Research and write the Black history of your own state or country']
    P0 = [w for w in d['pacing'] if w['week'] <= 30]; cap = [w for w in d['pacing'] if not w['lessons'] and ('apstone' in w['note'] or 'Final' in w['note'] or 'Present' in w['note'])]
    new = [([40, 41], 'Unit 11: before 1619 and the first Black presidents'), ([42, 43], 'Unit 11: mistakes people make, and people left out'), ([44, 45], 'Unit 12: every region, and the movement across the country'), ([46, 47], 'Unit 12: around the world, and 1968 to today'), ([48, 49], 'Unit 13: COVID-19, and how we remember our dead'), ([50, 51], 'Unit 14: every century, and the place you live')]
    d['pacing'] = P0 + [{'week': 31 + n, 'lessons': a, 'note': b} for n, (a, b) in enumerate(new)] + [{**w, 'week': 37 + n} for n, w in enumerate(cap)]
    d['finalTest'] = {'count': 30, 'note': 'A 30-question mixed review of all fourteen units. Aim for 80 percent before you call the course done.'}
    if 'January 1, 2027' not in d['reviewStatus']: d['reviewStatus'] += ' Four units were added and single-state wording was widened on January 1, 2027, using the sources listed in each lesson. Those additions also have not been reviewed by a historian or teacher.'
    d['reviewed'] = '2027-01-01'
    for r in (['BlackPast', 'https://www.blackpast.org/'], ['National Park Service: African American heritage', 'https://www.nps.gov/subjects/africanamericanheritage/index.htm']):
        if r not in d['refs']: d['refs'].append(r)
    ind = 2 if raw.startswith('{\n  ') else 1 if raw.startswith('{\n ') else None
    for n, (stem, ch, k) in BANK.items():
        q = d['questions'][n]; q.update(q=stem, choices=ch, answer=k, whyNot=[[c, 'Not this one. ' + q['explanation']] for j, c in enumerate(ch) if j != k])
    open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind, **({} if ind else {'separators': (',', ':')}))); print(sum(len(u['lessons']) for u in d['units']), 'lessons,', len(d['questions']), 'questions,', d['pacing'][-1]['week'], 'weeks')
if __name__ == '__main__': main()
