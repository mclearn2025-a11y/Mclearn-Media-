UNIT = {
"title": "Data and database fundamentals",
"summary": "Why data is valuable and how structured, semi-structured and unstructured data differ; how relational and non-relational databases organize data with tables, records, fields, keys and schemas; how SQL and other access methods create, read, change and protect data; and how backups and good data handling keep it safe.",
"lessons": [
{
"title": "The value of data and the types of data",
"objective": "Explain how organizations turn data into decisions, and classify data as structured, semi-structured or unstructured, and as quantitative or qualitative.",
"content": """Data is often called the most valuable asset an organization has. Stores decide what to stock from sales data, hospitals track patient outcomes, cities plan bus routes from rider counts, and AI systems are trained on huge amounts of data. Tech+ expects you to explain why data matters and how it is classified.

From data to decisions. Recall the difference from Unit 1: data is raw facts; information is data processed into meaning. A common way to describe the climb is the data, information, knowledge, wisdom chain:
- Data: 1,240 sales of umbrellas.
- Information: umbrella sales are up 60 percent on rainy weeks.
- Knowledge: when the forecast shows rain, demand jumps.
- Action or wisdom: order extra umbrellas when rain is forecast.
Data-driven decision-making means using evidence like this instead of guesses. It needs data that is accurate, complete, timely and relevant. Poor-quality data, such as duplicates, typos and missing values, leads to poor decisions ("garbage in, garbage out").

How data creates value:
- Understanding customers and users: what they buy, when and why.
- Improving operations: finding slow steps, reducing waste, predicting when equipment needs maintenance.
- Planning: forecasting demand, budgets and staffing.
- Products: recommendations, personalization and AI features are built on data.
- Compliance and reporting: governments and funders require accurate records.
Because data is valuable, it is also a target for theft, and it must be protected by law and by good practice.

Data as an asset. Organizations treat data like property: it has value, an owner, rules about who can use it, and a life cycle (created, stored, used, shared, archived, destroyed). Intellectual property, trade secrets, customer lists and research data can be worth more than buildings or equipment.

Structured, semi-structured and unstructured data:
- Structured data fits a fixed format of rows and columns with defined types, like a spreadsheet or a relational database table: customer ID, name, ZIP code, order total. It is easy to search, sort and analyze.
- Semi-structured data has some organization (tags or keys) but no fixed table shape. Examples: JSON and XML files, email (with structured headers such as From, To and Date, and a free-text body), and many web and app data feeds.
- Unstructured data has no predefined model: documents, photos, videos, audio recordings, social media posts. Most of the world's data is unstructured. It takes more effort, and often AI tools, to analyze.

Quantitative and qualitative data:
- Quantitative data is numbers you can measure or count: temperature, price, number of visits.
- Qualitative data describes qualities in words or categories: customer comments, favorite color, interview notes.
Both matter. Numbers show what is happening; comments often explain why.

Where data comes from. Sensors and IoT devices, transactions (sales, payments), forms and surveys, website and app logs, social media, public data sets (such as government statistics) and purchased data. Each source has its own quality and privacy concerns.

Data and privacy. Personally identifiable information (PII), such as names, Social Security numbers, birthdays, addresses and phone numbers, can identify a person. Protected health information (PHI) is covered by health privacy laws such as HIPAA in the United States, and student education records by FERPA. Collect only the data you need, keep it secure, and follow the organization's rules about who may see it.

Data and AI. Machine learning systems learn patterns from data. If the data is incomplete or biased, the system's results will be too. That is why data quality, labeling and fairness checks are now central IT and data jobs.""",
"example": """Show me: classifying a coffee shop's data.

Mia manages a coffee shop's records.
- Sales table (date, item, size, price, payment type): structured and quantitative.
- Online orders exported as JSON: semi-structured.
- Customer comment cards: unstructured and qualitative.
- Security camera video: unstructured.
She turns sales data into information ("oat milk lattes doubled since September"), compares it with comment cards ("people ask for more dairy-free choices"), and decides to add two new dairy-free drinks: a data-driven decision. She keeps the loyalty program's phone numbers (PII) in a system only managers can open.""",
"terms": [
{"t": "Structured data", "d": "Data organized in a fixed format of rows and columns."},
{"t": "Semi-structured data", "d": "Data with tags or keys but no fixed table shape, such as JSON or XML."},
{"t": "Unstructured data", "d": "Data with no predefined model, such as documents, photos and video."},
{"t": "Quantitative data", "d": "Numeric data that can be measured or counted."},
{"t": "Qualitative data", "d": "Descriptive data in words or categories."},
{"t": "PII", "d": "Personally identifiable information: data that can identify a specific person."}
],
"apply": "Pick an organization you know (a school, church, team or store). List six kinds of data it keeps. Classify each as structured, semi-structured or unstructured and as quantitative or qualitative, mark any that contain PII, and write one decision the organization could make with that data.",
"practice": [
{"task": "Is an email message structured, semi-structured or unstructured?", "answer": "Semi-structured: its headers are organized, but the body is free text."},
{"task": "Is 'The service was friendly' quantitative or qualitative?", "answer": "Qualitative."},
{"task": "What does 'garbage in, garbage out' mean?", "answer": "Poor-quality input data produces poor-quality results and decisions."}
],
"quiz": [
{"q": "Which is an example of structured data?", "choices": ["A spreadsheet of order numbers, dates and totals", "A folder of vacation photos", "A recorded phone call", "A handwritten letter"], "answer": 0, "explanation": "Rows and columns with defined fields are structured data."},
{"q": "A JSON file from a web service is usually what kind of data?", "choices": ["Structured", "Semi-structured", "Unstructured", "Analog"], "answer": 1, "explanation": "JSON uses keys and nesting but no fixed table, so it is semi-structured."},
{"q": "Which is personally identifiable information?", "choices": ["The average age of all customers", "A customer's full name and home address", "The number of sales last month", "The store's opening hours"], "answer": 1, "explanation": "A name with an address identifies a specific person; averages and totals do not."}
],
"sources": [["U.S. Department of Labor: Guidance on the protection of PII", "https://www.dol.gov/general/ppii"], ["HHS: Summary of the HIPAA Privacy Rule", "https://www.hhs.gov/hipaa/for-professionals/privacy/laws-regulations/index.html"], ["Data.gov: U.S. government open data", "https://data.gov/"]]
},
{
"title": "Databases: relational and non-relational structures",
"objective": "Describe how relational databases organize data with tables, records, fields, primary and foreign keys, constraints and schemas, and compare them with non-relational (NoSQL) databases and flat files.",
"content": """When data grows beyond a few hundred rows or many people need it at once, organizations use a database: an organized collection of data managed by a database management system (DBMS). Tech+ asks you to know how databases are structured and how they differ from a simple file.

Flat files versus databases. A flat file is a single table of data stored in a file, such as a spreadsheet or a CSV (comma-separated values) text file. Flat files are simple and portable, and great for small lists. They struggle when:
- Many people need to edit at the same time.
- The same data repeats in many rows (a customer's address typed into every order), which wastes space and leads to mismatches when it changes.
- The data is large, or needs strict rules and security.
Databases solve these problems. They support many users at once, enforce rules, scale to huge sizes, control access and recover from failures.

Relational databases. A relational database stores data in tables that relate to one another. Examples of relational DBMSs: Microsoft SQL Server, MySQL, PostgreSQL, Oracle Database and SQLite. Key vocabulary:
- Table: a set of data about one kind of thing, such as Customers or Orders.
- Record (row or tuple): one item in the table, such as one customer.
- Field (column or attribute): one piece of information stored for every record, such as LastName or Email.
- Primary key: a field (or set of fields) whose value uniquely identifies each record, such as CustomerID. It can't be empty or repeat.
- Foreign key: a field in one table that refers to the primary key of another table, creating a relationship. The Orders table has a CustomerID field that points to the Customers table.
- Relationships: one-to-one, one-to-many (one customer, many orders) and many-to-many (students and classes, usually handled through a linking table).
- Constraints: rules the database enforces, such as NOT NULL (a value is required), UNIQUE (no duplicates), data types (a date field accepts only dates) and foreign key rules (you can't add an order for a customer who doesn't exist). Constraints protect data quality.
- Schema: the blueprint of the database: its tables, fields, data types, keys and relationships.
- Normalization: organizing tables so each fact is stored once, reducing repeated data. The customer's address lives in Customers, not in every order.

Non-relational (NoSQL) databases. Not all data fits neatly into tables. NoSQL databases store data in other shapes and are often used for very large, fast-changing or semi-structured data:
- Document databases store records as documents, often JSON (example: MongoDB). Each document can have different fields.
- Key-value stores keep simple pairs, like a giant dictionary, for very fast lookups (example: Redis). Used for caching and session data.
- Column-family (wide-column) databases store data by columns for huge data sets spread across many servers (example: Apache Cassandra).
- Graph databases store nodes and the relationships between them (example: Neo4j). Good for social networks, recommendations and fraud detection, where connections matter most.
NoSQL databases usually scale out across many servers easily and allow flexible schemas; relational databases are strong on consistency, complex queries and enforced relationships. Many systems use both.

Databases behind everyday life. Your bank balance, a school's grades, a store's inventory, your playlists and a hospital's patient records all live in databases. Websites are typically three-tier apps (Unit 4) with a database as the data tier.

Who works with databases. Database administrators (DBAs) install, secure, back up and tune databases. Developers write code that reads and writes data. Data analysts query data to answer questions. All of them need the concepts in this lesson.""",
"example": """Show me: designing two tables for a lending library of tools.

Members table: MemberID (primary key), FirstName, LastName, Phone (NOT NULL), JoinDate (date).
Loans table: LoanID (primary key), MemberID (foreign key to Members), ToolName, DateOut, DateDue.

One member can have many loans: a one-to-many relationship. The member's phone number is stored once in Members, not in every loan (normalization). If someone tries to record a loan for MemberID 999 and no such member exists, the foreign key constraint rejects it.

A flat spreadsheet with every column in one sheet would repeat each member's phone number on every loan row, and updating a phone number would mean finding every copy.""",
"terms": [
{"t": "Database", "d": "An organized collection of data managed by a database management system (DBMS)."},
{"t": "Record", "d": "One row in a table: all the data about one item."},
{"t": "Field", "d": "One column in a table: one attribute stored for every record."},
{"t": "Primary key", "d": "A field that uniquely identifies each record in a table."},
{"t": "Foreign key", "d": "A field that refers to another table's primary key, linking the tables."},
{"t": "Schema", "d": "The structure of a database: its tables, fields, data types, keys and relationships."}
],
"apply": "Design a small relational database for something you know (a sports team, a church food drive, a class). Draw two or three tables with their fields, mark each primary key and foreign key, give each field a data type, and add one constraint. Explain one problem your design avoids that a single flat spreadsheet would have.",
"practice": [
{"task": "What makes a good primary key?", "answer": "A value that is unique for every record and never empty, such as a generated ID number."},
{"task": "In a school database, one teacher teaches many classes. What kind of relationship is that?", "answer": "One-to-many."},
{"task": "Which NoSQL type is best for mapping friendships in a social network?", "answer": "A graph database."}
],
"quiz": [
{"q": "In a relational database, what is a foreign key?", "choices": ["A field that refers to the primary key of another table", "A password for the database", "A field that holds only foreign-language text", "A backup copy of a table"], "answer": 0, "explanation": "A foreign key links a record to a record in another table."},
{"q": "Which term means one row of data in a table?", "choices": ["Field", "Record", "Schema", "Constraint"], "answer": 1, "explanation": "A record (row) holds all the data about one item; a field is a column."},
{"q": "Which is a document (NoSQL) database feature?", "choices": ["Records are stored as flexible documents such as JSON", "Every table must have the same columns", "It can only store numbers", "It is the same thing as a CSV file"], "answer": 0, "explanation": "Document databases store JSON-like documents whose fields can differ."}
],
"sources": [["Khan Academy: Intro to SQL: Querying and managing data", "https://www.khanacademy.org/computing/computer-programming/sql"], ["PostgreSQL documentation: Tutorial", "https://www.postgresql.org/docs/current/tutorial.html"], ["MongoDB: What is a document database?", "https://www.mongodb.com/resources/basics/databases/document-databases"]]
},
{
"title": "Working with databases: SQL and access methods",
"objective": "Read and write basic SQL statements (SELECT, INSERT, UPDATE, DELETE and CREATE TABLE), sort them into data manipulation and data definition commands, and compare the ways people and programs access databases.",
"content": """Knowing how a database is organized is half the story. The other half is how people and programs get data in and out. SQL (Structured Query Language) is the standard language for relational databases, and the Tech+ exam expects you to recognize basic commands.

SQL statements fall into groups:
- Data definition language (DDL) defines and changes the structure (schema):
  - CREATE: make a new database, table or index. CREATE TABLE Students (StudentID INT PRIMARY KEY, FirstName VARCHAR(50), GradeLevel INT);
  - ALTER: change a table, such as adding a column. ALTER TABLE Students ADD Email VARCHAR(100);
  - DROP: delete a whole table or database, structure and data together. DROP TABLE OldScores; Use with great care.
- Data manipulation language (DML) works with the data inside tables:
  - SELECT: read data. SELECT FirstName, GradeLevel FROM Students WHERE GradeLevel = 10 ORDER BY FirstName;
  - INSERT: add new records. INSERT INTO Students (StudentID, FirstName, GradeLevel) VALUES (101, 'Aaliyah', 10);
  - UPDATE: change existing records. UPDATE Students SET GradeLevel = 11 WHERE StudentID = 101;
  - DELETE: remove records. DELETE FROM Students WHERE StudentID = 101;
- Data control language (DCL) manages permissions: GRANT gives a user rights; REVOKE takes them away.

Reading a SELECT statement:
- SELECT lists the columns to show (SELECT * means all columns).
- FROM names the table.
- WHERE filters rows by a condition (WHERE State = 'MS' AND Total > 100).
- ORDER BY sorts the results (ASC for ascending, DESC for descending).
- Functions such as COUNT, SUM, AVG, MIN and MAX summarize data: SELECT COUNT(*) FROM Orders WHERE Status = 'Open';
- JOIN combines rows from related tables using their keys: SELECT Customers.Name, Orders.Total FROM Customers JOIN Orders ON Customers.CustomerID = Orders.CustomerID;

A critical safety point. UPDATE and DELETE without a WHERE clause change or remove every row in the table. Always write the WHERE clause first, test it with a SELECT to see which rows it matches, and make sure there's a recent backup.

Ways to access a database. Tech+ lists several access methods:
- Direct or manual access: a database administrator connects with a database tool or command line and runs queries or changes directly. Powerful, so it's limited to trained, authorized people.
- Programmatic access: an application's code connects to the database and runs queries, often through an API or a library. This is how websites and apps read and save data. Developers use parameterized queries so user input can't be used to inject SQL commands (SQL injection is a common attack).
- User interface or utility access: a graphical tool or form lets people view and edit data without writing SQL, such as a front-end form in Microsoft Access, a database management app, or a company's web screen for staff.
- Query and report builders: tools that let users build queries by choosing fields and filters, and produce reports and dashboards, such as those in business intelligence software. Analysts use these heavily.

Permissions and security. Databases have their own accounts and permissions. Follow least privilege: a reporting tool may only need SELECT on certain tables; only administrators should be able to DROP tables. Log who changes what. Encrypt sensitive data, and keep the database server off the public internet whenever possible.

Transactions. Databases group related changes into a transaction that either finishes completely or not at all. When you move money between bank accounts, the withdrawal and the deposit happen together, or neither happens. This keeps data consistent even if a system crashes in the middle.

Practice safely. Free tools, such as the SQLite database or the online SQL lessons from Khan Academy and others, let you practice every command here without risk to real data.""",
"example": """Show me: answering a manager's question with SQL.

A thrift store's database has a Donations table with DonationID, Item, Category, Price and DateReceived. The manager asks, "How many clothing items came in this month, and which are the five most expensive?"

  SELECT COUNT(*) FROM Donations WHERE Category = 'Clothing' AND DateReceived >= '2026-12-01';
  SELECT Item, Price FROM Donations WHERE Category = 'Clothing' ORDER BY Price DESC LIMIT 5;

Later, a jacket's price was entered wrong. Before changing it, the volunteer runs SELECT * FROM Donations WHERE DonationID = 4471; to confirm it's the right record, then UPDATE Donations SET Price = 18.00 WHERE DonationID = 4471;""",
"terms": [
{"t": "SQL", "d": "Structured Query Language: the standard language for relational databases."},
{"t": "SELECT", "d": "The SQL command that reads data from tables."},
{"t": "DDL", "d": "Data definition language: commands such as CREATE, ALTER and DROP that change structure."},
{"t": "DML", "d": "Data manipulation language: commands such as SELECT, INSERT, UPDATE and DELETE that work with data."},
{"t": "Query", "d": "A request for data from a database."},
{"t": "SQL injection", "d": "An attack that slips SQL commands into user input; prevented with parameterized queries."}
],
"apply": "Use a free SQL practice site or SQLite. Create a table for something you collect or track (books, games, recipes) with at least four fields and a primary key. Insert five records, then write and run a SELECT with WHERE, one with ORDER BY, one using COUNT, and one UPDATE that uses WHERE. Write down each statement and its result.",
"practice": [
{"task": "Which SQL command adds a new record to a table?", "answer": "INSERT."},
{"task": "Is ALTER part of DDL or DML?", "answer": "DDL: it changes the table's structure."},
{"task": "What happens if you run DELETE FROM Customers; with no WHERE clause?", "answer": "Every row in the Customers table is deleted."}
],
"quiz": [
{"q": "Which SQL statement reads data without changing it?", "choices": ["SELECT", "UPDATE", "DROP", "INSERT"], "answer": 0, "explanation": "SELECT retrieves data; the others add, change or remove data or structure."},
{"q": "Which command removes an entire table and its structure?", "choices": ["DELETE", "DROP", "ALTER", "SELECT"], "answer": 1, "explanation": "DROP removes the table itself. DELETE removes rows but keeps the table."},
{"q": "A sales app saves orders to its database through its own code. Which access method is this?", "choices": ["Programmatic access", "Manual access", "Report builder", "Flat-file import"], "answer": 0, "explanation": "When application code connects and runs queries, that is programmatic access."}
],
"sources": [["Khan Academy: Intro to SQL", "https://www.khanacademy.org/computing/computer-programming/sql"], ["SQLite: Documentation (free database)", "https://www.sqlite.org/docs.html"], ["OWASP: SQL injection prevention cheat sheet", "https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html"]]
},
{
"title": "Backups, data storage and data handling",
"objective": "Compare full, incremental and differential backups, apply the 3-2-1 backup rule, and choose backup and data-handling practices that protect against loss, ransomware and privacy breaches.",
"content": """Every storage device eventually fails, people delete things by mistake, and ransomware encrypts files and demands payment. A good backup is the difference between a bad afternoon and losing years of work. Tech+ tests backup types and best practices.

What a backup is. A backup is a separate copy of data that you can restore if the original is lost or damaged. Syncing is not the same as backing up: if a synced cloud folder deletes or encrypts a file, the change syncs everywhere. A real backup keeps older versions you can go back to.

Backup types:
- Full backup: copies all selected data every time. Simplest to restore (one set), but takes the most time and space.
- Incremental backup: copies only what changed since the last backup of any kind. Fast and small each day, but restoring needs the last full backup plus every incremental after it, in order.
- Differential backup: copies everything that changed since the last full backup. Each differential grows during the week, but restoring needs only the last full backup plus the latest differential.
A common schedule: a full backup every Sunday, then incremental or differential backups each night.
- Snapshot: a point-in-time copy of a whole system or volume, common with virtual machines and storage systems. Useful for quick rollback, but a snapshot stored on the same system is not a full replacement for an off-site backup.
- Image backup: a complete copy of a drive, including the operating system, so a whole computer can be restored at once.

The 3-2-1 rule. A widely recommended practice, including in CISA guidance:
- 3 copies of important data (the original plus two backups),
- on 2 different types of storage (for example an internal drive and an external drive or NAS),
- with 1 copy off-site (in the cloud or another location), so a fire, flood or theft doesn't destroy everything.
Many organizations add an offline or immutable copy (one that can't be changed or deleted for a set time), because ransomware tries to find and encrypt backups too.

Backup locations:
- Local: an external drive or NAS. Fast to restore, but at risk from the same disaster, and from ransomware if always connected.
- Cloud: an online backup service. Off-site and automatic; restoring large amounts takes time and depends on internet speed.
- Off-site physical: drives or tapes stored at another site.

Test your backups. A backup that has never been restored is a hope, not a plan. Regularly restore a few files, and occasionally a whole system, to prove it works. Check that backup jobs actually ran, and watch for error messages.

Recovery goals. Two terms help decide how often to back up:
- How much data can we afford to lose? (If losing a day's work is acceptable, nightly backups may be enough; a bank needs far more.) This is the recovery point objective (RPO).
- How fast must we be running again? This is the recovery time objective (RTO).

Data handling and retention:
- Classify data by sensitivity (public, internal, confidential, restricted) and protect it accordingly.
- Keep data only as long as needed, following legal retention rules; then dispose of it securely.
- Secure disposal: simply deleting a file or formatting a drive may leave recoverable data. Use secure wipe tools for drives being reused, and physical destruction (shredding, degaussing for magnetic drives) for drives being thrown away. NIST's media sanitization guidance (SP 800-88) describes clear, purge and destroy methods.
- Encrypt backups that contain sensitive information, and protect backup accounts with strong passwords and multifactor authentication.
- Follow privacy laws and policies for PII, health and student records.

Everyday backups for people. Turn on your phone's cloud backup, back up your computer to an external drive and a cloud service, and store important documents (IDs, insurance, school records) as encrypted digital copies plus a safe paper copy.""",
"example": """Show me: restoring after ransomware at a small dental office.

On Thursday, ransomware encrypts the office's shared drive. Because the IT contractor followed 3-2-1 with an offline copy:
- Copy 1: the server (encrypted by the attack, unusable).
- Copy 2: a NAS that received nightly incremental backups, also hit because it was always connected.
- Copy 3: a cloud backup with 30 days of versions that the ransomware couldn't reach, protected by multifactor authentication.
The contractor wipes and rebuilds the server, restores Sunday's full backup plus Monday, Tuesday and Wednesday's incrementals from the cloud, and the office reopens Friday, losing only Thursday morning's work. Afterward, the contractor makes the NAS copy disconnected (offline) when not running backups, and documents the incident.""",
"terms": [
{"t": "Full backup", "d": "A copy of all selected data each time."},
{"t": "Incremental backup", "d": "A copy of only the data changed since the last backup of any kind."},
{"t": "Differential backup", "d": "A copy of all data changed since the last full backup."},
{"t": "3-2-1 rule", "d": "Three copies of data, on two types of storage, with one copy off-site."},
{"t": "Immutable backup", "d": "A backup that can't be changed or deleted for a set period, protecting against ransomware."},
{"t": "Data sanitization", "d": "Securely removing data from storage so it can't be recovered."}
],
"apply": "Write a backup plan for your own files or for a small organization you know. Name what is backed up, the backup type and schedule, where each of the three copies lives (showing how it meets 3-2-1), how often you'll test a restore, and how old drives will be wiped or destroyed. Then turn on at least one backup you don't have yet.",
"practice": [
{"task": "To restore from Sunday's full backup and nightly incrementals on Thursday, which sets do you need?", "answer": "Sunday's full backup plus Monday's, Tuesday's and Wednesday's incrementals, in order."},
{"task": "To restore from Sunday's full backup and nightly differentials on Thursday, which sets do you need?", "answer": "Sunday's full backup plus Wednesday's differential."},
{"task": "Why isn't a synced cloud folder a true backup?", "answer": "Deletions and encrypted files sync to every copy; a backup keeps older versions you can restore."}
],
"quiz": [
{"q": "Which backup type copies only the data that changed since the last backup of any kind?", "choices": ["Full", "Incremental", "Differential", "Image"], "answer": 1, "explanation": "Incremental backups copy changes since the most recent backup, full or incremental."},
{"q": "What does the 3-2-1 backup rule recommend?", "choices": ["Three copies, two storage types, one off-site", "Three backups a day for two weeks", "Three drives in RAID 1", "Three passwords for two accounts"], "answer": 0, "explanation": "Keep three copies on two different media with one stored off-site."},
{"q": "What is the best way to know a backup will work in an emergency?", "choices": ["Test restoring files from it regularly", "Make the backup file names longer", "Back up only once a year", "Store it on the same drive as the original"], "answer": 0, "explanation": "Only a tested restore proves the backup is usable."}
],
"sources": [["CISA: Data backup options (PDF)", "https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf"], ["CISA: Stop Ransomware guide", "https://www.cisa.gov/stopransomware/ransomware-guide"], ["NIST SP 800-88 Rev. 1: Guidelines for media sanitization", "https://csrc.nist.gov/pubs/sp/800/88/r1/final"]]
}
]
}
