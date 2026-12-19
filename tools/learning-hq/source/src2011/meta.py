# McLearn original course. Folder tag 2011 is only a build number; the course id is "citizenship".
# Built 2026-12-19 at the person's request ("a course that helps people train for their green card or the US
# citizenship"). Education only: not legal advice, not affiliated with or endorsed by USCIS.
# Facts checked December 2026 by web search, because uscis.gov, travel.state.gov and justice.gov cannot be reached
# from the cloud build session: 2025 civics test (N-400 filed on or after Oct 20, 2025: up to 20 of 128 questions,
# 12 correct; 2008 test 6 of 10; 65/20 asterisked 20, 6 of 10), English test format and scoring guidelines, 50/20,
# 55/15, N-648, 60-90 day re-exam, PM-602-0188 (Aug 15, 2025, holistic good moral character), PM-602-0194 (Jan 1,
# 2026, holds for listed high-risk countries), N-400 fee $760 paper / $710 online in late 2026 (G-1055), DV $1
# registration fee (Sept 16, 2025 rule) and DV-2027 passport requirement. The civics practice items are written in
# McLearn's own words; learners are sent to the official USCIS lists. Officeholders named as of December 2026.
import importlib.util as _ilu, os as _os

META = {
    "id": "citizenship",
    "schema": 2,
    "title": "U.S. Citizenship and Green Card Prep: Civics, English, the N-400 and Permanent Residence",
    "tagline": "Get ready to become a U.S. citizen: check your eligibility, understand Form N-400 and the green card paths, learn the civics and English for the naturalization test, rehearse the interview and plan your oath day.",
    "description": (
        "A complete McLearn Media course for permanent residents, future green card holders and families helping them. "
        "Six units cover the path to citizenship, naturalization eligibility, Form N-400, good moral character and how "
        "to get real legal help and avoid notario fraud; green cards through family, work, investment, the diversity "
        "lottery and humanitarian protection, adjustment of status and consular processing, and conditional residence; "
        "American government and American history for the civics test (2008 and 2025 versions); the English speaking, "
        "reading and writing tests and the age and disability exceptions; and the interview, a full mock interview, "
        "results, the oath ceremony and life as a new citizen. Education only: not legal advice, and not affiliated with "
        "or endorsed by USCIS."
    ),
    "objectives": [
        "Explain the difference between a visa, a green card and citizenship, and the steps of naturalization",
        "Check naturalization eligibility and prepare an honest, complete Form N-400 with the right evidence",
        "Find qualified legal help and recognize and report immigration scams",
        "Compare the family, work, lottery and humanitarian paths to a green card and the two ways to finish them",
        "Answer civics questions about American government and history aloud, with the reasons behind them",
        "Pass practice versions of the English speaking, reading and writing tests",
        "Rehearse the interview, respond to any result, and plan the oath ceremony and first steps as a citizen",
    ],
    "refs": [
        ["USCIS: Citizenship Resource Center", "https://www.uscis.gov/citizenship"],
        ["USCIS: Study for the test (civics and English)", "https://www.uscis.gov/citizenship/find-study-materials-and-resources/study-for-the-test"],
        ["USCIS: Test updates (answers that change)", "https://www.uscis.gov/citizenship/testupdates"],
        ["USCIS: N-400, Application for Naturalization", "https://www.uscis.gov/n-400"],
        ["USCIS: Green card", "https://www.uscis.gov/green-card"],
        ["USCIS: Avoid Scams", "https://www.uscis.gov/avoid-scams"],
        ["DOJ EOIR: Recognized organizations and accredited representatives", "https://www.justice.gov/eoir/recognized-organizations-and-accredited-representatives-roster-state-and-city"],
        ["U.S. Department of State: Visa Bulletin", "https://travel.state.gov/content/travel/en/legal/visa-law0/visa-bulletin.html"],
    ],
    "reviewed": "2026-12-19",
    "reviewStatus": (
        "Complete McLearn Media course (about 8 to 12 weeks at 3 hours a week, plus your own practice of the official "
        "civics list). Test formats, forms, fees and policies were checked in December 2026 against USCIS announcements "
        "as reported by legal and news sources and the USCIS pages linked in the lessons; uscis.gov itself could not be "
        "opened from the build system, so confirm every rule, fee and answer on uscis.gov before you file or interview. "
        "The civics practice questions are written in McLearn's own words and are multiple choice for self-checking; "
        "the real civics test is spoken. No immigration attorney or accredited representative has reviewed this course "
        "yet. It is not legal advice, and it is not affiliated with or endorsed by U.S. Citizenship and Immigration "
        "Services, the Department of State or any government agency. Finishing it earns a McLearn Course Completion "
        "Record only."
    ),
    "finalTest": {"count": 20, "note": "A 20-question mixed review of all six units, the same length as the 2025 civics test. Say your answer out loud before you look at the choices. Aim for 80 percent, then practice the official USCIS list for your test version."},
    "legalNotice": {
        "date": "December 19, 2026",
        "text": (
            "Education, not legal advice. This lesson explains U.S. immigration rules as of {date}. Immigration law and "
            "USCIS policies change often, and every case is different. McLearn Media is not USCIS and is not affiliated "
            "with any government agency. Check uscis.gov before you file anything, and for advice about your own case talk "
            "to a licensed immigration attorney or a Department of Justice accredited representative. Never pay a notario "
            "or anyone who promises guaranteed results."
        ),
        "lessons": [],
    },
}

_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _ilu.spec_from_file_location("u%d" % _i, _os.path.join(_here, "unit%d.py" % _i))
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
