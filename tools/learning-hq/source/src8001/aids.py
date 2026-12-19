# Per-unit study aids for Computer and IT Fundamentals (Tech+ prep). Memory anchors are McLearn study devices, not official terms.
AIDS = [
{"unit": 1, "table": {"title": "Numbers, units and the troubleshooting steps", "head": ["Item", "What to remember"], "rows": [
  ["Binary place values", "128, 64, 32, 16, 8, 4, 2, 1 (one byte = 0 to 255)"], ["Hexadecimal", "0-9 then A-F (10-15); one hex digit = 4 bits; 0xFF = 255"],
  ["Octal", "0-7; one digit = 3 bits; Linux chmod 755"], ["B versus b", "B = bytes (storage); b = bits (network speed); 8 bits = 1 byte"],
  ["Storage ladder", "KB, MB, GB, TB, PB (each about 1,000 times the last)"], ["Speed units", "GHz = CPU clock; Mbps/Gbps = throughput; ms = latency"],
  ["Troubleshooting", "Identify, research, theory, test, plan and implement, verify and prevent, document"]]},
 "anchors": [["Big B is for Bytes", "Capital B means bytes (storage); lowercase b means bits (network speed)."], ["Divide by 8 for the download", "Turn Mbps into MB per second by dividing by 8."], ["Document last, always", "Documentation is the final troubleshooting step on CompTIA exams."]],
 "videos": ["binary to decimal conversion explained", "hexadecimal numbers explained for beginners", "CompTIA troubleshooting methodology steps"]},
{"unit": 2, "table": {"title": "Hardware at a glance", "head": ["Part or term", "Job", "Exam clue"], "rows": [
  ["CPU", "Runs instructions", "Cores, GHz; x64 or ARM"], ["RAM", "Short-term working memory", "Volatile; more RAM helps many open apps"],
  ["SSD / NVMe", "Fast storage with no moving parts", "Best for the OS drive"], ["HDD", "Magnetic spinning storage", "Cheapest per GB for archives"],
  ["UEFI", "Firmware that starts the PC", "POST, Secure Boot"], ["PSU", "Turns AC into DC", "Too few watts causes shutdowns under load"],
  ["HDMI / DisplayPort", "Digital video", "HDMI also carries audio"], ["RJ45", "Ethernet jack", "RJ11 is the smaller phone jack"]]},
 "anchors": [["Memory forgets, storage remembers", "RAM is cleared at power-off; drives keep data."], ["RAID is not a backup", "Mirroring copies deletions and ransomware too."], ["Driver from the maker", "Get drivers only from the device maker or the OS update service."]],
 "videos": ["inside a computer components explained", "SSD vs HDD vs NVMe explained", "computer ports and connectors explained"]},
{"unit": 3, "table": {"title": "Networking quick reference", "head": ["Term", "Meaning or value"], "rows": [
  ["Router / switch / AP", "Between networks / within a LAN / wireless onto wired"], ["IPv4 / IPv6", "32-bit dotted decimal / 128-bit hexadecimal groups"],
  ["169.254.x.x", "APIPA: no address from DHCP"], ["DHCP / DNS", "Hands out addresses / turns names into IP addresses"],
  ["Ports", "22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS, 3389 RDP"], ["Wi-Fi", "802.11ax = Wi-Fi 6; 2.4 GHz farther, 5/6 GHz faster"],
  ["Secure SOHO", "New admin password, firmware, WPA3, no WPS, guest network"], ["Cloud models", "IaaS (you manage most), PaaS, SaaS (you manage least)"]]},
 "anchors": [["DNS is the phone book", "Names in, IP addresses out."], ["One-six-nine means no DHCP", "A 169.254 address means the device never got a DHCP lease."], ["SaaS: Software, all set", "In SaaS the provider runs everything; in IaaS you manage the most."]],
 "videos": ["how DNS works explained simply", "DHCP explained for beginners", "IaaS PaaS SaaS explained"]},
{"unit": 4, "table": {"title": "Software and file systems", "head": ["Item", "Key fact"], "rows": [
  ["NTFS", "Windows system drives; permissions and encryption"], ["FAT32", "Very compatible; single files under 4 GB"],
  ["exFAT", "Flash drives shared by Windows and Mac; large files"], ["ext4 / APFS", "Linux / Apple"],
  ["Concurrent license", "Limits how many people use it at once"], ["Three-tier app", "Presentation, logic, data"],
  ["Cache / cookies", "Stored page copies / small site data files"], ["Private browsing", "Nothing saved on the device; not anonymous"]]},
 "anchors": [["The last extension wins", "report.pdf.exe is a program, not a PDF."], ["FAT32 can't carry four", "No single file of 4 GB or more on FAT32."], ["HTTPS means private, not honest", "Encryption doesn't prove a site is trustworthy."]],
 "videos": ["NTFS vs FAT32 vs exFAT explained", "software license types explained", "how to clear browser cache and cookies"]},
{"unit": 5, "table": {"title": "Programming building blocks", "head": ["Concept", "Example"], "rows": [
  ["Compiled", "C, C++, Rust, Go"], ["Interpreted / scripting", "Python, JavaScript / PowerShell, Bash"], ["Markup / query", "HTML, XML / SQL"],
  ["Data types", "int 42, float 3.5, char 'A', string \"Hi\", Boolean true"], ["Array index", "Starts at 0: colors[0] is the first item"],
  ["Branch / loop", "IF/ELSE / FOR, WHILE"], ["Flowchart shapes", "Oval start/end, rectangle process, diamond decision, parallelogram input/output"],
  ["Object", "Properties describe; methods do"]]},
 "anchors": [["HTML marks up, it doesn't think", "Markup structures content; it has no logic."], ["Zero comes first", "Most arrays start at index 0."], ["Diamonds decide", "A decision in a flowchart is a diamond."]],
 "videos": ["compiled vs interpreted languages explained", "variables and data types for beginners", "flowcharts and pseudocode explained"]},
{"unit": 6, "table": {"title": "Data and databases", "head": ["Term", "Meaning"], "rows": [
  ["Structured / semi / unstructured", "Tables / JSON, XML, email / photos, video, documents"], ["Record / field", "Row / column"],
  ["Primary key / foreign key", "Unique ID in a table / link to another table's key"], ["DDL", "CREATE, ALTER, DROP (structure)"],
  ["DML", "SELECT, INSERT, UPDATE, DELETE (data)"], ["Incremental / differential", "Since last backup / since last full backup"],
  ["3-2-1", "Three copies, two media, one off-site"]]},
 "anchors": [["WHERE before you delete", "UPDATE or DELETE with no WHERE changes every row."], ["Incremental needs them all", "Restore the full backup plus every incremental after it."], ["Primary is unique, foreign points home", "A foreign key points to another table's primary key."]],
 "videos": ["relational database primary key foreign key explained", "SQL SELECT tutorial for beginners", "full incremental differential backup explained"]},
{"unit": 7, "table": {"title": "Security essentials", "head": ["Term", "Meaning"], "rows": [
  ["CIA triad", "Confidentiality, integrity, availability"], ["Worm / trojan / ransomware", "Spreads itself / disguised as useful / encrypts and demands payment"],
  ["Phishing / smishing / vishing", "Email / text / voice call"], ["AAA", "Authentication (who), authorization (what), accounting (logs)"],
  ["MFA", "Two or more different factor types"], ["NIST passwords", "15+ characters alone, unique, no forced rotation"],
  ["At rest / in transit", "BitLocker, FileVault / HTTPS, VPN, WPA3"], ["Hashing", "One-way fingerprint; not reversible"]]},
 "anchors": [["Stop, verify, report", "Check any urgent request through a channel you already trust, then report it."], ["Know, have, are", "Real MFA mixes factor types: something you know, have or are."], ["Patch fast, back up often", "Updates close known holes; tested backups beat ransomware."]],
 "videos": ["CIA triad explained cybersecurity basics", "how to spot a phishing email", "multifactor authentication explained"]},
]
