# Worked, step-by-step solutions for money math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    'Using the Rule of 72, about how many years does money take to double at 8 percent?': [
        'Rule of 72: years to double = 72 / rate.', '72 / 8 = 9 years.'],
    'Using the Rule of 72, about how long does money take to double at 6 percent?': [
        '72 / 6 = 12 years.'],
    'An investment earns 7 percent while inflation is 3 percent. What is the approximate real return?': [
        'Real return = nominal return - inflation.', '7 - 3 = about 4 percent.'],
    'If inflation is 4 percent and your savings earn 1 percent, your purchasing power': [
        'Real return = 1 - 4 = -3 percent.', 'A negative real return means each dollar buys less: purchasing power falls.'],
    '$10,000 grows 7 percent a year for 10 years. About what is it worth?': [
        'Growth factor: 1.07 multiplied by itself 10 times = about 1.967.', '$10,000 x 1.967 = about $19,670.', 'Simple interest would give only $17,000; compounding adds the rest.'],
    'An investment falls from $10,000 to $7,500. What percent gain is needed to get back to $10,000?': [
        'Amount to regain: $10,000 - $7,500 = $2,500.', 'Divide by the new, lower value: $2,500 / $7,500 = 0.333.', 'About 33 percent.'],
    'A single person has $280,000 in one individual savings account at one FDIC-insured bank. How much is uninsured?': [
        'Coverage: $250,000 per depositor, per bank, per ownership category.', '$280,000 - $250,000 = $30,000 uninsured.'],
    'A stock is $72 and pays $1.80 a year in dividends. What is the dividend yield?': [
        'Yield = annual dividend / price.', '$1.80 / $72 = 0.025 = 2.5 percent.'],
    'A stock is $120 and earnings per share are $8. What is the P/E ratio?': [
        'P/E = price / earnings per share.', '$120 / $8 = 15.'],
    'You buy 20 shares at $30, receive $1 per share in dividends, and the price rises to $33. What is the total return in dollars?': [
        'Price gain: ($33 - $30) x 20 = $60.', 'Dividends: $1 x 20 = $20.', 'Total return: $60 + $20 = $80.'],
    'A $1,000 bond has a 6 percent coupon paid twice a year. How much is each payment?': [
        'Yearly interest: $1,000 x 0.06 = $60.', 'Twice a year: $60 / 2 = $30.'],
    'You buy a $1,000 Treasury bill for $978. How much do you earn at maturity?': [
        'You receive face value at maturity: $1,000.', '$1,000 - $978 = $22.'],
    'A fund has $8,000,000 in assets, $80,000 in liabilities and 400,000 shares. What is its NAV per share?': [
        'Net assets: $8,000,000 - $80,000 = $7,920,000.', 'NAV: $7,920,000 / 400,000 = $19.80.'],
    'A crypto asset falls 80 percent from $1,000. What is it worth?': [
        'Remaining share: 100 - 80 = 20 percent.', '$1,000 x 0.20 = $200.'],
    'A $20,000 portfolio is 60 percent stocks and 40 percent bonds. Stocks fall 25 percent; bonds rise 5 percent. What is it worth?': [
        'Stocks: $20,000 x 0.60 = $12,000; after a 25 percent drop: $12,000 x 0.75 = $9,000.', 'Bonds: $20,000 x 0.40 = $8,000; after a 5 percent rise: $8,000 x 1.05 = $8,400.', 'Total: $9,000 + $8,400 = $17,400.'],
    'A fund\'s expense ratio is 0.75 percent. What does it cost per year on $3,000?': [
        '0.75 percent = 0.0075.', '$3,000 x 0.0075 = $22.50.'],
    'An expense ratio of 0.10 percent on $10,000 costs about': [
        '0.10 percent = 0.001.', '$10,000 x 0.001 = $10 a year.'],
    'A fund has a 5 percent front-end load. How much of a $400 investment goes into the fund?': [
        'Load: $400 x 0.05 = $20.', 'Invested: $400 - $20 = $380.'],
    'An adviser charges 1 percent a year on $90,000. What is the yearly fee?': [
        '$90,000 x 0.01 = $900.'],
    'You invest $600 each month at share prices of $20, $25 and $15. What is your average cost per share?': [
        'Shares bought: $600 / $20 = 30; $600 / $25 = 24; $600 / $15 = 40.', 'Total: 94 shares for $1,800.', 'Average cost: $1,800 / 94 = about $19.15.', 'The average price was $20, so dollar-cost averaging lowered the cost.'],
    'A portfolio worth $20,000 has a 70 percent stock target. Stocks are worth $15,400. How much stock should be sold to rebalance?': [
        'Target stock value: $20,000 x 0.70 = $14,000.', 'Excess: $15,400 - $14,000 = $1,400 to sell.'],
    'A fund earned 9 percent a year, but its average investor earned 7.6 percent because of poorly timed trades. What is the behavior gap?': [
        '9 - 7.6 = 1.4 percentage points a year.'],
    'A worker earns $50,000. The employer matches 100 percent up to 4 percent of pay. How much is the full match?': [
        'Contribution needed: $50,000 x 0.04 = $2,000.', 'A 100 percent match equals it: $2,000.'],
    'A worker earns $40,000. The employer matches 50 cents per dollar up to 6 percent. How much is the full match?': [
        'Contribution needed: $40,000 x 0.06 = $2,400.', 'Match: $2,400 x 0.50 = $1,200.'],
    'A 17-year-old earned $2,600 in 2026. What is the most that can go into her Roth IRA?': [
        'Limit: the lesser of earned income or $7,500.', '$2,600 is less than $7,500.', 'Most allowed: $2,600.'],
    'A worker in the 22 percent bracket deducts a $4,000 traditional IRA contribution. About how much federal tax is saved?': [
        '$4,000 x 0.22 = $880.'],
    'A person needs $32,000 a year from savings in retirement. Using the 25-times rule, what is the target?': [
        '$32,000 x 25 = $800,000.', 'Check: 4 percent of $800,000 = $32,000.'],
    'Using the 25-times rule, needing $50,000 a year from savings suggests a target of': [
        '$50,000 x 25 = $1,250,000.'],
    'You buy 25 shares at $18.40 with no commission. What is the total cost?': [
        '25 x $18.40 = $460.'],
    'You buy shares for $1,800 and sell them for $2,450. What is the gain?': [
        'Gain = sale price - cost basis.', '$2,450 - $1,800 = $650.'],
    'In 2026, a single filer\'s taxable income including a long-term gain is $45,000. What federal rate applies to the gain?': [
        '2026 single 0 percent bracket: taxable income up to $49,450.', '$45,000 is below $49,450.', 'The gain is taxed at 0 percent federally.'],
    'A fund returned 50 percent over five years. About what is its average annual return?': [
        'Growth factor over five years: 1.50.', 'Yearly factor: the fifth root of 1.50 = about 1.084.', 'Average annual return: about 8.4 percent (not 50 / 5 = 10).'],
    'A fund returned 50 percent over five years. Its average annual return is about': [
        'Fifth root of 1.50 = about 1.084.', 'About 8.4 percent a year.'],
    'A promoter guarantees 3 percent a month. About what simple yearly return is that?': [
        '3 percent x 12 months = 36 percent a year.', 'A guaranteed 36 percent is a fraud red flag.'],
    'A call option with a $50 strike costs $3 per share. What stock price is the break-even at expiration?': [
        'Call break-even = strike + premium.', '$50 + $3 = $53.'],
    'With 2 to 1 leverage, what drop in the underlying investment wipes out the entire stake?': [
        'Leverage multiplies the move by 2.', 'A 50 percent drop x 2 = 100 percent loss.'],
    'A plan invests $150 a month to a 401(k) and $125 a month to a Roth IRA. What is invested each year?': [
        'Monthly: $150 + $125 = $275.', 'Yearly: $275 x 12 = $3,300.'],
}
