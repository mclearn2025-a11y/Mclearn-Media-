# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Retirement and Tax-Advantaged Accounts'
Q = [
('What is the 2026 employee contribution limit for a 401(k) for someone under 50?', ['$24,500', '$7,500', '$32,500', '$72,000'], 0, 'Limits are set by the IRS each year.'),
('A worker earns $50,000. The employer matches 100 percent up to 4 percent of pay. How much is the full match?', ['$2,000', '$4,000', '$500', '$200'], 0, '4 percent of $50,000 = $2,000 contributed; the match equals it.'),
('A worker earns $40,000. The employer matches 50 cents per dollar up to 6 percent. How much is the full match?', ['$1,200', '$2,400', '$1,000', '$600'], 0, '6 percent x $40,000 = $2,400; match = $2,400 x 0.50 = $1,200.'),
('What happens to unvested employer contributions if you leave a job early?', ['You may lose them', 'You keep them all', 'They become taxable gifts', 'They move to Social Security'], 0, 'Your own contributions are always fully yours.'),
('What is the 2026 IRA contribution limit for someone under 50?', ['$7,500', '$6,500', '$7,000', '$24,500'], 0, 'Age 50 and older can add $1,100.'),
('A 17-year-old earned $2,600 in 2026. What is the most that can go into her Roth IRA?', ['$2,600', '$7,500', '$0', '$1,300'], 0, 'The limit is the lesser of earned income or $7,500.'),
('Which is true of Roth IRA contributions?', ['They can be withdrawn at any time without tax or penalty', 'They are tax-deductible', 'They require RMDs at 73', 'Anyone can contribute regardless of income'], 0, 'Earnings follow stricter rules.'),
('A worker in the 22 percent bracket deducts a $4,000 traditional IRA contribution. About how much federal tax is saved?', ['$880', '$400', '$4,000', '$220'], 0, '$4,000 x 0.22 = $880.'),
('What is the 2026 HSA limit for family coverage?', ['$8,750', '$4,400', '$7,500', '$5,400'], 0, 'Add $1,000 at age 55 or older.'),
('Which children can receive the $1,000 Trump account pilot deposit?', ['U.S. citizen children with a Social Security number born from 2025 through 2028, if a parent elects it', 'Every child under 18', 'Only children of federal employees', 'Children who apply after age 18'], 0, 'Contributions of up to $5,000 a year began July 4, 2026.'),
('A person needs $32,000 a year from savings in retirement. Using the 25-times rule, what is the target?', ['$800,000', '$320,000', '$1,280,000', '$128,000'], 0, '$32,000 x 25 = $800,000.'),
("What is Social Security's full retirement age for people born in 1960 or later?", ['67', '62', '65', '70'], 0, 'Delaying past 67 increases monthly benefits up to 70.'),
]
CAT2 = 'Investing in Practice'
Q2 = [
('What does a limit order do?', ['Buys or sells only at a set price or better', 'Buys immediately at any price', 'Borrows money from the broker', 'Guarantees a profit'], 0, 'A limit order controls price but may not fill.'),
('A buy limit order is set at $30. The stock trades between $31 and $33 all day. What happens?', ['The order does not fill', 'It fills at $31', 'It fills at $33', 'It fills at $30 anyway'], 0, 'Limit orders fill only at the limit or better.'),
('You buy 25 shares at $18.40 with no commission. What is the total cost?', ['$460', '$43.40', '$184', '$4,600'], 0, '25 x $18.40 = $460.'),
('Why is margin risky for beginners?', ['It magnifies losses and charges interest, and the firm can sell your holdings', 'It is illegal', 'It is FDIC insured', 'It always lowers taxes'], 0, 'With margin, you can lose more than you invested.'),
('How long must an investment be held for a long-term capital gain?', ['More than one year', 'Any amount of time', 'Five years', 'Until retirement'], 0, 'Long-term gains get lower tax rates.'),
('You buy shares for $1,800 and sell them for $2,450. What is the gain?', ['$650', '$4,250', '$1,800', '$550'], 0, '$2,450 - $1,800 = $650.'),
("In 2026, a single filer's taxable income including a long-term gain is $45,000. What federal rate applies to the gain?", ['0 percent', '15 percent', '20 percent', '22 percent'], 0, 'Up to $49,450 single, long-term gains are taxed at 0 percent in 2026.'),
('Net capital losses can offset how much of other income each year?', ['Up to $3,000', 'Up to $500', 'Up to $10,000', 'Unlimited'], 0, 'Unused losses carry forward to future years.'),
('You sell a fund at a loss and buy the same fund 10 days later. What applies?', ['The wash sale rule, which disallows the loss for now', 'Nothing; the loss counts', 'A 10 percent penalty', 'SIPC protection'], 0, "The disallowed loss is added to the new shares' basis."),
('A fund returned 50 percent over five years. About what is its average annual return?', ['About 8.4 percent', '10 percent', '50 percent', '5 percent'], 0, '1.5^(1/5) - 1 = about 8.4 percent.'),
('What is a fiduciary?', ["A professional required to act in the client's best interest at all times and disclose conflicts", 'Any salesperson of investments', 'A type of index fund', 'An FDIC official'], 0, 'Investment advisers owe a fiduciary duty.'),
("Where can you check a broker's registration and disciplinary history for free?", ['FINRA BrokerCheck', 'A social media profile', 'The FDIC website', 'A stock tip newsletter'], 0, "The SEC's IAPD covers investment advisers."),
]
CAT3 = 'Protecting Yourself and Your Plan'
Q3 = [
('Which is a classic sign of investment fraud?', ['Guaranteed high returns with little or no risk', 'Registration with the SEC', 'A clear prospectus', 'Fees explained in writing'], 0, 'Real investments always carry risk.'),
('A Ponzi scheme pays early investors with', ['Money from newer investors', 'Real business profits', 'Government insurance', 'Bond interest'], 0, 'Ponzi schemes collapse when new money slows.'),
('A stranger you met online shows big crypto gains and asks you to join a trading site that charges a fee to withdraw. This is most likely', ['A relationship investment scam', 'A safe investment', 'SIPC-protected', 'A tax requirement'], 0, 'Stop, report to IC3 and the FTC, and call your bank.'),
('A promoter guarantees 3 percent a month. About what simple yearly return is that?', ['36 percent', '3 percent', '12 percent', '30 percent'], 0, '3 x 12 = 36 percent, guaranteed, which is a red flag.'),
('What is a pump-and-dump scheme?', ['Hyping an investment to raise its price, then selling to others at the top', 'A tax-saving strategy', 'A type of index fund', 'A bond feature'], 0, 'Late buyers are left with losses.'),
('A call option with a $50 strike costs $3 per share. What stock price is the break-even at expiration?', ['$53', '$50', '$47', '$3'], 0, '$50 + $3 = $53.'),
('What can happen to an option buyer if the stock does not move enough?', ['The option can expire worthless', 'The broker refunds the premium', 'The FDIC pays them', 'They receive the stock for free'], 0, 'Buyers can lose 100 percent of the premium.'),
('With 2 to 1 leverage, what drop in the underlying investment wipes out the entire stake?', ['50 percent', '100 percent', '25 percent', '10 percent'], 0, '2 x 50 percent = 100 percent loss.'),
('Which document usually decides who inherits a 401(k) or IRA?', ['The beneficiary designation form', 'A will', 'A tax return', 'A bank statement'], 0, 'Keep beneficiaries current after life events.'),
('Someone with $5,000 of 24 percent card debt inherits $30,000. What is a sound first step?', ['Pay off the card and build an emergency fund', 'Buy options with all of it', 'Put it all in one stock', 'Spend it all right away'], 0, 'Removing 24 percent debt is a guaranteed return.'),
('An investment plan should describe projections as', ['Estimates based on assumptions that are not guaranteed', 'Guaranteed results', 'Insured by the FDIC', 'Exact amounts'], 0, 'State your assumed return and that it is not a promise.'),
('A plan invests $150 a month to a 401(k) and $125 a month to a Roth IRA. What is invested each year?', ['$3,300', '$275', '$1,800', '$3,000'], 0, '($150 + $125) x 12 = $3,300.'),
]
