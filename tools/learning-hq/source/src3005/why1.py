# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'Using the Rule of 72, about how many years does money take to double at 8 percent?': {
  '8 years': 'That divides 72 by 9, not 8.',
  '72 years': 'That ignores the rate.',
  '4 years': 'That would require an 18 percent rate.',
},
'An investment earns 7 percent while inflation is 3 percent. What is the approximate real return?': {
  '10 percent': 'That adds inflation instead of subtracting it.',
  '7 percent': 'That is the nominal return.',
  '3 percent': 'That is the inflation rate.',
},
'What is compound growth?': {
  'Earning returns only on the original money': 'That is simple interest.',
  'A guaranteed rate of return': 'Compounding does not guarantee returns.',
  'A fee charged by a fund': 'Fees reduce growth.',
},
'$10,000 grows 7 percent a year for 10 years. About what is it worth?': {
  'About $17,000': 'That adds simple interest of $700 a year.',
  'About $10,700': 'That is one year of growth.',
  'About $70,000': 'That multiplies by 7.',
},
'Which should come before investing for most people?': {
  'Buying a new car': 'Large purchases do not build a foundation.',
  'Opening a margin account': 'Margin adds risk and is not a foundation.',
  'Picking individual stocks': 'Stock picking is not a foundation step.',
},
'Money needed in 18 months for a car is best kept in': {
  'A stock index fund': 'Stocks can fall sharply in 18 months.',
  'Cryptocurrency': 'Crypto is highly volatile.',
  'Options contracts': 'Options can expire worthless.',
},
'Paying off a credit card that charges 21 percent is like earning': {
  'A 7 percent return': "The saving equals the card's rate.",
  'Nothing': 'Avoided interest is a real return.',
  'A taxable dividend': 'Avoided interest is not taxed.',
},
'An investment falls from $10,000 to $7,500. What percent gain is needed to get back to $10,000?': {
  '25 percent': '25 percent of $7,500 is only $1,875.',
  '50 percent': 'That would overshoot to $11,250.',
  '75 percent': 'That is far more than needed.',
},
'Which describes risk capacity?': {
  'How much you enjoy risk': 'That is closer to risk tolerance.',
  "A fund's expense ratio": 'That is a cost measure.',
  'The FDIC limit': 'That is deposit insurance.',
},
'What does FDIC insurance cover?': {
  'Stocks bought through a bank': 'Investments are not covered.',
  'Cryptocurrency': 'Crypto is not an insured deposit.',
  'Losses in a mutual fund': 'Market losses are never insured.',
},
'A brokerage firm that is a SIPC member fails and customer shares are missing. SIPC protection is up to': {
  '$250,000 for losses in value': 'SIPC does not cover losses in value.',
  'Unlimited': 'SIPC has limits.',
  '$100,000': 'That is not the SIPC limit.',
},
'A single person has $280,000 in one individual savings account at one FDIC-insured bank. How much is uninsured?': {
  '$0': 'Coverage is $250,000 per ownership category at a bank.',
  '$280,000': 'Most of the money is insured.',
  '$250,000': 'That is the insured amount.',
},
'Owning a share of stock means you': {
  'Lent money to the company': 'That describes a bond.',
  'Are guaranteed a dividend': 'Dividends are not guaranteed.',
  'Are insured against losses': 'Stocks are not insured.',
},
'A stock is $72 and pays $1.80 a year in dividends. What is the dividend yield?': {
  '1.8 percent': 'That treats the dividend as a percent.',
  '4 percent': 'That divides $72 by $1,800.',
  '25 percent': 'That misplaces the decimal.',
},
'A stock is $120 and earnings per share are $8. What is the P/E ratio?': {
  '8': 'That is the earnings per share.',
  '12': 'That divides by 10.',
  '960': 'That multiplies instead of dividing.',
},
'You buy 20 shares at $30, receive $1 per share in dividends, and the price rises to $33. What is the total return in dollars?': {
  '$60': 'That leaves out the $20 of dividends.',
  '$20': 'That counts only dividends.',
  '$660': 'That is the ending value of the shares.',
},
'When interest rates rise, the prices of existing bonds usually': {
  'Rise': 'Rising rates make older, lower-coupon bonds less valuable.',
  'Stay the same': 'Bond prices respond to rate changes.',
  'Double': 'Price moves are not that large.',
},
'A $1,000 bond has a 6 percent coupon paid twice a year. How much is each payment?': {
  '$60': 'That is the yearly amount.',
  '$6': 'That is 0.6 percent.',
  '$120': 'That doubles the yearly amount.',
},
'You buy a $1,000 Treasury bill for $978. How much do you earn at maturity?': {
  '$978': 'That is the price paid.',
  '$1,000': 'That is the face value received.',
  '$2.20': 'That misplaces the decimal.',
},
'Interest on U.S. Treasury securities is': {
  'Free of all taxes': 'Federal tax applies.',
  'Taxed only by states': 'It is the reverse.',
  'Taxed at 0 percent for everyone': 'Treasury interest is ordinary income federally.',
},
'What is the yearly electronic purchase limit for Series I savings bonds per person?': {
  '$1,000': 'The limit is higher.',
  '$5,000': 'The electronic limit is $10,000.',
  'No limit': 'There is a yearly limit.',
},
'What does an index fund aim to do?': {
  'Beat the market every year': 'That is the goal of active funds, which most do not achieve over time.',
  'Guarantee returns': 'No fund guarantees returns.',
  'Avoid all losses': 'Index funds fall when the market falls.',
},
'A fund has $8,000,000 in assets, $80,000 in liabilities and 400,000 shares. What is its NAV per share?': {
  '$20.00': 'That ignores liabilities.',
  '$19.98': 'That subtracts only $8,000 in liabilities.',
  '$0.05': 'That divides shares by assets.',
},
'A crypto asset falls 80 percent from $1,000. What is it worth?': {
  '$800': 'That is the amount lost.',
  '$920': 'That subtracts only $80.',
  '$0': 'An 80 percent drop leaves 20 percent.',
},
'What is asset allocation?': {
  'Picking the best single stock': 'That is stock picking.',
  'Choosing a bank': 'That is about deposits.',
  'Timing the market': 'Timing is not allocation.',
},
'A $20,000 portfolio is 60 percent stocks and 40 percent bonds. Stocks fall 25 percent; bonds rise 5 percent. What is it worth?': {
  '$15,000': 'That applies the stock loss to the whole portfolio.',
  '$17,000': 'That ignores the bond gain.',
  '$20,000': 'The values changed.',
},
'Diversification mainly protects against': {
  'All market declines': 'Diversified portfolios still fall in broad declines.',
  'Inflation completely': 'Diversification does not eliminate inflation risk.',
  'Taxes': 'Diversification does not reduce taxes.',
},
"A fund's expense ratio is 0.75 percent. What does it cost per year on $3,000?": {
  '$2.25': 'That uses 0.075 percent.',
  '$225': 'That uses 7.5 percent.',
  '$75': 'That uses 2.5 percent.',
},
'A fund has a 5 percent front-end load. How much of a $400 investment goes into the fund?': {
  '$400': 'The load is taken first.',
  '$420': 'The load is subtracted, not added.',
  '$20': 'That is the load.',
},
'An adviser charges 1 percent a year on $90,000. What is the yearly fee?': {
  '$90': 'That is 0.1 percent.',
  '$9,000': 'That is 10 percent.',
  '$1,000': 'That rounds the balance up.',
},
'You invest $600 each month at share prices of $20, $25 and $15. What is your average cost per share?': {
  '$20.00': 'That is the average price, not your average cost.',
  '$15.00': 'That is only the lowest price.',
  '$25.00': 'That is only the highest price.',
},
'A portfolio worth $20,000 has a 70 percent stock target. Stocks are worth $15,400. How much stock should be sold to rebalance?': {
  '$4,600': 'That is the bond value, not the excess stock.',
  '$600': 'That uses a 74 percent target.',
  '$15,400': 'That sells all stocks.',
},
'What is a tax-efficient way to rebalance a taxable account?': {
  'Sell everything each month': 'Frequent sales create taxes.',
  'Never rebalance': 'Drift can raise risk.',
  'Buy only the best performer': 'That increases drift.',
},
'Buying a fund because it rose 50 percent last year is an example of': {
  'Diversification': 'Diversification spreads money widely.',
  'Dollar-cost averaging': 'That invests on a schedule regardless of price.',
  'Rebalancing': 'Rebalancing sells what has risen.',
},
'Loss aversion means investors': {
  'Enjoy losses': 'Losses are painful.',
  'Never invest': 'That is not the definition.',
  'Always rebalance': 'Bias is about feelings, not rebalancing.',
},
'A fund earned 9 percent a year, but its average investor earned 7.6 percent because of poorly timed trades. What is the behavior gap?': {
  '16.6 percentage points': 'That adds the two returns.',
  '9 percentage points': "That is the fund's return.",
  '0.4 percentage points': '9 - 7.6 is 1.4.',
},
}
