# McLearn original course. Folder tag 2008 is only a build number; the course id is "autism".
# Built 2026-12-11. Facts were checked against CDC, NIH (NIMH, NICHD, NIEHS), FDA, the U.S. Department of Education
# (IDEA regulations), SSA, EEOC/JAN, ASHA and peer-reviewed research; Mississippi agencies were checked on their own
# sites. Debated topics (ABA, profound autism, acetaminophen, FC/RPM, gestalt language programs) are presented with
# both sides and the state of the evidence. Education only: never diagnosis, medical, legal or financial advice.
META = {
    "id": "autism",
    "schema": 2,
    "title": "Understanding and Living with Autism",
    "tagline": "What autism is, what most people don't know, and how to support autistic people at every age.",
    "description": (
        "A complete McLearn Media course for families, teachers, autistic teens and adults, and anyone who wants to "
        "understand autism accurately. Six units cover what autism is and how it is diagnosed under the DSM-5-TR, its "
        "history and the myths that still spread (including the false vaccine claim), the medical, social and "
        "neurodiversity views and the language debate, sensory processing, meltdowns and co-occurring health "
        "conditions, girls, women, masking and burnout, communication and AAC, friendship and bullying, evidence-based "
        "supports and the ABA debate, treatments to avoid, school rights under IDEA and Section 504 with Mississippi "
        "contacts, and adult life: transition, work, benefits, independent living and family support. Every lesson "
        "has a worked example, exercises, a quick check and an applied task. Education, not diagnosis or medical "
        "advice."
    ),
    "objectives": [
        "Explain what autism is, how it is diagnosed under the DSM-5-TR, and what current prevalence data do and do not show",
        "Separate evidence from myth about the causes of autism, including the disproved vaccine and parenting claims and debated claims such as acetaminophen",
        "Describe sensory processing, stimming, meltdowns, shutdowns, masking, burnout and common co-occurring conditions, and respond supportively",
        "Support communication and connection, including AAC with aided language modeling, visual supports and inclusive friendships",
        "Evaluate supports and treatments using evidence and red flags, and use rights under IDEA, Section 504 and the ADA, with Mississippi resources",
        "Plan for adult life: transition, work and accommodations, benefits and ABLE accounts, independent living, safety and family well-being",
    ],
    "refs": [
        ["CDC: Autism spectrum disorder", "https://www.cdc.gov/autism/index.html"],
        ["NIMH: Autism spectrum disorder", "https://www.nimh.nih.gov/health/topics/autism-spectrum-disorders-asd"],
        ["U.S. Department of Education: Individuals with Disabilities Education Act", "https://sites.ed.gov/idea/"],
        ["ASHA: Augmentative and alternative communication", "https://www.asha.org/practice-portal/professional-issues/augmentative-and-alternative-communication/"],
        ["National Clearinghouse on Autism Evidence and Practice (UNC)", "https://ncaep.fpg.unc.edu/"],
        ["Autistic Self Advocacy Network", "https://autisticadvocacy.org/"],
        ["Mississippi State Department of Health: Early Intervention (First Steps)", "https://msdh.ms.gov/ei"],
        ["Job Accommodation Network: Autism spectrum", "https://askjan.org/disabilities/Autism-Spectrum.cfm"],
    ],
    "reviewed": "2026-12-11",
    "reviewStatus": (
        "Complete McLearn Media course (about 12 weeks at 2 to 3 hours a week). Facts, figures and laws were checked on "
        "2026-12-11 against CDC, NIH, FDA, U.S. Department of Education, Social Security, EEOC and ASHA sources, "
        "peer-reviewed research and Mississippi agency sites, all linked in the lessons. Debated topics are presented "
        "with both sides. No clinician, autistic reviewer or educator has reviewed the course yet. It is education, "
        "not diagnosis, medical, legal or financial advice, and it does not award academic credit or a professional "
        "credential."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all six units. Aim for 80 percent before you call the course done."},
    "legalNotice": {
        "date": "December 11, 2026",
        "text": (
            "Education, not diagnosis. This lesson gives general information about autism as of {date}. It cannot "
            "diagnose anyone and is not medical, legal or financial advice. Talk with a qualified professional who "
            "knows the person before making health, school, legal or money decisions. In a crisis in the U.S., call or "
            "text 988, or call 911 for immediate danger."
        ),
        "lessons": [],
    },
}
import glob as _g, importlib.util as _iu, os as _os
_here = _os.path.dirname(_os.path.abspath(__file__))
for _i in range(1, 7):
    _s = _iu.spec_from_file_location('_u%d' % _i, _os.path.join(_here, 'unit%d.py' % _i))
    _m = _iu.module_from_spec(_s); _s.loader.exec_module(_m)
    META["legalNotice"]["lessons"] += [l["title"] for l in _m.UNIT["lessons"]]
