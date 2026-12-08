# Shared helper for the WorkKeys unit files. Not a bank or unit file, so merge.py ignores it.
def L(title, objective, content, example, terms, apply, quiz, deeper, practice, sources):
    for q, ch, a, why in quiz:
        assert 0 <= a < len(ch) and len(set(ch)) == len(ch), q
    for s in sources:
        assert s[1].startswith('https://'), s
    return {
        "title": title, "objective": objective, "content": content.strip(), "example": example.strip(),
        "terms": [{"t": t, "d": d} for t, d in terms], "apply": apply.strip(),
        "quiz": [{"q": q, "choices": list(ch), "answer": a, "explanation": why} for q, ch, a, why in quiz],
        "deeper": deeper.strip(), "practice": [{"task": t, "answer": a} for t, a in practice],
        "sources": [list(s) for s in sources],
    }

ACT_TESTS = ["ACT WorkKeys assessments (official list)", "https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-assessments.html"]
ACT_EXAMINEE = ["ACT WorkKeys: information for examinees", "https://www.act.org/content/act/en/products-and-services/act-workkeys/workkeys-info-for-examinees.html"]
ACT_NCRC = ["ACT WorkKeys National Career Readiness Certificate", "https://www.act.org/certificate/"]
ACT_NCRC_FAQ = ["ACT NCRC frequently asked questions", "https://www.act.org/certificate/faq.html"]
ACT_LEVELS = ["ACT WorkKeys NCRC levels graphic (PDF)", "https://act.org/content/dam/act/unsecured/documents/ACT-WorkKeys-NCRC-Levels-Graphic.pdf"]
ACT_OBS = ["ACT WorkKeys Workplace Observation", "https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-assessments/workplace-observation.html"]
KHAN_PRE = ["Khan Academy: pre-algebra", "https://www.khanacademy.org/math/pre-algebra"]
KHAN_ARITH = ["Khan Academy: arithmetic", "https://www.khanacademy.org/math/arithmetic"]
KHAN_GEO = ["Khan Academy: basic geometry and measurement", "https://www.khanacademy.org/math/basic-geo"]
KHAN_STATS = ["Khan Academy: statistics and probability", "https://www.khanacademy.org/math/statistics-probability"]
OS_PREALG = ["OpenStax: Prealgebra 2e (free textbook)", "https://openstax.org/details/books/prealgebra-2e"]
OS_STATS = ["OpenStax: Introductory Statistics (free textbook)", "https://openstax.org/details/books/introductory-statistics-2e"]
OS_PHYS = ["OpenStax: College Physics 2e (free textbook)", "https://openstax.org/details/books/college-physics-2e"]
NIST_UNITS = ["NIST: unit conversion", "https://www.nist.gov/pml/owm/metric-si/unit-conversion"]
CAREER = ["CareerOneStop (U.S. Department of Labor)", "https://www.careeronestop.org/"]
ONET = ["O*NET OnLine: skills and job profiles", "https://www.onetonline.org/"]
PLAIN = ["PlainLanguage.gov: federal plain language guidelines", "https://www.plainlanguage.gov/"]
OWL = ["Purdue Online Writing Lab", "https://owl.purdue.edu/"]
OSHA = ["OSHA: workplace safety and health", "https://www.osha.gov/"]
CENSUS_VIZ = ["U.S. Census Bureau: data visualizations", "https://www.census.gov/library/visualizations.html"]
