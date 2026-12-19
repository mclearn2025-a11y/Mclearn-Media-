# Computer and IT Fundamentals (CompTIA Tech+ prep). Folder tag 8001 is only a build number; the course id is "tech_plus".
# Built 2026-12-14 to 2026-12-19 as the first full course of the School of Technology. Exam format and domain weights
# for FC0-U71 were taken from CompTIA's published exam details and objectives as reproduced by several training
# providers, read through web search (comptia.org could not be opened from the build machine). Facts in the lessons
# are checked against NIST, CISA, FCC, FTC, BLS, IANA, Microsoft, Apple, Python.org, MDN and Cloudflare pages linked
# in each lesson. Independent study material: not affiliated with or endorsed by CompTIA.
# Bank: items_a.py and items_b.py are the editable sources; gen_bank.py writes bank1-6.py and why1-6.py.
META = {
    "id": "tech_plus",
    "schema": 2,
    "title": "Computer and IT Fundamentals (CompTIA Tech+ Prep)",
    "tagline": "Start your tech career: how computers, networks, software, data and security work, and how to pass the Tech+ exam.",
    "description": (
        "The first full course in McLearn's School of Technology, for anyone new to IT. Seven units follow the six "
        "domains of the CompTIA Tech+ (FC0-U71) exam: IT concepts and terminology (how computers work, binary and "
        "hexadecimal, units of measure and the troubleshooting method); infrastructure (devices, the parts inside a "
        "computer, storage, ports and peripherals, networks, IP addresses and DNS, Wi-Fi, internet service, cloud and "
        "virtualization); applications and software (operating systems, file systems, licensing, installing apps and "
        "web browsers); software development (language types, variables and data types, logic, functions and objects); "
        "data and databases (types of data, relational and NoSQL databases, SQL and backups); and security (malware, "
        "social engineering, passwords and multifactor authentication, device hardening and encryption). The timed "
        "practice exam has 70 questions in 60 minutes, weighted like the official domains. This is independent study "
        "material from McLearn Media. It is not affiliated with or endorsed by CompTIA, and only CompTIA's own exam "
        "awards the Tech+ certification."
    ),
    "objectives": [
        "Describe how computers process data, convert between binary, decimal and hexadecimal, compare units of storage and speed, and follow the troubleshooting method step by step",
        "Identify computing devices, internal components, storage types, ports and peripherals, and set up devices with the right drivers",
        "Explain how networks, IP addresses, DHCP, DNS, ports, Wi-Fi, internet services, virtualization and the cloud work, and secure a small wireless network",
        "Compare operating systems, file systems and software licenses, and install, manage and troubleshoot applications and web browsers",
        "Classify programming languages and read basic program logic, including variables, data types, branching, loops, functions and objects",
        "Classify data, describe relational and non-relational databases, read basic SQL, and plan backups",
        "Protect people and devices from malware and social engineering with strong authentication, hardening and encryption",
    ],
    "outline": (
        "This course follows the CompTIA Tech+ (FC0-U71) exam objectives as published by CompTIA and reproduced by "
        "training providers (checked through web search, December 2026). The exam has a maximum of 70 questions in 60 "
        "minutes, and the passing score is 650 on a scale of 100 to 900. Domain weights: IT concepts and terminology "
        "13 percent, infrastructure 24 percent, applications and software 18 percent, software development concepts 13 "
        "percent, data and database fundamentals 13 percent, and security 19 percent. Objective versions and wording "
        "change: download the current exam objectives from comptia.org before you study, and treat that document as the "
        "official source."
    ),
    "blueprint": [
        {"category": "1.0 IT Concepts and Terminology", "share": "13% (about 9 of 70 questions)", "units": "Unit 1"},
        {"category": "2.0 Infrastructure", "share": "24% (about 17 of 70)", "units": "Units 2 and 3"},
        {"category": "3.0 Applications and Software", "share": "18% (about 13 of 70)", "units": "Unit 4"},
        {"category": "4.0 Software Development Concepts", "share": "13% (about 9 of 70)", "units": "Unit 5"},
        {"category": "5.0 Data and Database Fundamentals", "share": "13% (about 9 of 70)", "units": "Unit 6"},
        {"category": "6.0 Security", "share": "19% (about 13 of 70)", "units": "Unit 7"},
    ],
    "refs": [
        ["CompTIA: Tech+ certification and exam objectives", "https://www.comptia.org/en-us/certifications/tech/"],
        ["NIST SP 800-63B-4: Digital identity guidelines (authentication)", "https://pages.nist.gov/800-63-4/sp800-63b.html"],
        ["NIST SP 800-145: The NIST definition of cloud computing", "https://csrc.nist.gov/pubs/sp/800/145/final"],
        ["CISA: Secure Our World", "https://www.cisa.gov/secure-our-world"],
        ["FCC: Broadband speed guide", "https://www.fcc.gov/consumers/guides/broadband-speed-guide"],
        ["BLS Occupational Outlook Handbook: Computer support specialists", "https://www.bls.gov/ooh/computer-and-information-technology/computer-support-specialists.htm"],
        ["Python.org: The Python tutorial", "https://docs.python.org/3/tutorial/index.html"],
        ["Khan Academy: Intro to SQL", "https://www.khanacademy.org/computing/computer-programming/sql"],
    ],
    "reviewed": "2026-12-19",
    "reviewStatus": (
        "Complete independent course (about 8 to 10 weeks at 3 to 4 hours a week). In December 2026 McLearn checked the "
        "Tech+ exam format and domain weights against CompTIA's published details as reproduced by several training "
        "providers (comptia.org itself could not be opened from McLearn's build environment), and the lesson facts "
        "against NIST, CISA, FCC, FTC, BLS and vendor documentation linked in each lesson. No CompTIA-certified "
        "instructor or IT professional has reviewed the course yet. It is not affiliated with or endorsed by CompTIA, "
        "and practice scores are McLearn estimates, not official scores. Completion earns a McLearn Course Completion "
        "Record, not a certification."
    ),
    "bankSegments": [163],
    "finalTest": {"count": 70, "note": "Not shown to learners. Exam courses use the timed practice exam instead, which matches the Tech+ format (70 questions, 60 minutes)."},
}
