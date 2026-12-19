UNIT = {
"title": "Infrastructure: networking, internet and cloud",
"summary": "How networks are built (LANs, WANs and the devices that connect them), how IP addresses, DHCP, DNS and ports get data to the right place, how Wi-Fi, Bluetooth and other wireless links work and how to secure a small network, the types of internet service, and what cloud computing and virtualization mean.",
"lessons": [
{
"title": "Network basics: types of networks and the devices that connect them",
"objective": "Distinguish LANs, WANs, PANs and other network types, and identify the job of a modem, router, switch, access point and firewall in a small network.",
"content": """A network is two or more devices connected so they can share data and resources such as files, printers and an internet connection. Nearly every IT job involves networks, and infrastructure is the largest Tech+ domain, so this lesson builds a picture you will use throughout the course.

Types of networks by size:
- PAN (personal area network): devices around one person, such as a phone, smartwatch and earbuds connected by Bluetooth.
- LAN (local area network): devices in one building or home, connected by Ethernet cables and Wi-Fi. A WLAN is a wireless LAN.
- MAN (metropolitan area network): networks across a city, such as a city government linking its offices.
- WAN (wide area network): networks that connect locations far apart. The internet is the largest WAN. Companies use WAN links or secure internet connections to join branch offices.
- SAN (storage area network): a dedicated high-speed network for storage in data centers.

Network devices and their jobs:
- Modem: connects your network to the internet service provider's line (cable, DSL, fiber or cellular). It translates between the provider's signal and your network. Fiber service uses an optical network terminal (ONT) for the same job.
- Router: moves traffic between networks, such as between your home LAN and the internet. It assigns local addresses, directs data to the right device, and usually performs network address translation (NAT) so many devices share one public internet address.
- Switch: connects many wired devices inside a LAN and sends each piece of data only to the device it is meant for, using MAC addresses. Offices use switches with many ports.
- Wireless access point (WAP or AP): lets wireless devices join a wired network. Larger buildings use several access points; home mesh systems spread Wi-Fi across a house the same way.
- Firewall: allows or blocks traffic based on rules, protecting a network from unwanted connections. Firewalls can be devices on the network or software on each computer.
Most homes and small offices use one box that combines a modem (sometimes), router, switch, access point and firewall. It is often called a wireless router or gateway. In business networks these jobs are usually separate devices.

Wired connections. Ethernet is the standard for wired LANs. Twisted-pair copper cables (Cat 5e, Cat 6, Cat 6a) with RJ45 connectors carry 1 Gbps or more over up to 100 meters. Fiber-optic cables carry light, are immune to electrical interference, and reach much farther at higher speeds, so they connect buildings and data centers. Wired connections are usually faster, steadier and more secure than wireless.

Clients and servers, and peer-to-peer. In a client-server network, clients (laptops, phones) request services and servers provide them. In a peer-to-peer network, devices share directly with each other without a central server, as when two laptops share a file over a local connection. Most organizations use client-server networks because they are easier to secure and manage.

Topology in brief. Most modern LANs use a star topology: every device connects to a central switch or access point. If one cable fails, only that device loses its connection. Mesh designs connect devices to several others, so traffic can take another path if one link fails; wireless mesh systems use this idea.

How data travels. Data is broken into small units called packets. Each packet carries the address it is going to and where it came from. Routers pass packets along the best path, and the receiving device puts them back together. Rules for how devices talk are called protocols; TCP/IP is the family of protocols the internet runs on.""",
"example": """Show me: drawing a small office network.

Rosa sets up a five-person office. The fiber provider's ONT connects to a router with a built-in firewall. The router plugs into an eight-port switch. Four desktops and a network printer connect to the switch with Cat 6 cables. A ceiling access point, also on the switch, covers laptops and phones. Rosa draws the diagram: internet, ONT, router/firewall, switch, then wired devices and the access point. When a desktop loses its connection, the diagram tells her to check its cable and switch port first, because the other devices are still online.""",
"terms": [
{"t": "LAN", "d": "Local area network: devices connected in one home or building."},
{"t": "WAN", "d": "Wide area network: networks connected over long distances; the internet is the largest."},
{"t": "Router", "d": "A device that forwards traffic between networks, such as a LAN and the internet."},
{"t": "Switch", "d": "A device that connects wired devices in a LAN and sends data to the right one."},
{"t": "Access point", "d": "A device that connects wireless devices to a wired network."},
{"t": "Firewall", "d": "Hardware or software that allows or blocks network traffic by rules."}
],
"apply": "Draw your home or school network as best you can: the internet connection, the modem or gateway, the router, any switches or mesh units, and at least five connected devices. Label each device's job, and mark which devices are wired and which are wireless.",
"practice": [
{"task": "Which device connects many wired computers inside an office LAN?", "answer": "A switch."},
{"task": "What type of network is a phone connected to a smartwatch and earbuds?", "answer": "A PAN (personal area network)."},
{"task": "Name one advantage of fiber-optic cable over copper.", "answer": "Any one: longer distance, higher speed, or immunity to electrical interference."}
],
"quiz": [
{"q": "Which device forwards traffic between a home network and the internet?", "choices": ["Switch", "Router", "Access point", "Keyboard"], "answer": 1, "explanation": "A router moves traffic between networks; a switch connects devices within one network."},
{"q": "What does a wireless access point do?", "choices": ["Lets wireless devices join a wired network", "Converts AC power to DC", "Stores files for the network", "Assigns domain names"], "answer": 0, "explanation": "An access point bridges wireless devices onto the wired network."},
{"q": "Which network type connects offices in different states?", "choices": ["PAN", "LAN", "WAN", "WLAN"], "answer": 2, "explanation": "A wide area network spans long distances, such as offices in different states."}
],
"sources": [["Cloudflare Learning Center: What is a LAN?", "https://www.cloudflare.com/learning/network-layer/what-is-a-lan/"], ["Cloudflare Learning Center: What is a router?", "https://www.cloudflare.com/learning/network-layer/what-is-a-router/"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "IP addresses, DHCP, DNS and ports",
"objective": "Explain how IP addresses, DHCP, DNS and port numbers work together to deliver data, and identify common ports and the difference between IPv4 and IPv6.",
"content": """When you type a website name and press Enter, several systems work together in less than a second to find the right server and the right program on it. These systems are the core of networking: addresses, automatic address assignment, name lookup and ports.

IP addresses. Every device on a network needs an Internet Protocol (IP) address, like a street address for data.
- IPv4 addresses are 32 bits long, written as four numbers from 0 to 255 separated by dots, such as 192.168.1.25. Each number is one byte, which is why 255 is the top value. IPv4 allows about 4.3 billion addresses, which is not enough for today's internet.
- IPv6 addresses are 128 bits long, written in eight groups of hexadecimal digits separated by colons, such as 2001:db8:85a3::8a2e:370:7334 (a double colon replaces groups of zeros). IPv6 has vastly more addresses and is used alongside IPv4 today.
- Private versus public. Inside homes and offices, devices use private IPv4 ranges such as 192.168.x.x, 10.x.x.x and 172.16.x.x to 172.31.x.x. These are not reachable directly from the internet. The router has a public IP address from the internet provider and uses NAT to share it among the private devices.
- An address starting with 169.254 (APIPA) means a Windows computer could not get an address from DHCP. That is a big troubleshooting clue: check the cable, the Wi-Fi connection or the DHCP server.
- 127.0.0.1 (localhost) is the loopback address: a device talking to itself, used for testing.

Other settings you will see: the subnet mask (such as 255.255.255.0) tells a device which addresses are on its own local network, and the default gateway is the router's address, where traffic for other networks is sent.

The MAC address. Every network interface also has a 48-bit MAC address, written in hex, such as 3C:52:82:1A:7F:04. The MAC address identifies the hardware on the local network; the IP address identifies where the device is on the network, and it can change.

DHCP (Dynamic Host Configuration Protocol). Typing addresses into every device by hand would be slow and error-prone. A DHCP server, usually built into the router, automatically hands each device an IP address, subnet mask, default gateway and DNS servers when it joins. The address is leased for a time and can change. Printers and servers often get a static address or a DHCP reservation so they can always be found at the same place.

DNS (Domain Name System). People remember names like www.example.com; computers need IP addresses. DNS is the internet's phone book: it translates domain names into IP addresses. If DNS fails, websites "won't load" even though the internet connection works; you could still reach a site by its IP address. A DNS problem is a common cause of the complaint "I'm connected but nothing loads."

Ports and protocols. An IP address gets data to the right device; a port number gets it to the right service on that device. Web servers listen on port 80 for HTTP and port 443 for HTTPS (encrypted). Common ports to know:
- 20/21 FTP (file transfer, unencrypted)
- 22 SSH (secure remote command line) and SFTP
- 23 Telnet (unencrypted remote access; avoid)
- 25 SMTP (sending email between servers)
- 53 DNS
- 80 HTTP and 443 HTTPS
- 110 POP3 and 143 IMAP (receiving email)
- 3389 RDP (Windows Remote Desktop)
Firewalls use ports in their rules, such as "allow 443 from the internet to the web server; block 3389."

TCP and UDP. Two transport protocols carry most traffic. TCP checks that every packet arrives in order and resends lost ones: good for web pages, email and file transfers. UDP sends without checking: faster, and good for live video, voice calls, games and DNS lookups, where speed matters more than a few lost packets.""",
"example": """Show me: troubleshooting 'connected but no internet.'

A student's laptop shows Wi-Fi bars but no websites load.
1. Kai checks the laptop's IP address (on Windows, ipconfig in the Command Prompt). It shows 169.254.10.4: an APIPA address. The laptop never got an address from DHCP.
2. He restarts the Wi-Fi connection; still 169.254. Other laptops are fine, so the router's DHCP works.
3. He forgets the network and reconnects with the correct password. The laptop now gets 192.168.1.57 with gateway 192.168.1.1.
4. Websites load. Kai documents: "Saved Wi-Fi profile was corrupt; deleted and reconnected."
Had the laptop gotten a normal address but names didn't load, Kai would have checked DNS next.""",
"terms": [
{"t": "IPv4", "d": "32-bit IP addresses written as four numbers from 0 to 255, such as 192.168.1.10."},
{"t": "IPv6", "d": "128-bit IP addresses written in hexadecimal groups separated by colons."},
{"t": "DHCP", "d": "A service that automatically assigns IP addresses and network settings."},
{"t": "DNS", "d": "The system that translates domain names into IP addresses."},
{"t": "Port", "d": "A number that identifies a specific service on a device, such as 443 for HTTPS."},
{"t": "Default gateway", "d": "The router address a device sends traffic to when the destination is on another network."}
],
"apply": "Find your device's IP address, default gateway and DNS servers (Windows: ipconfig /all; Mac: System Settings > Network > Details; phone: Wi-Fi settings, then the network's details). Write them down. Is your IP address private or public? Then look up which port each of these uses: HTTPS, SSH and DNS.",
"practice": [
{"task": "A computer has the address 169.254.33.8. What does this tell you?", "answer": "It is an APIPA address: the computer could not get an address from a DHCP server."},
{"task": "Which port does HTTPS use?", "answer": "Port 443."},
{"task": "Websites won't load by name, but they load when you type the IP address. Which service is failing?", "answer": "DNS."}
],
"quiz": [
{"q": "Which service automatically gives devices an IP address when they join a network?", "choices": ["DNS", "DHCP", "HTTPS", "SMTP"], "answer": 1, "explanation": "DHCP assigns IP addresses and related settings automatically."},
{"q": "What does DNS do?", "choices": ["Encrypts web traffic", "Translates domain names into IP addresses", "Connects printers to computers", "Speeds up hard drives"], "answer": 1, "explanation": "DNS works like a phone book, turning names such as example.com into IP addresses."},
{"q": "Which address is a valid IPv4 address?", "choices": ["192.168.1.300", "10.0.0.25", "2001:db8::1", "3C:52:82:1A:7F:04"], "answer": 1, "explanation": "IPv4 numbers run from 0 to 255; 300 is too large. The others are an IPv6 address and a MAC address."}
],
"sources": [["Cloudflare Learning Center: What is DNS?", "https://www.cloudflare.com/learning/dns/what-is-dns/"], ["Cloudflare Learning Center: What is my IP address?", "https://www.cloudflare.com/learning/dns/glossary/what-is-my-ip-address/"], ["IANA: Service name and transport protocol port number registry", "https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml"]]
},
{
"title": "Wireless networking: Wi-Fi, Bluetooth, NFC and securing a small network",
"objective": "Compare Wi-Fi standards and frequency bands with other wireless technologies, and configure the security settings of a small office or home wireless network.",
"content": """Wireless connections are everywhere, and most support calls about the internet are really calls about Wi-Fi. This lesson covers how Wi-Fi works, other short-range wireless links, and how to set up a secure small office/home office (SOHO) network.

Wi-Fi standards. Wi-Fi is based on the IEEE 802.11 family of standards. Newer standards are faster and handle crowded places better. The Wi-Fi Alliance gives recent standards simple generation names:
- 802.11n: Wi-Fi 4 (2.4 and 5 GHz)
- 802.11ac: Wi-Fi 5 (5 GHz)
- 802.11ax: Wi-Fi 6 (2.4 and 5 GHz) and Wi-Fi 6E (adds the 6 GHz band)
- 802.11be: Wi-Fi 7 (2.4, 5 and 6 GHz, with even wider channels)
Older standards (802.11a, b and g) still appear on exams and on very old devices. A network runs only as fast as the slowest standard both sides support.

Frequency bands. The band is the radio frequency, not the speed.
- 2.4 GHz reaches farther and passes through walls better, but is slower and more crowded (microwaves, Bluetooth and neighbors' networks share it).
- 5 GHz is faster with less interference, but shorter range.
- 6 GHz (Wi-Fi 6E and 7) is faster still and very uncrowded, with the shortest range.
Many routers broadcast more than one band. If a device far from the router drops often, the 2.4 GHz band may help; if a device near the router is slow, 5 or 6 GHz may help.

Signal problems. Walls, metal, water (including fish tanks and people), floors and distance weaken Wi-Fi. Interference from other networks or devices causes drops. Fixes include moving the router to a central, high, open spot, adding a mesh node or access point, changing the channel, and using a wired connection for devices that don't move.

Other wireless technologies:
- Bluetooth: short range (often about 10 meters) for headsets, keyboards, speakers and wearables. Devices pair once. Turn Bluetooth off or make devices non-discoverable when not needed.
- NFC (near-field communication): a few centimeters. Used for tap-to-pay, transit cards and pairing.
- RFID: tags read by radio, used for inventory, badges and toll tags; some tags have no battery.
- Cellular: 4G LTE and 5G connect phones and hotspots to a carrier's network over long distances.
- Infrared: line-of-sight, used mainly in TV remotes.

Setting up a secure SOHO wireless network. These steps appear often on CompTIA exams and protect real homes and offices:
1. Change the router's default administrator username and password. Default passwords are published online.
2. Update the router's firmware, and turn on automatic updates if available.
3. Use the strongest encryption your devices support: WPA3, or WPA2 with AES if some devices can't do WPA3. Never use WEP or an open network for private use; WEP is broken.
4. Set a strong, long Wi-Fi passphrase, different from the admin password.
5. Change the network name (SSID) from the default to one that doesn't reveal your name or address. Hiding the SSID adds little real security.
6. Turn off WPS (Wi-Fi Protected Setup), which has known weaknesses.
7. Create a guest network for visitors and IoT devices, separated from the main network.
8. Keep the router's firewall on, and turn off remote administration unless you need it.
9. Place the router centrally and adjust its power so the signal doesn't spread far beyond the building.

Public Wi-Fi. Open networks at cafes, airports and hotels may be monitored or faked. Avoid sensitive tasks on them, make sure sites use HTTPS, use a VPN if your school or employer provides one, and turn off automatic connection to open networks.""",
"example": """Show me: securing a family's new router.

Mr. Okafor's new router came with the SSID "NETGEAR-7731" and the admin password "password." His daughter Ada sets it up.
- She signs in to the router's admin page and changes the admin password to a long, unique one stored in the family password manager.
- She updates the firmware.
- She renames the SSID. Names like "Okafor-Home" or "Maple-Street-Net" would reveal the family's name or address, so she picks "BlueOtter."
- She chooses WPA3 Personal (WPA2/WPA3 mixed mode for an older printer) and a 20-character passphrase.
- She turns off WPS and remote management.
- She creates "BlueOtter-Guest" for visitors and moves the smart TV and doorbell camera to it.
She writes the settings on a card and keeps it in a safe place.""",
"terms": [
{"t": "802.11", "d": "The IEEE family of Wi-Fi standards, such as 802.11ax (Wi-Fi 6)."},
{"t": "SSID", "d": "The name of a wireless network."},
{"t": "WPA3", "d": "The current strongest Wi-Fi security standard; WPA2 with AES is the fallback."},
{"t": "WEP", "d": "An old, broken Wi-Fi encryption method that should never be used."},
{"t": "NFC", "d": "Near-field communication: very short-range wireless used for tap-to-pay and pairing."},
{"t": "Guest network", "d": "A separate wireless network for visitors and IoT devices, isolated from the main network."}
],
"apply": "Sign in to a router you are allowed to manage (your own, with permission). Check or write down: the Wi-Fi security mode, whether the admin password has been changed, whether WPS is on, whether a guest network exists and the firmware version. If you can't sign in to one, write the nine-step secure setup as a checklist you could hand a family member.",
"practice": [
{"task": "Which Wi-Fi band reaches farther through walls: 2.4 GHz or 5 GHz?", "answer": "2.4 GHz."},
{"task": "Which Wi-Fi security standard should never be used?", "answer": "WEP (and open networks for private use)."},
{"task": "What is the generation name for 802.11ax?", "answer": "Wi-Fi 6 (and Wi-Fi 6E when it adds the 6 GHz band)."}
],
"quiz": [
{"q": "Which is the first step when setting up a new home router securely?", "choices": ["Hide the SSID", "Change the default administrator password", "Turn on WPS", "Choose WEP encryption"], "answer": 1, "explanation": "Default admin passwords are public. Changing it comes first; hiding the SSID adds little, and WPS and WEP weaken security."},
{"q": "Which wireless technology is used for tap-to-pay at a checkout?", "choices": ["NFC", "802.11ac", "Infrared", "Cellular 5G"], "answer": 0, "explanation": "NFC works over a few centimeters and is used for contactless payments."},
{"q": "A laptop two floors away from the router drops its connection often. Which change is most likely to help?", "choices": ["Switch it to the 6 GHz band", "Use the 2.4 GHz band or add a mesh node or access point", "Turn on WEP", "Rename the SSID"], "answer": 1, "explanation": "2.4 GHz travels farther; adding an access point or mesh node brings the signal closer."}
],
"sources": [["Wi-Fi Alliance: Discover Wi-Fi security (WPA3)", "https://www.wi-fi.org/discover-wi-fi/security"], ["CISA: Home network security", "https://www.cisa.gov/news-events/news/home-network-security"], ["FTC: Using public Wi-Fi networks", "https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know"]]
},
{
"title": "Internet service types",
"objective": "Compare fiber, cable, DSL, cellular, fixed wireless and satellite internet service by speed, latency, availability and reliability, and recommend a service for a given situation.",
"content": """An internet service provider (ISP) connects homes and businesses to the internet. The type of connection decides how fast, how steady and how available it is. On the Tech+ exam, and when helping customers, you need to compare them.

Key terms first:
- Download speed: how fast data comes to you (streaming, browsing). Upload speed: how fast data goes out (video calls, posting video, backups to the cloud). Many plans have much lower upload than download speed.
- Latency: the delay before data arrives, in milliseconds. Low latency matters for video calls, online games and remote desktop.
- Symmetrical service has equal upload and download speed; asymmetrical service does not.
- Data caps limit how much data you can use in a month on some plans.

The main types of service:
- Fiber (fiber to the home or premises): light over glass fiber. The fastest and most reliable residential option, often symmetrical, with speeds of 1 Gbps or more and low latency. Availability is growing but still limited in many rural areas.
- Cable: uses the same coaxial cable network as cable TV, with a cable modem (DOCSIS standards). Fast downloads and widely available in towns and cities. Upload is usually much slower than download, and speed can dip at busy times because neighbors share the line.
- DSL (digital subscriber line): runs over telephone lines. Slower than cable or fiber, and speed drops the farther you are from the provider's equipment. Being replaced in many areas.
- Cellular (4G LTE and 5G): uses a mobile carrier's network, through a phone hotspot, a mobile hotspot device or a home 5G gateway. Good where wired service is poor, and portable. Speeds vary with signal and network load; some plans have data limits.
- Fixed wireless: an antenna on the building talks to a provider's tower in sight. Common in rural areas; needs a clear line of sight.
- Satellite: works almost anywhere with a view of the sky. Traditional satellites in high (geostationary) orbit have high latency, often over 500 milliseconds, which makes video calls and games feel laggy. Newer low Earth orbit (LEO) satellite services have much lower latency and higher speeds, but need clear sky views and can cost more. Heavy weather can interrupt both.
- Dial-up: uses a phone line and modem at very low speed. Mostly historic, but it still appears on exams.

Choosing a service. Match the service to the need and location:
- A remote worker who joins video calls all day needs good upload speed and low latency: fiber if available, then cable or a good 5G or LEO satellite option.
- A rural farm with no wired service: fixed wireless, cellular or satellite, depending on what reaches it.
- A small business that sends large files to clients: symmetrical fiber.
- A traveler: a phone hotspot or mobile hotspot device.
- A business that can't go offline: two connections from different types or providers (for example fiber plus cellular backup), so one can take over if the other fails.

Checking real-world speed. Advertised speeds are "up to" numbers. Use a speed test (the FCC and many providers offer them) while connected by Ethernet to see what the line delivers, then over Wi-Fi to see what the wireless adds or loses. If wired speed is good and Wi-Fi is slow, the problem is inside the building, not with the ISP.

Help for families. Low-cost internet programs exist through many providers and some state programs. The FCC's Broadband Map lets you see which providers say they serve an address.""",
"example": """Show me: recommending service for a home business.

Carla runs a bookkeeping business from her rural home. She uploads client files daily and joins video meetings. Her options: DSL at 25 Mbps down / 3 up, a 5G home gateway testing at 150 down / 20 up with 40 ms latency, or LEO satellite.

Her friend Theo compares: DSL's upload is too slow for her video calls. The 5G gateway gives good speeds and low enough latency, and costs less than satellite. He recommends the 5G gateway as the main line and keeps her phone's hotspot as a backup for meetings. He also suggests checking the FCC Broadband Map each year in case fiber reaches her road.""",
"terms": [
{"t": "ISP", "d": "Internet service provider: the company that connects you to the internet."},
{"t": "Fiber", "d": "Internet over glass fiber using light; very fast, low latency, often symmetrical."},
{"t": "DSL", "d": "Digital subscriber line: internet over telephone lines; slower and distance-limited."},
{"t": "Symmetrical", "d": "Service with the same upload and download speed."},
{"t": "LEO satellite", "d": "Low Earth orbit satellite internet with much lower latency than traditional satellite."},
{"t": "Data cap", "d": "A monthly limit on how much data a plan allows."}
],
"apply": "Look up your address (or your school's) on the FCC National Broadband Map. List the providers and connection types offered and their advertised speeds. Then run a speed test and write your download, upload and latency. Which service would you recommend for a student who streams lectures and joins video classes, and why?",
"practice": [
{"task": "Which service usually has the highest latency?", "answer": "Traditional geostationary satellite."},
{"task": "Which internet type uses the same coaxial cable as cable TV?", "answer": "Cable internet."},
{"task": "Wired speed tests at 300 Mbps, but Wi-Fi tests at 40 Mbps in the same room. Where is the problem?", "answer": "Inside the building: the Wi-Fi setup, not the ISP."}
],
"quiz": [
{"q": "Which internet service is usually the fastest and most reliable for a home where it is available?", "choices": ["DSL", "Dial-up", "Fiber", "Geostationary satellite"], "answer": 2, "explanation": "Fiber offers very high, often symmetrical speeds with low latency."},
{"q": "Why is traditional satellite internet a poor fit for online gaming?", "choices": ["It has very high latency", "It requires a telephone line", "It works only in cities", "It has no download speed"], "answer": 0, "explanation": "Signals travel to a satellite far above Earth and back, adding delay."},
{"q": "A rural home has no cable or fiber but has strong 5G coverage. Which option should be considered?", "choices": ["A cellular 5G home gateway", "Cable modem", "Fiber ONT", "Ethernet crossover cable"], "answer": 0, "explanation": "A 5G home gateway uses the carrier's cellular network where wired service is not available."}
],
"sources": [["FCC: National Broadband Map", "https://broadbandmap.fcc.gov/"], ["FCC: Broadband speed guide", "https://www.fcc.gov/consumers/guides/broadband-speed-guide"], ["FCC: Types of broadband connections", "https://www.fcc.gov/general/types-broadband-connections"]]
},
{
"title": "Cloud computing and virtualization",
"objective": "Explain virtualization and the cloud service models (IaaS, PaaS, SaaS) and deployment models (public, private, hybrid), and identify the benefits and risks of moving a service to the cloud.",
"content": """Much of today's technology runs in the cloud: email, file storage, streaming, school apps and the AI tools in the news. Cloud computing rests on an older idea, virtualization. Both appear on the Tech+ exam and in nearly every IT job.

Virtualization. Virtualization lets one physical computer run several virtual machines (VMs). Each VM acts like a separate computer with its own operating system and apps, sharing the real hardware. The software that creates and runs VMs is a hypervisor.
- A Type 1 (bare-metal) hypervisor runs directly on the hardware. Data centers and cloud providers use these.
- A Type 2 (hosted) hypervisor runs as an app on a normal operating system, such as VirtualBox on a laptop. It's great for learning: you can try Linux or test software safely without changing your main system.
Benefits: fewer physical servers (lower power and space costs), fast setup, easy backups through snapshots, and isolation, so a problem in one VM doesn't affect the others.
Containers are a lighter form of virtualization. Instead of a full operating system for each app, containers share the host's operating system kernel and package just the app and what it needs. They start in seconds and are widely used to run web services.

Cloud computing. Cloud computing means renting computing resources (servers, storage, databases, software) over the internet from a provider, paying for what you use instead of buying and running your own hardware. Key features: on-demand self-service, access from anywhere over the network, shared resources, rapid elasticity (scale up or down quickly) and measured service (pay per use). The U.S. National Institute of Standards and Technology (NIST) definition of cloud computing describes these traits.

Service models (who manages what):
- IaaS (infrastructure as a service): the provider gives you virtual servers, storage and networks; you manage the operating system and everything above it. Examples: virtual machines from Amazon Web Services (AWS), Microsoft Azure or Google Cloud.
- PaaS (platform as a service): the provider also manages the operating system and runtime; you bring your code and data. Developers use PaaS to run apps without managing servers.
- SaaS (software as a service): the provider runs the whole application; you just use it in a browser or app. Examples: web email, online office suites, customer-relationship systems and many school learning platforms.
A memory device: in SaaS you manage the least; in IaaS you manage the most.

Deployment models (who uses it):
- Public cloud: shared infrastructure run by a provider for many customers.
- Private cloud: cloud-style infrastructure used by one organization, in its own data center or hosted.
- Hybrid cloud: a mix of private (or on-premises) and public cloud working together.
- Community cloud: shared by organizations with common needs, such as government agencies.

Benefits of the cloud: no up-front hardware purchase, scaling for busy times, access from anywhere, built-in redundancy across data centers, and the provider handles much of the maintenance.

Risks and trade-offs: you depend on an internet connection and on the provider staying up; costs can grow if usage isn't watched; data may be stored in other places, which matters for privacy laws; and moving away from a provider can be hard (vendor lock-in). Security is shared: the provider secures the data centers and hardware, but the customer still must secure accounts, settings and data. Many cloud data leaks come from customer mistakes, such as storage left open to the public or accounts without multifactor authentication.

Where Tech+ leads: entry-level cloud certifications such as AWS Certified Cloud Practitioner and Microsoft Azure Fundamentals build directly on this lesson.""",
"example": """Show me: three ways to run one app.

A youth sports league needs a registration website.
- On-premises: buy a server, keep it in the office closet, install everything, and handle power, backups and repairs. High up-front cost.
- IaaS: rent a virtual server from a cloud provider and install the web software yourself. No hardware to buy, but someone must patch and secure the server.
- SaaS: sign up for an online registration service and configure the forms. The provider runs everything.
The volunteer treasurer chooses SaaS: no server to manage, it scales on registration day, and the league only needs to secure its admin accounts with strong passwords and multifactor authentication.""",
"terms": [
{"t": "Virtual machine", "d": "A software-based computer that runs its own operating system on shared hardware."},
{"t": "Hypervisor", "d": "Software that creates and runs virtual machines (Type 1 bare-metal, Type 2 hosted)."},
{"t": "Container", "d": "A lightweight package of an app and its needs that shares the host operating system."},
{"t": "IaaS", "d": "Infrastructure as a service: rented virtual servers, storage and networks."},
{"t": "PaaS", "d": "Platform as a service: a managed platform where developers run their code."},
{"t": "SaaS", "d": "Software as a service: a complete application used over the internet."}
],
"apply": "List five cloud services you use (email, storage, streaming, school or work apps). Label each as SaaS, PaaS or IaaS, and write one benefit and one risk of relying on it. Optional: install a free Type 2 hypervisor such as VirtualBox and create a Linux virtual machine, then note each step.",
"practice": [
{"task": "A company rents virtual servers and installs its own operating system. Which service model is this?", "answer": "IaaS."},
{"task": "What is the difference between a Type 1 and a Type 2 hypervisor?", "answer": "Type 1 runs directly on hardware; Type 2 runs as an app on an existing operating system."},
{"task": "Name one risk of moving to the cloud.", "answer": "Any one: dependence on the internet and provider, rising costs, vendor lock-in, data location and privacy concerns, or misconfigured security."}
],
"quiz": [
{"q": "A school uses an online learning platform in a browser with nothing to install or manage. Which cloud model is that?", "choices": ["IaaS", "PaaS", "SaaS", "On-premises"], "answer": 2, "explanation": "SaaS delivers a complete application over the internet."},
{"q": "What software creates and runs virtual machines?", "choices": ["Hypervisor", "Firewall", "Device driver", "Web browser"], "answer": 0, "explanation": "A hypervisor shares physical hardware among virtual machines."},
{"q": "An organization keeps sensitive records in its own data center and runs its website on a public cloud. Which deployment model is that?", "choices": ["Public", "Hybrid", "Community", "Peer-to-peer"], "answer": 1, "explanation": "A hybrid cloud mixes private or on-premises systems with public cloud."}
],
"sources": [["NIST SP 800-145: The NIST definition of cloud computing", "https://csrc.nist.gov/pubs/sp/800/145/final"], ["CISA: Cloud security technical reference architecture", "https://www.cisa.gov/resources-tools/resources/cloud-security-technical-reference-architecture"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
}
]
}
