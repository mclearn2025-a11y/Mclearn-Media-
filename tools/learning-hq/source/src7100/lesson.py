# Shared helper for the civil service unit files. Not a bank or unit file, so merge.py ignores it.
def L(title, objective, content, example, terms, apply, quiz, practice, sources):
    for q, ch, a, why in quiz:
        assert 0 <= a < len(ch) and len(set(ch)) == len(ch), q
    for s in sources:
        assert s[1].startswith('https://'), s
    return {
        "title": title, "objective": objective, "content": content.strip(), "example": example.strip(),
        "terms": [{"t": t, "d": d} for t, d in terms], "apply": apply.strip(),
        "quiz": [{"q": q, "choices": list(ch), "answer": a, "explanation": why} for q, ch, a, why in quiz],
        "practice": [{"task": t, "answer": a} for t, a in practice],
        "sources": [list(s) for s in sources],
    }

USAJOBS = ["USAJOBS: the official site for federal jobs", "https://www.usajobs.gov/"]
USAJOBS_HELP = ["USAJOBS Help Center: how the federal hiring process works", "https://help.usajobs.gov/"]
OPM = ["U.S. Office of Personnel Management (OPM)", "https://www.opm.gov/"]
OPM_HIRE = ["OPM: USA Hire assessments", "https://www.opm.gov/services-for-agencies/assessment-evaluation/usa-hire"]
OPM_VET = ["OPM: Vet Guide for HR Professionals (veterans' preference)", "https://www.opm.gov/policy-data-oversight/veterans-employment-initiative/vet-guide/"]
OPM_QUAL = ["OPM: General Schedule pay and qualification standards (search for qualification standards)", "https://www.opm.gov/"]
FEDSHIREVETS = ["FedsHireVets (OPM): veterans' preference explained", "https://www.fedshirevets.gov/"]
MSPB = ["U.S. Merit Systems Protection Board: the merit system principles", "https://www.mspb.gov/"]
USPS = ["USPS Careers (official)", "https://about.usps.com/careers/"]
USPS_EXAMS = ["USPS: employment exams and the Virtual Entry Assessment", "https://about.usps.com/careers/how-to-apply/exams.htm"]
USAGOV_JOBS = ["USA.gov: how to find a job (federal, state and local)", "https://www.usa.gov/job-help"]
USAGOV_STATES = ["USA.gov: official websites for every state and territory", "https://www.usa.gov/states"]
NYCS = ["New York State Department of Civil Service: exams and test guides", "https://www.cs.ny.gov/"]
NYCS_GUIDE = ["NYS Civil Service: Entry-Level Clerical test guide (PDF)", "https://www.cs.ny.gov/testing/test_guides/Clerical_EntryLevel_TestGuide.pdf"]
NYCS_HOW = ["NYS Civil Service: how to take a written test", "https://www.cs.ny.gov/pio/writtentest/prepare.cfm"]
NJCSC = ["New Jersey Civil Service Commission", "https://www.nj.gov/csc/"]
CALHR = ["California: CalCareers state jobs and exams", "https://www.calcareers.ca.gov/"]
PA = ["Pennsylvania: state employment and civil service", "https://www.employment.pa.gov/"]
POST_CA = ["California POST: Entry-Level Law Enforcement Test Battery (PELLETB) FAQs", "https://post.ca.gov/LE-Entry-Level-Test-Battery-Applicant-FAQs"]
POST_GUIDE = ["California POST: Applicant Preparation Guide for the PELLETB (PDF)", "https://post.ca.gov/portals/0/post_docs/publications/Applicant_Preparation_Guide_for-the-POST_Entry-Level-Law-Enforcement-Test-Battery.pdf"]
FMCSA_TPR = ["FMCSA Training Provider Registry (entry-level driver training)", "https://tpr.fmcsa.dot.gov/"]
FMCSA_CDL = ["FMCSA: commercial driver's license program", "https://www.fmcsa.dot.gov/registration/commercial-drivers-license"]
NREMT = ["National Registry of Emergency Medical Technicians (NREMT)", "https://www.nremt.org/"]
CFR_CNA = ["42 CFR 483.152: requirements for nurse aide training programs (Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/483.152"]
EPA_OPS = ["U.S. EPA (search for operator certification rules for water and wastewater)", "https://www.epa.gov/"]
OSHA_OUT = ["OSHA Outreach Training Program (10- and 30-hour cards)", "https://www.osha.gov/training/outreach"]
PLAIN = ["PlainLanguage.gov: federal plain language guidelines", "https://www.plainlanguage.gov/"]
OWL = ["Purdue Online Writing Lab: grammar, punctuation and spelling", "https://owl.purdue.edu/"]
KHAN_ARITH = ["Khan Academy: arithmetic", "https://www.khanacademy.org/math/arithmetic"]
KHAN_PRE = ["Khan Academy: pre-algebra", "https://www.khanacademy.org/math/pre-algebra"]
OS_PREALG = ["OpenStax: Prealgebra 2e (free textbook)", "https://openstax.org/details/books/prealgebra-2e"]
CAREER = ["CareerOneStop (U.S. Department of Labor): find your local American Job Center", "https://www.careeronestop.org/"]
CAREER_LIC = ["CareerOneStop: License Finder (every state's occupational licenses)", "https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx"]
CAREER_CERT = ["CareerOneStop: Certification Finder", "https://www.careeronestop.org/Toolkit/Training/find-certifications.aspx"]
ONET = ["O*NET OnLine: job profiles, tasks and skills", "https://www.onetonline.org/"]
ADA = ["ADA.gov: testing accommodations", "https://www.ada.gov/resources/testing-accommodations/"]
EEOC = ["U.S. EEOC: employment discrimination and your rights", "https://www.eeoc.gov/"]
