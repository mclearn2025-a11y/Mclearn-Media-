# Why-not rationales generated from bank6.py.
WHY = {
'What is 18 − 6 ÷ 3 × 2?': {
  '8': '8 comes from subtracting first, (18 − 6) ÷ 3 × 2; division and multiplication come before subtraction.',
  '4': '4 is (18 − 6) ÷ 3, which subtracts first and drops the × 2.',
  '10': "10 doesn't follow the order of operations; 6 ÷ 3 × 2 = 4, and 18 − 4 = 14.",
},
'What is (−4) × (−5) − 3?': {
  '−23': '−23 treats (−4)(−5) as −20, but a negative times a negative is positive.',
  '23': '23 adds 3 instead of subtracting it.',
  '−17': '−17 gets the sign of the product wrong.',
},
'What is −7 + 12 − (−3)?': {
  '2': '2 forgets that subtracting −3 means adding 3: 5 + 3 = 8.',
  '−2': '−2 makes sign errors in two places.',
  '22': '22 treats −7 as +7.',
},
'Which number is greatest?': {
  '0.45': '0.45 = 0.450, which is less than 0.500.',
  '0.405': '0.405 is less than 0.5.',
  '0.459': '0.459 is less than 0.500.',
},
'Round 3,846.275 to the nearest tenth.': {
  '3,846.2': '3,846.275 rounds up to 3,846.3 because the hundredths digit is 7.',
  '3,846.28': '3,846.28 is rounded to hundredths, not tenths.',
  '3,850': '3,850 is rounded to the nearest ten.',
},
'What is the value of the 7 in 4,173.2?': {
  '7': "7 is the face value, not the place value; it's in the tens place.",
  '700': '700 would be the hundreds place.',
  '0.7': '0.7 would be the tenths place.',
},
'What is 2/3 + 3/4?': {
  '5/7': '5/7 adds tops and bottoms; first convert to twelfths: 8/12 + 9/12.',
  '5/12': '5/12 adds the numerators 2 + 3 over the common denominator; convert first.',
  '6/7': '6/7 is not the sum; the answer is 17/12.',
},
'What is 5/6 − 1/4?': {
  '4/2': '4/2 subtracts tops and bottoms separately.',
  '1/2': "1/2 doesn't come from twelfths: 10/12 − 3/12 = 7/12.",
  '4/10': '4/10 subtracts the numerators and adds the denominators.',
},
'What is 3/5 × 10/9?': {
  '30/14': '30/14 adds the denominators instead of multiplying them.',
  '1/3': '1/3 is half the correct answer; 30/45 = 2/3.',
  '13/14': '13/14 adds instead of multiplying.',
},
'What is 2 1/4 ÷ 3/8?': {
  '27/32': '27/32 multiplies instead of dividing.',
  '8/3': '8/3 is just the reciprocal of 3/8.',
  '5': '5 is close but wrong: 9/4 × 8/3 = 6.',
},
'What is 0.4 × 0.06?': {
  '0.24': '0.24 has two decimal places; the product needs three.',
  '2.4': '2.4 misplaces the decimal.',
  '0.0024': '0.0024 has one decimal place too many.',
},
'What is 7.2 ÷ 0.08?': {
  '0.9': '0.9 moves the decimal the wrong way.',
  '9': '9 is off by a factor of 10.',
  '900': '900 is off by a factor of 10.',
},
'Write 3/8 as a percent.': {
  '38%': '38% is rounded; 3/8 is exactly 37.5%.',
  '3.8%': "3.8% doesn't come from 3 ÷ 8.",
  '0.375%': '0.375% forgets to multiply by 100.',
},
'Write 0.045 as a percent.': {
  '45%': '45% moves the decimal three places, not two.',
  '0.45%': '0.45% moves it only one place.',
  '450%': '450% moves it four places.',
},
'What is 35% of 240?': {
  '68': "68 isn't 35% of 240.",
  '96': '96 is 40% of 240.',
  '72': '72 is 30% of 240.',
},
'27 is what percent of 90?': {
  '27%': '27% uses 27 as the percent.',
  '33%': "33% isn't 27/90.",
  '3%': '3% drops a digit.',
},
'42 is 60% of what number?': {
  '25.2': '25.2 is 60% of 42, not the number 42 is 60% of.',
  '72': "72 isn't 42 ÷ 0.6.",
  '102': '102 adds 42 + 60.',
},
'A price rose from $40 to $50. What was the percent increase?': {
  '20%': '20% uses the new price ($50) as the base; percent change uses the original.',
  '10%': '10% is the dollar change, not the percent.',
  '50%': "50% isn't 10/40.",
},
'A population fell from 2,500 to 2,000. What was the percent decrease?': {
  '25%': '25% uses the new value (2,000) as the base.',
  '50%': "50% isn't 500/2,500.",
  '500%': '500 is the change, not the percent.',
},
'A $120 jacket is on sale for 30% off. What is the sale price?': {
  '$36': '$36 is the discount, not the sale price.',
  '$90': '$90 subtracts $30 instead of 30%.',
  '$80': "$80 isn't 70% of $120.",
},
'A meal costs $48 before a 7.5% tax. What is the total?': {
  '$55.50': '$55.50 adds 7.5 dollars instead of 7.5%.',
  '$51.00': '$51.00 understates the tax; 7.5% of 48 is $3.60.',
  '$52.60': '$52.60 adds the tax incorrectly.',
},
'A $200 item is discounted 20% and then the sale price is discounted another 25%. What is the final price?': {
  '$90': '$90 is 45% of $200, the discount if you add the percents, not the price.',
  '$110': '$110 wrongly adds the discounts to 45% off; the second discount is on $160.',
  '$100': '$100 would be 50% off.',
},
'What is the simple interest on $2,000 at 4% per year for 3 years?': {
  '$80': "$80 is one year's interest.",
  '$2,240': '$2,240 is the total balance, not the interest.',
  '$24': '$24 misplaces the decimal.',
},
'Which list is ordered from least to greatest?': {
  '1/3, 0.3, 35%': '1/3 ≈ 0.333 is greater than 0.3.',
  '35%, 1/3, 0.3': '35% is the greatest, not the least.',
  '1/3, 35%, 0.3': '35% = 0.35 is greater than 0.3.',
},
'What is the greatest common factor of 36 and 60?': {
  '6': '6 is a common factor, but not the greatest.',
  '18': "18 doesn't divide 60.",
  '180': '180 is the LCM, not the GCF.',
},
'What is the least common multiple of 8 and 12?': {
  '4': '4 is the GCF, not the LCM.',
  '48': '48 is a common multiple, but not the least.',
  '96': '96 is a common multiple, but not the least.',
},
'Which number is prime?': {
  '21': '21 = 3 × 7.',
  '27': '27 = 3 × 9.',
  '33': '33 = 3 × 11.',
},
'What is 4.7 × 10⁴ in standard form?': {
  '470': '470 moves the decimal 2 places.',
  '4,700': '4,700 moves it 3 places.',
  '470,000': '470,000 moves it 5 places.',
},
'What is 0.00063 in scientific notation?': {
  '6.3 × 10⁴': 'A positive exponent makes a large number.',
  '63 × 10⁻⁵': '63 × 10⁻⁵ is equal in value, but in scientific notation the first number must be from 1 to 10.',
  '6.3 × 10⁻³': '10⁻³ gives 0.0063.',
},
'What is |−12| − |5|?': {
  '−17': '−17 adds and then negates.',
  '17': '17 adds instead of subtracting.',
  '−7': 'Absolute values are positive: 12 − 5 = 7.',
},
'What is 3⁴?': {
  '12': '12 is 3 × 4.',
  '64': '64 is 4³.',
  '27': '27 is 3³.',
},
'What is √144 + √25?': {
  '13': '13 is √169, which adds before taking roots.',
  '169': '169 adds without taking roots.',
  '12': '12 is √144 alone.',
},
'The ratio of red to blue marbles is 3:7. There are 60 marbles. How many are blue?': {
  '18': '18 is the number of red marbles.',
  '21': '21 is 3 × 7.',
  '35': '35 is not 7/10 of 60.',
},
'A recipe uses 2 cups of flour for 12 muffins. How much flour is needed for 30 muffins?': {
  '4 cups': '4 cups would make 24 muffins.',
  '6 cups': '6 cups would make 36.',
  '4.5 cups': '4.5 cups would make 27.',
},
'A car uses 3 gallons of gas to travel 96 miles. At this rate, how far can it travel on 8 gallons?': {
  '288 miles': '288 is 96 × 3.',
  '240 miles': '240 uses 30 miles per gallon; the rate is 32.',
  '320 miles': '320 uses 40 miles per gallon.',
},
'Which is the better buy?': {
  '12 oz for $3.00': '12 oz for $3.00 is 25 cents per ounce, more than 22.5 cents.',
  'They cost the same per ounce': 'The unit prices differ.',
  '8 oz for $2.40': '8 oz for $2.40 is 30 cents per ounce.',
},
'How many inches are in 3.5 feet?': {
  '35': '35 treats a foot as 10 inches.',
  '40': "40 isn't 3.5 × 12.",
  '36': '36 is 3 feet.',
},
'How many minutes are in 2.25 hours?': {
  '125': "125 isn't 2.25 × 60.",
  '225': '225 treats an hour as 100 minutes.',
  '145': "145 isn't 2.25 × 60.",
},
'How many centimeters are in 2.4 meters?': {
  '24': '24 multiplies by 10.',
  '2,400': '2,400 multiplies by 1,000.',
  '0.24': '0.24 divides.',
},
'How many quarts are in 3 gallons?': {
  '6': '6 uses 2 quarts per gallon.',
  '9': '9 uses 3 quarts per gallon.',
  '16': '16 is cups in a gallon.',
},
'A map scale is 1 inch : 40 miles. Two towns are 2.75 inches apart on the map. How far apart are they?': {
  '100 miles': "100 isn't 2.75 × 40.",
  '120 miles': '120 is 3 × 40.',
  '80 miles': '80 is 2 × 40.',
},
'A runner covers 5 kilometers in 25 minutes. What is her average speed in kilometers per hour?': {
  '5': '5 is the distance, not the speed.',
  '20': "20 isn't 5 ÷ (25/60).",
  '10': "10 isn't 5 ÷ (25/60).",
},
'A printer prints 45 pages in 3 minutes. How many pages in 20 minutes?': {
  '270': "270 isn't 15 × 20.",
  '135': '135 is 9 minutes.',
  '225': '225 is 15 minutes.',
},
'Eight workers can paint a building in 6 days. At the same rate, how many days would 12 workers need?': {
  '9': '9 treats it as direct variation; more workers need fewer days.',
  '3': "3 isn't 48 ÷ 12.",
  '5': "5 isn't 48 ÷ 12.",
},
'Which is equivalent to 5/8?': {
  '0.58': '0.58 just reads the digits.',
  '0.85': '0.85 reverses the digits.',
  '0.6': '0.6 rounds.',
},
'What is 1.5 written as a fraction in simplest form?': {
  '15/10': '15/10 is equal but not in simplest form.',
  '1/5': "1/5 doesn't equal 1.5.",
  '5/3': "5/3 doesn't equal 1.5.",
},
'Which is the best estimate of 397 × 52?': {
  '2,000': '2,000 is off by a factor of 10.',
  '200,000': '200,000 is off by a factor of 10.',
  '15,000': '15,000 is too low; 400 × 50 = 20,000.',
},
"A shirt's price increases by 10%, then decreases by 10%. Compared with the original price, the final price is": {
  'The same': 'The 10% decrease is taken from a larger price, so the result is lower.',
  '1% higher': 'It is lower, not higher.',
  '10% lower': 'The net change is 1%, not 10%.',
},
'What is the reciprocal of 2 2/3?': {
  '8/3': '8/3 is the improper fraction, not the reciprocal.',
  '2 3/2': '2 3/2 just flips the fraction part.',
  '3/2': '3/2 is the reciprocal of 2/3 only.',
},
'A student answered 34 of 40 questions correctly. What percent is that?': {
  '84%': "84% isn't 34/40.",
  '80%': '80% would be 32 of 40.',
  '88%': "88% isn't 34/40.",
},
'A school has 480 students, and 15% walk to school. How many walk?': {
  '48': '48 is 10%.',
  '64': "64 isn't 15% of 480.",
  '80': "80 isn't 15% of 480.",
},
'Which value is between 1/4 and 1/3?': {
  '0.2': '0.2 is less than 1/4.',
  '0.35': '0.35 is more than 1/3.',
  '0.4': '0.4 is more than 1/3.',
},
'If 6 pencils cost $2.10, how much do 10 pencils cost?': {
  '$3.00': '$3.00 uses 30 cents each; each costs 35 cents.',
  '$3.60': '$3.60 is 36 cents each.',
  '$4.20': '$4.20 is twice $2.10, which is for 12 pencils.',
},
'A tank holds 2.5 liters. How many milliliters is that?': {
  '25': '25 multiplies by 10.',
  '250': '250 multiplies by 100.',
  '25,000': '25,000 multiplies by 10,000.',
},
'The temperature was −8°F at dawn and 15°F at noon. By how many degrees did it rise?': {
  '7': '7 subtracts 15 − 8 and ignores the negative.',
  '−23': 'A rise is positive.',
  '8': '8 is only the climb from −8 to 0.',
},
'Which expression equals 2⁵?': {
  '2 × 5': '2 × 5 = 10 multiplies the base and exponent.',
  '5²': '5² = 25 swaps the base and exponent.',
  '10': '10 is 2 × 5.',
},
'A class has 12 boys and 18 girls. What is the ratio of boys to total students?': {
  '2:3': '2:3 is boys to girls, not to the total.',
  '3:5': '3:5 is girls to total.',
  '12:18': '12:18 is boys to girls.',
},
'A car travels at 60 miles per hour. How many feet per second is that? (1 mile = 5,280 feet)': {
  '60': '60 is the speed in miles per hour.',
  '100': "100 isn't the conversion.",
  '44': '44 is half the answer, 30 mph.',
},
'Which is the closest estimate of 19.8% of 503?': {
  '50': '50 is about 10%.',
  '150': '150 is about 30%.',
  '10': '10 is about 2%.',
},
'What is the value of 5 + 3(8 − 2)²?': {
  '329': '329 squares 3 × 6 instead of squaring (8 − 2) first.',
  '61': "61 doesn't follow the order of operations.",
  '23': '23 forgets to square (8 − 2).',
},
}
