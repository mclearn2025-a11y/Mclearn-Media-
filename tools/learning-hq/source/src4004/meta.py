# McLearn original course. Folder tag 4004 is only a build number; the course id is "jobsite_safety".
# Built 2026-12-14 at the person's request (OSHA jobsite safety first in the next trades set).
# Honesty rules: McLearn is not an OSHA-authorized outreach trainer or online provider and cannot issue an OSHA
# (DOL) 10- or 30-hour card. This course teaches the hazards and rules covered in construction outreach topics.
# Facts checked 2026-12-13/14: BLS CFOI 2024 (released Feb 2026) and 2023 construction data; OSHA Outreach program
# rules (voluntary, cards do not expire federally, 90 days to issue, authorized online providers); OSHA penalties
# for 2026 (kept at 2025 levels); proposed federal heat rule (Aug 2024, not final); PPE fit rule (effective
# 1/13/2025); 29 CFR 1926 values for falls, ladders, scaffolds, excavations, electrical, silica, noise, fire,
# confined spaces, sanitation and first aid. Regulation text is not reproduced.
import importlib.util as _ilu, os as _os

META = {
    "id": "jobsite_safety",
    "schema": 2,
    "title": "Jobsite Safety: OSHA 10 and 30 Construction Prep",
    "tagline": "Learn to spot and control the hazards that hurt construction workers: falls, struck-by, caught-in, electrical, health hazards, tools, fire and emergencies, plus how to lead safety as a supervisor.",
    "description": (
        "A complete McLearn Media course for construction workers, apprentices, new and future supervisors, career "
        "changers and anyone getting ready for an OSHA 10- or 30-hour construction class. Six units cover why "
        "jobsite safety matters, how OSHA works and your rights; falls, ladders, scaffolds, fall arrest, rescue and "
        "aerial lifts; struck-by, trenching and excavation, machinery and lockout, electrical hazards, power lines, "
        "cranes and rigging; hazard communication, silica, lead, asbestos, noise, heat and cold and confined spaces; "
        "PPE, hand and power tools, fire and hot work, materials handling, housekeeping, ergonomics and emergencies; "
        "and supervising safety, OSHA inspections and recordkeeping, incident investigation, fatigue, impairment "
        "and mental health, with a site-specific safety plan capstone. Preparation only: McLearn is not an "
        "OSHA-authorized trainer and does not issue OSHA 10 or 30 cards."
    ),
    "objectives": [
        "Explain how OSHA works, your rights as a worker and your employer's responsibilities",
        "Recognize and control the Focus Four hazards: falls, struck-by, caught-in or between and electrocution",
        "Apply OSHA construction rules for fall protection, ladders, scaffolds, excavations, electrical work, cranes and confined spaces",
        "Protect workers from health hazards including chemicals, silica, lead, asbestos, noise, heat and cold",
        "Choose and care for PPE, use tools safely, prevent fires and respond to emergencies",
        "Lead safety as a supervisor or competent person, handle inspections and records, and investigate incidents",
        "Write a site-specific safety plan and know how to earn an official OSHA 10 or 30 card",
    ],
    "refs": [
        ["OSHA: Construction industry", "https://www.osha.gov/construction"],
        ["OSHA: Outreach Training Program (10- and 30-hour)", "https://www.osha.gov/training/outreach"],
        ["OSHA: Authorized online outreach training providers", "https://www.osha.gov/training/outreach/online-providers"],
        ["eCFR: 29 CFR Part 1926 Safety and health regulations for construction", "https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1926"],
        ["CDC NIOSH: Construction safety and health", "https://www.cdc.gov/niosh/construction/"],
        ["U.S. Bureau of Labor Statistics: Census of Fatal Occupational Injuries", "https://www.bls.gov/iif/fatal-injuries-tables.htm"],
        ["OSHA: State Plans", "https://www.osha.gov/stateplans"],
    ],
    "reviewed": "2026-12-14",
    "reviewStatus": (
        "Complete McLearn Media course (about 12 to 16 weeks at 3 to 4 hours a week, plus the capstone). Rules, "
        "penalty amounts, injury data and program requirements were checked on 2026-12-14 against OSHA, eCFR, NIOSH, "
        "CDC and BLS pages linked in the lessons. OSHA rules change and many states run their own OSHA-approved State "
        "Plans that may be stricter, so learners must confirm current requirements with OSHA, their State Plan, the "
        "equipment manufacturer and their employer. No OSHA-authorized trainer or certified safety professional has "
        "reviewed this course yet. It is not affiliated with or endorsed by OSHA, the U.S. Department of Labor or "
        "any OSHA Training Institute Education Center, it is not an OSHA Outreach Training Program class, and it "
        "does not issue an OSHA card. Finishing it earns a McLearn Course Completion Record only."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all six units. Aim for 80 percent before you call the course done, then take your OSHA 10 or 30 class from an OSHA-authorized trainer."},
    "legalNotice": {
        "date": "December 14, 2026",
        "text": (
            "Training, not an OSHA card. This lesson explains construction safety as of {date}. McLearn is not an "
            "OSHA-authorized outreach trainer, and this course does not give you a Department of Labor 10- or 30-hour "
            "card or meet any OSHA training requirement. It is not a substitute for your employer's site-specific "
            "training, the manufacturer's instructions or the rules of your state's OSHA plan. In an emergency, call 911."
        ),
        "lessons": [],
    },
}

_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _ilu.spec_from_file_location("u%d" % _i, _os.path.join(_here, "unit%d.py" % _i))
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
