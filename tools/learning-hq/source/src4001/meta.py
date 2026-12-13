# McLearn original course. Folder tag 4001 is only a build number; the course id is "electrician".
# Built 2026-12-13 at the person's request ("electrician, plumbing, minister/preacher, AC and heater courses").
# Honesty rules: McLearn cannot license anyone. This is preparation for apprenticeship work and state or local
# licensing exams. The NEC text is NOT reproduced: lessons explain concepts and name articles so learners look the
# requirement up in the edition their jurisdiction enforces. Figures were checked 2026-12-13 against OSHA, BLS, NFPA
# public pages and trade references (see each lesson's sources).
import importlib.util as _ilu, os as _os

META = {
    "id": "electrician",
    "schema": 2,
    "title": "Electrician Training: Safety, Theory, Code and Licensing Prep",
    "tagline": "Learn the electrical trade the right way: safety, theory, the NEC, real wiring practice and how to prepare for your state's license.",
    "description": (
        "A complete McLearn Media course for future and early-career electricians, apprentices, career changers and "
        "anyone preparing for a journeyman licensing exam. Six units cover the path to a license, how electricity "
        "injures people, lockout/tagout and protective equipment, and how the National Electrical Code (NFPA 70) is "
        "organized and enforced; Ohm's law, circuits, alternating current, transformers, motors and voltage drop; "
        "conductors, wiring methods, box and conduit fill, grounding and bonding, overcurrent, GFCI and AFCI "
        "protection and the residential service; branch circuits, switching, running a job from rough-in to final, "
        "commercial work and conduit bending, and motor and HVAC circuits; meters, troubleshooting, low-voltage and "
        "alarms, solar, batteries, EV charging and generators; and licensing exams, load calculations, the business "
        "of contracting, ethics and a capstone project. Preparation only: McLearn does not grant licenses, "
        "apprenticeship hours or certifications. Hands-on work must be learned under a licensed electrician."
    ),
    "objectives": [
        "Describe the U.S. path from apprentice to journeyman, master and contractor, and find your own state's licensing rules",
        "Apply shock and arc flash hazard knowledge, lockout/tagout, live-dead-live testing and PPE selection",
        "Solve circuit problems with Ohm's law, the power formula, series-parallel rules, AC and three-phase power and voltage drop",
        "Navigate the NEC by chapter and article, and apply ampacity, box fill, conduit fill, grounding, bonding and protection concepts",
        "Plan residential and commercial branch circuits, switching, motor and HVAC circuits, and run a job from permit to final",
        "Troubleshoot opens, shorts, ground faults and loose connections with the right meter and a systematic method",
        "Prepare for a licensing exam, perform a dwelling load calculation and plan a complete detached-building installation",
    ],
    "refs": [
        ["NFPA 70: National Electrical Code (free read-only access for registered users)", "https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70"],
        ["OSHA: Electrical safety", "https://www.osha.gov/electrical"],
        ["U.S. Bureau of Labor Statistics: Electricians", "https://www.bls.gov/ooh/construction-and-extraction/electricians.htm"],
        ["Apprenticeship.gov (U.S. Department of Labor)", "https://www.apprenticeship.gov/"],
        ["CareerOneStop: License finder", "https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx"],
        ["IAEI: NEC adoption by state", "https://www.iaei.org/page/nec-code-adoption"],
    ],
    "reviewed": "2026-12-13",
    "reviewStatus": (
        "Complete McLearn Media course (about 14 to 18 weeks at 3 to 4 hours a week, plus the capstone). Safety "
        "figures, code concepts and career data were checked on 2026-12-13 against OSHA, NFPA, BLS and Department of "
        "Labor pages linked in the lessons. Code references follow the 2020 and 2023 NEC unless a lesson says "
        "otherwise, and the 2026 edition moved and changed some rules, so learners must confirm every requirement in "
        "the edition their jurisdiction enforces. No licensed electrician, inspector or instructor has reviewed this "
        "course yet. It is not affiliated with or endorsed by NFPA, OSHA or any licensing board, it does not count as "
        "apprenticeship or classroom hours unless a board or program says so in writing, and it does not grant a "
        "license or certification. Finishing it earns a McLearn Course Completion Record only."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all six units. Aim for 80 percent before you call the course done."},
    "legalNotice": {
        "date": "December 13, 2026",
        "text": (
            "Training, not a license. This lesson explains the electrical trade as of {date}. It is not a substitute "
            "for supervised training, your employer's safety procedures or the code your jurisdiction enforces. Never "
            "work on energized equipment you have not been trained and authorized to work on. Electrical work for "
            "others requires a license and usually a permit where you live."
        ),
        "lessons": [],
    },
}

_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _ilu.spec_from_file_location("u%d" % _i, _os.path.join(_here, "unit%d.py" % _i))
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
