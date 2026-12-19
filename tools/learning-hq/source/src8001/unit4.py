UNIT = {
"title": "Applications and software",
"summary": "What operating systems do and how Windows, macOS, Linux, ChromeOS, Android and iOS compare; files, folders, extensions and file systems; the types of software and how licenses work; installing, updating and removing applications and how application architectures and delivery models work; and using, configuring and troubleshooting web browsers safely.",
"lessons": [
{
"title": "Operating systems: purpose, types and components",
"objective": "Describe what an operating system does, compare the major desktop and mobile operating systems, and identify OS components such as the kernel, drivers, services, processes and the user interface.",
"content": """The operating system (OS) is the most important software on any computer. It manages the hardware, runs applications, stores files and gives the user a way to work. Every IT technician needs to be comfortable moving between several operating systems.

What an operating system does:
- Manages hardware: the CPU, memory, storage and devices, through drivers.
- Runs applications: it loads programs into memory, shares the CPU among them, and keeps one program from interfering with another.
- Manages files: it organizes data into files and folders on storage.
- Controls access: user accounts, passwords and permissions decide who can use the computer and what they can change.
- Provides an interface: a graphical user interface (GUI) with windows, icons and menus, and a command-line interface (CLI) for typed commands.

OS components you will hear about:
- Kernel: the core of the OS that controls the hardware and memory and schedules tasks.
- Drivers: let the kernel talk to specific devices.
- Processes: programs that are running. A program can start several processes. Task Manager (Windows) and Activity Monitor (macOS) show them and let you end one that is frozen.
- Services (Windows) or daemons (Linux and macOS): background programs that run without a window, such as the print spooler, updates and antivirus.
- File system: how data is organized on a drive (covered next lesson).
- User interface: the desktop, the start menu or dock, notifications and settings.

Desktop and laptop operating systems:
- Microsoft Windows: the most common desktop OS, especially in businesses. Windows 11 is the current version; Windows 10 reached its end of support on October 14, 2025, which means no more free security updates for most users. Versions include Home and Pro, and Enterprise for large organizations.
- Apple macOS: runs only on Mac computers. Known for tight hardware and software integration and popular in creative fields.
- Linux: free and open source, with many distributions (such as Ubuntu, Fedora and Debian). Linux runs most web servers and cloud servers, many network devices and the Android kernel. It is great for practicing IT skills on an old computer.
- ChromeOS: Google's OS for Chromebooks, built around the Chrome browser and cloud apps, with automatic updates. Common in schools because devices are inexpensive and easy to manage centrally.
Server operating systems include Windows Server and Linux server distributions.

Mobile operating systems:
- Android (Google): open source at its core and used by many phone makers, so features and update schedules vary by manufacturer.
- iOS and iPadOS (Apple): run only on iPhones and iPads; apps come from Apple's App Store.
Mobile operating systems are touch-first, limit apps' access to each other (sandboxing), and ask the user for permission before an app can use the camera, location, contacts or microphone.

Embedded and real-time operating systems run inside devices such as cars, routers and medical equipment, often with no user interface at all.

Key ideas for the exam and the job:
- Updates matter. Operating system updates fix security holes and bugs. An OS that is past its end of life or end of support no longer gets security fixes and becomes a risk.
- Compatibility. Software must be made for the OS (and often the processor architecture) it runs on. A Windows program generally won't install on macOS or ChromeOS.
- 32-bit and 64-bit. A 64-bit OS can use far more memory than a 32-bit one. Most modern systems are 64-bit; 32-bit operating systems can't run 64-bit programs.
- Account types. Standard user accounts can't make system-wide changes; administrator accounts can. Using a standard account for daily work limits the damage malware can do.""",
"example": """Show me: choosing an OS for three users.

A community center is replacing computers.
- The front desk uses only web apps and email: ChromeOS laptops, which update themselves and can be managed from one admin console.
- The office manager uses a Windows-only accounting program: Windows 11 Pro.
- A volunteer teaches basic coding and server skills: an older desktop with Ubuntu Linux, free to install.
For each, the technician checks that the required software runs on that OS and that the device will receive security updates for several years.""",
"terms": [
{"t": "Operating system", "d": "Software that manages hardware, runs applications and provides the user interface."},
{"t": "Kernel", "d": "The core of the operating system that controls hardware, memory and task scheduling."},
{"t": "Process", "d": "A running instance of a program."},
{"t": "Service", "d": "A background program that runs without a window (called a daemon on Linux and macOS)."},
{"t": "GUI", "d": "Graphical user interface: windows, icons and menus."},
{"t": "End of support", "d": "The date after which a vendor stops providing security updates for a product."}
],
"apply": "On a computer or phone you use, find: the operating system name and version, whether updates are current, and the list of running apps or processes (Task Manager on Windows, Activity Monitor on macOS, Task Manager in ChromeOS with Search + Esc). Write which three processes use the most memory, and whether the device is still supported with security updates.",
"practice": [
{"task": "Which operating system runs most web servers and the core of Android?", "answer": "Linux."},
{"task": "Why should daily work be done in a standard account instead of an administrator account?", "answer": "A standard account can't make system-wide changes, so mistakes or malware do less damage."},
{"task": "What happens when an operating system reaches its end of support?", "answer": "It stops receiving security updates, so new vulnerabilities stay unpatched."}
],
"quiz": [
{"q": "Which part of the operating system controls the hardware and schedules tasks?", "choices": ["Kernel", "Web browser", "Desktop wallpaper", "Spreadsheet"], "answer": 0, "explanation": "The kernel is the core of the OS that manages hardware, memory and processes."},
{"q": "A school wants inexpensive laptops that update automatically and run mostly web apps. Which OS fits best?", "choices": ["ChromeOS", "Windows Server", "An embedded real-time OS", "iOS"], "answer": 0, "explanation": "ChromeOS is built around web apps, updates automatically and is easy to manage in schools."},
{"q": "Which tool shows the running processes on a Windows computer?", "choices": ["Task Manager", "Device Manager", "Disk Cleanup", "Notepad"], "answer": 0, "explanation": "Task Manager lists running apps and processes and their resource use."}
],
"sources": [["GCFGlobal: Understanding operating systems", "https://edu.gcfglobal.org/en/computerbasics/understanding-operating-systems/1/"], ["Microsoft: Windows 10 end of support", "https://www.microsoft.com/en-us/windows/end-of-support"], ["Ubuntu: Desktop Linux (free download and tutorials)", "https://ubuntu.com/tutorials"]]
},
{
"title": "Files, folders and file systems",
"objective": "Organize files with folders, paths and extensions, compare file systems (NTFS, FAT32, exFAT, ext4, APFS), and explain file permissions and compression.",
"content": """Everything a user saves becomes a file. Helping people find, organize, protect and move files is a daily part of IT support, and the Tech+ exam tests the vocabulary.

Files and folders. A file is a named collection of data: a document, a photo, a program. Folders (also called directories) hold files and other folders, creating a tree. The location of a file is its path:
- Windows: C:\\Users\\Maria\\Documents\\budget.xlsx (drive letter, backslashes).
- macOS and Linux: /Users/maria/Documents/budget.xlsx or /home/maria/Documents/budget.xlsx (forward slashes, starting from the root /).
Good organization uses clear folder names, consistent file names that include dates in year-month-day order (2026-12-14-report.docx sorts correctly), and fewer files left on the desktop.

File extensions. The letters after the last dot tell the OS what kind of file it is and which app opens it. Common ones:
- Documents: .docx (Word), .xlsx (Excel), .pptx (PowerPoint), .pdf (portable document), .txt (plain text), .rtf, .odt (OpenDocument)
- Images: .jpg/.jpeg (photos, compressed), .png (sharp graphics, supports transparency), .gif (simple animation), .svg (vector graphics), .heic (newer iPhone photos)
- Audio and video: .mp3, .wav, .flac (audio); .mp4, .mov, .avi (video)
- Compressed: .zip, .7z, .rar, .tar.gz
- Executable and scripts: .exe and .msi (Windows programs and installers), .app (macOS), .apk (Android), .bat, .ps1 (PowerShell), .sh (Linux shell scripts)
Windows hides known extensions by default, which lets attackers disguise "invoice.pdf.exe" as a PDF. Showing extensions (File Explorer > View > Show > File name extensions) is a useful safety habit. Never open an unexpected executable from email.

File systems. A file system is the method an OS uses to organize data on a drive. Formatting a drive sets up a file system and erases what was there.
- NTFS: the standard for Windows system drives. Supports large files, permissions, encryption and journaling (which helps recover from crashes).
- FAT32: very old and very compatible with almost every device, but a single file can't be larger than 4 GB, and the volume size is limited.
- exFAT: designed for flash drives and memory cards. Works on Windows and macOS, and handles files larger than 4 GB. A good choice for a USB drive shared between a PC and a Mac.
- ext4: the common Linux file system.
- APFS: Apple's file system for macOS and iOS, optimized for SSDs, with built-in encryption and snapshots. HFS+ is its older predecessor.

Permissions. File systems such as NTFS, ext4 and APFS let administrators control who can read, change or run files. On Windows, NTFS permissions include Read, Write, Modify and Full Control. On Linux, each file has read (r), write (w) and execute (x) permissions for the owner, the group and everyone else (the octal 755 from Unit 1). The principle of least privilege says to give each person only the access they need.

Compression. Compressing files makes them smaller for storage or email. Lossless compression (ZIP, PNG, FLAC) keeps every bit, so the original comes back exactly; it's required for documents and programs. Lossy compression (JPEG, MP3, most video) throws away detail people are unlikely to notice to save much more space; quality can drop if a file is compressed again and again.

File management tasks you will do:
- Find files with search, and check the Recycle Bin or Trash for deleted ones.
- Move versus copy: moving within the same drive relocates the file; copying makes a second one.
- Check free space and clean up large or temporary files.
- Use cloud sync folders (OneDrive, Google Drive, iCloud) carefully: deleting a synced file can delete it everywhere.""",
"example": """Show me: picking a file system.

Luis needs a USB drive to carry a 6 GB video file between his Windows laptop and a Mac at school. The drive came formatted as FAT32, and the copy fails with "file too large."

Reason: FAT32 can't store a single file over 4 GB. NTFS would hold the file, but Macs can only read NTFS by default, not write it. Luis backs up anything on the drive, then reformats it as exFAT, which both computers read and write and which allows files larger than 4 GB. The copy works.""",
"terms": [
{"t": "Path", "d": "The location of a file in the folder tree, such as C:\\Users\\Maria\\Documents."},
{"t": "File extension", "d": "The letters after the last dot in a file name that identify its type, such as .pdf."},
{"t": "File system", "d": "The way an OS organizes data on a drive, such as NTFS, exFAT or APFS."},
{"t": "Formatting", "d": "Preparing a drive with a file system; it erases the existing data."},
{"t": "Lossless compression", "d": "Compression that restores the original data exactly, such as ZIP."},
{"t": "Least privilege", "d": "Giving each user only the access needed to do their job."}
],
"apply": "Turn on file extensions in your file manager. In your Downloads folder, list ten files with their extensions and the app that opens each. Then create a folder structure for one part of your life (school, work or a hobby) with at least three levels, and rename five files using a year-month-day date format.",
"practice": [
{"task": "What is the largest single file FAT32 can store?", "answer": "Just under 4 GB."},
{"task": "Which file system is standard for Windows system drives?", "answer": "NTFS."},
{"task": "Is JPEG lossless or lossy compression?", "answer": "Lossy."}
],
"quiz": [
{"q": "Which file system works on both Windows and macOS and supports files larger than 4 GB, making it good for a shared flash drive?", "choices": ["FAT32", "exFAT", "ext4", "HFS+"], "answer": 1, "explanation": "exFAT is built for flash media, is read and written by both systems, and handles large files."},
{"q": "A file named report.pdf.exe arrives by email. What is it really?", "choices": ["A PDF document", "An executable program", "A compressed folder", "An image file"], "answer": 1, "explanation": "The last extension decides the type: .exe is a Windows program, which may be malware disguised as a PDF."},
{"q": "Which compression type is required for a spreadsheet so no data is lost?", "choices": ["Lossy", "Lossless", "Either, since spreadsheets don't change", "Neither; spreadsheets can't be compressed"], "answer": 1, "explanation": "Documents and programs need lossless compression, which restores every bit exactly."}
],
"sources": [["Microsoft Support: Common file name extensions in Windows", "https://support.microsoft.com/en-us/windows/common-file-name-extensions-in-windows-da4a4430-8e76-89c5-59f7-1cdbbc75cb01"], ["GCFGlobal: Working with files", "https://edu.gcfglobal.org/en/computerbasics/working-with-files/1/"], ["Apple Support: File system formats available in Disk Utility", "https://support.apple.com/guide/disk-utility/file-system-formats-dsku19ed921c/mac"]]
},
{
"title": "Software types and licensing",
"objective": "Classify software by purpose (productivity, collaboration, business and utility) and compare software license types, including proprietary, open source, subscription, single-use, site and concurrent licenses.",
"content": """Applications are the programs people use to get work done. Knowing the categories helps you recommend the right tool, and knowing licensing keeps an organization legal and avoids surprise costs.

Types of software by purpose:
- Productivity software: word processors (Microsoft Word, Google Docs, LibreOffice Writer), spreadsheets (Excel, Google Sheets), presentations (PowerPoint, Google Slides), note-taking and PDF tools.
- Collaboration software: email and calendars, instant messaging and chat (Microsoft Teams, Slack, Google Chat), video conferencing (Zoom, Teams, Google Meet), online workspaces and document sharing, where several people edit the same file at once.
- Business software: customer relationship management (CRM) to track customers and sales; enterprise resource planning (ERP) that ties together finance, inventory, purchasing and payroll; accounting software; point-of-sale systems; project management tools; and industry-specific programs, such as electronic health records in clinics.
- Utility software: tools that maintain the computer, such as antivirus and anti-malware, backup software, compression tools, disk cleanup and file recovery.
- Creative and media software: photo, audio and video editors, design and 3D tools.
- Web browsers, which are now the platform for many applications.
- AI-powered tools: writing assistants, chatbots and image generators are now built into many productivity apps. Use them under your organization's rules, check their output, and don't paste private information into tools that aren't approved for it.

Software licensing. When you buy software you usually don't own it; you buy a license, the legal permission to use it under certain terms. The terms are in the end-user license agreement (EULA) that you accept when you install. Using software outside its license is software piracy, which can bring fines and malware.

License types to know:
- Proprietary (closed source): the company keeps the source code private and controls how the software is used. Examples include Microsoft Office and Adobe Photoshop.
- Open source: the source code is public and can be studied, changed and shared under the license's terms. Many open-source programs are free, such as LibreOffice, Firefox, VLC and the Linux kernel. Open-source licenses differ; some require that changes be shared under the same license.
- Freeware: free to use, but the code is closed.
- Shareware or trial: free for a limited time or with limited features, then requires payment.
- Subscription: you pay monthly or yearly and get updates while you pay; stop paying and you lose access. Many productivity and creative suites are now sold this way.
- Perpetual (one-time purchase): you pay once and can use that version indefinitely, though upgrades may cost extra.

How many people can use it:
- Single-use (single-seat) license: for one user or one device.
- Group, volume or site license: covers many users or a whole location, usually at a discount, and is managed centrally.
- Concurrent license: allows a set number of people to use the software at the same time. If the license allows 20 concurrent users, the 21st person must wait until someone closes the program.
- Per-device versus per-user: some licenses are tied to a computer, others to a person who may use several devices.

Managing licenses at work. IT teams keep a software inventory, track license keys and renewal dates, remove unused licenses to save money, and make sure no unlicensed software is installed. Product keys and activation tie a license to a device or account.

Choosing software. Ask: Does it do the job? Does it run on our devices and operating system? What does it cost over three years, including subscriptions? Is it supported and updated? Who can see our data? A free open-source program may be the best fit, or a paid tool may save hours of work.""",
"example": """Show me: licensing for a small design firm.

The firm has 12 employees. All need email and office apps; 4 designers need a professional design suite; the whole team occasionally uses a 3D tool.
- Office apps: a subscription business plan, one license per user, so each person can use it on their laptop and phone.
- Design suite: 4 per-user subscriptions, only for the designers.
- 3D tool: a concurrent license for 3 users, since no more than 3 people use it at the same time.
- PDF reader and media player: free tools from the developer's official site.
The office manager adds every license, its cost and its renewal date to a spreadsheet and sets reminders a month before each renewal.""",
"terms": [
{"t": "License", "d": "Legal permission to use software under specific terms."},
{"t": "EULA", "d": "End-user license agreement: the terms you accept when you install software."},
{"t": "Open source", "d": "Software whose source code is public and can be changed and shared under its license."},
{"t": "Subscription license", "d": "Paying regularly for access and updates; access ends when payments stop."},
{"t": "Concurrent license", "d": "A license that limits how many people use the software at the same time."},
{"t": "CRM", "d": "Customer relationship management software for tracking customers and sales."}
],
"apply": "List eight programs or apps you use. For each, write its category (productivity, collaboration, business, utility, creative or other) and its license type (free, open source, subscription, one-time purchase, or don't know). For two of them, find the license or terms page and write one rule it sets.",
"practice": [
{"task": "A company has 50 employees but no more than 15 use a statistics program at once. Which license type saves money?", "answer": "A concurrent license for 15 users."},
{"task": "Name one open-source application.", "answer": "Any one, such as LibreOffice, Firefox, VLC, GIMP or the Linux kernel."},
{"task": "Which software category tracks customers and sales?", "answer": "CRM (customer relationship management)."}
],
"quiz": [
{"q": "Which license type lets users view and modify the source code?", "choices": ["Proprietary", "Open source", "Freeware", "Shareware"], "answer": 1, "explanation": "Open-source licenses make the source code available to study, change and share under their terms."},
{"q": "What happens with most subscription software when payments stop?", "choices": ["You own it permanently", "Access ends or features are locked", "It turns into open source", "It becomes a site license"], "answer": 1, "explanation": "Subscriptions provide access only while you keep paying."},
{"q": "Which type of software is antivirus?", "choices": ["Utility", "Collaboration", "Presentation", "CRM"], "answer": 0, "explanation": "Antivirus maintains and protects the computer, which makes it a utility."}
],
"sources": [["Open Source Initiative: The open source definition", "https://opensource.org/osd"], ["U.S. Copyright Office: Copyright basics", "https://www.copyright.gov/what-is-copyright/"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "Installing and managing applications, architectures and delivery models",
"objective": "Install, update and remove applications safely, and compare application architectures (one-tier, two-tier, three-tier) and delivery models (local, network-hosted and cloud-hosted).",
"content": """Installing software looks simple, but technicians follow a process so that apps work, stay secure and don't break other programs. Tech+ also asks how applications are built and delivered.

Before you install:
- Check system requirements: operating system and version, processor architecture (x64 or ARM; 32-bit or 64-bit), RAM, storage and graphics.
- Check the license and that the organization approves the software.
- Get it from a trusted source: the developer's official site, an official app store (Microsoft Store, Mac App Store, Google Play, Apple App Store) or your organization's software portal. Avoid "download" sites that wrap installers with adware.
- Check permissions: installing usually needs administrator rights. In many workplaces, users can't install software themselves; IT pushes approved apps.

During installation:
- Read each screen. Uncheck bundled extras such as toolbars or "special offers" you didn't ask for.
- Choose the install location and options. A custom install lets you skip parts you don't need.
- Note any license keys, accounts or settings for the documentation.

After installation:
- Test that the program opens and does what the user needs.
- Turn on automatic updates, or make sure IT's update system covers it. Updates fix security holes and bugs; outdated apps are a common way attackers get in.
- On mobile, review the permissions the app asks for. A flashlight app has no reason to read your contacts.

Removing software. Use the operating system's proper uninstall method: Settings > Apps on Windows, dragging the app to the Trash or using its uninstaller on macOS, the package manager on Linux, or long-press > uninstall on phones. Deleting the program's folder by hand can leave pieces behind. Remove software that's no longer needed; every installed program is something to patch.

Application architecture: where the parts of an app run.
- One-tier (single-tier): everything (interface, logic and data) runs on one computer. Example: a standalone photo editor working on local files.
- Two-tier (client-server): the client app on the user's computer talks directly to a database on a server. Example: an older office accounting program that connects to a shared database.
- Three-tier: separate layers for the presentation (the user interface, often a web browser), the application logic (an application server) and the data (a database server). Most web applications work this way. Separating the tiers makes it easier to scale, secure and update each part.
- N-tier (multi-tier): more than three layers, such as adding a caching or security layer.

Delivery models: how the app reaches the user.
- Locally installed: the app is installed on each device and runs there. Works offline, but each device must be installed and updated.
- Network-hosted: the app runs on a server on the organization's own network, and users reach it on the LAN. Easier to update in one place, but users must be on the network or connected by VPN.
- Cloud-hosted: the app runs on the internet (often as SaaS) and users reach it through a browser or a thin app. Available anywhere with internet; updates happen automatically; depends on the provider and the connection.
- Hybrid apps combine local installation with cloud storage or services, such as a desktop office suite that saves to cloud storage.

App stores and package managers. App stores review apps (to a degree) and handle updates. On Linux, package managers such as apt and dnf install and update software from trusted repositories with one command, for example sudo apt install gimp. Windows has winget for the same job.

Compatibility tools. If an app is too old for a new OS, options include compatibility mode, running it in a virtual machine, or finding a modern replacement. Running unsupported software is a security risk, so plan to replace it.""",
"example": """Show me: rolling out a video meeting app at a school.

Ms. Johnson, the school's tech lead, must install a video meeting app on 60 Windows laptops.
1. She checks requirements: Windows 11, x64, 4 GB RAM. All laptops qualify.
2. She downloads the enterprise installer from the vendor's official site, not a third-party site.
3. She installs it on one laptop first and tests audio, video and screen sharing.
4. She deploys it to the rest through the school's management console, so students don't need admin rights, and sets updates to install automatically.
5. She documents the version, the deployment date and the settings she used.
A three-tier view helps her explain it to the principal: the app on each laptop is the presentation tier; the vendor's servers run the logic and store meeting data.""",
"terms": [
{"t": "System requirements", "d": "The minimum hardware and software an application needs to run."},
{"t": "Three-tier architecture", "d": "An app split into presentation, logic and data layers, as in most web apps."},
{"t": "Client-server", "d": "A design where clients request services and servers provide them."},
{"t": "Cloud-hosted", "d": "An application that runs on the internet and is reached through a browser or thin app."},
{"t": "Package manager", "d": "A tool that installs and updates software from trusted repositories, such as apt."},
{"t": "Bloatware", "d": "Unwanted software bundled with a device or installer."}
],
"apply": "Pick a free, legitimate app you want (for example a PDF reader or LibreOffice). Before installing, write its system requirements and where you'll get it. Install it, uncheck any extras, test it, and set updates. Then uninstall something you no longer use the proper way. Write the steps you took.",
"practice": [
{"task": "In a three-tier web app, what are the three tiers?", "answer": "Presentation (user interface), application logic and data (database)."},
{"task": "Why is deleting a program's folder a poor way to remove it?", "answer": "It leaves settings, services and other pieces behind; use the OS's uninstall method."},
{"task": "What is one advantage of a locally installed app over a cloud-hosted one?", "answer": "It can work offline."}
],
"quiz": [
{"q": "Which application architecture separates the user interface, business logic and database onto different layers?", "choices": ["One-tier", "Two-tier", "Three-tier", "Peer-to-peer"], "answer": 2, "explanation": "Three-tier architecture splits presentation, logic and data."},
{"q": "What should you check first before installing new software?", "choices": ["The system requirements", "The color of the icon", "How many reviews mention the logo", "Whether the installer is large"], "answer": 0, "explanation": "System requirements tell you whether the device can run the software at all."},
{"q": "A company's app runs on a server in its own building, and staff reach it from the office LAN. Which delivery model is this?", "choices": ["Locally installed", "Network-hosted", "Cloud-hosted", "Embedded"], "answer": 1, "explanation": "Network-hosted apps run on the organization's own network servers."}
],
"sources": [["CISA: Understanding patches and software updates", "https://www.cisa.gov/news-events/news/understanding-patches-and-software-updates"], ["Microsoft Learn: Use WinGet to install and manage applications", "https://learn.microsoft.com/en-us/windows/package-manager/winget/"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "Web browsers: settings, safe use and troubleshooting",
"objective": "Configure common web browser settings (cache, cookies, extensions, privacy and security options), recognize secure and unsafe sites, and troubleshoot common browser problems.",
"content": """The web browser is the most-used application on most computers, and for many people it is the computer: email, school, work apps and shopping all run inside it. Tech+ covers browser settings, safe browsing and fixing common problems.

Common browsers. Google Chrome, Microsoft Edge, Apple Safari, Mozilla Firefox and others such as Brave and Opera. Chrome, Edge, Brave and Opera share the same open-source engine (Chromium), so many settings look alike. Keep browsers updated; they update often to patch security holes.

Browser features and settings:
- Cache: the browser stores copies of web pages, images and scripts so sites load faster next time. A corrupt or outdated cache can make a site look broken or show old content. Clearing the cache (or doing a hard refresh with Ctrl + Shift + R, or Cmd + Shift + R on a Mac) often fixes it.
- Cookies: small files that websites store in the browser to remember you: your login, your shopping cart, your settings. First-party cookies come from the site you're on. Third-party cookies come from other companies, often advertisers, and are used to track you across sites. Browsers let you block third-party cookies.
- History and autofill: saved records of sites visited and saved form entries. Clearing browsing data removes them.
- Saved passwords: built-in password managers can create and store strong, unique passwords. On a shared or public computer, never save passwords.
- Private or incognito mode: doesn't save history, cookies or form data on that device after you close the window. It does not hide you from websites, your employer or school network, or your internet provider, and it is not antivirus.
- Extensions and add-ons: small programs that add features (ad blockers, password managers, grammar checkers). They can read and change pages you visit, so install only trusted extensions from the official store, review their permissions, and remove ones you don't use. Malicious extensions can steal data.
- Pop-up blocker: stops unwanted windows. Some legitimate sites (such as some school or bank portals) need pop-ups allowed for that site only.
- Default search engine and homepage: watch for unwanted changes, which can be a sign of adware or a malicious extension (a browser hijacker).
- Proxy settings: route browser traffic through another server. Workplaces may set a proxy; unexpected proxy changes can be a sign of malware.
- Synchronization: signing in to the browser syncs bookmarks, passwords and settings across devices.

Is this site safe? Look for:
- HTTPS and a valid certificate. HTTPS encrypts the connection between your browser and the site. Browsers show warnings for invalid, expired or mismatched certificates; don't click past them on sites where you enter information. HTTPS proves the connection is private, not that the site is honest: scam sites use HTTPS too.
- The real domain. Read the address carefully: "paypal.com.account-check.net" is not PayPal; the real domain is the part just before the first single slash (account-check.net). Look-alike spellings, extra words and odd endings are warning signs.
- Unexpected prompts to download a "player" or "update," fake virus warnings with phone numbers, and pressure to act now are signs of a scam.

Troubleshooting browser problems, following the methodology:
- A site won't load: check other sites (is it the internet or one site?), try another browser, clear the cache, disable extensions, check the date and time on the computer (a wrong clock breaks HTTPS certificates).
- Constant pop-ups or a changed homepage: check extensions and installed programs for adware, reset the browser settings, and run an anti-malware scan.
- Slow browser: too many tabs or extensions; close unused tabs, remove extensions, update the browser.
- A web app acts strangely after an update: clear the site's cookies and cache, or try a private window to test without extensions and stored data.""",
"example": """Show me: fixing a 'broken' school portal.

Jamal's mom says the school portal shows an old schedule and the login button does nothing.
1. Identify: other sites work; the portal looks broken only in her browser.
2. Theory: stale cache or an extension interfering.
3. Test: Jamal opens the portal in a private window, which loads it without extensions or cached files. It works.
4. Plan and implement: he clears the cached files and the cookies for that site only, then turns extensions back on one at a time. The coupon extension breaks the login, so he removes it.
5. Verify: the new schedule shows and login works in a normal window.
6. Document: he writes a sticky note for his mom about the extension.""",
"terms": [
{"t": "Cache", "d": "Stored copies of web content that make sites load faster; clearing it fixes stale pages."},
{"t": "Cookie", "d": "A small file a website stores in the browser to remember settings or logins."},
{"t": "Third-party cookie", "d": "A cookie set by a company other than the site you're visiting, often for tracking."},
{"t": "Private browsing", "d": "A mode that doesn't keep history or cookies after the window closes; not anonymity."},
{"t": "Extension", "d": "A small add-on program that changes or adds browser features."},
{"t": "Certificate", "d": "A digital credential that proves a site's identity and enables HTTPS."}
],
"apply": "In the browser you use most, find and write down: how to clear the cache and cookies for one site, how many extensions are installed (remove any you don't use), whether third-party cookies are blocked, and whether the browser is up to date. Then look at three web addresses from your email or texts and identify the real domain of each.",
"practice": [
{"task": "What does private browsing hide, and what doesn't it hide?", "answer": "It doesn't save history, cookies or form data on the device; it doesn't hide your activity from websites, your network or your internet provider."},
{"task": "Your homepage and search engine changed by themselves. What should you check?", "answer": "Extensions and recently installed programs for adware or a browser hijacker; then reset the browser and run an anti-malware scan."},
{"task": "What is the real domain in https://login.bank.com.secure-verify.co/home?", "answer": "secure-verify.co, not bank.com."}
],
"quiz": [
{"q": "A website shows old content even after it was updated. What should you try first?", "choices": ["Clear the browser cache or do a hard refresh", "Reinstall the operating system", "Replace the network card", "Turn off the firewall"], "answer": 0, "explanation": "Cached files can show outdated content; clearing them loads fresh copies."},
{"q": "What does HTTPS guarantee?", "choices": ["The site is honest and safe to buy from", "The connection between the browser and the site is encrypted", "The site has no malware", "No cookies are used"], "answer": 1, "explanation": "HTTPS encrypts the connection; scam sites can also use HTTPS."},
{"q": "Why should you limit browser extensions?", "choices": ["Extensions can read and change the pages you visit", "Extensions make every site use HTTPS", "Extensions are required by law", "Extensions slow down only printers"], "answer": 0, "explanation": "Extensions get broad access to your browsing; untrusted ones can steal data."}
],
"sources": [["FTC: How to recognize and avoid phishing scams", "https://consumer.ftc.gov/articles/how-recognize-and-avoid-phishing-scams"], ["CISA: Understanding website certificates", "https://www.cisa.gov/news-events/news/understanding-website-certificates"], ["Google Chrome Help: Clear cache and cookies", "https://support.google.com/chrome/answer/2392709"]]
}
]
}
