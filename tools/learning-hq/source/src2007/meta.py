# McLearn original course. Folder tag 2007 is only a build number; the course id is "black_history".
# Built 2026-12-10 from Michael Shun McLaurin's book project "Before Adam, Beyond the Chains" (manuscript, student
# workbook and answer key in the McLearn Enterprise Google Drive folder). Units follow the book's 10 chapters, with
# workbook topics the book does not cover (Swahili Coast, Underground Railroad and Civil War, Great Migration, Black
# Power) folded into the closest unit. Every historical claim was checked against reputable sources; where the book
# states a disputed or unsupported claim as fact, the course teaches it as a debate (see "Weigh the evidence" notes).
META = {
    "id": "black_history",
    "schema": 2,
    "title": "Black History: Before Adam, Beyond the Chains",
    "tagline": "The story of African peoples and the diaspora, from human origins to today.",
    "description": (
        "A complete McLearn Media course built from the book Before Adam, Beyond the Chains by Michael Shun McLaurin. "
        "Ten units follow the book's ten chapters: human origins in Africa, African science and technology, kings and "
        "queens, Africans in Europe and the Bible, the Americas before and after 1492, the laws behind the slave trade "
        "and colonization, hard truths inside the story, freedom won by Maroons, Haiti and Ethiopia, Reconstruction and "
        "Mississippi, and Pan-Africanism to today. Written for high school students, homeschool families and adult "
        "learners. Every lesson has a primary source or worked example, a quick check and an applied task, and the "
        "course teaches you to weigh evidence: where historians disagree, you will see both sides and why."
    ),
    "objectives": [
        "Explain the scientific evidence that modern humans first evolved in Africa and why skin color varies",
        "Describe African achievements in mathematics, astronomy, metallurgy and architecture, and how colonial writers tried to deny them",
        "Compare African states and rulers, from Kush and Mali to Ndongo and Ethiopia, and how they defended their sovereignty",
        "Analyze the laws, papal bulls, slave codes and treaties that built the Atlantic slave trade and the colonization of Africa",
        "Trace Black resistance and self-government, from Maroon communities and the Haitian Revolution to Reconstruction, Mound Bayou and the civil rights movement in Mississippi",
        "Weigh historical evidence: tell documented facts from debated claims, read primary sources critically and write an evidence-based argument",
    ],
    "refs": [
        ["Smithsonian National Museum of African American History and Culture", "https://nmaahc.si.edu/"],
        ["Smithsonian Human Origins Program", "https://humanorigins.si.edu/"],
        ["SlaveVoyages: the Trans-Atlantic and Intra-American slave trade databases", "https://www.slavevoyages.org/"],
        ["UNESCO General History of Africa", "https://www.unesco.org/en/general-history-africa"],
        ["Library of Congress: African American history collections", "https://www.loc.gov/collections/?q=african+american+history"],
        ["Mississippi Encyclopedia", "https://mississippiencyclopedia.org/"],
        ["The Metropolitan Museum of Art: Heilbrunn Timeline of Art History (Africa)", "https://www.metmuseum.org/toah/"],
    ],
    "reviewed": "2026-12-10",
    "reviewStatus": (
        "Complete McLearn Media course based on the book Before Adam, Beyond the Chains by Michael Shun McLaurin. "
        "Facts, dates and figures were checked against museum, university, government and peer-reviewed sources on "
        "2026-12-10, and claims that historians still debate are labeled as debated. No historian or teacher has "
        "reviewed the course yet. It is not a state-approved course and does not award academic credit."
    ),
    "finalTest": {"count": 30, "note": "A 30-question mixed review of all ten units. Aim for 80 percent before you call the course done."},
}

# 36-week pacing (from the workbook's year plan): 3 weeks per unit, then 6 capstone weeks.
# "lessons" are 0-based indexes into the course's flat lesson list (unit 1 lesson 1 = 0).
_UNITS = ["Human origins and the Nile", "African science and technology", "Kings, queens and empires",
          "Africans in Europe and the medieval world", "The Americas and Afro-Indigenous history",
          "The paper trail: law, the slave trade and colonization", "Hard truths and the wider diaspora",
          "Freedom won: Maroons, Haiti and Adwa", "Resistance, Reconstruction and Mississippi",
          "Pan-Africanism, Mississippi frontlines and today"]
_P = []
for _u, _name in enumerate(_UNITS):
    _b = _u * 4
    _P.append({"week": _u * 3 + 1, "lessons": [_b, _b + 1], "note": "Unit %d: %s, lessons 1-2" % (_u + 1, _name)})
    _P.append({"week": _u * 3 + 2, "lessons": [_b + 2], "note": "Unit %d: lesson 3 and its applied task" % (_u + 1)})
    _P.append({"week": _u * 3 + 3, "lessons": [_b + 3], "note": "Unit %d: lesson 4, unit essay and unit review%s" % (_u + 1, "; midterm review" if _u == 4 else "")})
_P += [
    {"week": 31, "lessons": [], "note": "Capstone part 1: choose a local theme, find and transcribe two records from before 1965"},
    {"week": 32, "lessons": [], "note": "Capstone part 2: interview an elder or community member and write the transcript"},
    {"week": 33, "lessons": [], "note": "Capstone part 3: map or photograph one local Black history site"},
    {"week": 34, "lessons": [], "note": "Capstone part 4: build the exhibit (display, slide show or website)"},
    {"week": 35, "lessons": [], "note": "Final test and capstone revision"},
    {"week": 36, "lessons": [], "note": "Present the exhibit and finish the portfolio"},
]
META["pacing"] = _P
