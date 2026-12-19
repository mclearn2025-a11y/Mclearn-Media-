UNIT = {
"title": "Infrastructure: computing devices and hardware",
"summary": "The kinds of computing devices and what each is for, the parts inside a computer (motherboard, CPU, memory, firmware, power and cooling), the storage options from internal drives to the cloud, the ports and connectors that link devices, and how to install and set up peripherals with the right drivers.",
"lessons": [
{
"title": "Computing devices and what they are for",
"objective": "Compare common computing devices (workstations, laptops, mobile devices, servers, IoT and embedded systems) and choose the right device for a given purpose.",
"content": """Before you can support technology, you need to know what kinds of devices exist and why each one is used. The Tech+ exam asks you to match devices to purposes and to recognize their strengths and limits.

Workstations and desktops. A desktop computer sits in one place and is built from separate parts: a case (often called a tower), a monitor, a keyboard and a mouse. Desktops are easy to repair and upgrade, can hold powerful processors and graphics cards, and usually cost less than a laptop with the same power. A workstation is a high-end desktop built for demanding work such as video editing, engineering design, scientific modeling or training AI models. An all-in-one puts the computer inside the monitor to save space, but is harder to upgrade.

Laptops and portable computers. Laptops combine the screen, keyboard, touchpad, battery and computer in one unit. They trade some power and repairability for portability. Ultrabooks are very thin and light; 2-in-1 laptops fold or detach into a tablet; Chromebooks run ChromeOS and rely heavily on web and cloud apps, which makes them popular in schools. Laptops often have soldered memory and fewer ports, so check before you promise an upgrade.

Mobile devices. Smartphones and tablets run mobile operating systems, mainly Android and iOS (iPadOS on iPads). They have touchscreens, cameras, GPS, cellular radios and many sensors. Wearables such as smartwatches and fitness trackers pair with a phone. Mobile devices are managed differently from computers: apps come from app stores, and organizations often use mobile device management (MDM) software to enforce passcodes, install work apps and wipe a lost phone remotely.

Servers. A server provides a service to other computers on a network: storing files, hosting websites, running databases, sending email or handling sign-ins. Servers are built for reliability, with extra power supplies, error-correcting memory, multiple drives and remote management. They come in tower, rack-mount (installed in standard racks in a data center) and blade forms. Today many servers are virtual machines running in a cloud provider's data center rather than boxes in the office.

Gaming consoles and specialized devices. Consoles are computers tuned for games and media. Point-of-sale systems run store checkouts. Kiosks, ATMs and digital signs are computers locked down for one job.

Internet of Things (IoT). IoT devices are everyday objects with a network connection: smart thermostats, doorbell cameras, smart speakers, light bulbs, medical monitors, factory sensors and connected cars. They are convenient, but many have weak default passwords and rarely get updates, so they are a common security risk. Good practice is to change default passwords, update firmware and put IoT devices on a separate network.

Embedded systems. An embedded system is a computer built into a larger device to control one function: the computer in a microwave, a car's anti-lock brakes, a printer or a medical infusion pump. It usually has firmware instead of a full operating system, and the user rarely sees it.

Choosing the right device. Ask four questions: What tasks must it do? Where will it be used? What must it connect to? Who will support it? A traveling sales rep needs a light laptop with long battery life; a video editor needs a workstation with a strong GPU and lots of RAM; a warehouse needs rugged handheld scanners; a small office that shares files may need a network storage device or a cloud service rather than its own server.""",
"example": """Show me: matching devices to needs at a small nonprofit.

Lena is helping a food pantry choose technology.
- The director travels to meetings and writes grants: a lightweight laptop with good battery life.
- The volunteer check-in desk only needs a web-based sign-in form: a low-cost Chromebook or tablet in a stand.
- Volunteers need shared documents and a calendar: a cloud productivity service, not an office server.
- The walk-in cooler needs temperature alerts: an IoT temperature sensor, placed on the guest Wi-Fi network and set up with a new, strong password.
Lena writes down each choice with the reason, so the board understands why the budget looks the way it does.""",
"terms": [
{"t": "Workstation", "d": "A high-performance desktop built for demanding professional work."},
{"t": "Server", "d": "A computer that provides services, such as files, websites or sign-ins, to other computers."},
{"t": "Rack-mount", "d": "A server or device built to install in a standard equipment rack."},
{"t": "IoT", "d": "Internet of Things: everyday objects with network connections and sensors."},
{"t": "Embedded system", "d": "A computer built into a larger device to control a specific function."},
{"t": "MDM", "d": "Mobile device management: software organizations use to secure and manage phones and tablets."}
],
"apply": "List every computing device in your home (include smart TVs, game consoles, routers and IoT devices). For each, write its category, its main purpose, and one way it could be made more secure. Circle any that still use a default password.",
"practice": [
{"task": "Which device type is built for reliability and provides services to many users?", "answer": "A server."},
{"task": "Give two examples of embedded systems.", "answer": "Any two, such as a car's engine control computer, a microwave's controller, a printer's controller or a medical infusion pump."},
{"task": "Why are IoT devices a common security risk?", "answer": "Many ship with default passwords, get few updates and are often placed on the main network."}
],
"quiz": [
{"q": "A video editor needs a computer for 4K editing and 3D effects. Which device fits best?", "choices": ["A basic Chromebook", "A workstation with a strong GPU and plenty of RAM", "A smart speaker", "An embedded system"], "answer": 1, "explanation": "Demanding media work needs a workstation's processor, graphics and memory."},
{"q": "Which device is an example of the Internet of Things?", "choices": ["A rack-mount database server", "A smart thermostat", "A desktop tower", "A USB keyboard"], "answer": 1, "explanation": "IoT devices are everyday objects, such as thermostats, with a network connection."},
{"q": "What is the main job of a server?", "choices": ["To provide services to other computers on a network", "To play games at the highest frame rate", "To replace every user's laptop", "To display digital signs only"], "answer": 0, "explanation": "Servers provide services, such as files, websites, databases and sign-ins, to clients."}
],
"sources": [["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"], ["CISA: Securing the Internet of Things", "https://www.cisa.gov/topics/cybersecurity-best-practices"], ["GCFGlobal: Computer basics: what is a computer?", "https://edu.gcfglobal.org/en/computerbasics/what-is-a-computer/1/"]]
},
{
"title": "Inside the computer: motherboard, CPU, memory, firmware, power and cooling",
"objective": "Identify the main internal components of a computer and explain what each does, including the difference between memory and storage and the role of BIOS/UEFI firmware.",
"content": """Opening a computer case can look confusing, but every computer has the same main parts. Knowing what each does helps you read spec sheets, choose upgrades and troubleshoot.

Motherboard. The motherboard (also called the system board or mainboard) is the main circuit board. Every other part plugs into it or connects through it. It holds the CPU socket, memory slots, expansion slots, storage connectors and the chipset that moves data between parts. The motherboard's form factor, such as ATX or the smaller microATX and mini-ITX, decides what case it fits.

Central processing unit (CPU). The CPU runs program instructions. Modern CPUs have several cores, each able to work on its own task, so a computer can do many things at once. Clock speed is measured in gigahertz (GHz), but cores, cache (very fast memory on the chip) and design all affect real speed. The two main CPU architectures are x86/x64, used by Intel and AMD in most Windows PCs, and ARM, used in nearly all phones and tablets, Apple's M-series Macs and many newer Windows laptops. Software built for one architecture does not always run on the other without translation.

Graphics processing unit (GPU). The GPU draws images on screen. It can be built into the CPU (integrated graphics), which is fine for office work, or be a separate card (dedicated or discrete graphics) with its own memory, needed for gaming, 3D design and much AI work. Some newer chips also include a neural processing unit (NPU) to run AI features efficiently.

Memory (RAM). Random access memory holds the programs and data in use right now. It is very fast and volatile: it is cleared when power is lost. More RAM lets a computer keep more programs and browser tabs open without slowing down. Desktop memory comes on sticks called DIMMs, and laptop memory on smaller SO-DIMMs, though many thin laptops solder memory to the board. Generations, such as DDR4 and DDR5, are not interchangeable.

Memory versus storage. This is a top exam point. Memory (RAM) is short-term workspace that empties at shutdown. Storage (a solid-state drive or hard drive) keeps files and the operating system when the power is off. A computer that is slow when many programs are open usually needs more RAM; a computer that says "disk full" needs more storage.

Firmware: BIOS and UEFI. Firmware is software stored on a chip on the motherboard. When you press the power button, firmware tests the hardware (the power-on self-test, or POST), finds a boot device and starts the operating system. The older standard is BIOS; nearly all modern computers use UEFI, which supports large drives, a graphical setup screen and Secure Boot (which helps stop malicious code from loading during startup). You enter the firmware setup by pressing a key such as F2, F10, F12 or Delete during startup. Firmware can be updated, but only from the manufacturer and with stable power.

Expansion cards. Slots called PCI Express (PCIe) hold expansion cards: graphics cards, network cards, sound cards and some fast storage.

Power supply unit (PSU). The PSU converts alternating current (AC) from the wall into the direct current (DC) the parts use. Its capacity is rated in watts. A PSU that is too small for a new graphics card can cause crashes or shutdowns under load. Laptops use an external power adapter and an internal battery.

Cooling. Parts make heat, and heat damages them. Cooling includes heat sinks, fans, thermal paste between the CPU and its heat sink, and sometimes liquid cooling. A computer that shuts down by itself under load, or whose fans are loud and constant, may be overheating: clean the dust, check the fans and keep the vents clear.

Network interface card (NIC). The NIC connects the computer to a network, wired (Ethernet) or wireless (Wi-Fi). Most are built into the motherboard. Every NIC has a unique hardware address, the MAC address.""",
"example": """Show me: reading a spec sheet.

A laptop listing says: "ARM processor, 8 cores; 16 GB LPDDR5 (soldered); 512 GB NVMe SSD; integrated GPU with NPU; Wi-Fi 6E; UEFI with Secure Boot."

What it tells a technician:
- ARM: check that the customer's required software runs on ARM.
- 16 GB soldered memory: enough for most office work, but it can't be upgraded later.
- 512 GB NVMe SSD: fast storage; the amount of space for files.
- Integrated GPU with NPU: fine for office work and on-device AI features, not heavy 3D work.
- UEFI with Secure Boot: modern firmware that helps block boot-time malware.""",
"terms": [
{"t": "Motherboard", "d": "The main circuit board that connects all of a computer's parts."},
{"t": "Core", "d": "An independent processing unit inside a CPU."},
{"t": "UEFI", "d": "Modern firmware that starts the computer, replacing BIOS; supports Secure Boot."},
{"t": "POST", "d": "Power-on self-test: firmware's hardware check at startup."},
{"t": "PSU", "d": "Power supply unit: converts wall AC power to the DC power components use."},
{"t": "NIC", "d": "Network interface card: connects a device to a network; has a MAC address."}
],
"apply": "Find your computer's specs (on Windows: Settings > System > About; on a Mac: Apple menu > About This Mac; on a Chromebook: Settings > About ChromeOS, or search for your model). Write the CPU, number of cores if listed, RAM, storage type and size, and graphics. Then say whether this computer would be better helped by more RAM or more storage, and why.",
"practice": [
{"task": "A computer slows down badly when ten browser tabs are open, but the drive is half empty. What upgrade helps most?", "answer": "More RAM, because memory, not storage, is running out."},
{"task": "What does the PSU do?", "answer": "It converts AC wall power to the DC power the computer's parts use."},
{"task": "Name one advantage of UEFI over BIOS.", "answer": "Any one: Secure Boot, support for very large drives, a graphical setup screen, faster startup."}
],
"quiz": [
{"q": "Which component keeps data when the computer is turned off?", "choices": ["RAM", "CPU cache", "Solid-state drive", "GPU memory"], "answer": 2, "explanation": "Storage devices such as SSDs are non-volatile. RAM, cache and GPU memory lose their contents without power."},
{"q": "What does UEFI firmware do when the computer starts?", "choices": ["Runs the power-on self-test and starts the operating system", "Converts AC power into DC power", "Stores the user's documents", "Cools the processor"], "answer": 0, "explanation": "Firmware checks the hardware (POST), finds the boot device and loads the operating system."},
{"q": "Which processor architecture is used in nearly all smartphones?", "choices": ["x64", "ARM", "PCIe", "ATX"], "answer": 1, "explanation": "ARM processors power nearly all phones and tablets. PCIe is a slot type and ATX is a motherboard size."}
],
"sources": [["GCFGlobal: Inside a computer", "https://edu.gcfglobal.org/en/computerbasics/inside-a-computer/1/"], ["Microsoft Support: Find your PC's specs", "https://support.microsoft.com/en-us/windows/which-version-of-windows-operating-system-am-i-running-628bec99-476a-2c13-5296-9dd081cdd808"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "Storage: drives, local, network and cloud storage",
"objective": "Compare storage types (HDD, SSD, NVMe, flash, optical) and storage locations (local, network-attached and cloud), and choose storage that fits a need for speed, capacity, cost and access.",
"content": """Every file you save has to live somewhere. The Tech+ exam expects you to compare storage devices and decide where data should be kept.

Hard disk drives (HDDs). An HDD stores data magnetically on spinning platters read by a moving arm. HDDs give the most capacity for the money, so they are used for large backups and archives. They are slower than solid-state drives, make some noise, and can be damaged by drops because of their moving parts. Speed is partly described by spindle speed, such as 5,400 or 7,200 revolutions per minute (rpm).

Solid-state drives (SSDs). An SSD stores data in flash memory chips with no moving parts. SSDs are much faster, quieter and more shock-resistant than HDDs, and they make a computer start and open programs quickly. Most new computers use an SSD for the operating system. SSDs connect in two common ways:
- SATA: the same connection many HDDs use; solid but limited speed.
- NVMe over PCIe, often on a small M.2 stick: several times faster than SATA. (M.2 describes the shape; a given M.2 drive may be SATA or NVMe, so check before you buy.)

Flash media. USB flash drives and memory cards (SD and microSD) are small, portable flash storage used to move files, expand phone or camera storage, and boot installers. They are easy to lose, so sensitive data on them should be encrypted.

Optical media. CDs, DVDs and Blu-ray discs store data with a laser. They are mostly legacy today, but some organizations still use them for software, media or long-term archives.

Where data lives: local, network and cloud.
- Local storage is inside or plugged into the computer. It is fast and works offline, but if the device is lost, stolen or fails, the data goes with it unless it is backed up.
- Network-attached storage (NAS) is a storage device on the local network that several people can reach, often with multiple drives for safety. A file server does the same job using a server. A storage area network (SAN) is a high-speed storage network used in larger data centers.
- Cloud storage keeps files on a provider's servers over the internet (for example OneDrive, Google Drive, iCloud or Dropbox). It can be reached from anywhere and makes sharing easy. It depends on an internet connection, a subscription or free-tier limit, and the provider's security and privacy terms.

Redundancy. Storage fails, so important systems use more than one drive. RAID (redundant array of independent disks) combines drives: RAID 1 mirrors data on two drives so one can fail; RAID 5 spreads data and parity across three or more drives; RAID 0 stripes data for speed but has no protection at all. RAID is not a backup: if a file is deleted or encrypted by ransomware, the change is copied to every drive.

Choosing storage. Weigh four things: speed, capacity, cost per gigabyte and access.
- Fastest for the operating system and programs: NVMe SSD.
- Lots of cheap space for backups and video archives: HDD or NAS.
- Sharing with a team in many places: cloud storage.
- Carrying files to a print shop: a USB flash drive (encrypted if sensitive).

Storage health and life. SSDs wear out after very large amounts of writing, though modern drives last for years of normal use. HDDs wear mechanically. Warning signs include clicking noises from an HDD, frequent freezes when opening files, or a health warning from the drive's built-in monitoring (S.M.A.R.T.). Back up first, then replace.""",
"example": """Show me: a storage plan for a photographer.

Ana shoots weddings and has about 4 TB of photos.
- Working drive: a 2 TB NVMe SSD inside her laptop for current projects, because editing needs speed.
- Archive: a two-drive NAS at home set to mirror (RAID 1), holding all finished projects.
- Off-site copy: a cloud backup service for finished client folders, so a fire or theft at home doesn't wipe out her business.
- Delivery: clients download photos from a shared cloud folder instead of a flash drive.
She writes the plan down and checks once a month that the cloud backup ran.""",
"terms": [
{"t": "HDD", "d": "Hard disk drive: magnetic storage on spinning platters; large and inexpensive, but slower."},
{"t": "SSD", "d": "Solid-state drive: flash-memory storage with no moving parts; fast and durable."},
{"t": "NVMe", "d": "A fast storage protocol that connects SSDs over PCIe, often in the M.2 form."},
{"t": "NAS", "d": "Network-attached storage: a storage device that shares files on the local network."},
{"t": "Cloud storage", "d": "Storage on a provider's servers, reached over the internet."},
{"t": "RAID", "d": "Combining several drives for speed or fault tolerance; not a backup."}
],
"apply": "Make a storage map of your own important files (photos, school or work documents, music). For each, write where it lives now (local, network or cloud), whether a second copy exists, and one change that would make losing it less likely.",
"practice": [
{"task": "Which storage type gives the most capacity for the lowest cost?", "answer": "A hard disk drive (HDD)."},
{"task": "Why is RAID 1 not a backup?", "answer": "It mirrors changes instantly, so a deleted or ransomware-encrypted file is lost on both drives."},
{"task": "A small team in three cities needs to edit the same files. What storage location fits?", "answer": "Cloud storage, which everyone can reach over the internet."}
],
"quiz": [
{"q": "Which storage device has no moving parts and is the fastest common choice for an operating system drive?", "choices": ["7,200 rpm HDD", "DVD", "NVMe SSD", "Tape drive"], "answer": 2, "explanation": "NVMe SSDs use flash memory over PCIe and are much faster than HDDs or optical media."},
{"q": "What is network-attached storage (NAS)?", "choices": ["A storage device that shares files over the local network", "Memory that is cleared at shutdown", "A cloud service run by an internet provider", "A type of optical disc"], "answer": 0, "explanation": "A NAS sits on the local network and lets several users store and share files."},
{"q": "Which RAID level offers speed but no protection if a drive fails?", "choices": ["RAID 1", "RAID 5", "RAID 0", "RAID 10"], "answer": 2, "explanation": "RAID 0 stripes data across drives with no redundancy; losing one drive loses everything."}
],
"sources": [["GCFGlobal: Understanding hard drives and storage", "https://edu.gcfglobal.org/en/computerbasics/understanding-operating-systems/1/"], ["CISA: Data backup options (PDF)", "https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "Ports, connectors and peripherals",
"objective": "Identify common ports and connectors (USB, HDMI, DisplayPort, Thunderbolt, RJ45 and legacy video) and match each peripheral to the connection it needs.",
"content": """A peripheral is any device you connect to a computer: a monitor, keyboard, mouse, printer, webcam, headset, external drive or game controller. Connecting it means choosing the right port and cable. On the Tech+ exam you will identify ports by name and purpose.

USB (Universal Serial Bus). USB is the most common connection for keyboards, mice, flash drives, printers, phones and external drives.
- USB-A is the flat rectangle found on most computers and chargers.
- USB-C is the small, oval, reversible connector on newer phones, laptops and tablets. It can carry data, video and power over one cable. USB-C describes the shape; the speed and features depend on the standard behind it (such as USB 3.2 or USB4), so not every USB-C cable or port does everything.
- Micro-USB and Mini-USB are older small connectors found on older phones and devices.
- Speed grows with the version, from USB 2.0 (480 Mbps) to USB 3.x and USB4 at many gigabits per second. Blue inside a USB-A port often marks USB 3.
- USB Power Delivery lets USB-C charge laptops. Use a charger and cable rated for the device.

Video connections.
- HDMI carries digital video and audio in one cable. It connects TVs, monitors, projectors and game consoles.
- DisplayPort is common on computer monitors and supports high resolutions and refresh rates. Mini DisplayPort is a smaller version.
- Thunderbolt (versions 3, 4 and 5) uses the USB-C shape and carries very fast data, video and power; it can daisy-chain devices and connect docking stations. It is marked with a lightning-bolt icon.
- Legacy video: VGA (analog, blue 15-pin connector) and DVI (digital, larger white connector) still show up on older projectors and monitors. An adapter may be needed.

Network and other connections.
- RJ45 is the Ethernet network jack, slightly wider than a phone jack, used with twisted-pair cables such as Cat 5e, Cat 6 and Cat 6a.
- RJ11 is the smaller telephone jack used for landlines and DSL.
- 3.5 mm audio jacks connect headphones and microphones; some combine both.
- Lightning is Apple's older connector on many iPhones; newer iPhones use USB-C.

Wireless peripherals. Bluetooth connects keyboards, mice, headsets and speakers over short distances without cables. You pair a Bluetooth device once, and it reconnects automatically. Some peripherals use a small USB wireless receiver (a dongle) instead. Printers and smart TVs often connect over Wi-Fi.

Docking stations and hubs. A dock or USB-C hub turns one laptop port into many: monitors, Ethernet, USB-A ports and charging. They are common in offices that use hot desks.

Matching the right port. Ask: What does the device need to carry (data, video, audio, power, network)? What ports do both ends have? Is an adapter needed? A projector with only VGA and a laptop with only USB-C needs a USB-C-to-VGA adapter. A 4K monitor at a high refresh rate needs a port and cable that support it, often DisplayPort or a capable HDMI version.

Troubleshooting connections. Many "broken device" calls are connection problems. Check that the cable is fully seated at both ends, try another port, try another cable, and check the input source on a monitor or TV. For USB devices, a different port or a powered hub may fix a device that keeps disconnecting.""",
"example": """Show me: setting up a hot desk.

Devon has a laptop with two USB-C ports (one Thunderbolt) and a desk with a 27-inch monitor, a wired keyboard and mouse, and an Ethernet jack.

He plugs a single Thunderbolt cable from the laptop into the desk's docking station. The dock connects to the monitor with DisplayPort, to the keyboard and mouse with USB-A, and to the wall jack with an RJ45 Ethernet cable. The same cable charges the laptop. One plug, and his whole desk works. When the monitor shows "No signal," he checks the monitor's input setting and switches it to DisplayPort.""",
"terms": [
{"t": "Peripheral", "d": "A device connected to a computer, such as a printer, monitor or keyboard."},
{"t": "USB-C", "d": "A small reversible connector that can carry data, video and power."},
{"t": "HDMI", "d": "A digital connection that carries video and audio together."},
{"t": "DisplayPort", "d": "A digital video connection common on computer monitors."},
{"t": "Thunderbolt", "d": "A very fast connection using the USB-C shape for data, video and power."},
{"t": "RJ45", "d": "The connector on Ethernet network cables."}
],
"apply": "Look at the ports on a computer, TV or game console you can reach. Draw or list each port, name it, and write one device you would connect to it. If you have a cable drawer, identify three cables by their connectors.",
"practice": [
{"task": "Which connector carries video and audio in one cable to most TVs?", "answer": "HDMI."},
{"task": "A projector has only a blue 15-pin port. What is it, and what might a modern laptop need?", "answer": "VGA, an analog legacy port. The laptop will likely need an adapter, such as USB-C or HDMI to VGA."},
{"task": "Which wireless technology pairs headphones to a phone?", "answer": "Bluetooth."}
],
"quiz": [
{"q": "Which connector is used for wired Ethernet networking?", "choices": ["RJ11", "RJ45", "HDMI", "VGA"], "answer": 1, "explanation": "RJ45 is the Ethernet connector. RJ11 is the smaller telephone connector."},
{"q": "What is true about USB-C?", "choices": ["It can carry data, video and power, depending on the standard behind it", "It is an analog video connector", "It is used only for audio", "It is the same as RJ45"], "answer": 0, "explanation": "USB-C is a connector shape; what a port can do depends on the USB or Thunderbolt standard behind it."},
{"q": "A monitor plugged into a laptop shows 'No signal.' The cable is firmly seated. What should you check next?", "choices": ["Replace the motherboard", "The monitor's input source setting", "The printer driver", "The Wi-Fi password"], "answer": 1, "explanation": "Checking the input source is a quick, obvious step that fixes many no-signal problems."}
],
"sources": [["USB Implementers Forum: USB-C and USB standards", "https://www.usb.org/"], ["GCFGlobal: Buttons and ports on a computer", "https://edu.gcfglobal.org/en/computerbasics/buttons-and-ports-on-a-computer/1/"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "Setting up devices: drivers, installation and printers",
"objective": "Install and configure a peripheral by following setup steps, choosing and updating the correct driver, and troubleshooting common printer and device problems.",
"content": """Plugging in a device is only half the job. The operating system must recognize it, load the right software, and set it up for the user. This lesson walks through installing peripherals the way a technician does.

Drivers. A device driver is software that lets the operating system talk to a piece of hardware. Without the right driver, a printer may not print, a graphics card may run at low resolution, or a webcam may not appear at all. Most common devices are plug and play: the operating system detects them and installs a driver automatically, often from Windows Update or the operating system's built-in library. Specialized or new devices may need a driver from the manufacturer's website.

Driver best practices:
- Get drivers only from the device maker or the operating system's update service, never from random download sites, which can bundle malware.
- Match the driver to the operating system and its version, and to the processor architecture (x64 or ARM).
- If a new driver causes problems, roll back to the previous version. On Windows, Device Manager shows every device, flags problems with a warning icon, and lets you update, roll back, disable or uninstall drivers.

Steps for installing a peripheral:
1. Read the quick-start guide. Some devices want the software installed before you plug them in.
2. Connect the device to the right port, and power it on if it needs its own power.
3. Let the operating system detect it, or install the manufacturer's driver and app.
4. Configure it: set a default printer, choose a monitor's resolution and arrangement, set mouse speed, pair a Bluetooth device.
5. Test it: print a test page, play audio, open the camera app.
6. Document the setup if it's a work device, including any account, IP address or settings you used.

Display settings. With more than one monitor, choose Duplicate (same picture on both, good for presenting) or Extend (one big desktop across screens). Set each monitor to its native resolution for the sharpest picture. Scaling makes text larger on high-resolution screens.

Printers. Printers cause many help-desk calls, so they deserve attention.
- Types: inkjet printers spray liquid ink and are good for photos; laser printers fuse toner powder with heat and are fast and inexpensive per page for documents; thermal printers use heat-sensitive paper for receipts and labels; 3D printers build objects layer by layer from plastic filament or resin.
- Connections: USB for one computer; Ethernet or Wi-Fi to share with many users on the network. A network printer should have a fixed (reserved) IP address so computers can always find it.
- Multifunction devices print, scan, copy and sometimes fax.
- Common problems and fixes: paper jams (follow the printer's diagram and remove paper gently in the direction it travels), low ink or toner, the wrong default printer selected, a stuck print queue (cancel the jobs, restart the print spooler service or the printer), and a printer that changed IP address after a power outage.

Other peripheral setup tips:
- Webcams and microphones: check the privacy permissions in the operating system, which can block apps from using them.
- Bluetooth: put the device in pairing mode, then pair it from the computer's Bluetooth settings.
- External drives: a new drive may need to be formatted with a file system the computer can read before use; formatting erases it.

Safety and care. Turn off and unplug a device before opening it. Use an anti-static strap when touching internal parts, because static electricity can damage components. Lift heavy printers with help.""",
"example": """Show me: fixing a printer that 'stopped working.'

Ms. Patel can't print to the office printer after a weekend power outage. Kim, the office tech, follows the method.

Identify: no one in the office can print; the printer's screen shows it is ready. Theory: the printer got a new IP address from the router after the outage, so computers are looking in the old place. Test: Kim prints the printer's network configuration page and sees a different IP address than the one in the computers' settings. Fix: she sets a DHCP reservation on the router so the printer always gets the same address, and updates the printer on each computer. Verify: everyone prints a test page. Document: she records the reserved address on the printer's label and in the office tech notes.""",
"terms": [
{"t": "Device driver", "d": "Software that lets the operating system communicate with a hardware device."},
{"t": "Plug and play", "d": "Automatic detection and setup of a device when it is connected."},
{"t": "Device Manager", "d": "The Windows tool for viewing devices and updating, rolling back or disabling drivers."},
{"t": "Print queue", "d": "The list of documents waiting to print; a stuck job can block the rest."},
{"t": "Laser printer", "d": "A printer that fuses toner powder to paper with heat; fast and economical for documents."},
{"t": "Extend mode", "d": "A multi-monitor setting that spreads one desktop across several screens."}
],
"apply": "Pair a Bluetooth device or connect a printer, monitor or webcam you own, step by step. Write each step, the driver or app it used (if any), the settings you changed, and how you tested it. If something went wrong, write the troubleshooting step that fixed it.",
"practice": [
{"task": "A new graphics driver makes the screen flicker. What can you do in Device Manager?", "answer": "Roll back the driver to the previous version."},
{"task": "Which printer type is best for printing many text documents cheaply?", "answer": "A laser printer."},
{"task": "Why give a network printer a reserved IP address?", "answer": "So its address never changes and computers can always find it."}
],
"quiz": [
{"q": "What does a device driver do?", "choices": ["Lets the operating system communicate with hardware", "Supplies power to the device", "Encrypts the device's data", "Connects the device to the internet"], "answer": 0, "explanation": "A driver translates between the operating system and the hardware."},
{"q": "Where is the safest place to get a driver for a new scanner?", "choices": ["A pop-up ad that offers free drivers", "The scanner maker's website or the OS update service", "A file shared on a forum", "Any site that ranks first in search"], "answer": 1, "explanation": "Use the manufacturer or the operating system's update service; unknown sites may bundle malware."},
{"q": "A presenter wants the same picture on the laptop screen and the projector. Which display mode fits?", "choices": ["Extend", "Duplicate", "Second screen only", "Rotate"], "answer": 1, "explanation": "Duplicate (mirror) shows the same image on both screens."}
],
"sources": [["Microsoft Support: Update drivers manually in Windows", "https://support.microsoft.com/en-us/windows/update-drivers-manually-in-windows-ec62f46c-ff14-c91d-eead-d7126dc1f7b6"], ["GCFGlobal: Setting up a computer", "https://edu.gcfglobal.org/en/computerbasics/setting-up-a-computer/1/"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
}
]
}
