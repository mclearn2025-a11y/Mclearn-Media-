# McLearn original course. Folder tag 4003 is only a build number; the course id is "hvac".
# Built 2026-12-13 at the person's request ("AC and heater" course in the trades set).
# Honesty rules: McLearn cannot certify or license anyone. This prepares learners for the EPA Section 608 exam
# (given only by EPA-approved certifying organizations), voluntary certifications and state or local licensing exams.
# Figures checked 2026-12-13: BLS (May 2025 median, 2025-35 outlook), EPA Section 608 and AIM Act pages (Technology
# Transitions final rule of May 26, 2026 removed the installation deadline for pre-2025 split-system components;
# ER&R leak repair from 1/1/2026 with a residential AC/HP exemption), DOE 2023 SEER2/HSPF2 standards, 25C ended
# after 12/31/2025. Code text is not reproduced.
import importlib.util as _ilu, os as _os

META = {
    "id": "hvac",
    "schema": 2,
    "title": "HVAC Training: Heating, Air Conditioning, Refrigeration and EPA 608 Prep",
    "tagline": "Learn heating and air the right way: safety, the refrigeration cycle, EPA 608 rules, electrical controls, furnaces and heat pumps, airflow, installation, service and how to prepare for your exams.",
    "description": (
        "A complete McLearn Media course for future and early-career HVACR technicians, helpers, career changers and "
        "anyone preparing for the EPA Section 608 exam or a state or local mechanical license. Six units cover the "
        "trade, safety, heat, pressure, humidity and HVAC math; the refrigeration cycle, superheat and subcooling, "
        "EPA 608 Core and Types I, II and III, recovery, evacuation and the A2L refrigerant transition; electrical "
        "basics, motors, capacitors, thermostats, wiring diagrams and safety controls; gas furnaces, combustion and "
        "carbon monoxide safety, heat pumps, boilers and no-heat troubleshooting; load calculations, ducts and static "
        "pressure, indoor air quality, efficiency ratings and installing and commissioning a split system; and "
        "no-cool service, commercial HVAC and refrigeration, exam preparation, running an honest business and a "
        "heat pump replacement capstone. Preparation only: McLearn does not grant EPA 608 certification, NATE "
        "certification or any license."
    ),
    "objectives": [
        "Describe HVACR careers and the difference between EPA 608 certification, voluntary certifications and state or local licenses",
        "Work safely around electricity, refrigerants, pressurized gases, brazing, heights, heat and carbon monoxide",
        "Explain the refrigeration cycle and use pressures, superheat and subcooling to diagnose and charge systems",
        "Apply EPA Section 608 and AIM Act rules for refrigerant recovery, recycling, reclaim, leak repair and A2L refrigerants",
        "Read wiring diagrams and troubleshoot motors, capacitors, contactors, thermostats and safety controls",
        "Size, install and commission heating and cooling systems with load calculations, airflow measurement and combustion testing",
        "Prepare for the EPA 608 and licensing exams, price work honestly and plan a complete heat pump replacement",
    ],
    "refs": [
        ["U.S. EPA: Section 608 technician certification", "https://www.epa.gov/section608/section-608-technician-certification-0"],
        ["U.S. EPA: Technology Transitions (AIM Act)", "https://www.epa.gov/climate-hfcs-reduction/technology-transitions"],
        ["U.S. Department of Energy: Heat pump systems", "https://www.energy.gov/energysaver/heat-pump-systems"],
        ["ACCA: Manual J residential load calculation", "https://www.acca.org/standards/technical-manuals/manual-j"],
        ["CDC: Carbon monoxide poisoning", "https://www.cdc.gov/carbon-monoxide/"],
        ["U.S. Bureau of Labor Statistics: HVACR mechanics and installers", "https://www.bls.gov/ooh/installation-maintenance-and-repair/heating-air-conditioning-and-refrigeration-mechanics-and-installers.htm"],
        ["CareerOneStop: License finder", "https://www.careeronestop.org/Toolkit/Training/find-licenses.aspx"],
    ],
    "reviewed": "2026-12-13",
    "reviewStatus": (
        "Complete McLearn Media course (about 14 to 18 weeks at 3 to 4 hours a week, plus the capstone). Refrigerant "
        "rules, efficiency standards, safety guidance and career data were checked on 2026-12-13 against EPA, DOE, "
        "CDC, OSHA and BLS pages linked in the lessons. Refrigerant and efficiency rules are changing (the AIM Act "
        "Technology Transitions and leak repair rules were revised in 2025 and 2026), so learners must confirm current "
        "requirements with EPA, their certifying organization, the equipment manufacturer and the code their "
        "jurisdiction enforces. No licensed HVAC contractor, inspector or instructor has reviewed this course yet. It "
        "is not affiliated with or endorsed by EPA, any EPA-approved certifying organization, NATE, ACCA, AHRI or any "
        "licensing board, and it does not grant EPA 608 certification, any other certification or a license. "
        "Finishing it earns a McLearn Course Completion Record only."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all six units. Aim for 80 percent before you call the course done, and take an EPA-approved organization's practice materials before your 608 exam."},
    "legalNotice": {
        "date": "December 13, 2026",
        "text": (
            "Training, not a certification or license. This lesson explains HVACR work as of {date}. It is not a "
            "substitute for supervised training, the manufacturer's instructions, your employer's safety procedures or "
            "the codes your jurisdiction enforces. Federal law requires EPA Section 608 certification from an "
            "EPA-approved organization to handle refrigerant, and HVAC, gas and electrical work for others usually "
            "requires a license and a permit where you live."
        ),
        "lessons": [],
    },
}

_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _ilu.spec_from_file_location("u%d" % _i, _os.path.join(_here, "unit%d.py" % _i))
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
