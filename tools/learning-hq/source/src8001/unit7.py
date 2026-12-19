UNIT = {
"title": "Security",
"summary": "The goals of security (confidentiality, integrity and availability) and the malware that threatens them; social engineering and how to spot it; authentication, authorization and accounting, strong passwords, password managers and multifactor authentication; hardening devices with updates, antivirus, firewalls and least privilege; and encryption, privacy and safe use of networks.",
"lessons": [
{
"title": "Security basics: the CIA triad and common threats",
"objective": "Explain confidentiality, integrity and availability, and identify common malware types (virus, worm, trojan, ransomware, spyware, keylogger, rootkit, adware) by their behavior.",
"content": """Security is the second-largest Tech+ domain, and it is part of every IT job. Every security decision protects one or more of three goals, called the CIA triad.

The CIA triad:
- Confidentiality: only authorized people can see the data. Threatened by data breaches, stolen passwords, shoulder surfing and lost laptops. Protected by access controls, encryption and training.
- Integrity: data is accurate and hasn't been changed without permission. Threatened by tampering, malware and mistakes. Protected by permissions, hashing (a fingerprint that changes if data changes), digital signatures, logs and backups.
- Availability: systems and data are there when authorized users need them. Threatened by hardware failure, power outages, ransomware and denial-of-service (DoS) attacks that flood a service with traffic. Protected by backups, redundancy, power protection and patching.
A useful exam habit: when a question describes an attack, ask which of the three it harms. Ransomware that locks files harms availability (and often confidentiality, when attackers also steal and threaten to leak data).

Threats, vulnerabilities and risk. A vulnerability is a weakness, such as an unpatched program or a weak password. A threat is something that could exploit it, such as an attacker or malware. Risk combines how likely an attack is and how much harm it would do. Security work reduces risk; it can never make it zero.

Malware (malicious software). Know these types by how they behave:
- Virus: attaches to a file or program and spreads when that file is opened or shared. Needs a person to run it.
- Worm: spreads by itself across networks by exploiting vulnerabilities, without anyone opening a file.
- Trojan (Trojan horse): pretends to be useful software (a free game, a fake update, a cracked app) but carries a harmful payload, such as a backdoor for remote control.
- Ransomware: encrypts files or locks systems and demands payment. CISA and the FBI advise against paying; paying doesn't guarantee recovery and funds more attacks. Tested offline backups are the best defense.
- Spyware: secretly watches what you do and collects information.
- Keylogger: records keystrokes to steal passwords and messages. Can be software or a small hardware device plugged in between a keyboard and a computer.
- Adware: floods the user with ads and may change browser settings; often bundled with free downloads.
- Rootkit: hides deep in the operating system (or firmware) to give attackers hidden control and conceal other malware. Hard to detect and often requires wiping and reinstalling.
- Botnet: a network of infected devices (bots) controlled by an attacker, often used for denial-of-service attacks or spam. Unsecured IoT devices often end up in botnets.
- Cryptominer (cryptojacking): uses your device's power to mine cryptocurrency for the attacker, slowing the device.

How malware gets in: email attachments and links, malicious or hacked websites, fake downloads and pirated software, infected USB drives, unpatched software, and weak or stolen passwords.

Signs of infection: a suddenly slow computer, constant pop-ups, a changed browser homepage, new toolbars or programs you didn't install, antivirus turned off by itself, files renamed with strange extensions or a ransom note, friends receiving messages you didn't send, and unusual network activity.

What to do if you suspect malware, at work: disconnect the device from the network (unplug Ethernet, turn off Wi-Fi) to stop the spread, don't keep using it, and report it to IT or security right away. Technicians then scan with updated anti-malware tools, remove the infection or wipe and reinstall, change passwords from a clean device, and restore data from backups.

Insider threats and physical security. Not every threat comes from outside: unhappy or careless employees can leak or damage data. Physical security, such as locked server rooms, badge access, cable locks for laptops and screens that lock automatically, protects the hardware itself.""",
"example": """Show me: naming the threat and the goal it harms.

1. A pharmacy's files are encrypted and a note demands payment: ransomware; availability (and possibly confidentiality if data was stolen).
2. A free 'PDF converter' secretly opens a backdoor: a trojan; confidentiality and integrity.
3. Malware spreads to every unpatched computer on a network overnight with no one clicking anything: a worm; availability and integrity.
4. Someone changes a student's grade in the school database: an integrity attack.
5. A website is flooded with traffic from thousands of hacked cameras: a denial-of-service attack from a botnet; availability.""",
"terms": [
{"t": "CIA triad", "d": "Confidentiality, integrity and availability: the three goals of security."},
{"t": "Vulnerability", "d": "A weakness that could be exploited, such as unpatched software."},
{"t": "Ransomware", "d": "Malware that encrypts or locks data and demands payment."},
{"t": "Trojan", "d": "Malware disguised as useful software."},
{"t": "Worm", "d": "Malware that spreads across networks by itself."},
{"t": "Rootkit", "d": "Malware that hides deep in a system to give attackers hidden control."}
],
"apply": "Read one recent alert or advisory on CISA's website (cisa.gov/news-events/cybersecurity-advisories) or the FTC's consumer alerts. Write which malware or threat it describes, which part of the CIA triad it harms, how it spreads, and two actions that would protect a home or small business.",
"practice": [
{"task": "Which malware spreads across a network without anyone opening a file?", "answer": "A worm."},
{"task": "A denial-of-service attack harms which part of the CIA triad?", "answer": "Availability."},
{"task": "What should you do first if your work computer shows a ransom note?", "answer": "Disconnect it from the network and report it to IT or security immediately."}
],
"quiz": [
{"q": "Which part of the CIA triad is harmed when an attacker changes financial records without permission?", "choices": ["Confidentiality", "Integrity", "Availability", "Authentication"], "answer": 1, "explanation": "Integrity means data is accurate and unchanged except by authorized people."},
{"q": "A free game download secretly installs a program that lets an attacker control the computer. What type of malware is this?", "choices": ["Worm", "Trojan", "Adware", "Cryptominer"], "answer": 1, "explanation": "A trojan disguises itself as something useful while carrying a harmful payload."},
{"q": "Which malware records everything a user types?", "choices": ["Keylogger", "Rootkit", "Ransomware", "Botnet"], "answer": 0, "explanation": "Keyloggers capture keystrokes to steal passwords and messages."}
],
"sources": [["CISA: Stop Ransomware", "https://www.cisa.gov/stopransomware"], ["NIST: Cybersecurity Framework 2.0", "https://www.nist.gov/cyberframework"], ["FTC: Malware: how to protect against, detect and remove it", "https://consumer.ftc.gov/articles/malware-how-protect-against-detect-and-remove-it"]]
},
{
"title": "Social engineering and safe behavior",
"objective": "Recognize social engineering attacks (phishing, spear phishing, vishing, smishing, pretexting, impersonation, shoulder surfing, tailgating and dumpster diving) and respond to them safely.",
"content": """Many successful attacks don't break technology; they trick people. Social engineering is manipulating people into giving up information, money or access. Attackers use pressure, fear, curiosity, helpfulness and trust. Because technology defenses are strong, people are often the easiest way in, which is why awareness training is part of every security program.

Digital social engineering:
- Phishing: fake emails that look like they come from a trusted source (a bank, a delivery company, your school's IT team) and try to get you to click a link, open an attachment, enter a password or send money.
- Spear phishing: phishing aimed at a specific person, using details about them (their boss's name, a real project) to seem believable.
- Whaling: spear phishing aimed at executives or other high-value targets.
- Business email compromise (BEC): an attacker poses as an executive or vendor and asks staff to wire money, buy gift cards or change payment details.
- Smishing: phishing by text message ("Your package is held. Pay the $1.99 fee here").
- Vishing: phishing by voice call, often posing as tech support, a bank, a government agency or a relative in trouble. Attackers can fake caller ID, and AI tools can now imitate real voices.
- Pharming and fake websites: sending people to look-alike sites that capture logins.
- QR code phishing ("quishing"): malicious QR codes on flyers, parking meters or emails.

In-person social engineering:
- Pretexting: inventing a believable story ("I'm from the copier company, here to fix the printer") to get access or information.
- Impersonation: pretending to be a coworker, delivery driver, inspector or IT staff.
- Tailgating and piggybacking: following an authorized person through a secure door. Tailgating happens without their knowledge; piggybacking is when they knowingly let the person in, often to be polite.
- Shoulder surfing: watching someone type a password or PIN, or read a screen. Privacy screens and awareness help.
- Dumpster diving: searching trash for documents, notes and old devices with useful information. Shred papers and wipe devices.
- Baiting: leaving infected USB drives where people will find and plug them in.

Red flags that something is social engineering:
- Urgency or threats: "Your account will be closed in 24 hours."
- Requests for passwords, codes or payment, especially gift cards, wire transfers or cryptocurrency. Real IT staff and banks won't ask for your password or a multifactor code.
- A sender address or link domain that doesn't match the real organization (check the domain carefully, as in Unit 4).
- Unexpected attachments, especially .zip, .exe, .html or macro-enabled Office files.
- Requests that skip normal procedures: "Don't tell anyone, just do it now."
- Offers too good to be true, and poor fit with what you expected.

Safe responses:
- Stop and verify through a different, trusted channel: call the person at a number you already have, or type the company's real website address yourself. Don't use the phone number or link in the suspicious message.
- Don't click, reply, open attachments or scan unknown QR codes when in doubt.
- Report it. At work, use the "report phishing" button or tell IT or security; quick reports protect coworkers. Consumers can report scams to the FTC at ReportFraud.ftc.gov and phishing emails to reportphishing@apwg.org.
- If you already clicked or entered a password: tell IT immediately, change the password from a different device, and turn on multifactor authentication if it isn't on.
- Challenge politely in person: ask unknown visitors to check in at the front desk, and don't hold secure doors for people without a badge.

Why training works. People who know the warning signs and feel safe reporting mistakes stop many attacks early. A culture where it's normal to say "Let me verify that" is one of the strongest defenses an organization has.""",
"example": """Show me: three messages, three responses.

1. An email from "IT Support <helpdesk@schoool-portal.com>" says: "Your mailbox is full. Log in within 2 hours or lose your email." The domain has an extra o and the message is urgent. Ms. Rivera clicks the report phishing button and deletes it.
2. A text says her package needs a $1.99 redelivery fee, with a short link. She ignores the link and checks her actual delivery app; there's no problem. Smishing.
3. A caller says he's from her bank's fraud team and needs the code just texted to her phone. A real bank won't ask for that code. She hangs up and calls the number on the back of her card. The bank confirms it was a scam: vishing.""",
"terms": [
{"t": "Social engineering", "d": "Manipulating people into revealing information, money or access."},
{"t": "Phishing", "d": "Fraudulent messages that pose as trusted sources to steal information or money."},
{"t": "Spear phishing", "d": "Phishing targeted at a specific person using details about them."},
{"t": "Smishing", "d": "Phishing by text message."},
{"t": "Vishing", "d": "Phishing by voice call."},
{"t": "Tailgating", "d": "Following an authorized person through a secure entrance without permission."}
],
"apply": "Find two suspicious messages in your email spam folder or texts (don't click anything). For each, list every red flag, identify the type of attack, and write what you would do to verify and report it. Then set up one protective habit: a family 'safe word' for emergency calls, or the report-phishing button in your email app.",
"practice": [
{"task": "A caller claiming to be from IT asks for your password to 'fix your account.' What type of attack is this, and what do you do?", "answer": "Vishing and pretexting. Refuse, hang up, and report it to IT using a known number."},
{"task": "Someone without a badge follows you through a secure door while you're on the phone. What is this called?", "answer": "Tailgating."},
{"task": "Name two red flags of a phishing email.", "answer": "Any two: urgency or threats, a mismatched sender or link domain, requests for passwords or payment, unexpected attachments, requests to skip procedures."}
],
"quiz": [
{"q": "An attacker sends a text message with a fake delivery link. What is this called?", "choices": ["Smishing", "Vishing", "Tailgating", "Dumpster diving"], "answer": 0, "explanation": "Smishing is phishing by SMS text message."},
{"q": "What is the safest way to check whether an urgent email from your 'bank' is real?", "choices": ["Click the link in the email to check", "Reply and ask if it's real", "Contact the bank using a number or website you already know", "Forward it to all your contacts"], "answer": 2, "explanation": "Verify through a separate, trusted channel, never through the suspicious message."},
{"q": "Someone watches over your shoulder as you enter your PIN. What attack is this?", "choices": ["Phishing", "Shoulder surfing", "Pretexting", "Baiting"], "answer": 1, "explanation": "Shoulder surfing means looking at someone's screen or keypad to steal information."}
],
"sources": [["CISA: Avoiding social engineering and phishing attacks", "https://www.cisa.gov/news-events/news/avoiding-social-engineering-and-phishing-attacks"], ["FTC: How to recognize and avoid phishing scams", "https://consumer.ftc.gov/articles/how-recognize-and-avoid-phishing-scams"], ["FTC: Report fraud", "https://reportfraud.ftc.gov/"]]
},
{
"title": "Authentication, authorization and accounting: passwords and MFA",
"objective": "Distinguish authentication, authorization and accounting, apply current password guidance, and set up multifactor authentication using different factor types.",
"content": """Every time you sign in, three security ideas are at work. CompTIA calls them AAA: authentication, authorization and accounting. They control who gets in, what they can do, and what they did.

AAA:
- Authentication proves who you are: a password, a fingerprint, a security key.
- Authorization decides what you're allowed to do once you're in: read a file, edit a spreadsheet, approve payments, install software. It is based on your role and permissions.
- Accounting (or auditing) records what you did: sign-in times, files opened, changes made. Logs help investigate problems and attacks.
Example: a nurse badges into the hospital system (authentication), can view only her patients' charts (authorization), and every chart she opens is logged (accounting).

Authentication factors. Factors are categories of proof:
- Something you know: a password, PIN or answer to a security question.
- Something you have: a phone with an authenticator app, a hardware security key, a smart card or badge.
- Something you are: biometrics such as fingerprint, face or voice recognition.
- Somewhere you are: location, such as being on the company network or in an allowed country.
- Something you do: behavior patterns such as typing rhythm.

Multifactor authentication (MFA) requires two or more different factor types. A password plus a code from an app is MFA; a password plus a security question is not, because both are "something you know." CISA says MFA makes people far less likely to be hacked, and recommends it on email, banking, social media and work accounts.

MFA options from strongest to weakest:
- Phishing-resistant MFA: hardware security keys and passkeys (based on the FIDO standards) can't be tricked into working on a fake site. CISA calls this the gold standard.
- Authenticator app codes or push notifications with number matching.
- Text message (SMS) codes: much better than nothing, but they can be intercepted or stolen through SIM swapping.
Never approve an MFA prompt you didn't start; a flood of unexpected prompts ("MFA fatigue") means someone has your password.

Passkeys. A passkey replaces a password with a cryptographic key stored on your device, unlocked with your face, fingerprint or PIN. There's nothing to type or steal on a fake site. Many major services now support them.

Password guidance. NIST's digital identity guidelines (SP 800-63B, Revision 4, finalized in 2025) changed old habits. Their main points:
- Length matters most. Passwords used as the only factor should be at least 15 characters; NIST allows a minimum of 8 when the password is part of MFA. Systems should allow long passwords (at least 64 characters) and spaces.
- Use passphrases: several random words are long and easier to remember ("violet tractor ocean pencil").
- No forced complexity rules (such as "must include a symbol") and no forced periodic changes. Change a password when there's evidence it was compromised.
- Check new passwords against lists of breached or common passwords.
- Don't use password hints or knowledge-based security questions.
Always: use a different password for every account, because attackers try stolen passwords on many sites (credential stuffing).

Password managers. A password manager generates and stores long, unique passwords for every account, protected by one strong master password and MFA. It also helps against phishing, because it won't fill in your password on a fake site. CISA recommends them.

Other account security ideas:
- Single sign-on (SSO): one sign-in gives access to many apps. Convenient and easier to secure, but that one account must be strongly protected with MFA.
- Account lockout after several wrong passwords slows down guessing attacks.
- Least privilege and role-based access: give users only the permissions their job needs, and use separate admin accounts for admin work.
- Remove accounts promptly when people leave an organization.""",
"example": """Show me: securing a family's accounts in one evening.

DeShawn helps his grandmother secure her accounts.
1. He installs a reputable password manager and creates a long passphrase as its master password, written on a card kept in her safe.
2. He changes her email password first (email resets every other account) to a long unique password generated by the manager.
3. He turns on MFA for her email and bank using an authenticator app on her phone, and saves the backup codes in the safe.
4. He sets up a passkey for her email, so she signs in with her fingerprint.
5. He tells her: "No one from the bank or tech support will ever ask for a code. If you get an MFA prompt you didn't start, say no and call me."
Authentication: password plus phone. Authorization: only she can see her bank account. Accounting: the bank's sign-in history shows each login.""",
"terms": [
{"t": "Authentication", "d": "Proving who you are, such as with a password or fingerprint."},
{"t": "Authorization", "d": "Deciding what an authenticated user is allowed to do."},
{"t": "Accounting", "d": "Recording what users do, such as sign-ins and changes, in logs."},
{"t": "MFA", "d": "Multifactor authentication: using two or more different types of factors."},
{"t": "Passkey", "d": "A phishing-resistant sign-in method using a cryptographic key unlocked on your device."},
{"t": "Password manager", "d": "Software that creates, stores and fills long, unique passwords."}
],
"apply": "Check your three most important accounts (email, banking, school or work). For each, write whether it has a unique password, whether MFA is on and which type, and whether it supports passkeys. Turn on MFA for at least one account that doesn't have it, and save the backup codes somewhere safe.",
"practice": [
{"task": "Is a password plus a PIN multifactor authentication?", "answer": "No. Both are something you know, so it is a single factor type."},
{"task": "A user can sign in but can't open the payroll folder. Which part of AAA is working as designed?", "answer": "Authorization: the user is authenticated but not permitted to access payroll."},
{"task": "According to NIST SP 800-63B-4, what is the minimum length for a password used as the only factor?", "answer": "15 characters."}
],
"quiz": [
{"q": "Which is an example of multifactor authentication?", "choices": ["A password and a security question", "A password and a code from an authenticator app", "Two different passwords", "A PIN and a password"], "answer": 1, "explanation": "MFA combines different factor types: something you know plus something you have."},
{"q": "What does authorization determine?", "choices": ["Who the user is", "What an authenticated user is allowed to do", "What the user did last week", "The user's password length"], "answer": 1, "explanation": "Authorization sets permissions after the user's identity is confirmed."},
{"q": "Which password practice matches current NIST guidance?", "choices": ["Force everyone to change passwords every 30 days", "Require one symbol and one number in an 8-character password", "Use long, unique passphrases and change them when compromised", "Reuse one strong password on every site"], "answer": 2, "explanation": "NIST favors length, uniqueness and breach checks over forced complexity and routine changes."}
],
"sources": [["NIST SP 800-63B-4: Digital identity guidelines, authentication", "https://pages.nist.gov/800-63-4/sp800-63b.html"], ["CISA: More than a password (multifactor authentication)", "https://www.cisa.gov/MFA"], ["CISA: Use strong passwords and a password manager", "https://www.cisa.gov/secure-our-world/use-strong-passwords"]]
},
{
"title": "Device hardening and security best practices",
"objective": "Harden a computer or mobile device by applying updates, anti-malware, firewalls, least privilege, screen locks, disabling unneeded services and secure disposal, and explain why each step reduces risk.",
"content": """Hardening means making a device harder to attack by removing weaknesses. Most successful attacks use known problems that a few good habits would have closed. Tech+ expects you to know these habits and to recommend them.

1. Keep everything updated. Install operating system, browser, app and firmware updates promptly, and turn on automatic updates. Updates (patches) fix security holes that attackers actively use. CISA keeps a public Known Exploited Vulnerabilities catalog of flaws already being attacked. Replace devices and software that have reached end of life and no longer get updates.

2. Use anti-malware protection. Keep antivirus or anti-malware software (such as Microsoft Defender, built into Windows) turned on and updated so it can recognize new threats. Modern tools also use behavior monitoring to catch suspicious activity, and many organizations use endpoint detection and response (EDR) tools that watch for attacks across every device. Never run two real-time antivirus programs at once; they conflict.

3. Turn on the firewall. A host-based firewall on each device blocks unwanted incoming connections, even on a network that is already protected. Windows, macOS and Linux all include one. Only allow the specific ports and apps that are needed.

4. Use least privilege. Do daily work in a standard user account, and use an administrator account only when needed. On Windows, User Account Control (UAC) prompts before changes that need admin rights; read the prompt before approving it. Don't give users admin rights they don't need, and remove access when people change roles or leave.

5. Lock the device. Require a password, PIN or biometric to unlock, and set the screen to lock automatically after a few minutes. Lock your screen when you step away (Windows key + L; Control + Command + Q on a Mac). On phones, use a strong passcode, not a simple swipe.

6. Change defaults and remove what you don't need. Change default passwords on every device, especially routers, cameras and IoT gadgets. Uninstall unused software, remove unused browser extensions, and disable services and features you don't use (such as remote access, file sharing or Bluetooth when not needed). Every running service is a possible way in; removing it shrinks the attack surface.

7. Encrypt the device. Turn on full-disk encryption (BitLocker or device encryption on Windows, FileVault on macOS; phones encrypt by default when a passcode is set) so a lost or stolen device doesn't expose its data.

8. Back up. Follow the 3-2-1 rule from Unit 6. Backups are the last defense against ransomware and failure.

9. Be careful with software and media. Install apps only from trusted sources, don't use pirated software, and don't plug in USB drives you found. Disable autorun of removable media.

10. Secure mobile devices. Keep the OS updated, review app permissions (location, camera, microphone, contacts), turn on "find my device" with remote wipe, and avoid unknown charging stations and Wi-Fi. Organizations use MDM to enforce these settings on work phones.

11. Protect privacy settings. Review telemetry and ad-tracking settings, location history and which apps can see your data.

12. Dispose of devices securely. Before selling, donating or recycling a computer or phone, back up what you need, sign out of accounts, and perform a factory reset or secure wipe; with encryption turned on, a reset makes the old data unreadable. Destroy drives that held highly sensitive data.

Policies and people. Organizations write these practices into an acceptable use policy (AUP) that users agree to, and support them with training. Security is a habit, not a product: the best tools fail if people disable them or click past every warning.

Following frameworks. The NIST Cybersecurity Framework 2.0 organizes security into six functions: Govern, Identify, Protect, Detect, Respond and Recover. Hardening is mostly Protect, but good security uses all six.""",
"example": """Show me: hardening a donated laptop for a student.

Ms. Carter's school receives a used Windows laptop for a student.
1. She wipes it and installs a fresh copy of Windows 11, removing anything the donor left.
2. She runs Windows Update until no updates remain, and updates the firmware from the maker's site.
3. She confirms Microsoft Defender and the firewall are on.
4. She creates a standard account for the student and keeps a separate admin account for school IT.
5. She turns on device encryption, sets a PIN and a five-minute screen lock, and turns on Find my device.
6. She removes preinstalled trial software and disables remote desktop.
7. She documents the laptop's serial number, settings and the date in the school's inventory.""",
"terms": [
{"t": "Hardening", "d": "Reducing a device's weaknesses so it is harder to attack."},
{"t": "Patch", "d": "An update that fixes a bug or security vulnerability."},
{"t": "Host-based firewall", "d": "A firewall that runs on an individual device."},
{"t": "Attack surface", "d": "All the possible ways an attacker could get into a system."},
{"t": "Full-disk encryption", "d": "Encrypting an entire drive so data is unreadable without the key, such as BitLocker or FileVault."},
{"t": "Acceptable use policy", "d": "An organization's rules for how its technology may be used."}
],
"apply": "Do a hardening check on your own computer or phone using this lesson's twelve steps. For each step, mark done, not done or not applicable. Fix at least three items that are not done (for example: turn on automatic updates, set a screen lock time, remove unused apps), and write what you changed.",
"practice": [
{"task": "Why should daily work be done in a standard account?", "answer": "If malware runs or a mistake happens, it can't make system-wide changes without admin rights."},
{"task": "Name the built-in full-disk encryption tools for Windows and macOS.", "answer": "BitLocker (or device encryption) on Windows; FileVault on macOS."},
{"task": "What should you do before donating an old phone?", "answer": "Back up what you need, sign out of accounts, and factory reset or securely wipe it."}
],
"quiz": [
{"q": "Which action reduces a computer's attack surface?", "choices": ["Disabling services and removing software that aren't needed", "Running two antivirus programs at once", "Using the same password everywhere", "Turning off automatic updates"], "answer": 0, "explanation": "Fewer running services and programs mean fewer ways in."},
{"q": "What is the main reason to install security patches quickly?", "choices": ["They fix vulnerabilities that attackers may already be exploiting", "They make the desktop look newer", "They remove the need for backups", "They give users admin rights"], "answer": 0, "explanation": "Patches close known holes; attackers target unpatched systems."},
{"q": "A laptop is stolen from a car. Which protection keeps the files on its drive unreadable?", "choices": ["A pop-up blocker", "Full-disk encryption", "A screen saver", "A larger hard drive"], "answer": 1, "explanation": "Full-disk encryption protects data at rest if the device is lost or stolen."}
],
"sources": [["CISA: Secure Our World (update software, use MFA, strong passwords, recognize phishing)", "https://www.cisa.gov/secure-our-world"], ["CISA: Known Exploited Vulnerabilities catalog", "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"], ["NIST: Cybersecurity Framework 2.0", "https://www.nist.gov/cyberframework"]]
},
{
"title": "Encryption, privacy and secure connections",
"objective": "Explain encryption at rest and in transit, symmetric and asymmetric encryption, hashing and VPNs, and apply privacy practices that protect personal information online.",
"content": """Encryption is the math that keeps data secret even if someone captures it. It protects online banking, messaging, Wi-Fi and stolen laptops. The Tech+ exam expects you to know what encryption does, where it is used and how it supports privacy.

What encryption does. Encryption scrambles readable data (plaintext) into unreadable data (ciphertext) using an algorithm and a key. Only someone with the right key can decrypt it back. Strong modern encryption, such as AES (the Advanced Encryption Standard), would take an impractical amount of time to break by guessing keys, so keys must be protected.

Data states:
- Data at rest: stored on a drive, phone, USB stick, backup or in the cloud. Protected by full-disk encryption (BitLocker, FileVault), encrypted databases and encrypted backups.
- Data in transit (in motion): moving across a network. Protected by HTTPS (using TLS), encrypted Wi-Fi (WPA2 or WPA3), VPNs, and secure protocols such as SSH and SFTP instead of Telnet and FTP.
- Data in use: being processed in memory. Harder to protect; it's an active research area.

Symmetric and asymmetric encryption:
- Symmetric encryption uses the same key to encrypt and decrypt. It's fast and used for bulk data (AES is symmetric). The challenge is sharing the key safely.
- Asymmetric encryption (public key cryptography) uses a pair of keys: a public key anyone can have, and a private key only the owner keeps. Data encrypted with the public key can only be decrypted with the private key. It solves the key-sharing problem and makes digital signatures possible, but it is slower. HTTPS uses asymmetric encryption to set up the connection and agree on a symmetric key, then uses symmetric encryption for speed.

Certificates. A digital certificate ties a public key to an identity, such as a website's domain, and is signed by a trusted certificate authority (CA). Your browser checks the certificate; a warning means it's expired, doesn't match the site, or isn't trusted.

Hashing is not encryption. A hash function turns data into a fixed-length value (a digest) that can't be reversed. The same input always gives the same hash; a tiny change gives a completely different hash. Uses: checking integrity (comparing a downloaded file's hash to the one the publisher lists), and storing passwords safely, because systems store a salted hash of your password, not the password itself. Common algorithms include the SHA-2 family, such as SHA-256; older ones such as MD5 are no longer considered secure for security uses.

Digital signatures use a private key to sign data, and anyone can check the signature with the public key. They prove who sent something and that it wasn't changed (integrity and non-repudiation). Software updates are signed so your device can trust them.

VPNs. A virtual private network creates an encrypted tunnel between your device and a VPN server. Organizations use VPNs so remote workers can safely reach internal systems. On public Wi-Fi, a trusted VPN protects your traffic from others on that network. A VPN does not make you anonymous or protect you from phishing or malware, and a VPN provider can see your traffic, so choose one you trust (your employer's or school's, when provided).

Privacy practices. Privacy is about controlling who collects and uses your personal information:
- Share less. Don't post your birth date, address, school schedule or travel plans publicly. Review social media privacy settings.
- Check app permissions and location sharing, and turn off what isn't needed.
- Read what you're agreeing to. Privacy policies say what data an app collects and shares.
- Manage cookies and tracking in your browser; consider blocking third-party cookies.
- Use secure messaging with end-to-end encryption for sensitive conversations; with end-to-end encryption, only the people in the conversation can read messages, not the service.
- Protect your identity: monitor bank and credit statements, and consider freezing your credit with the three credit bureaus (it's free in the United States).
- Be careful with AI tools: don't enter private, confidential or customer information into tools that aren't approved for it, because what you type may be stored or reviewed.

Laws. Privacy laws set rules for some data: HIPAA for health information, FERPA for student records, COPPA for children under 13 online, the EU's GDPR for people in Europe, and state laws such as California's CCPA/CPRA. You don't need to memorize them for Tech+, but you should know organizations must follow them.""",
"example": """Show me: keeping a client's files private.

Rashad, a freelance bookkeeper, receives tax documents from a client.
- In transit: instead of email attachments, he uses a secure client portal over HTTPS, and he checks the browser shows a valid certificate.
- At rest: his laptop has FileVault full-disk encryption, and his backups are encrypted.
- Integrity: when he downloads the portal's desktop app, he compares its SHA-256 hash with the one on the vendor's site. They match.
- On the road: at a hotel, he connects to the portal only through his VPN.
- Privacy: he never pastes client details into an AI chatbot that isn't approved for confidential data, and he keeps the files only as long as the law requires.""",
"terms": [
{"t": "Encryption", "d": "Scrambling data with an algorithm and key so only authorized people can read it."},
{"t": "Data at rest", "d": "Stored data, such as files on a drive or in a backup."},
{"t": "Data in transit", "d": "Data moving across a network."},
{"t": "Asymmetric encryption", "d": "Encryption with a public key and a matching private key."},
{"t": "Hashing", "d": "A one-way function that produces a fixed-length fingerprint of data."},
{"t": "VPN", "d": "Virtual private network: an encrypted tunnel between a device and a VPN server."}
],
"apply": "Do a privacy and encryption check. On your phone and computer, confirm whether device encryption is on. Review the privacy settings of one social media account and one app with location access, and tighten at least two settings. Find one site you use that supports HTTPS and view its certificate (click the icon beside the address). Write what you found and changed.",
"practice": [
{"task": "Is a file on a backup drive data at rest or in transit?", "answer": "Data at rest."},
{"task": "Which uses one shared key: symmetric or asymmetric encryption?", "answer": "Symmetric encryption."},
{"task": "Why do systems store a hash of your password instead of the password?", "answer": "A hash can't be reversed, so a stolen database doesn't reveal the actual passwords (especially when hashes are salted)."}
],
"quiz": [
{"q": "Which protects data in transit between a browser and a website?", "choices": ["HTTPS (TLS)", "Full-disk encryption", "A screen lock", "A RAID array"], "answer": 0, "explanation": "HTTPS encrypts the connection as data travels; the others protect stored data or devices."},
{"q": "What is a key difference between hashing and encryption?", "choices": ["Hashing is one-way; encryption can be reversed with the key", "Hashing needs two keys", "Encryption can't be reversed", "They are the same thing"], "answer": 0, "explanation": "A hash can't be turned back into the original data; encrypted data can be decrypted with the key."},
{"q": "In asymmetric encryption, which key must be kept secret?", "choices": ["The public key", "The private key", "Both keys", "Neither key"], "answer": 1, "explanation": "The public key can be shared; the private key must stay with its owner."}
],
"sources": [["CISA: Understanding encryption", "https://www.cisa.gov/news-events/news/understanding-encryption"], ["FTC: Protecting your privacy online", "https://consumer.ftc.gov/articles/protect-your-privacy-online"], ["USA.gov: How to place or lift a credit freeze", "https://www.usa.gov/credit-freeze"]]
}
]
}
