# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Getting Ready to Invest'
Q = [
('Using the Rule of 72, about how many years does money take to double at 8 percent?', ['9 years', '8 years', '72 years', '4 years'], 0, '72 / 8 = 9 years.'),
('An investment earns 7 percent while inflation is 3 percent. What is the approximate real return?', ['4 percent', '10 percent', '7 percent', '3 percent'], 0, 'Real return is about 7 - 3 = 4 percent.'),
('What is compound growth?', ['Earning returns on both the original money and past returns', 'Earning returns only on the original money', 'A guaranteed rate of return', 'A fee charged by a fund'], 0, 'Growth on growth builds wealth over time.'),
('$10,000 grows 7 percent a year for 10 years. About what is it worth?', ['About $19,700', 'About $17,000', 'About $10,700', 'About $70,000'], 0, '$10,000 x 1.07^10 = about $19,672.'),
('Which should come before investing for most people?', ['A starter emergency fund and paying down high-interest debt', 'Buying a new car', 'Opening a margin account', 'Picking individual stocks'], 0, 'A strong foundation prevents forced selling and costly interest.'),
('Money needed in 18 months for a car is best kept in', ['An insured savings account, CD or Treasury bills', 'A stock index fund', 'Cryptocurrency', 'Options contracts'], 0, 'Short-term money should be safe and stable.'),
('Paying off a credit card that charges 21 percent is like earning', ['A guaranteed 21 percent return', 'A 7 percent return', 'Nothing', 'A taxable dividend'], 0, 'No investment guarantees 21 percent.'),
('An investment falls from $10,000 to $7,500. What percent gain is needed to get back to $10,000?', ['About 33 percent', '25 percent', '50 percent', '75 percent'], 0, '$2,500 / $7,500 = about 33 percent.'),
('Which describes risk capacity?', ['How much loss you can afford without harming your goals', 'How much you enjoy risk', "A fund's expense ratio", 'The FDIC limit'], 0, 'A long time horizon usually raises risk capacity.'),
('What does FDIC insurance cover?', ['Deposits such as checking, savings and CDs at member banks', 'Stocks bought through a bank', 'Cryptocurrency', 'Losses in a mutual fund'], 0, 'Coverage is $250,000 per depositor, per bank, per ownership category.'),
('A brokerage firm that is a SIPC member fails and customer shares are missing. SIPC protection is up to', ['$500,000 per customer, including $250,000 in cash', '$250,000 for losses in value', 'Unlimited', '$100,000'], 0, 'SIPC restores missing assets; it does not cover market drops.'),
('A single person has $280,000 in one individual savings account at one FDIC-insured bank. How much is uninsured?', ['$30,000', '$0', '$280,000', '$250,000'], 0, '$280,000 - $250,000 = $30,000.'),
]
CAT2 = 'What You Can Invest In'
Q2 = [
('Owning a share of stock means you', ['Own a small part of a company', 'Lent money to the company', 'Are guaranteed a dividend', 'Are insured against losses'], 0, 'Stock is ownership (equity).'),
('A stock is $72 and pays $1.80 a year in dividends. What is the dividend yield?', ['2.5 percent', '1.8 percent', '4 percent', '25 percent'], 0, '$1.80 / $72 = 0.025 = 2.5 percent.'),
('A stock is $120 and earnings per share are $8. What is the P/E ratio?', ['15', '8', '12', '960'], 0, '$120 / $8 = 15.'),
('You buy 20 shares at $30, receive $1 per share in dividends, and the price rises to $33. What is the total return in dollars?', ['$80', '$60', '$20', '$660'], 0, 'Price gain ($3 x 20 = $60) plus dividends ($20) = $80.'),
('When interest rates rise, the prices of existing bonds usually', ['Fall', 'Rise', 'Stay the same', 'Double'], 0, 'This is interest rate risk.'),
('A $1,000 bond has a 6 percent coupon paid twice a year. How much is each payment?', ['$30', '$60', '$6', '$120'], 0, '$1,000 x 0.06 = $60 a year; $60 / 2 = $30.'),
('You buy a $1,000 Treasury bill for $978. How much do you earn at maturity?', ['$22', '$978', '$1,000', '$2.20'], 0, '$1,000 - $978 = $22.'),
('Interest on U.S. Treasury securities is', ['Subject to federal income tax but exempt from state and local income tax', 'Free of all taxes', 'Taxed only by states', 'Taxed at 0 percent for everyone'], 0, 'State and local exemption is a Treasury feature.'),
('What is the yearly electronic purchase limit for Series I savings bonds per person?', ['$10,000', '$1,000', '$5,000', 'No limit'], 0, 'I bonds combine a fixed rate and an inflation rate.'),
('What does an index fund aim to do?', ['Match the performance of a market index at low cost', 'Beat the market every year', 'Guarantee returns', 'Avoid all losses'], 0, 'Index funds track an index minus small costs.'),
('A fund has $8,000,000 in assets, $80,000 in liabilities and 400,000 shares. What is its NAV per share?', ['$19.80', '$20.00', '$19.98', '$0.05'], 0, '($8,000,000 - $80,000) / 400,000 = $19.80.'),
('A crypto asset falls 80 percent from $1,000. What is it worth?', ['$200', '$800', '$920', '$0'], 0, '$1,000 x 0.20 = $200.'),
]
CAT3 = 'Building a Portfolio'
Q3 = [
('What is asset allocation?', ['How a portfolio is divided among stocks, bonds and cash', 'Picking the best single stock', 'Choosing a bank', 'Timing the market'], 0, 'Allocation drives long-term growth and short-term swings.'),
('A $20,000 portfolio is 60 percent stocks and 40 percent bonds. Stocks fall 25 percent; bonds rise 5 percent. What is it worth?', ['$17,400', '$15,000', '$17,000', '$20,000'], 0, 'Stocks $12,000 x 0.75 = $9,000; bonds $8,000 x 1.05 = $8,400; total $17,400.'),
('Diversification mainly protects against', ['One company or investment ruining the portfolio', 'All market declines', 'Inflation completely', 'Taxes'], 0, 'Owning many investments limits company risk.'),
("A fund's expense ratio is 0.75 percent. What does it cost per year on $3,000?", ['$22.50', '$2.25', '$225', '$75'], 0, '$3,000 x 0.0075 = $22.50.'),
('A fund has a 5 percent front-end load. How much of a $400 investment goes into the fund?', ['$380', '$400', '$420', '$20'], 0, '$400 x 0.05 = $20 load; $400 - $20 = $380.'),
('An adviser charges 1 percent a year on $90,000. What is the yearly fee?', ['$900', '$90', '$9,000', '$1,000'], 0, '$90,000 x 0.01 = $900.'),
('You invest $600 each month at share prices of $20, $25 and $15. What is your average cost per share?', ['About $19.15', '$20.00', '$15.00', '$25.00'], 0, 'Shares: 30 + 24 + 40 = 94 for $1,800; $1,800 / 94 = about $19.15.'),
('A portfolio worth $20,000 has a 70 percent stock target. Stocks are worth $15,400. How much stock should be sold to rebalance?', ['$1,400', '$4,600', '$600', '$15,400'], 0, 'Target $20,000 x 0.70 = $14,000; sell $15,400 - $14,000 = $1,400.'),
('What is a tax-efficient way to rebalance a taxable account?', ['Direct new contributions to the part below target', 'Sell everything each month', 'Never rebalance', 'Buy only the best performer'], 0, 'New money rebalances without selling.'),
('Buying a fund because it rose 50 percent last year is an example of', ['Chasing performance (recency bias)', 'Diversification', 'Dollar-cost averaging', 'Rebalancing'], 0, "Last year's winners often do not repeat."),
('Loss aversion means investors', ['Feel losses more strongly than equal gains', 'Enjoy losses', 'Never invest', 'Always rebalance'], 0, 'Losses feel about twice as strong, which can lead to panic selling.'),
('A fund earned 9 percent a year, but its average investor earned 7.6 percent because of poorly timed trades. What is the behavior gap?', ['1.4 percentage points', '16.6 percentage points', '9 percentage points', '0.4 percentage points'], 0, '9 - 7.6 = 1.4 percentage points a year.'),
]
