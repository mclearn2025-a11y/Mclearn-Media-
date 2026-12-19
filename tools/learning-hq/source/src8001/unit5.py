UNIT = {
"title": "Software development concepts",
"summary": "How programming languages are grouped (compiled, interpreted, scripting, markup, query and assembly); the building blocks of every program (variables, constants, data types and arrays); program logic with pseudocode, flowcharts, branching and loops; and functions, objects and how software teams plan, build and track code.",
"lessons": [
{
"title": "Programming language categories",
"objective": "Classify programming languages as compiled, interpreted, scripting, markup, query or assembly, and match each category to a typical use.",
"content": """Every app, website and AI tool was written in a programming language. You don't have to be a programmer to pass Tech+, but you do need to know how languages are grouped and what each group is used for. This also helps you talk with developers and decide whether a coding career might fit you.

How code becomes something a computer can run. CPUs only understand machine code: binary instructions specific to the processor. Humans write source code in a language people can read, and it must be translated.

Compiled languages. A compiler translates the whole program into machine code ahead of time, producing an executable file (such as an .exe on Windows). Compiled programs usually run fast, and the source code doesn't have to be shared to run them. The trade-off: you must recompile for each platform and after every change. Examples: C, C++, Rust, Go. (Java and C# compile to an in-between form called bytecode that a runtime then runs, a hybrid approach.) Used for operating systems, games, device drivers and performance-critical software.

Interpreted languages. An interpreter reads and runs the source code line by line at the moment the program runs. This makes them quick to write and test, and the same code runs on any system with the interpreter. They are often slower than compiled code. Examples: Python, JavaScript, Ruby and PHP. Python is the most common first language for learners and is widely used for data analysis, automation and artificial intelligence. JavaScript runs in every web browser and powers interactive websites.

Scripting languages. Scripting languages are interpreted languages used to automate tasks and control other programs. Examples:
- PowerShell: automates Windows administration.
- Bash: the Linux and macOS shell for running commands and scripts.
- Python and JavaScript are also widely used for scripting.
A short script can, for example, create 50 user accounts, rename hundreds of files or back up a folder every night. Scripting is one of the most useful skills for IT support staff.

Markup languages. Markup languages describe the structure and presentation of content; they don't perform logic or calculations. Examples:
- HTML (HyperText Markup Language): the structure of every web page, using tags such as <h1> for a heading and <p> for a paragraph.
- XML: stores and carries data with custom tags.
- Markdown: lightweight formatting for notes and documentation.
CSS (Cascading Style Sheets) styles web pages (colors, fonts, layout); it is a style sheet language, not a programming language. Exam questions often check that you know HTML is markup, not a programming language.

Query languages. Query languages ask questions of databases. SQL (Structured Query Language) is the standard for relational databases: SELECT name FROM customers WHERE state = 'MS'; returns the names of customers in Mississippi. Unit 6 covers SQL in more depth.

Assembly language. Assembly is a low-level language that uses short words (mnemonics such as MOV and ADD) that map almost one-to-one to machine instructions for a specific processor. It's used where every bit of speed or control matters: some parts of operating systems, device firmware and embedded systems. It's hard to write and isn't portable between processor types.

High-level versus low-level. High-level languages (Python, Java) are closer to human language and hide hardware details. Low-level languages (assembly, machine code) are close to the hardware. Higher-level code is faster to write; lower-level code gives more control.

Choosing a language. Developers choose by the job: JavaScript, HTML and CSS for websites; Swift for Apple apps and Kotlin for Android apps; Python for data and AI; SQL for databases; C or C++ for systems and games; PowerShell or Bash for administration. Many careers use more than one.

AI coding assistants now suggest and write code. They speed up work, but a person still has to understand the code, test it, and check it for security problems, so the fundamentals in this unit still matter.""",
"example": """Show me: one task, three kinds of code.

Task: show the message "Hello, Tech+" to a user.
- Python (interpreted): print("Hello, Tech+"). Run it with the Python interpreter and it shows the message.
- HTML (markup): <h1>Hello, Tech+</h1>. It doesn't run logic; it tells the browser to display a heading.
- PowerShell (scripting): Write-Output "Hello, Tech+". An admin might add this to a script that also creates user accounts.
A C program that prints the same line must be compiled first, producing an executable file you then run.""",
"terms": [
{"t": "Source code", "d": "The human-readable instructions a programmer writes."},
{"t": "Compiler", "d": "A program that translates the whole source code into machine code before it runs."},
{"t": "Interpreter", "d": "A program that reads and runs source code line by line at run time."},
{"t": "Scripting language", "d": "A language used to automate tasks, such as PowerShell or Bash."},
{"t": "Markup language", "d": "A language that structures content, such as HTML; it doesn't perform logic."},
{"t": "Assembly language", "d": "A low-level language of short mnemonics that map closely to machine instructions."}
],
"apply": "Visit a free online code editor (for example the Python tutorial on python.org or a browser-based HTML playground). Write and run one line of Python that prints your name, and one HTML heading with your name. Then write two sentences explaining which one is a programming language and which is a markup language, and why.",
"practice": [
{"task": "Which category is SQL?", "answer": "A query language, used to work with databases."},
{"task": "Name one advantage of compiled code and one of interpreted code.", "answer": "Compiled: usually runs faster. Interpreted: quick to write and test, and runs on any system with the interpreter."},
{"task": "Which language would an admin most likely use to automate Windows tasks?", "answer": "PowerShell."}
],
"quiz": [
{"q": "Which of these is a markup language?", "choices": ["Python", "HTML", "C++", "Assembly"], "answer": 1, "explanation": "HTML structures web content with tags; it doesn't perform logic."},
{"q": "What does a compiler do?", "choices": ["Translates the whole program into machine code before it runs", "Runs the program one line at a time", "Styles a web page", "Searches a database"], "answer": 0, "explanation": "A compiler converts source code into an executable ahead of time."},
{"q": "Which language is designed to retrieve data from a relational database?", "choices": ["SQL", "CSS", "Bash", "XML"], "answer": 0, "explanation": "SQL is the query language for relational databases."}
],
"sources": [["Python.org: The Python tutorial", "https://docs.python.org/3/tutorial/index.html"], ["MDN Web Docs: What is HTML?", "https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/Creating_the_content"], ["Microsoft Learn: What is PowerShell?", "https://learn.microsoft.com/en-us/powershell/scripting/overview"]]
},
{
"title": "Variables, constants, data types and arrays",
"objective": "Identify variables, constants and data types (integer, float, string, character and Boolean), and use arrays or lists to store collections of values.",
"content": """Every program stores and changes data. The words in this lesson, such as variable, constant, data type and array, appear on the Tech+ exam and in every programming language.

Variables. A variable is a named storage spot for a value that can change while the program runs. Think of a labeled box: the label is the variable's name, and the contents can be replaced.

  score = 0
  score = score + 10

After these two lines, score holds 10. Good variable names describe their contents: total_price is clearer than tp. Most languages are case-sensitive, so Score and score are different variables.

Constants. A constant is a named value that does not change while the program runs, such as the number of days in a week or a sales tax rate the program uses. Many languages write constants in capital letters by convention: TAX_RATE = 0.07. Using a constant means you can update the value in one place instead of hunting through the code.

Data types. A data type tells the computer what kind of value is stored, how much memory to use, and what you can do with it. The main types to know:
- Integer (int): whole numbers with no decimal point: 42, -7, 0. Used for counting, such as the number of students.
- Floating point (float, double, decimal): numbers with a decimal point: 3.14, 19.99, -0.5. Used for measurements and money (though programs that handle money often use special decimal types to avoid rounding errors).
- Character (char): a single letter, digit or symbol: 'A', '7', '$'.
- String: text, a sequence of characters: "Hello", "MS 39201", "555-0142". Strings are usually written in quotes. A number in quotes ("42") is a string, not a number, so "42" + "8" may give "428" instead of 50.
- Boolean (bool): only two values, true or false. Used for yes-or-no conditions: is_logged_in = true.
Some languages make you declare the type (int age = 30;), called static typing; others, such as Python and JavaScript, figure it out from the value (age = 30), called dynamic typing.

Why types matter. Choosing the wrong type causes bugs. Storing a ZIP code as an integer drops leading zeros (01234 becomes 1234), so ZIP codes and phone numbers are stored as strings. Adding a string to a number may cause an error or a strange result. Converting between types is called casting: turning the string "42" into the integer 42 before doing math.

Arrays and lists. An array (called a list in Python) stores several values under one name, in order. Each value has a position called an index, which in most languages starts at 0:

  colors = ["red", "green", "blue"]
  colors[0] is "red"; colors[2] is "blue"

Arrays let a program handle many items without a separate variable for each: all the grades in a class, all the files in a folder, all the products in a cart. Loops (next lesson) are often used to go through every item in an array. Some languages make arrays a fixed size; lists can usually grow and shrink.

Other collections you may see:
- Dictionary or map: stores key-value pairs, such as {"name": "Ana", "age": 17}, so you look up a value by its key.
- Two-dimensional array: a grid of rows and columns, like a spreadsheet.

Identifiers and naming rules. Variable, constant and function names are called identifiers. They usually can't start with a number or contain spaces, and they can't be a reserved word of the language (such as if or for). Styles include snake_case (total_price) and camelCase (totalPrice).

Putting it together. A simple grade calculator might use a constant PASSING = 70, a list of integer scores, a float for the average, a string for the student's name, and a Boolean passed that is true when the average is at least 70.""",
"example": """Show me: choosing data types for a sign-up form.

A youth league's sign-up program stores:
- player_name = "Tyrese Brown" (string)
- age = 11 (integer)
- height_inches = 58.5 (float)
- jersey_size = 'M' (character)
- parent_phone = "601-555-0199" (string, because it has dashes and is never used in math)
- zip_code = "39056" (string, to keep any leading zeros)
- paid_fee = true (Boolean)
- MAX_TEAM_SIZE = 12 (constant)
- teams = ["Hawks", "Lions", "Rockets"] (a list; teams[1] is "Lions")""",
"terms": [
{"t": "Variable", "d": "A named storage location whose value can change while a program runs."},
{"t": "Constant", "d": "A named value that stays the same while a program runs."},
{"t": "Integer", "d": "A whole number data type, with no decimal point."},
{"t": "String", "d": "A data type for text, a sequence of characters."},
{"t": "Boolean", "d": "A data type with only two values: true or false."},
{"t": "Array", "d": "An ordered collection of values under one name, reached by index (usually starting at 0)."}
],
"apply": "Design the variables for a simple app you'd like to build (a grocery list, a workout log or a budget tracker). List at least eight variables or constants with a good name, a data type and a sample value, including at least one Boolean, one constant and one array. Explain why you chose string or number for anything that looks numeric.",
"practice": [
{"task": "What data type fits the value 19.99?", "answer": "Floating point (float or decimal)."},
{"task": "In the list ['a', 'b', 'c', 'd'], what is at index 2?", "answer": "'c' (indexes start at 0)."},
{"task": "Why should a phone number be stored as a string?", "answer": "It isn't used in math and may include dashes or leading zeros that a number type would lose."}
],
"quiz": [
{"q": "Which data type can hold only true or false?", "choices": ["Integer", "String", "Boolean", "Float"], "answer": 2, "explanation": "A Boolean stores one of two values, true or false."},
{"q": "What is the difference between a variable and a constant?", "choices": ["A variable's value can change; a constant's cannot", "A constant can change; a variable cannot", "They are the same thing", "Variables hold only text"], "answer": 0, "explanation": "Variables can be reassigned while the program runs; constants stay fixed."},
{"q": "In most languages, what index does the first item of an array have?", "choices": ["0", "1", "-1", "It has no index"], "answer": 0, "explanation": "Most languages use zero-based indexing, so the first item is at index 0."}
],
"sources": [["Python.org tutorial: An informal introduction (numbers, strings, lists)", "https://docs.python.org/3/tutorial/introduction.html"], ["MDN Web Docs: JavaScript data types and data structures", "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Data_structures"], ["Khan Academy: Intro to programming (variables)", "https://www.khanacademy.org/computing/computer-programming"]]
},
{
"title": "Program logic: pseudocode, flowcharts, branching and loops",
"objective": "Read and write pseudocode and flowcharts that use sequence, branching (if/else) and loops (for and while), and predict the output of a short program.",
"content": """Programs follow logic: a set of steps in a certain order, with decisions and repetition. Before writing real code, programmers often plan the logic with pseudocode or flowcharts. Tech+ asks you to read simple logic and predict what happens.

Algorithms. An algorithm is a step-by-step set of instructions for solving a problem, like a recipe. Every program is built from three kinds of control:
1. Sequence: steps run one after another, in order.
2. Branching (selection): the program chooses a path based on a condition.
3. Looping (iteration): the program repeats steps.

Pseudocode. Pseudocode describes logic in plain, structured language, not tied to any programming language. It lets you think through a solution before worrying about exact syntax.

  START
  SET total TO 0
  FOR each price IN cart
      ADD price TO total
  END FOR
  IF total > 50 THEN
      DISPLAY "Free shipping"
  ELSE
      DISPLAY "Shipping is $5"
  END IF
  END

Flowcharts. A flowchart draws logic with standard shapes connected by arrows:
- Oval (terminator): start or end.
- Rectangle (process): an action, such as "add price to total."
- Diamond (decision): a yes/no question, with two arrows out.
- Parallelogram (input/output): reading input or displaying output.
- Arrows: the direction of flow.
A loop in a flowchart is an arrow that goes back to an earlier step.

Branching. Branching uses conditions that are true or false. Comparison operators build conditions:
- == equal to (a single = usually assigns a value), != not equal to
- >, <, >=, <= greater than, less than, and "or equal to"
Logical operators combine conditions:
- AND: both must be true. (age >= 16 AND has_permit)
- OR: at least one must be true. (is_member OR has_coupon)
- NOT: reverses a condition.
Branching forms:
- IF ... THEN: do something only when a condition is true.
- IF ... ELSE: choose between two paths.
- ELSE IF (elif): check several conditions in order; the first true one runs.
- Some languages also have a switch or case statement for choosing among many values.

Loops.
- A FOR loop repeats a set number of times or once for each item in a collection: FOR i FROM 1 TO 5 runs 5 times.
- A WHILE loop repeats as long as a condition stays true: WHILE password is wrong, ask again. It may run zero times if the condition starts false.
- A DO-WHILE (or repeat-until) loop runs at least once, then checks the condition.
- An infinite loop never stops, because the condition never becomes false; it is a common bug that makes a program freeze. Make sure something inside the loop moves it toward ending, like adding 1 to a counter.

Tracing code. To predict output, walk through the code one step at a time and write down each variable's value. Example:

  count = 1
  WHILE count <= 3
      DISPLAY count * 2
      count = count + 1
  END WHILE

Trace: count 1 shows 2; count 2 shows 4; count 3 shows 6; count becomes 4, the condition is false, and the loop ends. Output: 2, 4, 6.

Why logic matters beyond programming. Troubleshooting is branching logic ("If the cable is fine, then check the port"). Spreadsheet formulas use IF statements. Automation tools and AI agents are built from conditions and loops. Reading logic carefully is a skill every tech job uses.""",
"example": """Show me: a password check, in pseudocode and as a flowchart.

Pseudocode:
  SET attempts TO 0
  REPEAT
      INPUT password
      ADD 1 TO attempts
  UNTIL password is correct OR attempts = 3
  IF password is correct THEN DISPLAY "Welcome" ELSE DISPLAY "Account locked"

Flowchart: an oval Start; a rectangle "attempts = 0"; a parallelogram "Input password"; a rectangle "attempts + 1"; a diamond "Correct OR attempts = 3?" with No looping back to the input; then a diamond "Correct?" with Yes to "Display Welcome" and No to "Display Account locked"; an oval End.

Tracing: a user types a wrong password twice, then the right one. Attempts goes 1, 2, 3; on the third, the password is correct, the loop ends and "Welcome" displays.""",
"terms": [
{"t": "Algorithm", "d": "A step-by-step set of instructions for solving a problem."},
{"t": "Pseudocode", "d": "Plain, structured language that describes program logic without real syntax."},
{"t": "Flowchart", "d": "A diagram of logic using shapes such as ovals, rectangles and decision diamonds."},
{"t": "Branching", "d": "Choosing a path in a program based on a condition (if/else)."},
{"t": "Loop", "d": "Code that repeats: a for loop a set number of times, a while loop while a condition holds."},
{"t": "Infinite loop", "d": "A loop whose condition never becomes false, so it never stops."}
],
"apply": "Write pseudocode and draw a flowchart for an everyday decision, such as deciding what to wear based on the weather, or a vending machine that checks whether enough money was inserted. Use at least one IF/ELSE and one loop. Then trace it with two different inputs and write the result of each.",
"practice": [
{"task": "What does this display? x = 5; IF x > 3 THEN DISPLAY 'big' ELSE DISPLAY 'small'.", "answer": "big."},
{"task": "How many times does 'FOR i FROM 1 TO 4' repeat?", "answer": "4 times."},
{"task": "Which flowchart shape shows a yes/no decision?", "answer": "A diamond."}
],
"quiz": [
{"q": "Which flowchart shape represents a decision?", "choices": ["Oval", "Rectangle", "Diamond", "Parallelogram"], "answer": 2, "explanation": "The diamond holds a yes/no question with two paths out."},
{"q": "total = 0; FOR n IN [2, 4, 6]: total = total + n. What is total at the end?", "choices": ["6", "8", "12", "0"], "answer": 2, "explanation": "2 + 4 + 6 = 12."},
{"q": "Which loop is guaranteed to run at least once?", "choices": ["A while loop", "A do-while (repeat-until) loop", "A for loop over an empty list", "An if statement"], "answer": 1, "explanation": "A do-while loop runs its body first, then checks the condition."}
],
"sources": [["Khan Academy: Algorithms (Computer science theory)", "https://www.khanacademy.org/computing/computer-science/algorithms"], ["Python.org tutorial: More control flow tools (if, for, while)", "https://docs.python.org/3/tutorial/controlflow.html"], ["CompTIA: Tech+ certification", "https://www.comptia.org/en-us/certifications/tech/"]]
},
{
"title": "Functions, objects and how software is built",
"objective": "Explain functions, parameters and return values and object-oriented ideas (objects, properties, methods), and describe the software development life cycle, testing and version control.",
"content": """As programs grow, developers organize code into reusable pieces and follow a process to plan, build, test and maintain it. This lesson covers the last software development ideas on the Tech+ exam.

Functions. A function (also called a procedure, method or subroutine) is a named block of code that does one job and can be used again and again. Instead of writing the same steps in ten places, you write the function once and call it ten times.

  FUNCTION area(length, width)
      RETURN length * width
  END FUNCTION

  room = area(12, 10)    -> room is 120

- Parameters (or arguments) are the inputs passed into a function: length and width.
- The return value is the result the function sends back: 120.
- Calling a function means running it: area(12, 10).
Functions make code shorter, easier to read and easier to fix: correct the function once and every place that uses it is fixed. Most languages also come with built-in functions (such as print or a function to find the length of a list) and libraries, which are collections of ready-made functions others have written.

Objects and object-oriented programming (OOP). Many languages, including Python, Java, C#, C++ and JavaScript, organize code around objects, which bundle data and behavior together.
- A class is a blueprint, such as Car.
- An object is one thing built from that blueprint, such as my_car.
- Properties (also called attributes or fields) are the object's data: color = "blue", mileage = 42000.
- Methods are the object's actions, functions that belong to it: start(), drive(miles).
For example, a Student object might have the properties name and grade_level and the method enroll(course). OOP helps teams model real-world things and reuse code. On the exam, remember: properties and attributes describe; methods do.

The software development life cycle (SDLC). Teams follow a life cycle so software meets real needs and stays reliable:
1. Planning: define the problem, the goals, the budget and the timeline.
2. Requirements analysis: work with users to decide exactly what the software must do.
3. Design: plan the architecture, data, screens and security.
4. Development (coding): write the code.
5. Testing: find and fix bugs before release. Unit tests check small pieces; integration tests check that parts work together; user acceptance testing (UAT) has real users confirm it meets their needs.
6. Deployment: release the software to users.
7. Maintenance: fix bugs, patch security holes and add features over time.
Two common approaches: waterfall finishes each phase before the next, which suits projects with fixed requirements; agile works in short cycles (sprints, often two weeks), delivering small working pieces and adjusting based on feedback.

Version control. Version control systems track every change to code, who made it and why, and let a team undo mistakes. Git is the most widely used; services such as GitHub and GitLab host Git repositories online. Key ideas: a repository holds the project; a commit saves a set of changes with a message; a branch lets someone work on a feature without disturbing the main code; a merge brings the work back together. Version control is also useful for documentation and configuration files.

Security in development. Secure coding means checking all user input (so an attacker can't inject commands or SQL), never storing passwords in plain text, keeping secrets such as passwords and keys out of code, and updating libraries that have known vulnerabilities. Security belongs in every phase, not just at the end.

Comments and documentation. Comments are notes in code for humans (for example # calculate tax in Python); the computer ignores them. Good comments explain why code does something.

APIs. An application programming interface (API) is a defined way for one program to ask another for data or actions, such as a weather app asking a weather service for today's forecast. APIs connect most modern apps and AI services.""",
"example": """Show me: a function and an object for a library app.

Function:
  FUNCTION late_fee(days_late)
      RETURN days_late * 0.25
  END FUNCTION
  late_fee(8) returns 2.00.

Object: the class Book has properties title, author and is_checked_out (a Boolean), and methods check_out() and return_book(). Calling my_book.check_out() sets is_checked_out to true.

Life cycle: the library team plans the app, gathers requirements from librarians, designs the screens, codes it in two-week agile sprints with Git branches for each feature, tests it with real librarians (UAT), deploys it, and keeps maintaining it.""",
"terms": [
{"t": "Function", "d": "A named, reusable block of code that performs one task; may take parameters and return a value."},
{"t": "Parameter", "d": "An input value passed to a function."},
{"t": "Object", "d": "An instance of a class that bundles properties (data) and methods (actions)."},
{"t": "Method", "d": "A function that belongs to an object and describes something it can do."},
{"t": "SDLC", "d": "Software development life cycle: planning, requirements, design, coding, testing, deployment, maintenance."},
{"t": "Version control", "d": "A system, such as Git, that tracks changes to code and lets teams work together safely."}
],
"apply": "Choose an everyday object (a phone, a pet, a bank account). Write it as a class with at least three properties and two methods. Then write one function in pseudocode that uses parameters and returns a value (for example, a tip calculator). Optional: create a free GitHub account, make a repository and commit your notes as a README file.",
"practice": [
{"task": "In FUNCTION add(a, b) RETURN a + b, what are a and b?", "answer": "Parameters (inputs to the function)."},
{"task": "Which is a property and which is a method: color, accelerate()?", "answer": "color is a property; accelerate() is a method."},
{"task": "Which SDLC phase has real users confirm the software meets their needs?", "answer": "Testing, specifically user acceptance testing (UAT)."}
],
"quiz": [
{"q": "What is the main benefit of using functions?", "choices": ["Code can be reused and fixed in one place", "Programs no longer need testing", "Functions make variables constant", "Functions remove the need for data types"], "answer": 0, "explanation": "Functions package steps once so they can be called many times and corrected in one place."},
{"q": "In object-oriented programming, what describes an object's data, such as its color or size?", "choices": ["Methods", "Properties (attributes)", "Loops", "Comments"], "answer": 1, "explanation": "Properties or attributes store an object's data; methods are its actions."},
{"q": "Which tool tracks changes to code and lets developers work on separate branches?", "choices": ["A compiler", "Git (version control)", "A flowchart", "A spreadsheet"], "answer": 1, "explanation": "Version control systems such as Git record every change and support branching and merging."}
],
"sources": [["Python.org tutorial: Defining functions and classes", "https://docs.python.org/3/tutorial/classes.html"], ["GitHub Docs: About Git", "https://docs.github.com/en/get-started/using-git/about-git"], ["NIST: Secure Software Development Framework (SP 800-218)", "https://csrc.nist.gov/pubs/sp/800/218/final"]]
}
]
}
