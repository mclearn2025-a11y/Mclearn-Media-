# McLearn original course. Folder tag 4005 is only a build number; the course id is "carpentry".
# Built 2026-12-14 at the person's request (carpentry and construction, next in the School of Skilled Trades).
# Honesty rules: McLearn is not an NCCER accredited training sponsor, a registered apprenticeship program or a
# licensing agency. Topics follow what carpentry programs commonly teach; no NCCER text is reproduced.
# Facts checked 2026-12-14: BLS Occupational Outlook Handbook, Carpenters (May 2025 median, 2025-35 outlook,
# openings); IRC examples (stairs, guards, anchorage, egress, notching) labeled "confirm your adopted edition";
# AWC DCA 6; EPA RRP; OSHA 1926 excavation and fall rules; FTC Cooling-Off Rule. Code text is not reproduced.
import importlib.util as _ilu, os as _os

META = {
    "id": "carpentry",
    "schema": 2,
    "title": "Carpentry and Construction Training: Tools, Framing, Finishing and Career Prep",
    "tagline": "Learn the carpentry trade from tools and safety through construction math, foundations, framing, roofs, stairs, the building envelope, finishes and remodeling, then plan your path to an apprenticeship, credentials or your own business.",
    "description": (
        "A complete McLearn Media course for future carpenters, construction apprentices, career changers, DIY "
        "homeowners and anyone getting ready for a carpentry or construction program. Six units cover the trade, "
        "safety, hand and power tools and lumber; construction math, estimating, drawings, codes and layout; "
        "foundations, concrete, sill plates, floor framing and materials handling; wall and roof framing, stairs, "
        "sheathing, weather barriers, flashing, windows and doors; roofing, siding, insulation, drywall, trim, "
        "cabinets, remodeling and decks; and communication, estimating and contracts, contractor licensing and "
        "business, exam preparation and a backyard shed capstone plan. Training only: it is not an NCCER credential, "
        "apprenticeship hours or a contractor license."
    ),
    "objectives": [
        "Describe the carpentry trade, its career paths and the habits that keep carpenters safe",
        "Choose, use and care for hand and power tools, lumber, panels and fasteners",
        "Do construction math, estimate materials, read drawings and lay out a building square and level",
        "Explain foundations, concrete, sill plates and floor framing, and handle materials safely",
        "Frame walls, roofs and stairs and install sheathing, weather barriers, flashing, windows and doors",
        "Install roofing, siding, insulation, drywall, trim and cabinets and plan safe remodels and decks",
        "Estimate and price a job, understand contracts and licensing, prepare for exams and plan a complete project",
    ],
    "refs": [
        ["U.S. Bureau of Labor Statistics: Carpenters", "https://www.bls.gov/ooh/construction-and-extraction/carpenters.htm"],
        ["Apprenticeship.gov: Find an apprenticeship", "https://www.apprenticeship.gov/apprenticeship-job-finder"],
        ["NCCER: Construction training and credentials", "https://www.nccer.org/"],
        ["International Code Council: Free code access", "https://codes.iccsafe.org/"],
        ["American Wood Council: DCA 6 deck guide and span tools", "https://awc.org/"],
        ["OSHA: Construction industry", "https://www.osha.gov/construction"],
        ["EPA: Lead Renovation, Repair and Painting Program", "https://www.epa.gov/lead/renovation-repair-and-painting-program"],
    ],
    "reviewed": "2026-12-14",
    "reviewStatus": (
        "Complete McLearn Media course (about 12 to 16 weeks at 3 to 4 hours a week, plus the capstone). Career data, "
        "safety rules and the example code values were checked on 2026-12-14 against BLS, OSHA, EPA, ICC, AWC and FTC "
        "pages linked in the lessons. Code values are examples from the International Residential Code: your state or "
        "city adopts its own edition with amendments, so confirm every value with your adopted code, the plans and the "
        "manufacturer's instructions. No licensed contractor, carpentry instructor or building official has reviewed "
        "this course yet. It is not affiliated with or endorsed by NCCER, the International Code Council, the American "
        "Wood Council or any union or apprenticeship program. Finishing it earns a McLearn Course Completion Record only."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all six units. Aim for 80 percent before you call the course done, then look into an apprenticeship, an NCCER program or your state's contractor rules."},
    "legalNotice": {
        "date": "December 14, 2026",
        "text": (
            "Training, not a license or credential. This lesson explains carpentry practice as of {date}. It does not "
            "give you an NCCER credential, registered apprenticeship hours or a contractor license, and code values shown "
            "are examples: follow the code your state or city adopted, the plans, the manufacturer's instructions and your "
            "employer's safety program. In an emergency, call 911."
        ),
        "lessons": [],
    },
}

_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _ilu.spec_from_file_location("u%d" % _i, _os.path.join(_here, "unit%d.py" % _i))
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
