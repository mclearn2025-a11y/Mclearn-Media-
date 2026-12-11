# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'What is the 2026 employee contribution limit for a 401(k) for someone under 50?': {
  '$7,500': 'That is the IRA limit.',
  '$32,500': 'That includes the age 50+ catch-up.',
  '$72,000': 'That is the combined employee and employer limit.',
},
'A worker earns $50,000. The employer matches 100 percent up to 4 percent of pay. How much is the full match?': {
  '$4,000': 'That doubles the match.',
  '$500': 'That is 1 percent.',
  '$200': 'That misplaces the decimal.',
},
'A worker earns $40,000. The employer matches 50 cents per dollar up to 6 percent. How much is the full match?': {
  '$2,400': "That is the worker's contribution, not the match.",
  '$1,000': 'That uses 5 percent.',
  '$600': 'That uses 50 cents up to 3 percent of pay.',
},
'What happens to unvested employer contributions if you leave a job early?': {
  'You keep them all': 'Unvested money can be forfeited.',
  'They become taxable gifts': 'They are forfeited, not gifted.',
  'They move to Social Security': 'They do not go to Social Security.',
},
'What is the 2026 IRA contribution limit for someone under 50?': {
  '$6,500': 'That is an older limit.',
  '$7,000': 'That was the 2025 limit.',
  '$24,500': 'That is the 401(k) limit.',
},
'A 17-year-old earned $2,600 in 2026. What is the most that can go into her Roth IRA?': {
  '$7,500': 'Contributions cannot exceed earned income.',
  '$0': 'Minors with earned income can contribute through a custodial Roth IRA.',
  '$1,300': 'There is no 50 percent rule.',
},
'Which is true of Roth IRA contributions?': {
  'They are tax-deductible': 'Roth contributions are after-tax.',
  'They require RMDs at 73': 'Original owners have no RMDs.',
  'Anyone can contribute regardless of income': 'Income limits apply.',
},
'A worker in the 22 percent bracket deducts a $4,000 traditional IRA contribution. About how much federal tax is saved?': {
  '$400': 'That uses 10 percent.',
  '$4,000': 'That is the contribution, not the tax saved.',
  '$220': 'That uses 22 percent of $1,000.',
},
'What is the 2026 HSA limit for family coverage?': {
  '$4,400': 'That is the self-only limit.',
  '$7,500': 'That is the IRA limit.',
  '$5,400': 'That is self-only plus the 55+ catch-up.',
},
'Which children can receive the $1,000 Trump account pilot deposit?': {
  'Every child under 18': 'The pilot is for births in 2025 through 2028.',
  'Only children of federal employees': "Eligibility is not based on a parent's job.",
  'Children who apply after age 18': 'The pilot is for young children.',
},
'A person needs $32,000 a year from savings in retirement. Using the 25-times rule, what is the target?': {
  '$320,000': 'That multiplies by 10.',
  '$1,280,000': 'That multiplies by 40.',
  '$128,000': 'That multiplies by 4.',
},
"What is Social Security's full retirement age for people born in 1960 or later?": {
  '62': '62 is the earliest claiming age, with a reduced benefit.',
  '65': '65 is when Medicare usually begins.',
  '70': 'Benefits stop growing at 70.',
},
'What does a limit order do?': {
  'Buys immediately at any price': 'That is a market order.',
  'Borrows money from the broker': 'That is margin.',
  'Guarantees a profit': 'No order type guarantees profit.',
},
'A buy limit order is set at $30. The stock trades between $31 and $33 all day. What happens?': {
  'It fills at $31': 'A buy limit fills only at $30 or lower.',
  'It fills at $33': 'That is above the limit.',
  'It fills at $30 anyway': 'The price never reached $30.',
},
'You buy 25 shares at $18.40 with no commission. What is the total cost?': {
  '$43.40': 'That adds instead of multiplying.',
  '$184': 'That uses 10 shares.',
  '$4,600': 'That misplaces the decimal.',
},
'Why is margin risky for beginners?': {
  'It is illegal': 'Margin is legal but risky.',
  'It is FDIC insured': 'Margin loans are not insured.',
  'It always lowers taxes': 'Margin has nothing to do with lowering taxes.',
},
'How long must an investment be held for a long-term capital gain?': {
  'Any amount of time': 'One year or less is short-term.',
  'Five years': 'The rule is more than one year.',
  'Until retirement': 'Holding period, not age, decides.',
},
'You buy shares for $1,800 and sell them for $2,450. What is the gain?': {
  '$4,250': 'That adds the two amounts.',
  '$1,800': 'That is the cost basis.',
  '$550': 'That is a subtraction error.',
},
"In 2026, a single filer's taxable income including a long-term gain is $45,000. What federal rate applies to the gain?": {
  '15 percent': '15 percent starts above $49,450 for single filers.',
  '20 percent': '20 percent applies above $545,500.',
  '22 percent': 'That is an ordinary income rate, not a long-term gains rate.',
},
'Net capital losses can offset how much of other income each year?': {
  'Up to $500': 'The limit is higher.',
  'Up to $10,000': 'That is not the capital loss limit.',
  'Unlimited': 'Extra losses carry forward instead.',
},
'You sell a fund at a loss and buy the same fund 10 days later. What applies?': {
  'Nothing; the loss counts': 'Rebuying within 30 days triggers the rule.',
  'A 10 percent penalty': 'There is no such penalty.',
  'SIPC protection': 'SIPC is unrelated.',
},
'A fund returned 50 percent over five years. About what is its average annual return?': {
  '10 percent': 'That divides 50 by 5 and ignores compounding.',
  '50 percent': 'That is the five-year total.',
  '5 percent': 'That is too low.',
},
'What is a fiduciary?': {
  'Any salesperson of investments': 'Not all sellers are fiduciaries.',
  'A type of index fund': 'Fiduciary describes a duty, not a product.',
  'An FDIC official': 'It is not an FDIC role.',
},
"Where can you check a broker's registration and disciplinary history for free?": {
  'A social media profile': 'Profiles are not verified records.',
  'The FDIC website': 'The FDIC covers banks, not brokers.',
  'A stock tip newsletter': 'Newsletters are not official records.',
},
'Which is a classic sign of investment fraud?': {
  'Registration with the SEC': 'Registration is a good sign, not a red flag.',
  'A clear prospectus': 'Clear disclosure is a good sign.',
  'Fees explained in writing': 'Written fees are a good sign.',
},
'A Ponzi scheme pays early investors with': {
  'Real business profits': 'There are no real profits.',
  'Government insurance': 'No insurance is involved.',
  'Bond interest': 'There are no real bonds.',
},
'A stranger you met online shows big crypto gains and asks you to join a trading site that charges a fee to withdraw. This is most likely': {
  'A safe investment': 'Withdrawal fees on unfamiliar sites are a scam tactic.',
  'SIPC-protected': 'SIPC does not cover such sites.',
  'A tax requirement': 'The IRS does not collect taxes this way.',
},
'A promoter guarantees 3 percent a month. About what simple yearly return is that?': {
  '3 percent': 'That is one month.',
  '12 percent': 'That uses 1 percent a month.',
  '30 percent': 'That uses 10 months.',
},
'What is a pump-and-dump scheme?': {
  'A tax-saving strategy': 'It is fraud, not tax planning.',
  'A type of index fund': 'Index funds are not schemes.',
  'A bond feature': 'It has nothing to do with bonds.',
},
'A call option with a $50 strike costs $3 per share. What stock price is the break-even at expiration?': {
  '$50': 'That ignores the premium.',
  '$47': 'That subtracts the premium, which applies to puts.',
  '$3': 'That is the premium.',
},
'What can happen to an option buyer if the stock does not move enough?': {
  'The broker refunds the premium': 'Premiums are not refunded.',
  'The FDIC pays them': 'Options are not insured.',
  'They receive the stock for free': 'Options do not work that way.',
},
'With 2 to 1 leverage, what drop in the underlying investment wipes out the entire stake?': {
  '100 percent': 'Leverage makes losses happen faster.',
  '25 percent': 'That would lose half the stake.',
  '10 percent': 'That would lose 20 percent of the stake.',
},
'Which document usually decides who inherits a 401(k) or IRA?': {
  'A will': 'Beneficiary forms usually override a will.',
  'A tax return': 'Tax returns do not name heirs.',
  'A bank statement': 'Statements do not name heirs.',
},
'Someone with $5,000 of 24 percent card debt inherits $30,000. What is a sound first step?': {
  'Buy options with all of it': 'That is speculation.',
  'Put it all in one stock': 'That is concentrated risk.',
  'Spend it all right away': 'A plan prevents regret.',
},
'An investment plan should describe projections as': {
  'Guaranteed results': 'No projection is guaranteed.',
  'Insured by the FDIC': 'Investments are not insured.',
  'Exact amounts': 'Returns vary.',
},
'A plan invests $150 a month to a 401(k) and $125 a month to a Roth IRA. What is invested each year?': {
  '$275': 'That is one month.',
  '$1,800': 'That is only the 401(k).',
  '$3,000': 'That uses $250 a month.',
},
}
