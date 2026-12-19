# Official outline crosswalk for Computer and IT Fundamentals: the CompTIA Tech+ (FC0-U71) exam domains.
# Domain names and weights are from CompTIA's published objectives (read through search, December 2026); topic labels
# are McLearn's paraphrase of what each domain covers.
CROSSWALK = {
 "source": "CompTIA Tech+ (FC0-U71) exam objectives, domain weights as reproduced by several training providers, read through search December 2026",
 "note": "Weights are shares of the exam. Download the current objectives PDF from comptia.org: it is the official list and its numbering can change between versions.",
 "rows": [
  {"cat": "1.0 IT Concepts and Terminology", "weight": "13%", "status": "domain and weight confirmed by several published copies (via search)", "bank": ["IT Concepts and Terminology"], "topics": [
    ["Basics of computing: input, processing, output and storage", ["input", "processing", "output"]],
    ["Notational systems: binary, hexadecimal, decimal, octal", ["binary", "hexadecimal", "octal"]],
    ["Units of measure: storage, throughput, processing speed", ["megabyte", "mbps", "ghz"]],
    ["Troubleshooting methodology", ["troubleshooting", "theory of probable cause"]]]},
  {"cat": "2.0 Infrastructure", "weight": "24%", "status": "domain and weight confirmed by several published copies (via search)", "bank": ["Infrastructure"], "topics": [
    ["Computing devices and their purposes", ["server", "iot", "embedded"]],
    ["Internal computing components", ["motherboard", "cpu", "ram", "power supply"]],
    ["Storage types and locations", ["ssd", "hdd", "nas", "cloud storage"]],
    ["Peripherals, ports and connectors", ["usb", "hdmi", "rj45"]],
    ["Network devices and concepts: IP, DHCP, DNS, ports", ["router", "dhcp", "dns", "ipv4"]],
    ["Wireless technologies and securing a SOHO network", ["wi-fi", "wpa3", "bluetooth", "nfc"]],
    ["Internet service types", ["fiber", "dsl", "satellite", "cellular"]],
    ["Virtualization and cloud computing", ["virtual machine", "hypervisor", "iaas", "saas"]]]},
  {"cat": "3.0 Applications and Software", "weight": "18%", "status": "domain and weight confirmed by several published copies (via search)", "bank": ["Applications and Software"], "topics": [
    ["Operating system purpose, types and components", ["operating system", "kernel", "linux"]],
    ["File management and file systems", ["ntfs", "fat32", "exfat", "file extension"]],
    ["Software types and licensing", ["license", "open source", "subscription"]],
    ["Application installation, architecture and delivery models", ["three-tier", "system requirements", "cloud-hosted"]],
    ["Web browser features and configuration", ["browser", "cache", "cookie", "extension"]]]},
  {"cat": "4.0 Software Development Concepts", "weight": "13%", "status": "domain and weight confirmed by several published copies (via search)", "bank": ["Software Development Concepts"], "topics": [
    ["Programming language categories", ["compiled", "interpreted", "markup", "scripting"]],
    ["Programming fundamentals: variables, constants, data types, arrays", ["variable", "constant", "boolean", "array"]],
    ["Logic: pseudocode, flowcharts, branching, looping", ["pseudocode", "flowchart", "loop"]],
    ["Functions, objects and the development process", ["function", "method", "version control"]]]},
  {"cat": "5.0 Data and Database Fundamentals", "weight": "13%", "status": "domain and weight confirmed by several published copies (via search)", "bank": ["Data and Database Fundamentals"], "topics": [
    ["Value and types of data", ["structured", "unstructured", "data-driven"]],
    ["Database structures: relational and non-relational", ["primary key", "foreign key", "schema", "nosql"]],
    ["Database use and access methods, SQL", ["select", "insert", "programmatic"]],
    ["Data backups and data handling", ["backup", "incremental", "differential"]]]},
  {"cat": "6.0 Security", "weight": "19%", "status": "domain and weight confirmed by several published copies (via search)", "bank": ["Security"], "topics": [
    ["Confidentiality, integrity and availability; threats and malware", ["confidentiality", "integrity", "malware", "ransomware"]],
    ["Social engineering", ["phishing", "social engineering", "tailgating"]],
    ["Authentication, authorization, accounting; passwords and MFA", ["authentication", "authorization", "multifactor"]],
    ["Device security and hardening best practices", ["hardening", "patch", "firewall"]],
    ["Encryption, privacy and secure browsing", ["encryption", "hashing", "vpn", "privacy"]]]},
 ]
}
