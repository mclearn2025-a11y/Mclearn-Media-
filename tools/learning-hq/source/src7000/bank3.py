# Workplace Documents bank: hand-written workplace documents, each with five questions.
# Format per set: (id, title, document text, [(level, question, [choices, key FIRST], explanation), ...]).
# The key is always the first choice here; merge.py shuffles answer positions. Levels are McLearn's WorkKeys tags (3-7).
CAT = 'Workplace Documents'
_SETS = [

('wd-01', 'Notice: Break room refrigerator', """NOTICE: BREAK ROOM REFRIGERATOR

The break room refrigerator will be cleaned out every Friday at 4:00 p.m. Any food left inside at that time will be thrown away. Please label your food with your name and the date. Containers from home should be taken home each Friday. Questions? See Marcus in the front office.""",
[(3, 'According to the refrigerator notice, when is the refrigerator cleaned out?', ['Every Friday at 4:00 p.m.', 'Every Monday morning', 'Every day at closing', 'Once a month'], 'The notice says it will be cleaned out every Friday at 4:00 p.m.'),
 (3, 'What should employees write on their food, according to the refrigerator notice?', ['Their name and the date', 'Only their department', 'The price of the food', 'The time they arrived'], 'The notice says to label food with your name and the date.'),
 (3, 'According to the refrigerator notice, what happens to food left in the refrigerator at cleanout time?', ['It is thrown away', 'It is moved to the front office', 'It is labeled with a warning', 'It is kept until Monday'], 'Any food left inside at that time will be thrown away.'),
 (4, 'An employee left a home container in the refrigerator on a Friday at 3:00 p.m. and plans to get it Monday. What is most likely to happen to it, based on the refrigerator notice?', ['It will be thrown away at 4:00 p.m. Friday', 'It will be safe until Monday', 'Marcus will call the employee', 'It will be labeled and saved'], 'Food left at the 4:00 p.m. Friday cleanout is thrown away, and containers should go home each Friday.'),
 (3, 'Who should employees see with questions about the refrigerator notice?', ['Marcus in the front office', 'Their shift supervisor', 'Human resources', 'The cleaning crew'], 'The notice says to see Marcus in the front office.')]),

('wd-02', 'Email: Schedule change for inventory', """To: All store associates
From: Priya Shah, Store Manager
Subject: Inventory count on Sunday

Our yearly inventory count will be held this Sunday, October 12. The store will close to customers at 5:00 p.m. instead of 8:00 p.m. All associates scheduled Sunday will work from 4:00 p.m. to 10:00 p.m. instead of their regular shift. Wear closed-toe shoes, because you will be using step ladders. Dinner will be provided at 7:00 p.m. If you cannot work the new hours, tell your department lead by Thursday.""",
[(3, 'According to the email, when will the store close to customers on Sunday?', ['5:00 p.m.', '8:00 p.m.', '4:00 p.m.', '10:00 p.m.'], 'The store will close at 5:00 p.m. instead of 8:00 p.m.'),
 (3, 'What is the purpose of the inventory email?', ['To announce changed hours for the yearly inventory count', 'To announce a new dress code', 'To invite associates to a dinner party', 'To ask for overtime volunteers'], 'The email tells associates about the inventory count and its changed hours.'),
 (4, 'Why does the inventory email tell associates to wear closed-toe shoes?', ['They will be using step ladders', 'It is a new uniform rule', 'The store will be cold', 'Customers will be present'], 'The email says to wear closed-toe shoes because you will be using step ladders.'),
 (4, 'Based on the inventory email, what should an associate who cannot work 4:00 p.m. to 10:00 p.m. on Sunday do?', ['Tell the department lead by Thursday', 'Email Priya Shah on Sunday', 'Work the regular shift instead', 'Find a replacement and tell no one'], 'The email says to tell your department lead by Thursday.'),
 (3, 'According to the inventory email, at what time will dinner be provided?', ['7:00 p.m.', '5:00 p.m.', '4:00 p.m.', '10:00 p.m.'], 'Dinner will be provided at 7:00 p.m.')]),

('wd-03', 'Job aid: Restocking the coffee station', """JOB AID: RESTOCKING THE COFFEE STATION

1. Check the station at the start of every hour.
2. Refill cups, lids and sleeves so each stack is at least half full.
3. Refill sugar and creamer packets from the bins under the counter.
4. Wipe the counter with a sanitizing cloth from the red bucket.
5. Empty the trash if it is more than two-thirds full.
6. Initial the checklist on the side of the cabinet.""",
[(3, 'According to the coffee station job aid, how often should the station be checked?', ['At the start of every hour', 'Twice a day', 'Every 30 minutes', 'When a customer complains'], 'Step 1: check the station at the start of every hour.'),
 (3, 'Where are the sugar and creamer refills kept, according to the job aid?', ['In the bins under the counter', 'In the red bucket', 'On the side of the cabinet', 'In the back storeroom'], 'Step 3 says the packets are in the bins under the counter.'),
 (4, 'According to the job aid, what step comes right after wiping the counter?', ['Empty the trash if it is more than two-thirds full', 'Refill sugar and creamer', 'Initial the checklist', 'Refill cups and lids'], 'Wiping the counter is step 4; step 5 is emptying the trash if needed.'),
 (4, 'The trash at the coffee station is half full. What should the worker do, according to the job aid?', ['Leave it and move to the next step', 'Empty it right away', 'Call a supervisor', 'Move it to the storeroom'], 'Step 5 says to empty the trash only if it is more than two-thirds full. Half is less than two-thirds.'),
 (3, 'What is the last step in the coffee station job aid?', ['Initial the checklist on the side of the cabinet', 'Wipe the counter', 'Empty the trash', 'Check the station'], 'Step 6, initialing the checklist, is last.')]),

('wd-04', 'Sign: Loading dock safety', """LOADING DOCK SAFETY

- Hard hats and safety vests are required past the yellow line.
- Pedestrians must use the marked walkway. Do not walk between a truck and the dock.
- Forklift drivers must sound the horn at every corner and doorway.
- Wheel chocks must be in place before anyone enters a trailer.
- Report all spills to the dock supervisor immediately.""",
[(3, 'According to the loading dock sign, what is required past the yellow line?', ['Hard hats and safety vests', 'Gloves and goggles', 'A forklift license', 'A visitor badge'], 'The sign says hard hats and safety vests are required past the yellow line.'),
 (3, 'According to the loading dock sign, where must pedestrians walk?', ['On the marked walkway', 'Between the truck and the dock', 'Behind the forklifts', 'Anywhere past the yellow line'], 'Pedestrians must use the marked walkway.'),
 (4, 'A worker needs to enter a trailer to check a load. What must be in place first, according to the sign?', ['Wheel chocks', 'A spill kit', 'A second worker', 'A forklift'], 'Wheel chocks must be in place before anyone enters a trailer.'),
 (4, 'A forklift driver approaches a doorway. What does the loading dock sign require?', ['Sound the horn', 'Stop and turn off the forklift', 'Wait for a spotter', 'Flash the lights twice'], 'Forklift drivers must sound the horn at every corner and doorway.'),
 (3, 'Whom should a worker tell about a spill on the dock, according to the sign?', ['The dock supervisor, immediately', 'Human resources, by the end of the shift', 'The cleaning crew, the next day', 'No one; clean it up quietly'], 'Report all spills to the dock supervisor immediately.')]),

('wd-05', 'Memo: Uniform pickup', """MEMO
To: New hires, starting March 3
From: Human Resources

Your uniforms are ready. Pick them up in Room 112 on Monday, February 24, or Tuesday, February 25, between 9:00 a.m. and 3:00 p.m. Bring your photo ID. Each new hire receives three shirts and one jacket at no cost. Extra shirts cost $12 each and can be ordered at pickup. Shirts that do not fit can be exchanged within 14 days if they have not been washed.""",
[(3, 'Where do new hires pick up uniforms, according to the memo?', ['Room 112', 'The front desk', 'Human Resources office', 'The warehouse'], 'The memo says to pick them up in Room 112.'),
 (3, 'What must new hires bring to uniform pickup?', ['Photo ID', 'A $12 payment', 'Their offer letter', 'A completed tax form'], 'The memo says to bring your photo ID.'),
 (4, 'A new hire wants five shirts in all. How much will the extra shirts cost, based on the memo?', ['$24', '$60', '$36', '$0'], 'Three shirts are free. Two extra shirts cost 2 × $12 = $24.'),
 (4, 'A new hire washed a shirt once and found it too small. Can it be exchanged, according to the memo?', ['No, only unwashed shirts can be exchanged', 'Yes, within 14 days', 'Yes, for $12', 'Only the jacket can be exchanged'], 'Exchanges are allowed within 14 days only if the shirt has not been washed.'),
 (3, 'What is the latest day new hires can pick up uniforms, according to the memo?', ['Tuesday, February 25', 'Monday, February 24', 'Monday, March 3', 'Any day before starting'], 'Pickup is Monday, February 24, or Tuesday, February 25.')]),

('wd-06', 'Text message from a supervisor', """From: Lena (Shift Supervisor), 6:42 a.m.

Morning team. Truck 4 is running about 90 minutes late, so the 7:00 unload will start around 8:30. Until then, Jamal and Rosa please do cycle counts in aisles 10-14. Everyone else, start on returns processing at station B. I'll text again when the truck is 15 minutes out. Don't clock out early for the delay.""",
[(3, 'According to the text message, about what time will the unload start?', ['8:30', '7:00', '6:42', '7:15'], 'The truck is about 90 minutes late, so the 7:00 unload will start around 8:30.'),
 (3, 'What should Jamal and Rosa do until the truck arrives, according to the message?', ['Cycle counts in aisles 10-14', 'Returns processing at station B', 'Wait at the dock', 'Clock out and return later'], 'Lena asks Jamal and Rosa to do cycle counts in aisles 10-14.'),
 (4, 'A worker other than Jamal or Rosa arrives at 7:00. Where should that worker go, based on the message?', ['Returns processing at station B', 'Aisles 10-14', 'The loading dock', 'Home until 8:30'], 'Everyone else is to start returns processing at station B.'),
 (4, 'When will Lena text the team again?', ['When the truck is 15 minutes out', 'At 7:00', 'At the end of the shift', 'Every 30 minutes'], 'She says she will text again when the truck is 15 minutes out.'),
 (5, 'What is the main reason for the changes in the text message?', ['A delivery truck is running late', 'The dock is being repaired', 'Two workers called in sick', 'Inventory is due today'], 'All the changes follow from Truck 4 running about 90 minutes late.')]),

('wd-07', 'Procedure: Handling a customer complaint by phone', """PROCEDURE: CUSTOMER COMPLAINTS BY PHONE

1. Greet the caller and give your first name.
2. Listen to the whole complaint without interrupting. Take notes.
3. Apologize for the problem, even if it was not your fault.
4. Look up the order in the system using the order number or the caller's phone number.
5. If the problem can be solved with a refund or credit of $50 or less, solve it yourself. If it needs more than $50, place the caller on a brief hold and get approval from a team lead.
6. Tell the caller exactly what will happen and when.
7. Enter a case note with the complaint, the solution and the date. Close the case only if the caller agrees the problem is solved.""",
[(4, 'According to the complaint procedure, what should a representative do right after apologizing?', ['Look up the order', 'Give a refund', 'Enter a case note', 'Get a team lead'], 'Step 3 is apologizing; step 4 is looking up the order.'),
 (5, 'A caller needs a $35 credit for a damaged item. What should the representative do?', ['Give the credit without a team lead', 'Place the caller on hold for team lead approval', 'Close the case right away', 'Transfer the caller to billing'], 'Credits of $50 or less can be given by the representative (step 5).'),
 (5, 'A caller needs a $120 refund. What does the procedure require?', ['Approval from a team lead while the caller is on a brief hold', 'A written request by mail', 'A supervisor callback the next day', 'Nothing special; issue the refund'], 'Over $50 requires a team lead\'s approval while the caller is on a brief hold.'),
 (5, 'The representative solves the problem, but the caller is still unhappy. Can the case be closed?', ['No, only if the caller agrees the problem is solved', 'Yes, once a note is entered', 'Yes, if the credit was under $50', 'Only by a team lead'], 'Step 7: close the case only if the caller agrees the problem is solved.'),
 (4, 'What two pieces of information can be used to look up an order, according to the procedure?', ['The order number or the caller\'s phone number', 'The caller\'s name or address', 'The date and the product name', 'The credit card number or email'], 'Step 4 names the order number or the caller\'s phone number.')]),

('wd-08', 'Policy: Paid time off requests', """PAID TIME OFF (PTO) REQUESTS

Full-time employees earn 4 hours of PTO for each two-week pay period. Part-time employees earn 2 hours per pay period. PTO may be used after 60 days of employment.

Requests for 3 or fewer days must be submitted in the scheduling app at least 7 days in advance. Requests for more than 3 days must be submitted at least 21 days in advance. Requests are approved in the order they are received, and no more than two employees from the same department may be off on the same day.

Unused PTO up to 40 hours carries over to the next year. Hours above 40 are lost on December 31.""",
[(4, 'How much PTO does a part-time employee earn per pay period, according to the policy?', ['2 hours', '4 hours', '8 hours', '1 day'], 'Part-time employees earn 2 hours per pay period.'),
 (5, 'A full-time employee wants 5 days off starting June 20. What is the latest date to submit the request?', ['May 30', 'June 13', 'June 6', 'May 20'], 'More than 3 days requires 21 days\' notice: 21 days before June 20 is May 30.'),
 (5, 'An employee hired 45 days ago wants to use PTO next week. What does the policy say?', ['PTO cannot be used until after 60 days of employment', 'It is allowed with 7 days\' notice', 'Only part-time employees must wait', 'It is allowed if a manager approves'], 'PTO may be used after 60 days of employment.'),
 (6, 'Two employees from Shipping are already approved off on May 9. A third Shipping employee submits a request for May 9 thirty days in advance. What is the most likely result?', ['It will be denied because two from the department are already off', 'It will be approved because it was submitted early', 'It will be approved because requests are first come, first served', 'The earlier requests will be canceled'], 'No more than two from the same department may be off the same day; the first two requests came first.'),
 (5, 'An employee has 52 unused PTO hours on December 31. How many carry over?', ['40', '52', '12', '0'], 'Up to 40 hours carry over; the 12 hours above 40 are lost.')]),

('wd-09', 'Product label: Floor cleaner concentrate', """ALL-PURPOSE FLOOR CLEANER CONCENTRATE

DIRECTIONS: For daily mopping, mix 2 ounces per gallon of warm water. For heavy dirt, mix 4 ounces per gallon. Do not use on unsealed wood. Change the solution when it looks dirty.

CAUTION: Causes eye irritation. Wear safety glasses. Do not mix with bleach or ammonia products. If in eyes: rinse with water for 15 minutes and get medical attention if irritation continues.

STORAGE: Keep from freezing. Keep container closed.""",
[(4, 'How much concentrate should be used for 3 gallons of water for daily mopping?', ['6 ounces', '12 ounces', '2 ounces', '4 ounces'], 'Daily mopping uses 2 ounces per gallon: 3 × 2 = 6 ounces.'),
 (5, 'A worker must mop a very dirty floor with a 2.5-gallon bucket. How much concentrate is needed?', ['10 ounces', '5 ounces', '4 ounces', '8 ounces'], 'Heavy dirt uses 4 ounces per gallon: 2.5 × 4 = 10 ounces.'),
 (4, 'Which floor should NOT be cleaned with this product?', ['Unsealed wood', 'Sealed tile', 'Concrete', 'Vinyl'], 'The label says do not use on unsealed wood.'),
 (4, 'Cleaner splashes into a worker\'s eye. What is the first thing to do, according to the label?', ['Rinse with water for 15 minutes', 'Get medical attention immediately', 'Wipe the eye with a dry cloth', 'Put on safety glasses'], 'If in eyes: rinse with water for 15 minutes; get medical attention if irritation continues.'),
 (5, 'A coworker suggests adding bleach to make the cleaner stronger. Based on the label, what is the best response?', ['Do not; the label says not to mix it with bleach', 'Use half as much bleach', 'Add bleach only for heavy dirt', 'Use cold water instead'], 'The caution section says do not mix with bleach or ammonia products.')]),

('wd-10', 'Email: New expense reimbursement process', """Subject: New expense reimbursement process starts July 1

Team,

Starting July 1, all expense reimbursements will go through the ExpenseNow app instead of paper forms. Submit each expense within 30 days of the purchase, with a photo of the itemized receipt. Credit card slips without item details will not be accepted.

Expenses under $75 are approved by your manager. Expenses of $75 or more also need approval from Finance, which adds about 3 business days. Reimbursements are paid in the next regular paycheck after final approval.

Paper forms submitted after June 30 will be returned. Training videos are on the intranet under Finance > Expenses.

Thanks,
Carlos Mendez, Finance Director""",
[(4, 'According to the email, how will expense reimbursements be submitted after July 1?', ['Through the ExpenseNow app', 'On paper forms', 'By email to Finance', 'At the front desk'], 'Starting July 1, all reimbursements go through the ExpenseNow app.'),
 (5, 'An employee submits a $48 lunch expense with only a credit card slip. What will most likely happen?', ['It will not be accepted, because an itemized receipt is required', 'It will be approved by the manager', 'Finance will approve it in 3 days', 'It will be paid in cash'], 'Credit card slips without item details will not be accepted.'),
 (5, 'Who must approve a $90 expense?', ['The manager and Finance', 'The manager only', 'Finance only', 'Carlos Mendez only'], 'Expenses of $75 or more need the manager and Finance.'),
 (5, 'A purchase was made on July 10. What is the last day to submit it under the new rules?', ['August 9', 'August 10', 'July 31', 'August 31'], 'Submit within 30 days of the purchase. July has 31 days, so July 10 + 30 days = August 9.'),
 (6, 'An employee mails a paper form on July 2. Based on the email, what is the most likely outcome?', ['The form will be returned', 'It will be processed more slowly', 'Finance will enter it into the app', 'It will be paid in the next paycheck'], 'Paper forms submitted after June 30 will be returned.')]),

('wd-11', 'Policy: Customer refunds at the service desk', """SERVICE DESK REFUND POLICY

Receipts. Items returned with a receipt within 30 days are refunded to the original form of payment. Items bought with a gift card are refunded to a new gift card.

No receipt. Without a receipt, associates may issue store credit for the lowest selling price in the past 60 days, up to $100 per customer per 90 days. A valid photo ID is required and is recorded in the system.

Exceptions. Electronics may be returned within 15 days only. Opened software, gift cards and final-sale items cannot be returned. Defective items may be exchanged for the same item at any time within the warranty period shown on the product.

Manager approval is required for any refund over $500 and for any exception to this policy.""",
[(5, 'A customer returns headphones (electronics) with a receipt 20 days after purchase. What should the associate do?', ['Decline the refund; electronics must be returned within 15 days', 'Give a full refund', 'Give store credit', 'Refund to a gift card'], 'Electronics may be returned within 15 days only.'),
 (5, 'A customer paid with a gift card and returns the item with a receipt after 10 days. How is the refund given?', ['On a new gift card', 'In cash', 'As store credit for the lowest price', 'On the customer\'s credit card'], 'Items bought with a gift card are refunded to a new gift card.'),
 (6, 'A customer without a receipt received $80 in store credit last month. Today the customer returns another item worth $40 without a receipt. What is the most the associate can give today without an exception?', ['$20 in store credit', '$40 in store credit', '$100 in store credit', 'Nothing at all'], 'No-receipt credit is capped at $100 per 90 days; $100 − $80 = $20 remains.'),
 (6, 'A blender breaks 8 months after purchase and the box shows a 1-year warranty. What does the policy allow?', ['An exchange for the same blender', 'A cash refund', 'No return; it is past 30 days', 'Store credit for the lowest price'], 'Defective items may be exchanged for the same item within the warranty period.'),
 (5, 'A customer with a receipt returns a $640 television after 5 days. Who must approve the refund?', ['A manager', 'Any associate', 'The customer service phone line', 'No approval is needed'], 'Manager approval is required for any refund over $500.')]),

('wd-12', 'Procedure: Lifting and carrying', """SAFE LIFTING PROCEDURE

Before lifting:
- Check the weight on the label. Items over 50 pounds need a two-person lift or a lifting device.
- Clear a path to where the item will go.

Lifting:
1. Stand close to the load with feet shoulder-width apart.
2. Bend at the knees and hips, not the waist. Keep your back straight.
3. Grip the load firmly and lift by straightening your legs.
4. Keep the load close to your body, between your knees and shoulders.
5. Turn by moving your feet. Do not twist your back.

Report any strain or pain to your supervisor the same day, even if it seems minor.""",
[(4, 'According to the procedure, what should be done for a 65-pound box?', ['Use a two-person lift or a lifting device', 'Lift it alone using your legs', 'Push it across the floor', 'Lift it quickly to reduce strain'], 'Items over 50 pounds need a two-person lift or a lifting device.'),
 (4, 'What should a worker do before lifting, according to the procedure?', ['Clear a path to where the item will go', 'Twist to test the back', 'Bend at the waist', 'Hold the load away from the body'], 'Before lifting: check the weight and clear a path.'),
 (5, 'A worker needs to place a box on a shelf to the left. How should the worker turn?', ['Move the feet instead of twisting the back', 'Twist at the waist while holding the box', 'Set the box down and push it', 'Turn the head and shoulders first'], 'Step 5: turn by moving your feet; do not twist your back.'),
 (5, 'A worker feels a small twinge in the lower back but keeps working. What does the procedure require?', ['Report it to the supervisor the same day', 'Report it only if it still hurts next week', 'Take a break and say nothing', 'Ask a coworker to finish the lift'], 'Report any strain or pain to your supervisor the same day, even if it seems minor.'),
 (6, 'What is the most likely reason the procedure says to keep the load between the knees and shoulders and close to the body?', ['It reduces strain on the back', 'It helps the worker see the label', 'It makes the load lighter', 'It is faster'], 'Keeping a load close and in the strong zone reduces the force on the back, which matches the procedure\'s goal of preventing strain.')]),

('wd-13', 'Policy: Workplace attendance and tardiness', """ATTENDANCE POLICY (HOURLY STAFF)

Occurrences. An absence counts as 1 occurrence. Arriving more than 7 minutes late or leaving more than 7 minutes early counts as 1/2 occurrence. A no-call, no-show counts as 3 occurrences.

Exclusions. Approved PTO, jury duty, bereavement leave, protected medical leave, and absences due to company closures do not count as occurrences.

Notice. Employees who will be absent must call the attendance line at least 2 hours before the shift starts. Calling less than 2 hours ahead adds 1/2 occurrence.

Corrective steps (within a rolling 12 months): 4 occurrences, verbal coaching; 6, written warning; 8, final warning; 10, review for termination.""",
[(5, 'An employee arrives 5 minutes late. How many occurrences does this count as?', ['None', '1/2', '1', '3'], 'Only arriving MORE than 7 minutes late counts; 5 minutes does not.'),
 (5, 'An employee calls the attendance line 1 hour before a shift to report an illness absence. How many occurrences result?', ['1 1/2', '1', '1/2', '3'], 'An absence is 1 occurrence, and calling less than 2 hours ahead adds 1/2.'),
 (6, 'An employee has 5 occurrences in the past 12 months and misses a shift for jury duty. What corrective step applies?', ['None new; jury duty is excluded, so the total stays at 5', 'A written warning at 6 occurrences', 'A final warning', 'Review for termination'], 'Jury duty does not count as an occurrence, so the employee remains at 5.'),
 (6, 'An employee at 3 occurrences has a no-call, no-show. Which corrective step applies?', ['A written warning (6 occurrences)', 'Verbal coaching (4 occurrences)', 'A final warning (8 occurrences)', 'Review for termination (10 occurrences)'], 'A no-call, no-show is 3 occurrences: 3 + 3 = 6, which triggers a written warning.'),
 (6, 'What is the most likely reason the policy adds 1/2 occurrence for calling less than 2 hours ahead?', ['To give managers time to find coverage', 'To punish illness', 'To reduce paperwork', 'To encourage jury duty'], 'Two hours\' notice lets the company cover the shift; the extra 1/2 occurrence encourages early calls.')]),

('wd-14', 'Memo: Visitor sign-in', """MEMO
To: All staff
From: Facilities and Security
Re: Visitor procedures (effective immediately)

All visitors, including vendors, contractors and job applicants, must sign in at the main lobby and wear a red VISITOR badge at all times. Visitors must be escorted by an employee in all areas beyond the lobby. Contractors with a current green contractor badge may move without an escort in their assigned work zone only.

Employees who host a visitor are responsible for returning the visitor to the lobby and collecting the badge. Lost badges must be reported to Security at once.

Delivery drivers who stay on the loading dock do not need to sign in at the lobby; they must sign the dock log instead.""",
[(4, 'According to the memo, where must visitors sign in?', ['The main lobby', 'The loading dock', 'The Security office', 'Their host\'s desk'], 'All visitors must sign in at the main lobby.'),
 (5, 'A job applicant arrives for an interview on the second floor. What does the memo require?', ['Sign in, wear a red badge, and be escorted beyond the lobby', 'Go directly to the second floor', 'Sign the dock log', 'Wear a green badge'], 'Applicants are visitors: they sign in, wear a red badge and must be escorted beyond the lobby.'),
 (6, 'A contractor with a current green badge needs to fix a light outside the assigned work zone. What does the memo suggest?', ['The contractor needs an escort outside the assigned zone', 'The green badge allows movement anywhere', 'The contractor must sign the dock log', 'No rule applies to contractors'], 'Green-badge contractors may move without escort in their assigned work zone only, so elsewhere they need an escort.'),
 (5, 'A delivery driver stays on the loading dock. What must the driver do?', ['Sign the dock log', 'Sign in at the main lobby', 'Wear a red badge and be escorted', 'Nothing'], 'Drivers who stay on the dock sign the dock log instead of the lobby sign-in.'),
 (5, 'Who is responsible for returning a visitor to the lobby and collecting the badge?', ['The employee who hosted the visitor', 'Security', 'The lobby receptionist', 'The visitor'], 'Employees who host a visitor are responsible for returning the visitor and collecting the badge.')]),

('wd-15', 'Safety data sheet excerpt: Degreaser', """SAFETY DATA SHEET (EXCERPT): HD DEGREASER

Section 2: Hazards. Flammable liquid and vapor. Causes skin irritation. May cause drowsiness or dizziness.

Section 4: First aid. Inhalation: move the person to fresh air. Skin: remove contaminated clothing and rinse skin with water for 15 minutes. Eyes: rinse cautiously with water for several minutes.

Section 7: Handling and storage. Keep away from heat, sparks and open flames. Use only outdoors or in a well-ventilated area. Store in a cool place in a tightly closed container. Ground containers when transferring.

Section 8: Protection. Wear chemical-resistant gloves and safety goggles. Use a respirator if ventilation is not adequate.""",
[(5, 'A worker using the degreaser feels dizzy. What first-aid step does the SDS give?', ['Move the person to fresh air', 'Rinse the eyes', 'Give water to drink', 'Remove the gloves'], 'Section 4, inhalation: move the person to fresh air. Dizziness is listed as a hazard of breathing vapor.'),
 (5, 'Which section of the SDS tells you what protective equipment to wear?', ['Section 8', 'Section 2', 'Section 4', 'Section 7'], 'Section 8 (Protection) lists gloves, goggles and a respirator.'),
 (6, 'A worker plans to use the degreaser near a welding station. Based on the SDS, why is this a problem?', ['The product is flammable and must be kept from sparks and flames', 'Welding requires a respirator', 'The product causes skin irritation', 'The product must be stored in a cool place'], 'Section 2 says it is flammable, and Section 7 says keep away from heat, sparks and open flames.'),
 (6, 'A worker must use the degreaser in a small closet with no fan. What does the SDS require?', ['Use a respirator, because ventilation is not adequate', 'Nothing extra; gloves are enough', 'Use only half the normal amount', 'Leave the container open to air it out'], 'Use only in a well-ventilated area; Section 8 says use a respirator if ventilation is not adequate.'),
 (5, 'Degreaser soaks through a worker\'s sleeve. What should be done?', ['Remove the clothing and rinse the skin with water for 15 minutes', 'Wipe the sleeve with a dry towel', 'Move to fresh air only', 'Wait to see if irritation develops'], 'Section 4, skin: remove contaminated clothing and rinse skin with water for 15 minutes.')]),

('wd-16', 'Email: Change to overtime approval', """Subject: Overtime approval changes, effective next pay period

Starting with the pay period that begins April 7, all overtime must be approved in advance by your department manager in the timekeeping system. Shift leads may no longer approve overtime.

Emergency overtime (for example, when a coworker leaves sick and a machine cannot be left unattended) may be worked without advance approval, but the employee must enter a note in the timekeeping system before the end of the shift explaining the emergency. The manager will review the note the next business day.

Overtime that is not approved in advance and is not documented as an emergency will still be paid, as required by law, but may lead to coaching under the attendance and scheduling policy.

- Maria Gonzales, Plant Manager""",
[(5, 'Starting April 7, who must approve overtime in advance?', ['The department manager', 'The shift lead', 'The plant manager', 'Payroll'], 'All overtime must be approved in advance by the department manager; shift leads may no longer approve it.'),
 (6, 'A coworker leaves sick, and an operator stays 2 extra hours so a running machine is not left unattended. No manager is reachable. What should the operator do?', ['Work the overtime and enter an emergency note before the end of the shift', 'Leave the machine at the normal end time', 'Ask the shift lead to approve the overtime', 'Wait until the next day to tell the manager'], 'This matches the emergency example; the employee must enter a note before the end of the shift.'),
 (6, 'An employee works 3 hours of overtime without approval and without an emergency note. What will happen, according to the email?', ['The overtime will be paid, but it may lead to coaching', 'The overtime will not be paid', 'The employee will be fired', 'The hours will be converted to PTO'], 'Such overtime will still be paid, as required by law, but may lead to coaching.'),
 (5, 'When does the manager review emergency overtime notes?', ['The next business day', 'Before the end of the shift', 'At the end of the pay period', 'Within one hour'], 'The manager will review the note the next business day.'),
 (6, 'Why does the email say unapproved overtime will still be paid?', ['Because the law requires it', 'Because the manager will approve it later', 'Because it was an emergency', 'Because shift leads approved it'], 'The email says it will be paid "as required by law."')]),

('wd-17', 'Contract excerpt: Equipment lease', """EQUIPMENT LEASE (EXCERPT)

1. Term. The lease begins on the Delivery Date and runs for 24 months.
2. Payments. Lessee shall pay $410 per month, due on the 1st of each month. A late fee of 5% of the monthly payment applies to any payment received after the 10th.
3. Maintenance. Lessor shall perform scheduled maintenance every 6 months at no charge. Repairs caused by misuse are billed to Lessee at $95 per hour plus parts.
4. Early termination. Lessee may end the lease after the first 12 months with 60 days' written notice and payment of an early-termination fee equal to two monthly payments.
5. Return. At the end of the term, Lessee shall return the equipment in good working order, normal wear excepted.""",
[(5, 'A payment arrives on the 14th. What is the late fee?', ['$20.50', '$41.00', '$5.00', '$95.00'], 'Payments after the 10th incur 5% of $410 = $20.50.'),
 (5, 'Who pays for the scheduled maintenance every 6 months?', ['The lessor, at no charge', 'The lessee, at $95 per hour', 'They split it', 'The manufacturer'], 'Section 3: the lessor performs scheduled maintenance at no charge.'),
 (6, 'An operator drops the machine and breaks a panel. A 3-hour repair needs $150 in parts. What will the lessee be billed?', ['$435', '$285', '$150', '$0'], 'Misuse repairs are billed at $95 per hour plus parts: 3 × $95 = $285 + $150 = $435.'),
 (6, 'After 9 months, the lessee wants to end the lease. What does the contract allow?', ['It cannot end early until after the first 12 months', 'It may end now with 60 days\' notice', 'It may end now by paying two monthly payments', 'It may end any time without a fee'], 'Early termination is allowed only after the first 12 months.'),
 (7, 'After 15 months, the lessee gives proper written notice to end the lease early. What is the early-termination fee, and what else must the lessee do?', ['$820, and return the equipment in good working order, normal wear excepted', '$410, and pay for scheduled maintenance', '$820, and pay a 5% late fee', '$3,690, the rest of the payments'], 'The fee equals two monthly payments (2 × $410 = $820), and the return clause still applies.')]),

('wd-18', 'Bulletin: Change to the cold-storage procedure', """OPERATIONS BULLETIN 24-07

Effective immediately, the cold-storage door must stay closed except while product is being moved in or out. Temperatures must be checked and logged every 2 hours instead of every 4. Last month, two loads of dairy were discarded after the room rose above 41°F overnight.

A door alarm now sounds if the door is open for more than 60 seconds. If the alarm sounds while you are moving product, finish the move and close the door; you do not need to report it. If you find the alarm sounding and no one is moving product, close the door, read the thermometer, and report the reading to the shift lead immediately.

If any temperature reading is above 41°F, move dairy and meat to the backup cooler and call maintenance.""",
[(5, 'How often must the cold-storage temperature be logged now, according to the bulletin?', ['Every 2 hours', 'Every 4 hours', 'Every 60 seconds', 'Once per shift'], 'Checks changed from every 4 hours to every 2 hours.'),
 (6, 'What is the most likely reason the bulletin was issued?', ['Product was lost when the temperature rose above 41°F', 'The door alarm broke', 'Dairy deliveries increased', 'The backup cooler was installed'], 'The bulletin follows the loss of two loads of dairy after the room rose above 41°F.'),
 (6, 'A worker finds the door alarm sounding and no one nearby. What should the worker do?', ['Close the door, read the thermometer and report the reading to the shift lead', 'Close the door and say nothing', 'Call maintenance only', 'Move all product to the backup cooler'], 'That situation calls for closing the door, reading the thermometer and reporting immediately.'),
 (6, 'The alarm sounds while a worker is moving 20 cases into the room. What does the bulletin say?', ['Finish the move, close the door, and no report is needed', 'Stop and report to the shift lead', 'Move the cases to the backup cooler', 'Prop the door and disable the alarm'], 'If the alarm sounds during a move, finish and close the door; no report is needed.'),
 (7, 'A 2:00 a.m. reading is 43°F. What actions does the bulletin require?', ['Move dairy and meat to the backup cooler and call maintenance', 'Log it and check again at 4:00 a.m.', 'Close the door and wait 60 seconds', 'Discard all the product'], 'Any reading above 41°F requires moving dairy and meat to the backup cooler and calling maintenance. Nothing says to discard product.')]),

('wd-19', 'Policy: Company vehicle use', """COMPANY VEHICLE POLICY

Company vehicles may be used only for company business. Brief personal stops (for example, a meal break) are allowed during business travel if the stop is on or near the business route. Non-employees may not ride in company vehicles except in an emergency.

Drivers must hold a valid driver's license and have completed the company's defensive-driving course within the last 3 years. Any accident, however minor, must be reported to Fleet Services within 24 hours on Form FS-2, and to police where required by law.

Fuel must be bought with the company fuel card. Personal reimbursement for fuel is allowed only when the card is declined or unavailable, with a receipt. Vehicles must be returned with at least a quarter tank.""",
[(5, 'A driver stops at a coffee shop next to the business route for 10 minutes. Is this allowed?', ['Yes, brief stops on or near the route are allowed', 'No, personal use is never allowed', 'Only with Fleet Services approval', 'Only if paid with the fuel card'], 'Brief personal stops on or near the business route are allowed.'),
 (6, 'An employee completed the defensive-driving course 4 years ago and has a valid license. Can the employee drive a company vehicle?', ['No, the course must be within the last 3 years', 'Yes, a valid license is enough', 'Yes, if the trip is short', 'Only with a passenger'], 'Drivers must have completed the course within the last 3 years.'),
 (6, 'A driver lightly scrapes a pole and sees no damage. What must the driver do?', ['Report it to Fleet Services within 24 hours on Form FS-2', 'Nothing, since there is no damage', 'Report it at the end of the month', 'Report it to police only'], 'Any accident, however minor, must be reported within 24 hours on Form FS-2.'),
 (6, 'A driver offers a ride to a client who missed the bus to the same meeting. What does the policy say?', ['Not allowed; non-employees may ride only in an emergency', 'Allowed, because it is company business', 'Allowed if the client signs a form', 'Allowed for short distances'], 'Non-employees may not ride except in an emergency. A missed bus is not described as an emergency.'),
 (5, 'The fuel card is declined at a station. What may the driver do?', ['Pay personally and request reimbursement with a receipt', 'Return the vehicle empty', 'Use a coworker\'s card', 'Skip fueling and leave it below a quarter tank'], 'Personal reimbursement is allowed when the card is declined, with a receipt.')]),

('wd-20', 'Procedure: Opening checklist for a pharmacy counter', """PHARMACY COUNTER OPENING CHECKLIST

Before the pharmacist arrives:
1. Disarm the alarm with your personal code. Never share codes.
2. Check the refrigerator thermometer. Record the reading. It must be between 36°F and 46°F. If it is outside this range, do NOT move any medicine; call the pharmacist at once.
3. Turn on the computers and the label printer.
4. Count the cash drawer and record the starting amount.

After the pharmacist arrives:
5. The pharmacist unlocks the controlled-substance cabinet. Technicians may not open it alone.
6. Open the drive-through window at 9:00 a.m.""",
[(5, 'The refrigerator reads 49°F at opening. What should the technician do?', ['Record it, leave the medicine where it is, and call the pharmacist at once', 'Move the medicine to another refrigerator', 'Turn the thermostat down and wait', 'Throw out the medicine'], 'Step 2: if outside 36°F to 46°F, do not move medicine and call the pharmacist at once.'),
 (5, 'Which task must wait until the pharmacist arrives?', ['Unlocking the controlled-substance cabinet', 'Counting the cash drawer', 'Turning on the computers', 'Checking the refrigerator'], 'Step 5 is done by the pharmacist; technicians may not open it alone.'),
 (5, 'A new technician forgot her alarm code. A coworker offers to share his. What does the checklist say?', ['Never share codes', 'Sharing is allowed in emergencies', 'The pharmacist can share codes', 'Use the code and change it later'], 'Step 1: never share codes.'),
 (6, 'The refrigerator reads 40°F. What is the next step after recording it?', ['Turn on the computers and the label printer', 'Call the pharmacist', 'Open the drive-through', 'Move the medicine'], '40°F is in range, so continue to step 3.'),
 (6, 'Why does the checklist most likely say NOT to move medicine when the temperature is out of range?', ['So the pharmacist can judge which medicines are still safe', 'Because moving medicine is slow', 'Because technicians cannot touch medicine', 'Because the alarm will sound'], 'The checklist sends the decision to the pharmacist, who is responsible for judging medicine safety.')]),

('wd-21', 'Regulation summary: Rest and meal breaks (sample state rule)', """SAMPLE STATE RULE: REST AND MEAL BREAKS FOR NON-EXEMPT EMPLOYEES

(a) An employee who works more than 5 hours in a workday must receive an unpaid, uninterrupted meal period of at least 30 minutes, starting no later than the end of the fifth hour of work.
(b) An employee may waive the meal period in writing if the total workday is no more than 6 hours.
(c) Employees receive a paid 10-minute rest break for each 4 hours worked or major fraction of 4 hours (more than 2 hours).
(d) If an employer fails to provide a required meal period, the employer shall pay the employee one additional hour of pay at the regular rate for that workday.
(e) An employer policy may provide more break time than this rule but not less.

(This is a sample rule written for practice. Real break laws differ by state.)""",
[(6, 'An employee works a 6-hour shift and signs a written waiver. Must the employer provide a meal period?', ['No, a written waiver is allowed for workdays of no more than 6 hours', 'Yes, every shift over 5 hours requires one', 'Only if the employee asks', 'Yes, but it can be 15 minutes'], 'Section (b): the meal period may be waived in writing if the day is no more than 6 hours.'),
 (6, 'How many paid rest breaks does an employee working 7 hours receive under section (c)?', ['2', '1', '3', '0'], 'One break for the first 4 hours, and 3 more hours is a major fraction (more than 2), so 2 breaks.'),
 (6, 'An employee starts work at 7:00 a.m. By what time must the meal period start?', ['By 12:00 p.m.', 'By 11:00 a.m.', 'By 1:00 p.m.', 'Any time before the shift ends'], 'It must start no later than the end of the fifth hour: 7:00 a.m. + 5 hours = 12:00 p.m.'),
 (7, 'A company handbook gives a 20-minute meal period for shifts over 5 hours. Which statement is correct under section (e)?', ['The handbook cannot give less than the rule\'s 30 minutes, so 30 minutes is required', 'The handbook controls because it is more specific', 'Employees may choose either', 'The rule applies only to exempt employees'], 'Section (e): employer policies may provide more than the rule but not less.'),
 (7, 'An employee earning $18 per hour works 8 hours and is not given a meal period. What does section (d) require?', ['One additional hour of pay, $18, for that workday', 'Payment for the missed 30 minutes, $9', 'A paid 10-minute break', 'Nothing if the employee did not complain'], 'Section (d): one additional hour of pay at the regular rate, $18.')]),

('wd-22', 'Manual excerpt and service bulletin: Mixer cleaning', """DOCUMENT 1: MIXER OPERATOR MANUAL (2021), CLEANING
1. Turn the power switch to OFF and wait until the bowl stops.
2. Remove the bowl and attachments and wash them in the three-compartment sink.
3. Wipe the mixer body with a damp cloth. Do not spray water on the motor housing.

DOCUMENT 2: SAFETY BULLETIN SB-25-03 (2025)
Effective immediately, all mixer cleaning must follow lockout/tagout (LOTO). Unplug the mixer or switch off its breaker, attach your personal lock and tag, and try the start button to confirm it will not run before cleaning. Turning off the power switch alone is not sufficient. All other cleaning steps in the operator manual remain in effect.""",
[(6, 'According to the bulletin, what must be done before cleaning that the 2021 manual did not require?', ['Lock out and tag out the mixer and test that it will not start', 'Spray the motor housing', 'Wash attachments in the sink', 'Wait for the bowl to stop'], 'The bulletin adds LOTO: disconnect power, lock and tag, and test before cleaning.'),
 (6, 'Which cleaning steps from the 2021 manual are still in effect?', ['Washing the bowl and attachments and wiping the body without spraying the motor', 'None of them', 'Only turning the power switch off', 'Only spraying the motor housing'], 'The bulletin says all other cleaning steps in the manual remain in effect.'),
 (7, 'An operator turns the switch to OFF, waits for the bowl to stop, and starts cleaning. Is this correct?', ['No; the newer bulletin says turning off the switch alone is not sufficient', 'Yes; it follows the manual', 'Yes, if the mixer is unplugged later', 'Only for quick cleanings'], 'The 2025 bulletin is newer and more specific about the hazard; switching off alone is not enough.'),
 (7, 'Why does the bulletin require trying the start button after locking out?', ['To confirm that the energy is really isolated before anyone touches the machine', 'To test whether the button is clean', 'To reset the timer', 'To check the lock'], 'Trying to start the machine verifies that energy is isolated, the purpose of LOTO.'),
 (6, 'An operator\'s personal lock is missing. Based on the documents, what is the best action?', ['Do not clean the mixer until a lock and tag can be applied; tell the supervisor', 'Clean it with the switch off', 'Use tape instead of a lock', 'Ask a coworker to watch the switch'], 'The bulletin requires a personal lock and tag. Without one, LOTO cannot be done, so the operator should not clean and should get help.')]),

('wd-23', 'Policy and memo: Holiday returns', """DOCUMENT 1: GENERAL RETURN POLICY
Items may be returned with a receipt within 30 days of purchase for a full refund.

DOCUMENT 2: HOLIDAY RETURN MEMO (posted November 1)
Items bought from November 15 through December 24 may be returned with a receipt until January 31. Electronics bought in that period may be returned until January 15. All other return rules still apply.""",
[(6, 'A coat bought December 10 is returned with a receipt on January 20. Is the return allowed?', ['Yes, the holiday memo extends returns to January 31', 'No, it is more than 30 days', 'Only for store credit', 'Only with a manager'], 'The specific holiday memo controls for purchases from November 15 to December 24: returns until January 31.'),
 (7, 'A tablet (electronics) bought December 5 is returned with a receipt on January 25. Is the return allowed?', ['No; holiday electronics must be returned by January 15', 'Yes; holiday returns run until January 31', 'Yes; it is within 60 days', 'Only without a receipt'], 'The memo sets January 15 for electronics bought in the holiday period.'),
 (6, 'A sweater bought November 10 is returned with a receipt on December 15. What applies?', ['The general 30-day policy, so it is late', 'The holiday memo, so it is allowed', 'Neither document', 'Only the electronics rule'], 'November 10 is before the holiday period, so the general 30-day rule applies; December 15 is 35 days later.'),
 (7, 'A shirt bought December 20 is returned without a receipt on January 5. What do the documents say?', ['The documents require a receipt, so the return is not covered', 'It is allowed until January 31', 'It is allowed for store credit', 'It is allowed because it is within 30 days'], 'Both documents allow returns "with a receipt." Neither covers returns without one, and the memo says all other rules still apply.'),
 (6, 'Which principle explains why the holiday memo controls for a December 1 purchase?', ['A specific rule controls a general rule', 'An older rule controls a newer one', 'The shortest deadline always applies', 'The customer chooses the rule'], 'The memo is written specifically for holiday purchases, so it controls the general 30-day policy for them.')]),

('wd-24', 'Policy excerpt: Remote work eligibility', """REMOTE WORK GUIDELINES (EXCERPT)

Eligibility. Employees who have completed 6 months of service, whose most recent performance rating is "Meets Expectations" or higher, and whose job duties can be done without on-site equipment may request up to 2 remote days per week.

Approval. Requests go to the employee's manager, who considers team coverage and customer needs. Approval may be withdrawn with 2 weeks' notice if business needs change or performance drops below "Meets Expectations."

Requirements. Remote employees must be reachable during core hours (10 a.m. to 3 p.m.), use a secure company laptop and VPN, and work from a location in the United States. Remote days may not be used in place of sick leave or for child care during work hours.""",
[(6, 'An employee with 8 months of service and a "Meets Expectations" rating works as a forklift operator. Is the employee likely eligible for remote days?', ['No; the job requires on-site equipment', 'Yes; service and rating qualify', 'Yes, for one day per week', 'Only during core hours'], 'Eligibility also requires duties that can be done without on-site equipment.'),
 (6, 'An eligible employee wants 3 remote days per week. What do the guidelines allow?', ['Up to 2 remote days per week', '3 days with manager approval', 'Unlimited days', '1 day per week'], 'Eligible employees may request up to 2 remote days per week.'),
 (7, 'An employee plans to work remotely for two weeks from a vacation home in Canada. Based on the guidelines, what is the issue?', ['Remote work must be from a location in the United States', 'It exceeds core hours', 'Vacation homes need a separate VPN', 'There is no issue'], 'The requirements say work from a location in the United States.'),
 (6, 'An employee is sick but feels able to answer a few emails. Under the guidelines, should the employee call it a remote day?', ['No; remote days may not be used in place of sick leave', 'Yes, if reachable during core hours', 'Yes, with manager approval', 'Only for half the day'], 'Remote days may not be used in place of sick leave.'),
 (7, 'A remote employee\'s rating drops to "Needs Improvement." What may the manager do?', ['Withdraw remote approval with 2 weeks\' notice', 'End remote work immediately without notice', 'Nothing until the next year', 'Reduce the employee to 1 day without notice'], 'Approval may be withdrawn with 2 weeks\' notice if performance drops below "Meets Expectations."')]),

('wd-25', 'Warranty terms: Commercial ice machine', """LIMITED WARRANTY: COMMERCIAL ICE MACHINE

1. Coverage. Parts and labor for 3 years from the installation date; compressor parts for 5 years (labor for the compressor is covered only during the first 3 years).
2. Conditions. Coverage requires installation by an authorized technician and cleaning according to Section 5. Keep the installation record and cleaning log.
3. Exclusions. Damage from improper water supply, power surges, freezing, or use of unapproved cleaning chemicals. Filters, light bulbs and other consumable parts.
4. Claims. Call the service line within 10 days after discovering a defect. Provide the serial number and installation record.
5. Cleaning. Clean and sanitize at least every 6 months with an approved cleaner, and record each cleaning in the log.""",
[(6, 'The compressor fails 4 years after installation. What does the warranty cover?', ['Compressor parts only; labor is not covered after 3 years', 'Parts and labor', 'Nothing; coverage ended at 3 years', 'Labor only'], 'Compressor parts are covered for 5 years; compressor labor only for the first 3.'),
 (6, 'A water filter wears out after 8 months. Is it covered?', ['No; filters are consumable parts and excluded', 'Yes; parts are covered for 3 years', 'Yes, if the cleaning log is complete', 'Only with the serial number'], 'Section 3 excludes filters and other consumable parts.'),
 (7, 'A defect appears in year 2. The owner has cleaned the machine every 6 months but never recorded the cleanings. What is the main risk to the claim?', ['Coverage requires cleaning according to Section 5, which includes recording each cleaning in the log', 'The machine is out of warranty', 'The claim must be filed in writing', 'Cleaning is not required'], 'Section 2 conditions coverage on cleaning per Section 5, which requires a log entry for each cleaning.'),
 (6, 'An owner discovers a leak on March 1. By when must the service line be called?', ['March 11', 'March 31', 'March 3', 'April 1'], 'Call within 10 days after discovering the defect: March 1 + 10 days = March 11.'),
 (7, 'A machine is damaged when a pipe freezes in an unheated room. What applies?', ['The damage is excluded because freezing damage is not covered', 'It is covered as a parts failure', 'It is covered if reported within 10 days', 'Only labor is covered'], 'Section 3 excludes damage from freezing.')]),

('wd-26', 'Policy: Social media and confidential information', """SOCIAL MEDIA AND CONFIDENTIALITY POLICY (EXCERPT)

1. Employees may discuss their own wages, hours and working conditions with coworkers and others, including on social media. Nothing in this policy limits that right.
2. Employees may not share confidential business information, such as unreleased product plans, customer lists, or customers' personal or health information.
3. Employees who post about the company's products must state that they work for the company.
4. Employees may not speak on the company's behalf without written approval from Communications.
5. Photos taken inside production areas may not be posted, because they may show confidential processes.""",
[(6, 'An employee posts that her team is being paid less than a competitor\'s workers and asks others to share their pay. Does the policy forbid this?', ['No; section 1 protects discussing wages and working conditions', 'Yes; pay is confidential business information', 'Yes; she needs approval from Communications', 'Only if she names the company'], 'Section 1 says employees may discuss their own wages, hours and working conditions, including on social media.'),
 (6, 'An employee wants to post a review praising the company\'s new blender. What must the post include?', ['A statement that the employee works for the company', 'Approval from Communications', 'A photo of the production line', 'Nothing special'], 'Section 3: posts about the company\'s products must state that the employee works there.'),
 (7, 'An employee takes a selfie on the production floor with a new prototype in the background and wants to post it. What does the policy say?', ['Do not post it; photos in production areas and unreleased product plans are restricted', 'Post it with a statement of employment', 'Post it if the face is the focus', 'Post it after the product is released, without approval'], 'Section 5 bans production-area photos, and section 2 protects unreleased product plans.'),
 (6, 'A reporter asks an employee to comment on a recall for a news story. What should the employee do?', ['Refer the reporter to Communications; speaking for the company needs written approval', 'Give a short comment', 'Post the answer on social media instead', 'Comment only about wages'], 'Section 4: no speaking on the company\'s behalf without written approval from Communications.'),
 (7, 'Which post would violate section 2?', ['A list of customers who bought a medical device', 'A complaint about long shifts', 'A photo from the company picnic in the parking lot', 'A post saying the employee is proud of the team'], 'Customer lists and customers\' health information are confidential business information under section 2.')]),

('wd-27', 'Procedure: Incident reporting', """INCIDENT REPORTING PROCEDURE

Definitions. An "injury" is any harm to a person that needs more than first aid. A "near miss" is an event that could have caused injury or damage but did not. "First aid" includes cleaning minor cuts, applying bandages, and using ice packs.

Steps.
1. Make the area safe and get help for anyone hurt. Call 911 for serious injuries.
2. Notify your supervisor immediately for any injury. Notify your supervisor before the end of the shift for first-aid cases and near misses.
3. Complete Form IR-1 within 24 hours for injuries and near misses. First-aid cases are logged in the first-aid book instead.
4. Do not move equipment involved in an injury until the supervisor releases the area, unless moving it is needed to prevent further harm.
5. The supervisor reviews each IR-1 within 3 business days and records corrective actions.""",
[(6, 'A pallet falls from a rack, but no one is hit. How should this be documented?', ['As a near miss on Form IR-1 within 24 hours', 'In the first-aid book', 'It does not need to be reported', 'With a call to 911'], 'A near miss could have caused injury but did not; near misses need IR-1 within 24 hours.'),
 (6, 'A worker gets a small cut that needs only a bandage. What is required?', ['Log it in the first-aid book and tell the supervisor before the end of the shift', 'Complete Form IR-1 within 24 hours', 'Call 911', 'Nothing'], 'Bandaging is first aid: log it in the first-aid book and notify the supervisor before the end of the shift.'),
 (7, 'A worker is injured by a cart. Oil is leaking from the cart toward a walkway, creating a slip hazard. May the cart be moved before the supervisor releases the area?', ['Yes, if moving it is needed to prevent further harm', 'No, never', 'Only by the injured worker', 'Only after Form IR-1 is complete'], 'Step 4 allows moving equipment when needed to prevent further harm.'),
 (6, 'A worker sprains an ankle and needs a doctor. When must the supervisor be notified?', ['Immediately', 'Before the end of the shift', 'Within 24 hours', 'Within 3 business days'], 'Needing more than first aid makes it an injury; injuries require immediate notice.'),
 (7, 'What is the most likely purpose of reporting near misses?', ['To find and fix hazards before someone is hurt', 'To count first-aid supplies', 'To discipline workers', 'To meet the 911 requirement'], 'Near misses show hazards that could cause injury; reporting them allows corrective action before harm occurs.')]),

('wd-28', 'Grant program rules: Training reimbursement', """EMPLOYEE TRAINING REIMBURSEMENT PROGRAM

Who is eligible. Regular employees who have completed 1 year of service and work at least 30 hours per week.

What is covered. Tuition and required fees for courses or certifications related to the employee's current job or a job in the company's posted career paths. Books are covered up to $200 per year. Travel, parking and late fees are not covered.

How much. Up to $3,000 per calendar year. Courses must be passed with a C or better (or a pass in pass/fail courses) to be reimbursed.

How to apply. Submit a pre-approval form to your manager and HR before the course starts. After completing the course, submit grades and receipts within 60 days.

Repayment. Employees who leave the company voluntarily within 12 months after reimbursement must repay 100% of it.""",
[(6, 'An employee with 2 years of service works 24 hours per week. Is the employee eligible?', ['No; eligibility requires at least 30 hours per week', 'Yes; 2 years of service is enough', 'Yes, for books only', 'Only with manager approval'], 'Both conditions are required: 1 year of service and at least 30 hours per week.'),
 (6, 'An eligible employee spends $2,600 on tuition, $350 on books and $120 on parking. What is the most the program will reimburse?', ['$2,800', '$3,000', '$3,070', '$2,950'], 'Tuition $2,600 + books capped at $200 = $2,800. Parking is not covered.'),
 (7, 'An employee takes an approved course but earns a D. What happens?', ['No reimbursement; courses must be passed with a C or better', 'Half reimbursement', 'Full reimbursement because it was pre-approved', 'Reimbursement for books only'], 'Courses must be passed with a C or better to be reimbursed.'),
 (6, 'When must an employee submit the pre-approval form?', ['Before the course starts', 'Within 60 days after the course', 'After grades are posted', 'Any time in the calendar year'], 'Pre-approval must be submitted before the course starts.'),
 (7, 'An employee is reimbursed $2,000 in March and resigns in November of the same year. What does the program require?', ['Repay the full $2,000', 'Repay half', 'Nothing, since the course was passed', 'Repay only the book costs'], 'Leaving voluntarily within 12 months after reimbursement requires repaying 100%.')]),

('wd-29', 'Lease clause and city ordinance: Sidewalk signs', """DOCUMENT 1: STOREFRONT LEASE, SECTION 14 (SIGNS)
Tenant may place one portable sidewalk sign in front of the premises during business hours, not larger than 24 inches wide and 36 inches tall. Tenant is responsible for any permits required by law.

DOCUMENT 2: CITY ORDINANCE 9-21 (SIDEWALK SIGNS, effective last year)
Portable sidewalk signs require an annual permit ($40). Signs may not exceed 24 inches wide by 42 inches tall and must leave at least 5 feet of clear sidewalk for pedestrians. Signs must be removed when the business is closed.""",
[(7, 'A store wants a sign 24 inches wide and 40 inches tall. Can it use this sign?', ['No; the lease limits height to 36 inches, which is stricter than the city\'s 42 inches', 'Yes; the city allows 42 inches', 'Yes, with a $40 permit', 'Only on weekends'], 'The sign must meet both documents. The lease\'s 36-inch limit is stricter, so a 40-inch sign breaks the lease.'),
 (6, 'What must the tenant get before placing any sidewalk sign?', ['An annual city permit', 'Written approval from the landlord for each day', 'A business license renewal', 'Nothing'], 'The ordinance requires an annual permit, and the lease makes the tenant responsible for required permits.'),
 (7, 'The sidewalk in front of the store is 7 feet wide. The sign is 2 feet wide. Is the placement allowed under the ordinance?', ['Yes; 5 feet of clear sidewalk remains', 'No; at least 6 feet must remain', 'No; signs are not allowed on narrow sidewalks', 'Only if the sign is 36 inches tall'], '7 feet − 2 feet = 5 feet clear, which meets the 5-foot minimum.'),
 (6, 'After closing, an employee leaves the sign outside overnight. Which document is broken?', ['Both; the lease allows it during business hours and the ordinance requires removal when closed', 'Only the lease', 'Only the ordinance', 'Neither'], 'The lease allows the sign during business hours only, and the ordinance requires removal when closed.'),
 (7, 'Which principle explains why the store must follow the city\'s permit rule even though the lease does not mention a fee?', ['A law applies along with the lease, and the lease says the tenant is responsible for permits required by law', 'The newer document always replaces the older one completely', 'The landlord sets city law', 'The stricter document is the only one that applies'], 'Both documents apply. The lease itself assigns legal permits to the tenant, and the ordinance requires one.')]),

('wd-30', 'Quality procedure with deviation note: Torque checks', """QUALITY PROCEDURE QP-12: TORQUE CHECKS ON ASSEMBLY LINE 3

1. At the start of each shift, verify the torque wrench calibration sticker is current (within 90 days).
2. Check torque on 1 unit out of every 25 assembled. Acceptable range: 28 to 32 newton-meters (N·m).
3. If a check is out of range, stop the line, quarantine every unit assembled since the last good check, and notify Quality.
4. Record every check in the line log with time, reading and initials.

DEVIATION NOTE DN-118 (Quality Manager, valid March 3 to March 17 only)
Because the new fastener supplier is being qualified, check 1 unit out of every 10 instead of every 25 on Line 3. All other parts of QP-12 remain in effect.""",
[(6, 'On March 10, how often must torque be checked on Line 3?', ['1 unit out of every 10', '1 unit out of every 25', 'Every unit', 'Once per shift'], 'The deviation note, valid March 3 to 17, changes the rate to 1 in 10.'),
 (6, 'On March 20, how often must torque be checked?', ['1 unit out of every 25', '1 unit out of every 10', 'Every unit', 'Only when Quality asks'], 'The deviation note expired on March 17, so QP-12\'s 1 in 25 applies again.'),
 (7, 'On March 12, a check reads 33.5 N·m. The last good check was 10 units earlier. What must happen?', ['Stop the line, quarantine the units assembled since the last good check, and notify Quality', 'Retighten that unit and continue', 'Record it and check the next 10 units', 'Quarantine only the failed unit'], '33.5 is outside 28 to 32. Step 3 still applies under the deviation note: stop, quarantine since the last good check, notify Quality.'),
 (6, 'An operator finds the wrench\'s calibration sticker dated 100 days ago. What does the procedure imply?', ['The wrench should not be used until it is recalibrated, because calibration must be within 90 days', 'It can be used for one more shift', 'Only the deviation note applies', 'Record the date and continue'], 'Step 1 requires a current sticker within 90 days; a 100-day-old calibration is not current.'),
 (7, 'What is the most likely reason for the temporary deviation note?', ['To catch fastener problems sooner while a new supplier is being qualified', 'To speed up the line', 'Because the torque range changed', 'Because the wrench is out of calibration'], 'The note says it is because the new fastener supplier is being qualified; more frequent checks catch problems sooner.')]),
]

PASSAGES = [{'id': i, 'title': t, 'cat': CAT, 'text': x, 'qs': [(q, ch, 0, why) for lv, q, ch, why in qs]} for i, t, x, qs in _SETS]
LEVELS = {q: lv for i, t, x, qs in _SETS for lv, q, ch, why in qs}
