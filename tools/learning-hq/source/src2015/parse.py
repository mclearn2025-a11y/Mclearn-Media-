"""Turns the course text in text/u*.txt into unit, deep and teach data for merge.py.
Line markers: #U unit | summary; #L lesson | objective; V term | meaning; C: content; D: deeper; E: example; A: apply;
P task | model answer; Q question | choices (right one starred) || ...; T: talk; X: second example; K think; N decide;
O done list; R reflect; W video search phrase; S source keys."""
import glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = {
 'NSDUH': ['SAMHSA: 2025 National Survey on Drug Use and Health, highlights', 'https://www.samhsa.gov/data/sites/default/files/NSDUH-2025-Annual-Release/2025-nsduh-nnr-highlights.pdf'],
 'NSDUH25': ['SAMHSA: 2025 National Survey on Drug Use and Health, highlights', 'https://www.samhsa.gov/data/sites/default/files/NSDUH-2025-Annual-Release/2025-nsduh-nnr-highlights.pdf'],
 'NSDUH24': ['SAMHSA: 2024 National Survey on Drug Use and Health, release', 'https://www.samhsa.gov/newsroom/press-announcements/20250728/samhsa-releases-annual-national-survey-on-drug-use-and-health'],
 'NIAAAAUD': ['National Institute on Alcohol Abuse and Alcoholism: Alcohol Use Disorder: From Risk to Diagnosis to Recovery', 'https://www.niaaa.nih.gov/health-professionals-communities/core-resource-on-alcohol/alcohol-use-disorder-risk-diagnosis-recovery'],
 'NIAAAOD': ['National Institute on Alcohol Abuse and Alcoholism: Alcohol Overdose', 'https://www.niaaa.nih.gov/sites/default/files/publications/Alcoholoverdose_508.pdf'],
 'NIAAANAV': ['NIAAA Alcohol Treatment Navigator: Types of Alcohol Treatment', 'https://alcoholtreatment.niaaa.nih.gov/what-to-know/types-of-alcohol-treatment'],
 'NIDASCI': ['National Institute on Drug Abuse: Drug Misuse and Addiction', 'https://nida.nih.gov/publications/drugs-brains-behavior-science-addiction/drug-misuse-addiction'],
 'NIDATREAT': ['National Institute on Drug Abuse: Treatment and Recovery', 'https://nida.nih.gov/publications/drugs-brains-behavior-science-addiction/treatment-recovery'],
 'NIDATX': ['National Institute on Drug Abuse: Treatment', 'https://nida.nih.gov/research-topics/treatment'],
 'NIDAWORDS': ['National Institute on Drug Abuse: Words Matter', 'https://nida.nih.gov/research-topics/addiction-science/words-matter-preferred-language-talking-about-addiction'],
 'NIDAMETH': ['National Institute on Drug Abuse: Methamphetamine', 'https://nida.nih.gov/research-topics/methamphetamine'],
 'NIDAMOUD': ['National Institute on Drug Abuse: Medications for Opioid Use Disorder', 'https://nida.nih.gov/research-topics/medications-opioid-use-disorder'],
 'NIDAOD': ['National Institute on Drug Abuse: Understanding an Overdose and How to Respond to One', 'https://nida.nih.gov/research-topics/parents-educators/lesson-plans/understanding-an-overdose-and-how-to-respond-to-one'],
 'NIDACOD': ['National Institute on Drug Abuse: Co-Occurring Disorders and Health Conditions', 'https://nida.nih.gov/research-topics/co-occurring-disorders-health-conditions'],
 'NIMHCOD': ['National Institute of Mental Health: Finding Help for Co-Occurring Substance Use and Mental Disorders', 'https://www.nimh.nih.gov/health/topics/substance-use-and-mental-health'],
 'TIP42': ['SAMHSA TIP 42: Substance Use Disorder Treatment for People With Co-Occurring Disorders', 'https://library.samhsa.gov/sites/default/files/tip-42-sud-treatment-pep20-02-01-004.pdf'],
 'CDCCAN': ['CDC: Understanding Your Risk for Cannabis Use Disorder', 'https://www.cdc.gov/cannabis/health-effects/cannabis-use-disorder.html'],
 'CDCCHS': ['CDC: Cannabis Hyperemesis Syndrome Situation Summary', 'https://www.cdc.gov/cannabis/situation-summary/hyperemesis-syndrome.html'],
 'CDCQUIT': ['CDC: How to Quit Smoking', 'https://www.cdc.gov/tobacco/about/how-to-quit.html'],
 'CDCEMERG': ['CDC: Emerging Drugs: What We Currently Know', 'https://www.cdc.gov/overdose-prevention/situation-summary/index.html'],
 'CDCMEDET': ['CDC: Medetomidine Situation Summary', 'https://www.cdc.gov/overdose-prevention/situation-summary/medetomidine.html'],
 'DEAMIX': ['DEA: Public Safety Advisory, May 12, 2026', 'https://www.dea.gov/press-releases/2026/05/12/public-safety-advisory'],
 'CDCDEATHS': ['CDC: Drug Overdose Deaths in the United States, 2024-2025', 'https://www.cdc.gov/nchs/products/databriefs/db580.htm'],
 'CDCSTIM': ['CDC: Stimulant Guide', 'https://www.cdc.gov/overdose-prevention/media/pdfs/2024/03/CDC-Stimulant-Guide.pdf'],
 'CDCNAL': ['CDC: Reversing Opioid Overdoses With Lifesaving Naloxone', 'https://www.cdc.gov/stop-overdose/media/pdfs/2024/04/Naloxone-Fact-Sheet-508.pdf'],
 'CDCMOUD': ['CDC: Opioid Use Disorder: Treating', 'https://www.cdc.gov/overdose-prevention/hcp/clinical-care/opioid-use-disorder-treating.html'],
 'CDCPREG': ['CDC: Treatment of Opioid Use Disorder Before, During, and After Pregnancy', 'https://www.cdc.gov/opioid-use-during-pregnancy/treatment/index.html'],
 'CDCSSP': ['CDC: Syringe Services Programs', 'https://www.cdc.gov/syringe-services-programs/php/'],
 'FDABENZO': ['FDA: Boxed Warning for the benzodiazepine drug class', 'https://www.fda.gov/drugs/fda-drug-safety-podcasts/fda-requiring-boxed-warning-updated-improve-safe-use-benzodiazepine-drug-class'],
 'FDADISP': ['FDA: Where and How to Dispose of Unused Medicines', 'https://www.fda.gov/consumers/consumer-updates/where-and-how-dispose-unused-medicines'],
 'NLMDRUG': ['MedlinePlus: Drugs and Young People', 'https://medlineplus.gov/drugsandyoungpeople.html'],
 'NLMTEEN': ['MedlinePlus: Teenagers and drugs', 'https://medlineplus.gov/ency/article/001975.htm'],
 'NLMWD': ['MedlinePlus: Alcohol withdrawal', 'https://medlineplus.gov/ency/article/000764.htm'],
 'NLMAUDTX': ['MedlinePlus: Alcohol Use Disorder Treatment', 'https://medlineplus.gov/alcoholusedisorderaudtreatment.html'],
 'SAMHSATALK': ['SAMHSA: Starting the Conversation', 'https://www.samhsa.gov/sites/default/files/starting-the-conversation-guide.pdf'],
 'SAMHSATEEN': ['SAMHSA: Helping your Child', 'https://www.samhsa.gov/find-support/helping-someone/helping-your-child'],
 'SAMHSAREC': ['SAMHSA: About Recovery', 'https://www.samhsa.gov/substance-use/recovery/about'],
 'SAMHSAPEER': ['SAMHSA: How Can a Peer Specialist Support My Recovery?', 'https://library.samhsa.gov/sites/default/files/peer-specialist-support-my-recovery-pep23-02-01-004.pdf'],
 'FINDTX': ['SAMHSA: Finding Quality Treatment for Substance Use Disorders', 'https://library.samhsa.gov/sites/default/files/pep18-treatment-loc.pdf'],
 'MSDMH': ['Mississippi Department of Mental Health: Alcohol and Drug Services', 'https://www.dmh.ms.gov/service-options/alcohol-and-drug-services/'],
 'MSH': ['Mississippi State Hospital: Patients and Families', 'https://www.msh.ms.gov/index.php/patients-and-families'],
 'DOLMH': ['U.S. Department of Labor: Mental Health at Work', 'https://www.dol.gov/general/mental-health-at-work'],
 'ADAOPIOID': ['U.S. Department of Justice: The ADA and the Opioid Crisis', 'https://www.ada.gov/assets/pdfs/opioid-guidance.pdf'],
 'HHSPART2': ['U.S. Department of Health and Human Services: Confidentiality of Substance Use Disorder Patient Records', 'https://www.hhs.gov/hipaa/part-2/index.html'],
 'NIOSHNAL': ['CDC, NIOSH: Using Naloxone to Reverse Opioid Overdose in the Workplace', 'https://www.cdc.gov/overdose-resources/pdf/2019-101.pdf'],
 'COCHRANE': ['Kelly and others (2020): Alcoholics Anonymous and 12-Step Facilitation Treatments', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8060988/'],
 'CRAFT': ['Roozen and others (2010): Community Reinforcement and Family Training', 'https://pubmed.ncbi.nlm.nih.gov/20626372/'],
 'NIHKIDS': ['National Institutes of Health: Millions of U.S. kids live with parents with substance use disorders', 'https://www.nih.gov/our-science/nih-research-matters/millions-us-kids-live-parents-substance-use-disorders'],
 'ALATEEN': ['National Institute on Drug Abuse: Living With an Adult Who Has a Substance Use Problem', 'https://nida.nih.gov/research-topics/parents-educators/conversation-starters/living-adult-who-has-substance-use-problem'],
 'ALANON': ['Al-Anon Family Groups', 'https://al-anon.org/'],
 'NIMHSTAT': ['National Institute of Mental Health: Mental Illness statistics', 'https://www.nimh.nih.gov/health/statistics/mental-illness'],
 'NIMHCARE': ['National Institute of Mental Health: Caring for Your Mental Health', 'https://www.nimh.nih.gov/health/topics/caring-for-your-mental-health'],
 'MHCDC': ['CDC: About Mental Health', 'https://www.cdc.gov/mental-health/about/index.html'],
 'NIMH5': ['National Institute of Mental Health: 5 Action Steps to Help Someone Having Thoughts of Suicide', 'https://www.nimh.nih.gov/health/publications/5-action-steps-to-help-someone-having-thoughts-of-suicide'],
 'NIMHSUI': ['National Institute of Mental Health: Frequently Asked Questions About Suicide', 'https://www.nimh.nih.gov/health/publications/suicide-faq'],
 'WHOBURN': ['World Health Organization: Burn-out an occupational phenomenon', 'https://www.who.int/standards/classifications/frequently-asked-questions/burn-out-an-occupational-phenomenon'],
 'CDCSLEEP': ['CDC: About Sleep', 'https://www.cdc.gov/sleep/about/index.html'],
 'CDCMOVE': ['CDC: Benefits of Physical Activity', 'https://www.cdc.gov/physical-activity-basics/benefits/index.html'],
 'CDCSTRESS': ['CDC: Managing Stress', 'https://www.cdc.gov/mental-health/living-with/index.html'],
 'CDCWELL': ['CDC: Improve Your Emotional Well-Being', 'https://www.cdc.gov/emotional-well-being/improve-your-emotional-well-being/index.html'],
 'NIMHANX': ['National Institute of Mental Health: Anxiety Disorders', 'https://www.nimh.nih.gov/health/topics/anxiety-disorders'],
 'NIMHTHER': ['National Institute of Mental Health: Psychotherapies', 'https://www.nimh.nih.gov/health/topics/psychotherapies'],
 'NIMHDEP': ['National Institute of Mental Health: Depression', 'https://www.nimh.nih.gov/health/publications/depression'],
 'NIMHBIP': ['National Institute of Mental Health: Bipolar Disorder', 'https://www.nimh.nih.gov/health/topics/bipolar-disorder'],
 'NIMHSCZ': ['National Institute of Mental Health: Schizophrenia', 'https://www.nimh.nih.gov/health/topics/schizophrenia'],
 'NIMHPTSD': ['National Institute of Mental Health: Post-Traumatic Stress Disorder', 'https://www.nimh.nih.gov/health/topics/post-traumatic-stress-disorder-ptsd'],
 'NIMHOCD': ['National Institute of Mental Health: Obsessive-Compulsive Disorder', 'https://www.nimh.nih.gov/health/topics/obsessive-compulsive-disorder-ocd'],
 'NIMHADHD': ['National Institute of Mental Health: Attention-Deficit/Hyperactivity Disorder', 'https://www.nimh.nih.gov/health/topics/attention-deficit-hyperactivity-disorder-adhd'],
 'NIMHEAT': ['National Institute of Mental Health: Eating Disorders', 'https://www.nimh.nih.gov/health/topics/eating-disorders'],
 'SAMHSA': ['SAMHSA National Helpline', 'https://www.samhsa.gov/find-help/helplines/national-helpline'],
 'NCCIH': ['National Center for Complementary and Integrative Health: Meditation and Mindfulness', 'https://www.nccih.nih.gov/health/meditation-and-mindfulness-effectiveness-and-safety'],
 'NLMGRIEF': ['MedlinePlus, National Library of Medicine: Bereavement', 'https://medlineplus.gov/bereavement.html'],
 'NAMI': ['National Alliance on Mental Illness: NAMI HelpLine', 'https://www.nami.org/help'],
 'NIMHHELP': ['National Institute of Mental Health: Help for Mental Illnesses', 'https://www.nimh.nih.gov/health/find-help'],
 'NIMHMED': ['National Institute of Mental Health: Mental Health Medications', 'https://www.nimh.nih.gov/health/topics/mental-health-medications'],
 'EEOC': ['EEOC: Depression, PTSD, and Other Mental Health Conditions in the Workplace', 'https://www.eeoc.gov/laws/guidance/depression-ptsd-other-mental-health-conditions-workplace-your-legal-rights'],
 'HRSA': ['HRSA: Find a Health Center', 'https://findahealthcenter.hrsa.gov/'],
 'NIMHCHILD': ['National Institute of Mental Health: Children and Mental Health', 'https://www.nimh.nih.gov/health/publications/children-and-mental-health'],
 'CDCCHILD': ["CDC: Children's Mental Health", 'https://www.cdc.gov/children-mental-health/about/index.html'],
 'L988': ['988 Suicide and Crisis Lifeline: What to expect', 'https://988lifeline.org/get-help/what-to-expect/'],
}
def parts(s, sep='|'):
    return [x.strip() for x in re.split(r'(?<!\|)\|(?!\|)' if sep == '|' else r'\|\|', s)]
def quiz(s, rot):
    head, rest = s.split('|', 1)
    opts = [parts(o) for o in rest.split('||')]
    opts = [o[-2:] if len(o) > 2 else o for o in opts]
    assert len(opts) == 4 and all(len(o) == 2 for o in opts), 'choices: ' + s[:100]
    assert opts[0][0].startswith('*') and not any(o[0].startswith('*') for o in opts[1:]), 'star: ' + s[:100]
    key, why = opts[0][0][1:].strip(), opts[0][1]
    ch = [o[0] for o in opts[1:]]; ch.insert(rot % 4, key)
    assert len(set(ch)) == 4, 'dup choice: ' + s[:100]
    return {'q': head.strip(), 'choices': ch, 'answer': rot % 4, 'explanation': why, 'whyNot': [[o[0], o[1]] for o in opts[1:]]}
def units():
    out, rot = [], 0
    for p in sorted(glob.glob(os.path.join(HERE, 'text', 'u*.txt'))):
        U = L = None; block = None
        for ln in open(p, encoding='utf8').read().split('\n'):
            m = re.match(r'^(#U|#L|[VPQKNORWS]|[CDEATX]:)(?: |$)(.*)$', ln)
            if m and m[1] in ('#U',):
                a, b = parts(m[2]); U = {'title': a, 'summary': b, 'lessons': []}; block = None; continue
            if m and m[1] == '#L':
                a, b = parts(m[2]); L = {'title': a, 'objective': b, 'terms': [], 'quiz': [], 'practice': [], 'think': [], 'T': '', 'C': '', 'D': '', 'E': '', 'A': '', 'X': ''}
                U['lessons'].append(L); block = None; continue
            if m and m[1][0] in 'CDEATX' and m[1][1:] == ':':
                block = m[1][0]; L[block] = m[2] + '\n' if m[2] else ''; continue
            if m and L is not None:
                k, v = m[1], m[2]
                # A one-letter line is only a marker when it is not ordinary text such as "A good..."
                if k == 'V': a, b = parts(v); L['terms'].append({'t': a, 'd': b})
                elif k == 'P': a, b = parts(v); L['practice'].append({'task': a, 'answer': b})
                elif k == 'Q': L['quiz'].append(quiz(v, rot)); rot += 1
                elif k == 'K': L['think'].append(parts(v))
                elif k == 'N':
                    body, why = v.rsplit('||', 1); f = parts(body)
                    assert f[1].startswith('*') and len(f) in (4, 5), L['title'] + ' N'
                    L['decide'] = {'q': f[0], 'choices': [f[1][1:].strip()] + f[2:], 'answer': 0, 'why': why.strip()}
                elif k == 'O': L['done'] = parts(v)
                elif k == 'R': L['reflect'] = v.strip()
                elif k == 'W': L['watch'] = v.strip()
                elif k == 'S': L['sources'] = [SRC[x] for x in v.split()]
                block = None; continue
            if block: L[block] += ln + '\n'
        out.append(U)
    return out
def lengthen(us):
    rows = [ln.split(' => ') for ln in open(os.path.join(HERE, 'text', 'longer.txt'), encoding='utf8').read().split('\n') if ln.strip()]
    used = [0] * len(rows)
    for u in us:
        for l in u['lessons']:
            for q in l['quiz'] + [l['decide']]:
                for i, (stem, old, new) in enumerate(rows):
                    if q['q'].startswith(stem) and old in q['choices']:
                        used[i] += 1
                        q['choices'] = [new if c == old else c for c in q['choices']]
                        if 'whyNot' in q: q['whyNot'] = [[new if c == old else c, w] for c, w in q['whyNot']]
    assert all(used), 'unused: ' + str([rows[i] for i, n in enumerate(used) if not n])
    return us
def deepen(us):
    by = {l['title']: l for u in us for l in u['lessons']}
    for ln in open(os.path.join(HERE, 'text', 'more.txt'), encoding='utf8').read().split('\n'):
        if ln.strip():
            t, x = ln.split(' => ', 1); by[t]['D'] = by[t]['D'].rstrip() + '\n\n' + x
    return us
def course():
    return deepen(lengthen(units()))
def bank():
    out, cat = [], ''
    for ln in open(os.path.join(HERE, 'text', 'bank.txt'), encoding='utf8').read().split('\n'):
        if ln.startswith('@'): cat = ln[1:].strip()
        elif ln.strip():
            q = quiz(ln, len(out)); q['category'] = cat; out.append(q)
    return out
_C = None
def _course():
    global _C
    if _C is None: _C = course()
    return _C
def unit(n):
    u = _course()[n - 1]
    return {'title': u['title'], 'summary': u['summary'], 'lessons': [
        {'title': l['title'], 'objective': l['objective'], 'content': l['C'].strip(), 'example': l['E'].strip(),
         'terms': l['terms'], 'apply': l['A'].strip(), 'quiz': [dict(q) for q in l['quiz']]} for l in u['lessons']]}
def deep():
    return {l['title']: {'deeper': l['D'].strip(), 'practice': l['practice'], 'sources': l['sources']} for u in _course() for l in u['lessons']}
def teach():
    return {l['title']: {'talk': l['T'].strip(), 'example2': l['X'].strip(), 'think': l['think'], 'decide': l['decide'],
                         'done': l['done'], 'reflect': l['reflect'], 'watch': l['watch']} for u in _course() for l in u['lessons']}
def bankcat(i):
    b = bank(); cats = list(dict.fromkeys(q['category'] for q in b)); c = cats[i]
    return c, [(q['q'], q['choices'], q['answer'], q['explanation']) for q in b if q['category'] == c]
def why():
    return {q['q']: {a: w for a, w in q['whyNot']} for q in bank()}
