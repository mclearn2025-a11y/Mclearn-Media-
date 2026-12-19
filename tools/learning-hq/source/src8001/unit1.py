UNIT = {
"title": "IT concepts and terminology",
"summary": "How a computer turns input into output, the number systems computers use (binary, decimal, hexadecimal and octal), the units that measure storage, speed and throughput, the step-by-step troubleshooting method IT professionals follow, and how tech careers and certifications like Tech+ fit together.",
"lessons": [
{
"title": "How computers work: input, processing, output and storage",
"objective": "Describe the input, processing, output and storage cycle, and classify everyday devices and actions by the part of the cycle they belong to.",
"content": """Every computer, from a smartwatch to a data center server, does the same four jobs. IT professionals call this the input, processing, output and storage cycle, often shortened to IPOS. When you can name which part of the cycle something belongs to, you can talk about any device clearly and start to troubleshoot it.

The four parts of the cycle:
- Input: getting data into the computer. A keyboard, mouse, touchscreen, microphone, camera, barcode scanner and a sensor that reads temperature are all input devices. Data can also arrive as input over a network, such as an email landing in your inbox.
- Processing: doing something with the data. The central processing unit (CPU) follows instructions, one tiny step at a time, billions of times per second. A graphics processing unit (GPU) does many small calculations at once, which is why it handles video, games and much of today's artificial intelligence work.
- Output: showing or sending the result. Monitors, speakers, printers and headphones are output devices. A message sent to another computer is output too.
- Storage: keeping data for later. Memory (RAM) holds what the computer is working on right now and is cleared when the power goes off. Storage, such as a solid-state drive, keeps files when the power is off.

Some devices do two jobs. A touchscreen is both input (you tap it) and output (it shows the picture). A network card both sends and receives. A multifunction printer prints (output) and scans (input). When a question asks you to classify a device, think about what it does in that moment.

Data and information. Data is raw facts: the numbers 72, 75 and 71. Information is data that has been processed so it means something: "The average temperature this week was 72.7 degrees." Computers turn data into information, and people use information to make decisions. This idea comes back in the data and database unit.

Hardware, software and the people who use them. Hardware is the physical equipment you can touch. Software is the set of instructions that tells the hardware what to do: the operating system (such as Windows, macOS, Linux, ChromeOS, Android or iOS) manages the hardware, and applications (such as a web browser or a spreadsheet) do tasks for the user. A complete computing system also includes the network that connects devices and the people who use and support it.

Why this matters on the job. When a user calls the help desk and says "the computer isn't working," your first job is to narrow it down. Is the problem with input (the keyboard doesn't type), processing (everything is very slow), output (the screen is blank) or storage (a file won't save)? Sorting the complaint into one part of the cycle points you toward the cause. A blank screen with a running fan and lights on the keyboard suggests an output problem, not a dead computer.

The value of IT to an organization. Businesses, schools, hospitals and governments depend on computers to store records, communicate, sell, pay people and keep services running. When systems go down, work stops. That is why IT support, networking, security and data jobs exist in nearly every industry, and why entry-level certifications such as CompTIA Tech+ start with these basics.

A note on what this course is. This is an independent McLearn Media course that prepares you for the topics on the CompTIA Tech+ exam. It is not made by, affiliated with or endorsed by CompTIA, and only CompTIA's own exam can earn the certification.""",
"example": """Show me: sorting a help-desk call into the IPOS cycle.

Marcus works the help desk at a small clinic. Three calls come in.

Call 1: "I'm typing, but no letters show up." Marcus asks whether the screen shows anything else changing, like the mouse pointer moving. It does. So output and processing are working; the problem is input. He checks the keyboard's cable and finds it loose.

Call 2: "My report says it saved, but when I open it tomorrow, it's gone." The problem is storage. Marcus learns the user saved to a temporary folder that gets cleared each night and shows them how to save to their documents folder.

Call 3: "Everything freezes when I open three programs." That points to processing and memory: the computer may not have enough RAM for that workload. Marcus checks the system's memory use and finds it at 98 percent.

In each case, naming the part of the cycle cut his troubleshooting time.""",
"terms": [
{"t": "IPOS cycle", "d": "Input, processing, output and storage: the four jobs every computer does."},
{"t": "CPU", "d": "Central processing unit: the chip that follows program instructions."},
{"t": "GPU", "d": "Graphics processing unit: a processor built for many calculations at once, used for graphics and AI."},
{"t": "RAM", "d": "Random access memory: fast, temporary working memory that is cleared when power is off."},
{"t": "Data", "d": "Raw facts and figures before they are processed."},
{"t": "Information", "d": "Data that has been processed and organized so it means something."}
],
"apply": "Pick three devices you use every day (for example your phone, a smart TV and a printer). For each, list one input, the processing it does, one output and where it stores data. Then name one device that does both input and output, and explain why.",
"practice": [
{"task": "Classify a webcam, a speaker and a solid-state drive in the IPOS cycle.", "answer": "Webcam: input. Speaker: output. Solid-state drive: storage."},
{"task": "A user says their screen is black, but the fan is running and the keyboard lights turn on and off when they press Caps Lock. Which part of the cycle would you check first?", "answer": "Output: the computer is running and responding to input, so check the monitor, its power and its cable."},
{"task": "Turn this data into information: test scores 80, 90 and 100.", "answer": "One example: the average score was 90, and every student scored 80 or higher."}
],
"quiz": [
{"q": "A barcode scanner at a store checkout is an example of which part of the IPOS cycle?", "choices": ["Input", "Processing", "Output", "Storage"], "answer": 0, "explanation": "The scanner reads the barcode and sends that data into the computer, which makes it an input device."},
{"q": "Which part of a computer loses its contents when the power is turned off?", "choices": ["Solid-state drive", "RAM", "Hard disk drive", "USB flash drive"], "answer": 1, "explanation": "RAM is volatile working memory. Drives and flash storage keep data without power."},
{"q": "Which statement describes information rather than raw data?", "choices": ["72, 75, 71", "A list of temperatures", "The week's average temperature was about 73 degrees", "A column of numbers in a file"], "answer": 2, "explanation": "Information is processed data that means something, such as an average with a label."}
],
"sources": [["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"], ["GCFGlobal: Computer basics (free)", "https://edu.gcfglobal.org/en/computerbasics/"], ["Khan Academy: Computers and the Internet", "https://www.khanacademy.org/computing/computers-and-internet"]]
},
{
"title": "Notational systems: binary, decimal, hexadecimal and octal",
"objective": "Convert numbers between binary, decimal and hexadecimal, and identify where each notational system is used in computing.",
"content": """A notational system is a way of writing numbers. People count in decimal because we have ten fingers. Computers work in binary because their circuits have two states: on or off. IT professionals also use hexadecimal and, less often, octal, because they are shorter ways to write binary. The Tech+ exam expects you to recognize each system and do simple conversions.

Decimal (base 10). Ten digits, 0 to 9. Each place is worth ten times the place to its right: ones, tens, hundreds, thousands. The number 347 means 3 hundreds + 4 tens + 7 ones.

Binary (base 2). Two digits, 0 and 1. Each digit is a bit. Each place is worth two times the place to its right. From right to left the place values are 1, 2, 4, 8, 16, 32, 64 and 128. Eight bits make a byte, so one byte can hold any value from 00000000 (0) to 11111111 (255): 256 different values.

To convert binary to decimal, add the place values that have a 1. Take 1011 0010:
- The 1s are in the 128, 32, 16 and 2 places.
- 128 + 32 + 16 + 2 = 178.

To convert decimal to binary, use the place values from the largest down. Take 75: 64 fits (75 - 64 = 11), 32 doesn't, 16 doesn't, 8 fits (11 - 8 = 3), 4 doesn't, 2 fits (3 - 2 = 1), 1 fits. Write a 1 for each place that fit: 0100 1011.

Hexadecimal (base 16). Sixteen digits: 0 to 9, then A (10), B (11), C (12), D (13), E (14) and F (15). Each hex digit stands for exactly four bits, so two hex digits describe one byte. That is why hex is everywhere in IT:
- Web colors: #FF0000 is red (FF = 255 red, 00 green, 00 blue).
- MAC addresses, the hardware addresses of network cards, are written in hex, such as 3C:52:82:1A:7F:04.
- IPv6 addresses are written in hex groups.
- Memory addresses and error codes are often shown in hex.
Hex numbers are often marked with 0x in front (0x2F) or an h after (2Fh), so they aren't confused with decimal.

To convert hex to decimal, multiply each digit by its place value (1, 16, 256...). 0x2F = 2 x 16 + 15 = 47. To convert hex to binary, write each hex digit as four bits: 2 = 0010 and F = 1111, so 0x2F = 0010 1111. Check: 32 + 15 = 47.

Octal (base 8). Digits 0 to 7, and each octal digit stands for three bits. You see octal mostly in Linux file permissions: chmod 755 gives the owner 7 (read, write and execute: 4 + 2 + 1) and everyone else 5 (read and execute: 4 + 1).

How to tell them apart on a test. Look for clues: a number made only of 0s and 1s, often in groups of four or eight, is probably binary. Letters A to F mean hex. A leading 0x means hex. Digits 8 or 9 rule out octal and binary.

Why it matters. You won't convert numbers by hand every day at work, but you will read hex MAC addresses, choose colors by hex code, set Linux permissions in octal, and understand why a byte holds 256 values. That last fact explains a lot: why a classic IPv4 address part runs from 0 to 255, why 8-bit color has 256 levels, and why storage is counted in bytes.""",
"example": """Show me: converting one value three ways.

Convert decimal 200 to binary and hex.

Binary: start at 128. 200 - 128 = 72 (1). 64 fits: 72 - 64 = 8 (1). 32 no (0). 16 no (0). 8 fits: 8 - 8 = 0 (1). 4 no (0), 2 no (0), 1 no (0). Result: 1100 1000.

Hex: split the bits into groups of four. 1100 = 12 = C. 1000 = 8. Result: 0xC8.

Check: C x 16 + 8 = 192 + 8 = 200. All three forms are the same number.""",
"terms": [
{"t": "Bit", "d": "A single binary digit, 0 or 1."},
{"t": "Byte", "d": "Eight bits; can hold 256 different values (0 to 255)."},
{"t": "Binary", "d": "Base 2: the number system computers use internally."},
{"t": "Hexadecimal", "d": "Base 16, using 0 to 9 and A to F; one hex digit equals four bits."},
{"t": "Octal", "d": "Base 8, using 0 to 7; one octal digit equals three bits."},
{"t": "Nibble", "d": "Four bits, or half a byte; one hex digit."}
],
"apply": "Write your age and the day of the month you were born in decimal, binary and hex. Then open any color picker (in a word processor, image editor or web search for 'color picker') and find the hex code for your favorite color. Write how much red, green and blue it has in decimal.",
"practice": [
{"task": "Convert binary 0110 0100 to decimal.", "answer": "64 + 32 + 4 = 100."},
{"task": "Convert hex 0x1A to decimal and to binary.", "answer": "1 x 16 + 10 = 26. Binary: 0001 1010."},
{"task": "What does chmod 644 give the owner of a Linux file?", "answer": "6 = 4 + 2: read and write. The group and others get 4: read only."}
],
"quiz": [
{"q": "What is binary 1111 1111 in decimal?", "choices": ["128", "255", "256", "1,111"], "answer": 1, "explanation": "128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255, the largest value one byte can hold."},
{"q": "Which notational system uses the digits 0 to 9 and the letters A to F?", "choices": ["Binary", "Octal", "Decimal", "Hexadecimal"], "answer": 3, "explanation": "Hexadecimal is base 16, so it needs six extra symbols, A to F, for the values 10 to 15."},
{"q": "How many bits does one hexadecimal digit represent?", "choices": ["Two", "Three", "Four", "Eight"], "answer": 2, "explanation": "Sixteen values need four bits (2 x 2 x 2 x 2 = 16). Octal digits use three bits."}
],
"sources": [["Khan Academy: Bits and binary numbers", "https://www.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:digital-information"], ["MDN Web Docs: CSS hex colors", "https://developer.mozilla.org/en-US/docs/Web/CSS/hex-color"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "Units of measure: bits, bytes, speed and throughput",
"objective": "Compare units of storage, throughput and processing speed, and calculate simple transfer times by converting between bits and bytes.",
"content": """Tech specs are full of units: a 512 GB drive, a 1 Gbps internet plan, a 3.2 GHz processor. Each measures something different. Mixing them up is one of the most common mistakes on the Tech+ exam and in real buying decisions.

Storage units measure how much data can be kept. They are counted in bytes (capital B):
- Kilobyte (KB): about one thousand bytes. A short plain-text email.
- Megabyte (MB): about one million bytes. A photo from a phone is usually a few MB.
- Gigabyte (GB): about one billion bytes. A movie download may be a few GB.
- Terabyte (TB): about one trillion bytes. Common size for an external backup drive.
- Petabyte (PB): about one thousand terabytes. Data center scale.

Each step up is 1,000 times bigger in the decimal (SI) system that drive makers use. Operating systems often count in powers of two, where each step is 1,024 times bigger. The official names for the binary units are kibibyte (KiB), mebibyte (MiB), gibibyte (GiB) and tebibyte (TiB). This is why a new "1 TB" drive shows up as about 931 GB in Windows: 1,000,000,000,000 bytes divided by 1,024 three times is about 931. Nothing is missing; the two systems count differently.

Throughput units measure how fast data moves over a connection. They are counted in bits per second (lowercase b):
- Kbps: thousands of bits per second.
- Mbps: millions of bits per second. Typical home internet plans are sold in Mbps.
- Gbps: billions of bits per second. Fiber plans and wired office networks often run at 1 Gbps or more.
- Tbps: trillions, used for internet backbones.

Bits versus bytes. A capital B means bytes; a lowercase b means bits. Eight bits make one byte. To estimate a download time, convert the file size to bits (multiply bytes by 8) or the speed to bytes (divide bits by 8). A 100 Mbps connection moves at most about 12.5 MB per second. Real downloads are a bit slower because of network overhead and other traffic.

Processing speed is measured in hertz (Hz): cycles per second. Modern CPUs run in gigahertz (GHz), billions of cycles per second. Clock speed is only part of performance. The number of cores (separate processing units on one chip), the amount of cache, and the design of the processor all matter, so a newer 3.0 GHz CPU can beat an older 3.5 GHz one. Hertz is also used for screen refresh rates (a 60 Hz or 144 Hz monitor redraws the image that many times per second) and for Wi-Fi bands (2.4 GHz, 5 GHz and 6 GHz), where it describes the radio frequency, not a speed.

Other units you will see:
- Pixels and resolution: 1920 x 1080 (Full HD) or 3840 x 2160 (4K) describe screen detail.
- Watts (W): power use or power supply capacity.
- Milliseconds (ms): latency, the delay before data starts to arrive. Lower is better for video calls and games.

Reading a spec sheet. When you compare devices, put each number with its unit and ask what it measures. RAM and storage are in GB or TB. Network and internet speeds are in Mbps or Gbps. CPU speed is in GHz. A laptop with "16 GB RAM, 512 GB SSD, 1 Gbps Ethernet, 3.4 GHz" lists working memory, storage, wired network speed and clock speed: four different things.""",
"example": """Show me: how long will this download take?

Aisha needs to download a 6 GB video project on a 200 Mbps connection.

Step 1: convert the file to bits. 6 GB x 8 = 48 gigabits, or 48,000 megabits.
Step 2: divide by the speed. 48,000 Mb / 200 Mbps = 240 seconds.
Step 3: convert to minutes. 240 / 60 = 4 minutes, at best.

She tells her manager "about four or five minutes," leaving room for overhead and other traffic on the network.""",
"terms": [
{"t": "Throughput", "d": "The amount of data actually moved over a connection per second."},
{"t": "Bandwidth", "d": "The maximum data rate a connection can carry."},
{"t": "Latency", "d": "The delay before data starts to arrive, measured in milliseconds."},
{"t": "Gigahertz (GHz)", "d": "Billions of cycles per second; used for CPU clock speed and radio frequencies."},
{"t": "Mbps", "d": "Megabits per second: a unit of network speed."},
{"t": "Gibibyte (GiB)", "d": "2 to the 30th power bytes (1,073,741,824 bytes); the binary unit near a gigabyte."}
],
"apply": "Look up the specs of a phone, laptop or game console you own or want. Write each spec with its unit and label it storage, memory, processing speed, network speed, display or power. Then run a free internet speed test and estimate how long a 2 GB file would take to download at your result.",
"practice": [
{"task": "How many megabytes per second is a 400 Mbps connection, at most?", "answer": "400 / 8 = 50 MB per second."},
{"task": "Which is larger: 2,000 MB or 1.5 GB?", "answer": "2,000 MB is about 2 GB, so it is larger than 1.5 GB."},
{"task": "A spec says 'Wi-Fi 6, 5 GHz.' Does 5 GHz describe speed?", "answer": "No. It is the radio frequency band. Speed is given in Mbps or Gbps."}
],
"quiz": [
{"q": "An internet plan is advertised at 300 Mbps. Which unit is that?", "choices": ["Megabytes per second", "Megabits per second", "Megahertz", "Megabytes of storage"], "answer": 1, "explanation": "A lowercase b means bits; network speeds are sold in bits per second."},
{"q": "Which unit would you use to describe the capacity of a solid-state drive?", "choices": ["GHz", "Mbps", "TB", "ms"], "answer": 2, "explanation": "Storage capacity is measured in bytes, such as GB or TB."},
{"q": "Why does a new 1 TB drive show as about 931 GB in some operating systems?", "choices": ["The drive was sold with missing space", "The OS counts in powers of 1,024 while the maker counts in 1,000", "Formatting erases most of the drive", "Drives lose space every year they are used"], "answer": 1, "explanation": "Drive makers use decimal units; many operating systems display binary units. The bytes are all there."}
],
"sources": [["NIST: Prefixes for binary multiples", "https://physics.nist.gov/cuu/Units/binary.html"], ["FCC: Broadband speed guide", "https://www.fcc.gov/consumers/guides/broadband-speed-guide"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "The troubleshooting methodology",
"objective": "Apply the CompTIA-style troubleshooting steps in order to a technology problem, and explain why each step, including documentation, matters.",
"content": """Good technicians are not people who know every answer. They are people who follow a method, so they find the answer even for problems they have never seen. CompTIA exams, including Tech+ and A+, teach the same troubleshooting methodology. Learn the steps in order; exam questions often ask "What should the technician do next?"

The steps:
1. Identify the problem. Gather information from the user and the system. Ask questions: What exactly happens? When did it start? What changed recently (a new update, a new device, a move)? Can you reproduce it? Look at error messages and logs. Identify the symptoms, and if there are several problems, handle them one at a time. Back up data before you make changes, when you can.
2. Research the knowledge base and the internet, if applicable. Many problems are known. Check the organization's knowledge base, the vendor's support site and reliable forums for the error message.
3. Establish a theory of probable cause. Question the obvious first: Is it plugged in? Is it turned on? Is the right input selected on the monitor? Start simple and work toward the complex. Some technicians work from the top of the system down (application first), some from the bottom up (power and cables first); either is fine if you are systematic.
4. Test the theory to determine the cause. Try a quick test that proves or disproves your theory, such as swapping a cable or testing the device on another computer. If the theory is confirmed, move on. If not, go back and establish a new theory, or escalate to someone with more experience or access.
5. Establish a plan of action to resolve the problem and implement the solution. Think about side effects: will the fix need a restart, interrupt other users, or require approval under the organization's change process? Then make the fix, or escalate if it is beyond your role.
6. Verify full system functionality and, if applicable, implement preventive measures. Make sure the original problem is gone and that nothing else broke. Ask the user to test. Then prevent a repeat: update software, label a cable, train the user.
7. Document findings, actions and outcomes. Record the problem, the cause, what you did and the result in the ticketing system or knowledge base. Documentation helps the next technician, shows patterns over time and protects you if questions come up later.

Common exam traps:
- Jumping to a fix before identifying the problem or testing a theory.
- Making several changes at once. If you change three things and the problem goes away, you don't know which change fixed it.
- Forgetting to verify full functionality.
- Skipping documentation. On CompTIA exams, documentation is the last step and it is never optional.

Soft skills are part of troubleshooting. Listen without interrupting, repeat the problem back to confirm you understood it, avoid jargon with non-technical users, and set expectations about how long a fix may take. A calm, respectful technician gets better information, and better information leads to faster fixes.

Escalation is not failure. Every help desk has levels. If a problem needs administrator rights, a vendor, or a specialist you aren't, escalating with good notes is the professional move. The documentation you have done so far makes the next person faster.""",
"example": """Show me: the method on a real ticket.

A teacher reports: "The classroom projector shows 'No signal.'"

1. Identify: Mr. Reyes says it worked yesterday. Today he plugged in a new laptop. Other rooms are fine.
2. Research: the school's knowledge base has an article on new laptops and projectors.
3. Theory: the new laptop isn't sending video to an external display (question the obvious).
4. Test: Mr. Reyes presses the display key (Windows + P) and chooses Duplicate. The picture appears. Theory confirmed.
5. Plan and implement: set the laptop to remember Duplicate for this display.
6. Verify: the video plays with sound; he can switch slides. Preventive measure: add a one-line note to the projector's label.
7. Document: the ticket records the symptom, cause (display mode), fix and the label added.""",
"terms": [
{"t": "Troubleshooting methodology", "d": "A step-by-step process for finding and fixing the cause of a problem."},
{"t": "Theory of probable cause", "d": "Your best explanation of what is causing the problem, to be tested."},
{"t": "Escalate", "d": "Pass a problem to someone with more expertise, access or authority."},
{"t": "Knowledge base", "d": "A searchable collection of known problems and solutions."},
{"t": "Preventive measure", "d": "An action that stops the same problem from happening again."},
{"t": "Ticket", "d": "A record in a help-desk system that tracks a problem from report to resolution."}
],
"apply": "Think of a technology problem you or a family member had (Wi-Fi drops, a printer won't print, a phone won't charge). Write it up as a seven-step ticket: what you would ask, where you would research, your theory, your test, the fix, how you'd verify it, and the documentation note.",
"practice": [
{"task": "A technician has just confirmed that a bad cable caused a printer failure. What comes next?", "answer": "Establish a plan of action and implement the solution (replace the cable), then verify full functionality and document."},
{"task": "Why should you change only one thing at a time?", "answer": "So you know which change fixed the problem, and you don't add new problems you can't trace."},
{"task": "Name two questions to ask a user when identifying a problem.", "answer": "Any two of: When did it start? What changed recently? Can you show me? Does it happen every time? Is anyone else affected?"}
],
"quiz": [
{"q": "According to the CompTIA troubleshooting methodology, what is the last step?", "choices": ["Verify full system functionality", "Document findings, actions and outcomes", "Implement the solution", "Establish a theory of probable cause"], "answer": 1, "explanation": "Documentation comes last, after the fix is verified."},
{"q": "A technician tests a theory and it turns out to be wrong. What should the technician do next?", "choices": ["Document the problem as solved", "Replace the computer", "Establish a new theory or escalate", "Implement the original plan anyway"], "answer": 2, "explanation": "If the theory is not confirmed, form a new theory or escalate the problem."},
{"q": "Which action belongs in the 'identify the problem' step?", "choices": ["Ask the user what changed recently", "Replace the hard drive", "Update the knowledge base article", "Reinstall the operating system"], "answer": 0, "explanation": "Identifying the problem means gathering information, including recent changes."}
],
"sources": [["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"], ["CompTIA: A+ certification (same troubleshooting method)", "https://www.comptia.org/en-us/certifications/a/"], ["GCFGlobal: Basic troubleshooting techniques", "https://edu.gcfglobal.org/en/computerbasics/basic-troubleshooting-techniques/1/"]]
},
{
"title": "Tech careers, certifications and the Tech+ exam",
"objective": "Describe the Tech+ exam format and domains, compare common entry-level tech career paths, and create a personal study and certification plan.",
"content": """You don't need a computer science degree to start a technology career. Many people start with an entry-level certification, a help-desk or support job, and then grow into networking, cybersecurity, cloud, data or software. This lesson shows how the pieces fit, what the Tech+ exam looks like, and how to plan your next steps.

What Tech+ is. CompTIA Tech+ (exam code FC0-U71) is CompTIA's entry-level exam for people who are new to IT or want to confirm their basic knowledge. It replaced the older IT Fundamentals+ (ITF+) exam. According to the exam details published by CompTIA and widely reproduced by training providers, it has a maximum of 70 questions in 60 minutes, and a passing score of 650 on a scale of 100 to 900. The six domains and their weights are:
- IT concepts and terminology: 13 percent
- Infrastructure: 24 percent
- Applications and software: 18 percent
- Software development concepts: 13 percent
- Data and database fundamentals: 13 percent
- Security: 19 percent

Exam details, prices and versions change. Before you register, check the exam page and the official exam objectives PDF on comptia.org, and book the exam only through CompTIA or its official testing partner. McLearn is not affiliated with CompTIA, does not sell vouchers, and its practice scores are estimates, not official scores.

How this course maps to the exam. Unit 1 covers IT concepts and terminology; Units 2 and 3 cover infrastructure (devices, hardware, networking, internet and cloud); Unit 4 covers applications and software; Unit 5 covers software development; Unit 6 covers data and databases; Unit 7 covers security. The timed practice exam has 70 questions in 60 minutes, weighted like the official domains.

Where Tech+ leads. Tech+ is a starting point. Common paths after it:
- IT support and help desk: CompTIA A+ is the usual next certification. Jobs include help-desk technician, desktop support and field technician.
- Networking: CompTIA Network+, then vendor certifications.
- Cybersecurity: CompTIA Security+ is a common first security certification.
- Cloud: AWS Certified Cloud Practitioner or Microsoft Azure Fundamentals (AZ-900).
- Data: data analytics certificates, SQL skills and tools like spreadsheets and dashboards.
- Software and AI: programming certificates and portfolios of real projects.

What the job market looks like. The U.S. Bureau of Labor Statistics (BLS) reports a median pay of about $62,890 a year for computer support specialists in May 2025, and projects a small decline (about 3 percent) in that occupation from 2025 to 2035, while many openings still come from people changing jobs or retiring. Pay and demand vary a lot by place, industry and specialty. Check the BLS Occupational Outlook Handbook and your state's labor market site for current numbers where you live.

Building experience while you study. Employers look for proof that you can do the work:
- Set up and document a home lab: an old laptop, a free Linux distribution, a home router you configure.
- Help family, a church, a school or a small business with tech, and keep notes on what you fixed.
- Build a simple portfolio: a few troubleshooting write-ups, a small program, a spreadsheet dashboard.
- Practice customer service. Help-desk work is half technology and half people.

A study plan that works. Study a little most days rather than cramming. After each unit, take the unit mastery check. Use the practice questions to find your weak domains, then reread those lessons. When you score well on full timed practice exams more than once, you are close to ready.""",
"example": """Show me: a 10-week Tech+ plan.

Jordan works full time and can study about four hours a week.

Weeks 1-2: Unit 1 and Unit 2, with a quick check after every lesson.
Weeks 3-4: Unit 3 (networking, internet and cloud). Jordan sets up a guest Wi-Fi network at home as practice.
Week 5: Unit 4 (applications and software).
Week 6: Unit 5 (software development). Jordan writes a ten-line program in a free online editor.
Week 7: Unit 6 (data). Jordan builds a small spreadsheet table and practices SQL in a free sandbox.
Week 8: Unit 7 (security). Jordan turns on multifactor authentication on every important account.
Week 9: Two full timed practice exams; review every missed question and its why-not reasons.
Week 10: Reread the weakest domain, one more practice exam, then register for the real exam on CompTIA's site.""",
"terms": [
{"t": "Certification", "d": "A credential from an organization showing you passed its exam; issued only by that organization."},
{"t": "Exam objectives", "d": "The official list of domains and topics an exam covers."},
{"t": "Domain", "d": "A major topic area of an exam, with a share of the questions."},
{"t": "Scaled score", "d": "A score converted to a fixed range (for Tech+, 100 to 900) so different exam forms compare fairly."},
{"t": "Home lab", "d": "Equipment and software you set up yourself to practice IT skills."},
{"t": "Help desk", "d": "The first-level support team that answers users' technology problems."}
],
"apply": "Write your own certification plan: the first certification you'll prepare for, your target exam month, the hours per week you can study, and two ways you'll build hands-on experience. Then look up the computer support specialist page in the BLS Occupational Outlook Handbook and note the pay and outlook for your state or the nation.",
"practice": [
{"task": "Which Tech+ domain carries the most weight?", "answer": "Infrastructure, at 24 percent."},
{"task": "Name the certification most people take after Tech+ for an IT support career.", "answer": "CompTIA A+."},
{"task": "Where should you check the current exam details and book the exam?", "answer": "On CompTIA's own website (the exam page and official exam objectives), through CompTIA or its official testing partner."}
],
"quiz": [
{"q": "Which statement about McLearn's Tech+ course is accurate?", "choices": ["Finishing it awards the CompTIA Tech+ certification", "It is independent preparation; only CompTIA's exam awards the certification", "It is the official CompTIA training program", "Its practice scores are official CompTIA scores"], "answer": 1, "explanation": "McLearn is independent and not affiliated with CompTIA. The certification comes only from passing CompTIA's exam."},
{"q": "Which two Tech+ domains together make up the largest share of the exam?", "choices": ["Infrastructure and security", "Software development and data", "IT concepts and data", "Applications and IT concepts"], "answer": 0, "explanation": "Infrastructure (24 percent) and security (19 percent) together are 43 percent."},
{"q": "What is a good way to build hands-on experience while studying for an entry-level IT certification?", "choices": ["Wait until you are hired to touch any equipment", "Set up a home lab and document what you configure and fix", "Memorize practice answers without the explanations", "Skip the security domain"], "answer": 1, "explanation": "Home labs and documented help for real people show employers you can do the work."}
],
"sources": [["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"], ["BLS Occupational Outlook Handbook: Computer support specialists", "https://www.bls.gov/ooh/computer-and-information-technology/computer-support-specialists.htm"], ["CareerOneStop (U.S. Department of Labor): Certification finder", "https://www.careeronestop.org/Toolkit/Training/find-certifications.aspx"]]
}
]
}
