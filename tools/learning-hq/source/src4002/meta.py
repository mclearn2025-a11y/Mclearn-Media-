# McLearn original course. Folder tag 4002 is only a build number; the course id is "plumbing".
# Built 2026-12-13 at the person's request ("electrician, plumbing, minister/preacher, AC and heater courses").
# Honesty rules: McLearn cannot license anyone. This is preparation for apprenticeship work and state or local
# licensing exams. Code text (IPC, UPC, IRC, IFGC, NFPA 54) is NOT reproduced: lessons explain concepts, give
# clearly labeled example values and send learners to the edition their jurisdiction enforces. Figures were checked
# 2026-12-13 against BLS, EPA, CDC, OSHA, DOE and Access Board pages (see each lesson's sources).
import importlib.util as _ilu, os as _os

META = {
    "id": "plumbing",
    "schema": 2,
    "title": "Plumbing Training: Safety, Systems, Code and Licensing Prep",
    "tagline": "Learn the plumbing trade the right way: safety, water supply, drainage and venting, fixtures and gas, service work and how to prepare for your state's license.",
    "description": (
        "A complete McLearn Media course for future and early-career plumbers, apprentices, career changers and "
        "anyone preparing for a journeyman plumbing exam. Six units cover the path to a license, jobsite safety "
        "(trenches, confined spaces, hot work, chemicals and sewage), how the IPC and UPC are adopted and enforced, "
        "pipe materials and plumbing math; water services, pressure and sizing, water heaters and relief valves, "
        "backflow prevention and water quality (lead, Legionella, treatment); traps, drain sizing, venting, "
        "cleanouts, sewers, septic systems, interceptors, ejectors and storm drainage; fixtures and WaterSense, "
        "rough-in and trim, fuel gas piping, accessible and commercial fixtures and running a job; service calls, "
        "leaks, drain cleaning and camera work, troubleshooting and emergencies; and licensing exams, specialty "
        "credentials, estimating, ethics and a capstone. Preparation only: McLearn does not grant licenses, "
        "apprenticeship hours or certifications. Hands-on work must be learned under a licensed plumber."
    ),
    "objectives": [
        "Describe the U.S. path from apprentice to journeyman, master and contractor, and find your own state's licensing rules",
        "Identify plumbing jobsite hazards and apply trench, confined space, hot work, chemical and biological controls",
        "Explain how plumbing codes are adopted and enforced, and look up requirements in the code and edition your area uses",
        "Size water supply, drainage, vent and fuel gas piping with the code's fixture unit and sizing methods",
        "Protect drinking water with backflow prevention, lead-free materials, safe water heater installation and scald control",
        "Rough in and set fixtures, run a job from permit to final, and troubleshoot leaks, clogs, water heaters and fixtures",
        "Prepare for a licensing exam, estimate a job honestly and plan a complete bathroom addition",
    ],
    "refs": [
        ["International Code Council: Free public access to the I-codes (IPC, IRC, IFGC)", "https://codes.iccsafe.org/"],
        ["IAPMO: Uniform Plumbing Code", "https://www.iapmo.org/"],
        ["OSHA: Trenching and excavation", "https://www.osha.gov/trenching-excavation"],
        ["U.S. EPA: WaterSense", "https://www.epa.gov/watersense"],
        ["U.S. Bureau of Labor Statistics: Plumbers, pipefitters and steamfitters", "https://www.bls.gov/ooh/construction-and-extraction/plumbers-pipefitters-and-steamfitters.htm"],
        ["Apprenticeship.gov (U.S. Department of Labor)", "https://www.apprenticeship.gov/"],
        ["CareerOneStop: License finder", "https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx"],
    ],
    "reviewed": "2026-12-13",
    "reviewStatus": (
        "Complete McLearn Media course (about 14 to 18 weeks at 3 to 4 hours a week, plus the capstone). Safety "
        "rules, water quality facts, efficiency limits and career data were checked on 2026-12-13 against OSHA, EPA, "
        "CDC, DOE, Access Board and BLS pages linked in the lessons. Code values in the lessons are labeled examples "
        "(mostly from the International Plumbing Code); the IPC, UPC and state codes differ and change every three "
        "years, so learners must confirm every requirement in the code and edition their jurisdiction enforces. No "
        "licensed plumber, inspector or instructor has reviewed this course yet. It is not affiliated with or "
        "endorsed by ICC, IAPMO, NFPA, ASSE, OSHA, EPA or any licensing board, it does not count as apprenticeship or "
        "classroom hours unless a board or program says so in writing, and it does not grant a license or "
        "certification. Finishing it earns a McLearn Course Completion Record only."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all six units. Aim for 80 percent before you call the course done."},
    "legalNotice": {
        "date": "December 13, 2026",
        "text": (
            "Training, not a license. This lesson explains the plumbing trade as of {date}. It is not a substitute "
            "for supervised training, your employer's safety procedures or the code your jurisdiction enforces. Never "
            "enter a trench, manhole or septic tank, or work on gas piping, without the training and authorization "
            "that work requires. Plumbing and gas work for others requires a license and usually a permit where you live."
        ),
        "lessons": [],
    },
}

_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _ilu.spec_from_file_location("u%d" % _i, _os.path.join(_here, "unit%d.py" % _i))
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
