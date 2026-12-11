# Writing and publishing practice bank, part 2.
CAT = "Self-publishing"
Q = [
("Self-published authors typically", ["Pay for services and keep more income and control", "Receive large advances", "Need an agent", "Cannot sell print books"], 0, "Indies act as their own publisher."),
("Kindle Unlimited income is based on", ["Copies sold", "Pages read from a shared fund", "Reviews", "Advances"], 1, "KU pays per page read."),
("Draft2Digital is an example of", ["A literary agency", "An ebook aggregator", "A printing press", "A PRO"], 1, "It distributes to many retailers."),
("Each format of a book needs", ["The same ISBN", "Its own ISBN", "No ISBN", "A UPC only"], 1, "Formats are separate editions."),
("In the U.S., copyright registration is required", ["For protection to exist", "Before suing for infringement", "To sell on Amazon", "To get an ISBN"], 1, "Protection is automatic; registration enables suits."),
("A Preassigned Control Number helps", ["Libraries catalog the book", "Set royalties", "Format ebooks", "Design covers"], 0, "It's a Library of Congress program."),
("A strong cover should be readable", ["Only in print", "Even as a small thumbnail", "Only up close", "Without a title"], 1, "Most shoppers see thumbnails first."),
("Extra image beyond the trim line on a print cover is", ["Bleed", "Gutter", "Kerning", "Spine"], 0, "Bleed prevents white edges."),
("The standard ebook file format is", ["PDF", "EPUB", "DOCX", "JPEG"], 1, "EPUB is the industry standard."),
("On KDP, a 70 percent ebook royalty typically applies to prices roughly between", ["$0.99 and $1.99", "$2.99 and $12.99", "$20 and $30", "Any price"], 1, "Since July 7, 2026, the 70 percent band on Amazon.com runs from $2.99 to $12.99 (it was $2.99 to $9.99 before). Check current terms."),
("BISAC codes are", ["Royalty rates", "Standard subject categories for books", "ISBN prefixes", "Cover sizes"], 1, "They categorize books by subject."),
("Before releasing a print book, you should", ["Skip proofing", "Order and review a printed proof", "Remove page numbers", "Change the ISBN"], 1, "Proofs catch errors."),
]
CAT2 = "Author platform and marketing"
Q2 = [
("An author's most valuable owned marketing channel is usually", ["A single social account", "An email newsletter list", "Paid ads", "Bookmarks"], 1, "Authors own their lists."),
("A free bonus story offered for newsletter sign-ups is a", ["Reader magnet", "Sell sheet", "Synopsis", "Pre-order"], 0, "Reader magnets build lists."),
("Email newsletters in the U.S. must include", ["A discount code", "An unsubscribe option and a physical address", "A free book", "Daily sends"], 1, "CAN-SPAM requirements."),
("ARC stands for", ["Author royalty check", "Advance reader copy", "Annual review cycle", "Audio recording contract"], 1, "ARCs go to early readers."),
("A sell sheet is designed for", ["Editors only", "Bookstores and libraries", "Printers", "Agents' commissions"], 1, "It presents key ordering information."),
("Pre-orders help authors by", ["Collecting orders and buzz before release", "Avoiding reviews", "Lowering print cost", "Replacing editing"], 0, "They build early momentum."),
("Read-through rate measures", ["How fast people read", "The share of readers who continue to the next book", "Page count", "Review ratings"], 1, "It tracks series continuation."),
("Advertising works best when", ["The book page already converts well", "There are no reviews", "The cover is unclear", "The book is out of print"], 0, "Ads amplify a strong product page."),
("Paying for positive reviews", ["Is a standard tactic", "Violates platform rules and FTC guidance", "Is required", "Improves royalties safely"], 1, "Fake or paid reviews are prohibited."),
("For genre fiction, a series helps marketing because", ["Each new reader may buy several books", "It reduces editing", "It avoids covers", "It lowers prices"], 0, "Series increase lifetime value per reader."),
("Deal newsletters feature", ["Full-price hardcovers", "Discounted or free books to large reader lists", "Agent lists", "Writing prompts only"], 1, "They promote deals."),
("Responding publicly to a negative review usually", ["Helps sales", "Backfires and should be avoided", "Is required", "Removes the review"], 1, "Authors should let reviews be."),
]
CAT3 = "Writing career and rights"
Q3 = [
("A hybrid author", ["Publishes both traditionally and independently", "Writes in two genres only", "Uses a ghostwriter", "Never self-publishes"], 0, "Hybrids use both paths."),
("Which is an income stream for writers?", ["Teaching workshops", "Paying reading fees", "Buying ISBNs", "Querying"], 0, "Teaching earns income."),
("Writers with self-employment income should usually", ["Ignore taxes", "Make estimated tax payments", "Only pay sales tax", "Wait for an audit"], 1, "No withholding means estimated payments."),
("A DMCA takedown notice targets", ["Bad reviews", "Infringing copies such as pirated books", "Low royalties", "Typos"], 1, "It removes infringing content."),
("Copyright protects", ["Ideas", "Original expression fixed in tangible form", "Titles", "Genres"], 1, "Ideas and titles aren't protected."),
("Quoting song lyrics in a novel usually requires", ["Nothing", "Permission from the rights holder", "An ISBN", "A sell sheet"], 1, "Lyrics are typically licensed."),
("Memoirists should be careful with real people's portrayals because of", ["Font choices", "Privacy and defamation concerns", "Trim sizes", "ISBNs"], 1, "Real people have legal protections."),
("A pen name", ["Is illegal", "Can be used for publishing while contracts and taxes use your legal name", "Removes copyright", "Requires a new ISBN agency"], 1, "Pseudonyms are allowed."),
("The Authors Guild can help members by", ["Printing books", "Reviewing contracts", "Selling ISBNs", "Writing books for them"], 1, "Contract review is a member benefit."),
("Each new book in a series tends to", ["Hurt earlier books", "Promote the backlist", "End the career", "Reduce rights"], 1, "New releases lift backlist sales."),
("Platform matters most when selling which kind of book traditionally?", ["Nonfiction", "Poetry", "Fiction always", "Picture books only"], 0, "Nonfiction buyers weigh platform."),
("A sustainable writing career is usually built by", ["One viral book", "Multiple books and income streams over time", "Avoiding readers", "Skipping revision"], 1, "Careers grow over years."),
]
