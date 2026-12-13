# McLearn original course. Folder tag 2010 is only a build number; the course id is "ministry".
# Built 2026-12-13 at the person's request ("minister preacher ... religious certification").
# Honesty rules: McLearn cannot license, ordain or endorse anyone. Ordination comes only from a church,
# denomination or religious body. Respectful across Christian traditions; no side taken on disputed doctrines.
# Facts checked 2026-12-13: IRS Pub 517 (dual status, housing allowance, Form 4361) and Pub 1828 (automatic
# exemption, no Form 990, $250 acknowledgment, campaign prohibition); Johnson Amendment consent judgment proposed
# July 2025 and not approved by the E.D. Texas court on March 31, 2026; Child Welfare Information Gateway (about 28
# states and Guam name clergy as mandated reporters); APC chaplain certification (graduate degree or equivalent,
# four CPE units, endorsement); clergy median wage about $60,810 (BLS data on O*NET); officiant rules vary by state.
import importlib.util as _ilu, os as _os

META = {
    "id": "ministry",
    "schema": 2,
    "title": "Ministry and Preaching: Foundations for Pastoral Service",
    "tagline": "Prepare for ministry the right way: testing your call, reading Scripture well, writing and preaching sermons, caring for people in crisis, leading worship and a church, and serving with integrity.",
    "description": (
        "A complete McLearn Media course for people sensing a call to ministry, licensed and lay ministers, deacons, "
        "chaplains in training, and anyone preparing for a church's licensing or ordination process. Six units cover "
        "discerning a call, ordination and licensing across traditions, theological education and the minister's "
        "spiritual life; how the Bible came to us, study tools and interpreting every kind of biblical writing; "
        "sermon forms, finding a central idea, structure, illustration, application, delivery and preaching "
        "traditions; listening, hospital and hospice visits, grief and funerals, crisis and mental health, and "
        "marriage preparation; worship and sacraments, church governance, discipleship and volunteers, church money, "
        "clergy taxes and the law, and outreach and chaplaincy; and ethics, safeguarding, burnout, officiating and a "
        "capstone ministry portfolio. Respectful across Christian traditions. Preparation only: McLearn does not "
        "ordain, license or endorse anyone."
    ),
    "objectives": [
        "Describe how churches test a call and how licensing, ordination and endorsement work across traditions",
        "Plan theological education and a healthy rule of life for ministry",
        "Interpret Scripture faithfully using context, genre, translations and study tools",
        "Write and deliver a clear sermon with one central idea, honest illustrations and specific application",
        "Provide pastoral care in illness, grief, crisis and marriage preparation, and refer to professionals when needed",
        "Lead worship and work within church polity, financial controls, clergy tax rules and the law",
        "Keep ethical boundaries, safeguard children and vulnerable adults, prevent burnout and plan your ministry development",
    ],
    "refs": [
        ["IRS Publication 517: Social Security and Other Information for Members of the Clergy", "https://www.irs.gov/publications/p517"],
        ["IRS Publication 1828: Tax Guide for Churches and Religious Organizations", "https://www.irs.gov/pub/irs-pdf/p1828.pdf"],
        ["Child Welfare Information Gateway: Clergy as mandatory reporters", "https://www.childwelfare.gov/topics/systemwide/laws-policies/statutes/clergymandated"],
        ["988 Suicide and Crisis Lifeline", "https://988lifeline.org/"],
        ["Association of Theological Schools", "https://www.ats.edu/"],
        ["Association of Professional Chaplains", "https://www.apchaplains.org/"],
        ["O*NET OnLine: Clergy", "https://www.onetonline.org/link/summary/21-2011.00"],
    ],
    "reviewed": "2026-12-13",
    "reviewStatus": (
        "Complete McLearn Media course (about 14 to 18 weeks at 3 to 4 hours a week, plus the capstone). Tax rules, "
        "reporting laws, chaplaincy standards and career data were checked on 2026-12-13 against IRS, Child Welfare "
        "Information Gateway, chaplaincy and BLS sources linked in the lessons. Rules on clergy taxes, church political "
        "activity, mandatory reporting and wedding officiants change and vary by state, so learners must confirm "
        "current requirements with official sources, their denomination and qualified professionals. The course "
        "describes Christian traditions respectfully and takes no side on disputed doctrines. No pastor, theologian, "
        "chaplain educator or denominational body has reviewed it yet. It is not affiliated with or endorsed by any "
        "church, denomination, seminary, accrediting body or chaplaincy board, and it does not ordain, license or "
        "endorse anyone. Finishing it earns a McLearn Course Completion Record only."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all six units. Aim for 80 percent before you call the course done, then review your portfolio with your pastor or mentor."},
    "legalNotice": {
        "date": "December 13, 2026",
        "text": (
            "Study, not ordination. This lesson reflects general information as of {date}. It is not a license to "
            "preach, ordination, an ecclesiastical endorsement, or legal, tax or mental health advice. Only a church, "
            "denomination or religious body can license or ordain you. Check your state's laws and qualified "
            "professionals for your situation. In a crisis, call or text 988, or call 911 in an emergency."
        ),
        "lessons": [],
    },
}

_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _ilu.spec_from_file_location("u%d" % _i, _os.path.join(_here, "unit%d.py" % _i))
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
