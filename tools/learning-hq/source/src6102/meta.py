# McLearn original course for the Healthcare and Nursing Academy. Folder tag 6102 is only a build number; the course id is "medterm".
# Built 2026-12-14 at the person's request ("Add it"), using the medical terminology quiz and chart-note key from the
# McLearn study packet as a starting point; every fact was rechecked against NLM MedlinePlus, NIH institutes, CDC,
# The Joint Commission, ISMP, AHA, USPSTF and OpenStax. Education only: not medical advice.
META = {
    "id": "medterm",
    "schema": 2,
    "title": "Medical Terminology and the Human Body",
    "tagline": "Read, build and say medical words, and know the body systems they describe.",
    "description": (
        "The foundation course of the Healthcare and Nursing Academy. Learn how medical words are built from roots, "
        "prefixes and suffixes; plurals, sound-alike words and safe abbreviations, including The Joint Commission's "
        "Do Not Use list; directional terms, body planes and quadrants; and the anatomy, conditions, tests and "
        "procedures of every body system. The last unit puts it to work: medication words, lab and imaging tests, "
        "surgery terms, mental health, cancer and life-span vocabulary, and turning a chart note into plain language. "
        "For future CNAs, medical assistants, phlebotomists, pharmacy technicians, coders and anyone starting in health "
        "care. Education, not medical advice."
    ),
    "objectives": [
        "Break any medical term into its root, combining vowel, prefix and suffix and define it from its parts",
        "Use plurals, pronunciation, sound-alike words and abbreviations safely, following the Do Not Use list and your employer's approved list",
        "Describe locations on the body with directional terms, planes, cavities, quadrants and regions",
        "Name the main structures, combining forms, conditions, tests and procedures of each body system",
        "Interpret medication, lab, imaging and surgical terms in orders and reports",
        "Translate a chart note into accurate plain language, and recognize which questions go to the provider",
    ],
    "refs": [
        ["MedlinePlus (National Library of Medicine): Understanding medical words tutorial", "https://medlineplus.gov/medwords/index.html"],
        ["OpenStax: Anatomy and Physiology 2e (free textbook)", "https://openstax.org/details/books/anatomy-and-physiology-2e"],
        ["NCI SEER Training Modules: Anatomy and physiology", "https://training.seer.cancer.gov/anatomy/"],
        ["The Joint Commission: Official Do Not Use list (PDF)", "https://www.jointcommission.org/-/media/tjc/documents/resources/patient-safety-topics/patient-safety/do_not_use_list_9_14_18.pdf"],
        ["ISMP: Error-prone abbreviations, symbols and dose designations", "https://www.ismp.org/recommendations/error-prone-abbreviations-list"],
        ["NCI Dictionary of Cancer Terms", "https://www.cancer.gov/publications/dictionaries/cancer-terms"],
        ["CDC: Plain language materials and resources", "https://www.cdc.gov/health-literacy/php/develop-materials/plain-language.html"],
    ],
    "reviewed": "2026-12-14",
    "reviewStatus": (
        "Complete McLearn Media course (about 8 weeks at 3 to 4 hours a week). Built from McLearn's own study packet "
        "and checked on 2026-12-14 against the National Library of Medicine, NIH institutes, CDC, The Joint Commission, "
        "ISMP, the American Heart Association, USPSTF and the OpenStax Anatomy and Physiology textbook, all linked in the "
        "lessons. No clinician or health care educator has reviewed it yet. It is education, not medical advice, and it "
        "is not a state-approved training program, academic credit or a professional credential. Completion earns a "
        "McLearn Course Completion Record."
    ),
    "finalTest": {"count": 40, "note": "A 40-question mixed review of all six units. Aim for 80 percent before you call the course done."},
    "legalNotice": {
        "date": "December 14, 2026",
        "text": (
            "Education, not medical advice. This lesson teaches medical vocabulary as of {date}. It can't diagnose or "
            "treat anyone. Follow your training program, your employer's policies and approved abbreviation list, and "
            "do only the tasks your role allows. In an emergency in the U.S., call 911; for a mental health crisis, "
            "call or text 988."
        ),
        "lessons": [],
    },
}
import importlib.util as _iu, os as _os
_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _iu.spec_from_file_location('_u%d' % _i, _os.path.join(_here, 'unit%d.py' % _i))
    _m = _iu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
