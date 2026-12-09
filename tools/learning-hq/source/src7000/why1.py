# Why each wrong choice is wrong, for bank1.py (Applied Math). Each reason was computed from the item's own numbers and checked.
WHY = {
    'Eli works as a receptionist for $15.00 per hour. How much does Eli earn for 12 hours of work?': {
        '$27.00': 'This adds the hourly rate and the hours ($15.00 + 12). Pay is rate times hours: $15.00 × 12 = $180.00.',
        '$195.00': 'This is pay for 13 hours, one hour too many. $15.00 × 12 = $180.00.',
        '$165.00': 'This is pay for 11 hours, one hour short. $15.00 × 12 = $180.00.',
    },
    'A customer buys items priced $14.38, $14.17 and $4.37, and pays with a $50 bill. How much change should the customer receive?': {
        '$32.92': '$32.92 is the total of the items, not the change. Subtract it from the $50.00 bill: $17.08.',
        '$18.08': 'This is a dollar too much. $50.00 − $32.92 = $17.08; check by adding: $32.92 + $17.08 = $50.00.',
        '$16.98': 'This is 10 cents short, a borrowing slip in the subtraction. $50.00 − $32.92 = $17.08.',
    },
    'A worker must pack 91 jars in cartons that hold 20 each. How many cartons are needed to pack all of them?': {
        '4': '4 cartons hold only 80. The other 11 would be left unpacked, so one more carton is needed.',
        '6': 'This is one carton more than needed. 5 cartons hold 100, which is already enough for 91.',
        '11': '11 is the remainder (items left over after 4 full cartons), not the number of cartons.',
    },
    'An order includes one roll of tape for $17.25, one bag of potting soil for $11.75 and one box of screws for $21.00. What is the total cost?': {
        '$51.00': 'This is a dollar too much. Line up the decimal points: $17.25 + $11.75 + $21.00 = $50.00.',
        '$49.00': 'This is a dollar too little. $17.25 + $11.75 + $21.00 = $50.00.',
        '$29.00': 'This leaves out one item (the $21.00 one). Add all three prices: $50.00.',
    },
    'A piece of trim is 5 feet 4 inches long. How many inches long is it?': {
        '54': 'This uses 10 inches per foot. A foot has 12 inches: 5 × 12 + 4 = 64.',
        '9': 'This just adds the two numbers. Feet must first be changed to inches: 5 × 12 = 60, plus 4 = 64.',
        '60': 'This converts the feet (60 inches) but forgets to add the extra 4 inches.',
    },
    'A coupon takes 25% off a purchase of $380.00. How much money does the coupon save?': {
        '$285.00': '$285.00 is what the customer still pays after the coupon, not the amount saved ($95.00).',
        '$25.00': 'This treats 25% as 25 dollars. 25% of $380.00 = 0.25 × $380.00 = $95.00.',
        '$9.50': 'The decimal point is off by one place. 25% = 0.25, and 0.25 × $380.00 = $95.00.',
    },
    '196 brochures will be divided equally among 4 offices. How many brochures does each office get?': {
        '784': 'This multiplies instead of dividing. Sharing equally means 196 ÷ 4 = 49.',
        '192': 'This subtracts the number of offices. Sharing equally means dividing: 196 ÷ 4 = 49.',
        '50': 'This is one too many. Check: 49 × 4 = 196, but 50 × 4 = 200.',
    },
    'Wen works as a forklift operator for $15.00 per hour. How much does Wen earn for 8 hours of work?': {
        '$23.00': 'This adds the hourly rate and the hours ($15.00 + 8). Pay is rate times hours: $15.00 × 8 = $120.00.',
        '$135.00': 'This is pay for 9 hours, one hour too many. $15.00 × 8 = $120.00.',
        '$105.00': 'This is pay for 7 hours, one hour short. $15.00 × 8 = $120.00.',
    },
    'A customer buys items priced $2.27, $2.48 and $11.23, and pays with a $20 bill. How much change should the customer receive?': {
        '$15.98': '$15.98 is the total of the items, not the change. Subtract it from the $20.00 bill: $4.02.',
        '$5.02': 'This is a dollar too much. $20.00 − $15.98 = $4.02; check by adding: $15.98 + $4.02 = $20.00.',
        '$3.92': 'This is 10 cents short, a borrowing slip in the subtraction. $20.00 − $15.98 = $4.02.',
    },
    'A worker must pack 178 parts in cartons that hold 25 each. How many cartons are needed to pack all of them?': {
        '7': '7 cartons hold only 175. The other 3 would be left unpacked, so one more carton is needed.',
        '9': 'This is one carton more than needed. 8 cartons hold 200, which is already enough for 178.',
        '3': '3 is the remainder (items left over after 7 full cartons), not the number of cartons.',
    },
    'An order includes one box of gloves for $10.75, one box of screws for $38.50 and one tray of seedlings for $21.50. What is the total cost?': {
        '$71.75': 'This is a dollar too much. Line up the decimal points: $10.75 + $38.50 + $21.50 = $70.75.',
        '$69.75': 'This is a dollar too little. $10.75 + $38.50 + $21.50 = $70.75.',
        '$49.25': 'This leaves out one item (the $21.50 one). Add all three prices: $70.75.',
    },
    'A piece of trim is 6 feet 8 inches long. How many inches long is it?': {
        '68': 'This uses 10 inches per foot. A foot has 12 inches: 6 × 12 + 8 = 80.',
        '14': 'This just adds the two numbers. Feet must first be changed to inches: 6 × 12 = 72, plus 8 = 80.',
        '72': 'This converts the feet (72 inches) but forgets to add the extra 8 inches.',
    },
    'A coupon takes 50% off a purchase of $280.00. How much money does the coupon save?': {
        '$50.00': 'This treats 50% as 50 dollars. 50% of $280.00 = 0.5 × $280.00 = $140.00.',
        '$14.00': 'The decimal point is off by one place. 50% = 0.5, and 0.5 × $280.00 = $140.00.',
        '$280.00': '$280.00 is the whole purchase. The coupon saves only 50% of it: $140.00.',
    },
    '135 brochures will be divided equally among 3 offices. How many brochures does each office get?': {
        '405': 'This multiplies instead of dividing. Sharing equally means 135 ÷ 3 = 45.',
        '132': 'This subtracts the number of offices. Sharing equally means dividing: 135 ÷ 3 = 45.',
        '46': 'This is one too many. Check: 45 × 3 = 135, but 46 × 3 = 138.',
    },
    'Jamal works as a cashier for $17.00 per hour. How much does Jamal earn for 10 hours of work?': {
        '$27.00': 'This adds the hourly rate and the hours ($17.00 + 10). Pay is rate times hours: $17.00 × 10 = $170.00.',
        '$187.00': 'This is pay for 11 hours, one hour too many. $17.00 × 10 = $170.00.',
        '$153.00': 'This is pay for 9 hours, one hour short. $17.00 × 10 = $170.00.',
    },
    'A customer buys items priced $4.37, $16.62 and $17.88, and pays with a $50 bill. How much change should the customer receive?': {
        '$38.87': '$38.87 is the total of the items, not the change. Subtract it from the $50.00 bill: $11.13.',
        '$12.13': 'This is a dollar too much. $50.00 − $38.87 = $11.13; check by adding: $38.87 + $11.13 = $50.00.',
        '$11.03': 'This is 10 cents short, a borrowing slip in the subtraction. $50.00 − $38.87 = $11.13.',
    },
    'An order includes one pack of batteries for $41.00, one safety vest for $31.50 and one roll of tape for $9.50. What is the total cost?': {
        '$83.00': 'This is a dollar too much. Line up the decimal points: $41.00 + $31.50 + $9.50 = $82.00.',
        '$81.00': 'This is a dollar too little. $41.00 + $31.50 + $9.50 = $82.00.',
        '$72.50': 'This leaves out one item (the $9.50 one). Add all three prices: $82.00.',
    },
    'A piece of trim is 8 feet 8 inches long. How many inches long is it?': {
        '88': 'This uses 10 inches per foot. A foot has 12 inches: 8 × 12 + 8 = 104.',
        '16': 'This just adds the two numbers. Feet must first be changed to inches: 8 × 12 = 96, plus 8 = 104.',
        '96': 'This converts the feet (96 inches) but forgets to add the extra 8 inches.',
    },
    'A coupon takes 50% off a purchase of $312.00. How much money does the coupon save?': {
        '$50.00': 'This treats 50% as 50 dollars. 50% of $312.00 = 0.5 × $312.00 = $156.00.',
        '$15.60': 'The decimal point is off by one place. 50% = 0.5, and 0.5 × $312.00 = $156.00.',
        '$312.00': '$312.00 is the whole purchase. The coupon saves only 50% of it: $156.00.',
    },
    '200 brochures will be divided equally among 4 offices. How many brochures does each office get?': {
        '800': 'This multiplies instead of dividing. Sharing equally means 200 ÷ 4 = 50.',
        '196': 'This subtracts the number of offices. Sharing equally means dividing: 200 ÷ 4 = 50.',
        '51': 'This is one too many. Check: 50 × 4 = 200, but 51 × 4 = 204.',
    },
    'Keisha works as a cashier for $16.00 per hour. How much does Keisha earn for 7 hours of work?': {
        '$23.00': 'This adds the hourly rate and the hours ($16.00 + 7). Pay is rate times hours: $16.00 × 7 = $112.00.',
        '$128.00': 'This is pay for 8 hours, one hour too many. $16.00 × 7 = $112.00.',
        '$96.00': 'This is pay for 6 hours, one hour short. $16.00 × 7 = $112.00.',
    },
    'A customer buys items priced $7.80, $6.82 and $10.46, and pays with a $50 bill. How much change should the customer receive?': {
        '$25.08': '$25.08 is the total of the items, not the change. Subtract it from the $50.00 bill: $24.92.',
        '$25.92': 'This is a dollar too much. $50.00 − $25.08 = $24.92; check by adding: $25.08 + $24.92 = $50.00.',
        '$24.82': 'This is 10 cents short, a borrowing slip in the subtraction. $50.00 − $25.08 = $24.92.',
    },
    'A worker must pack 282 bottles in cartons that hold 25 each. How many cartons are needed to pack all of them?': {
        '11': '11 cartons hold only 275. The other 7 would be left unpacked, so one more carton is needed.',
        '13': 'This is one carton more than needed. 12 cartons hold 300, which is already enough for 282.',
        '7': '7 is the remainder (items left over after 11 full cartons), not the number of cartons.',
    },
    'An order includes one roll of tape for $8.75, one bag of potting soil for $3.25 and one ink cartridge for $38.00. What is the total cost?': {
        '$51.00': 'This is a dollar too much. Line up the decimal points: $8.75 + $3.25 + $38.00 = $50.00.',
        '$49.00': 'This is a dollar too little. $8.75 + $3.25 + $38.00 = $50.00.',
        '$12.00': 'This leaves out one item (the $38.00 one). Add all three prices: $50.00.',
    },
    'A piece of trim is 14 feet 6 inches long. How many inches long is it?': {
        '146': 'This uses 10 inches per foot. A foot has 12 inches: 14 × 12 + 6 = 174.',
        '20': 'This just adds the two numbers. Feet must first be changed to inches: 14 × 12 = 168, plus 6 = 174.',
        '168': 'This converts the feet (168 inches) but forgets to add the extra 6 inches.',
    },
    'A coupon takes 20% off a purchase of $268.00. How much money does the coupon save?': {
        '$214.40': '$214.40 is what the customer still pays after the coupon, not the amount saved ($53.60).',
        '$20.00': 'This treats 20% as 20 dollars. 20% of $268.00 = 0.2 × $268.00 = $53.60.',
        '$5.36': 'The decimal point is off by one place. 20% = 0.2, and 0.2 × $268.00 = $53.60.',
    },
    '150 brochures will be divided equally among 5 offices. How many brochures does each office get?': {
        '750': 'This multiplies instead of dividing. Sharing equally means 150 ÷ 5 = 30.',
        '145': 'This subtracts the number of offices. Sharing equally means dividing: 150 ÷ 5 = 30.',
        '31': 'This is one too many. Check: 30 × 5 = 150, but 31 × 5 = 155.',
    },
    'Tariq works as a forklift operator for $22.00 per hour. How much does Tariq earn for 9 hours of work?': {
        '$31.00': 'This adds the hourly rate and the hours ($22.00 + 9). Pay is rate times hours: $22.00 × 9 = $198.00.',
        '$220.00': 'This is pay for 10 hours, one hour too many. $22.00 × 9 = $198.00.',
        '$176.00': 'This is pay for 8 hours, one hour short. $22.00 × 9 = $198.00.',
    },
    'A customer buys items priced $13.19 and $12.63, and pays with a $50 bill. How much change should the customer receive?': {
        '$25.82': '$25.82 is the total of the items, not the change. Subtract it from the $50.00 bill: $24.18.',
        '$25.18': 'This is a dollar too much. $50.00 − $25.82 = $24.18; check by adding: $25.82 + $24.18 = $50.00.',
        '$24.08': 'This is 10 cents short, a borrowing slip in the subtraction. $50.00 − $25.82 = $24.18.',
    },
    'An order includes one box of screws for $35.75, one roll of tape for $23.50 and one gallon of cleaner for $19.50. What is the total cost?': {
        '$79.75': 'This is a dollar too much. Line up the decimal points: $35.75 + $23.50 + $19.50 = $78.75.',
        '$77.75': 'This is a dollar too little. $35.75 + $23.50 + $19.50 = $78.75.',
        '$59.25': 'This leaves out one item (the $19.50 one). Add all three prices: $78.75.',
    },
    'A supervisor orders 3 packs of batteries at $14.75 each and 4 boxes of screws at $58.00 each. What is the total cost of the order?': {
        '$44.25': '$44.25 is only the first part of the order (3 × $14.75). Add the second part, 4 × $58.00 = $232.00, for $276.25.',
        '$72.75': 'This adds the two unit prices and ignores the quantities. Multiply each price by its quantity first, then add: $276.25.',
        '$103.25': 'This charges all 7 items at the first price, $14.75. The two items have different prices: $44.25 + $232.00 = $276.25.',
    },
    'A team recorded these numbers of tables served on 4 days: 352, 356, 336, 380. What is the average per day?': {
        '1424': '1,424 is the total for all 4 days. Divide by 4 to get the average: 356.',
        '358': 'This is 2 too high, likely an addition slip. The sum is 1,424, and 1,424 ÷ 4 = 356.',
        '475': 'This divides by 3 instead of 4. There are 4 days, so 1,424 ÷ 4 = 356.',
    },
    'A mix uses 1 part syrup to 3 parts soda water. How many quarts of soda water go with 4 quarts of syrup?': {
        '13': 'This is one too many. 4 ÷ 1 = 4, and 3 × 4 = 12.',
        '7': 'This adds the amounts (4 + 3). Ratios scale by multiplying: 4 ÷ 1 = 4 batches, and 3 × 4 = 12.',
        '24': 'This is too large. The recipe is scaled by 4 ÷ 1 = 4, so the other ingredient is 3 × 4 = 12.',
    },
    'A tool set normally costs $126.00. It is on sale for 30% off. What is the sale price?': {
        '$37.80': '$37.80 is the discount (30% of $126.00), not the sale price. Subtract it: $126.00 − $37.80 = $88.20.',
        '$96.00': 'This subtracts 30 dollars instead of 30%. 30% of $126.00 is $37.80, so the sale price is $88.20.',
        '$163.80': 'This adds the discount instead of subtracting it. $126.00 − $37.80 = $88.20.',
    },
    'An employee paid $18.00 per hour works 8 hours 45 minutes. How much does the employee earn?': {
        '$152.10': 'This treats 45 minutes as 0.45 hour. An hour has 60 minutes, so 45 minutes = 0.75 hour, and 8.75 × $18.00 = $157.50.',
        '$144.00': 'This pays only the 8 whole hours and leaves out the 45 minutes (0.75 hour).',
        '$162.00': 'This rounds up to 9 full hours. The 45 minutes are only 0.75 hour: 8.75 × $18.00 = $157.50.',
    },
    'A crew used 1/8 of the 200 pounds of flour on hand. How many pounds of flour did the crew use?': {
        '175': '175 is the amount left over, not the amount used (25).',
        '1600': 'This multiplies by the denominator. To find 1/8 of 200, divide by 8 and multiply by 1: 25.',
        '26': 'This is 1 too many. 200 ÷ 8 = 25, and 25 × 1 = 25.',
    },
    'A machine produces 30 pages per minute. How many pages does it produce in 40 minutes?': {
        '70': 'This adds the rate and the time. Total output is rate times time: 30 × 40 = 1,200.',
        '600': 'This is about half the output, as if the machine ran only 20 minutes. 30 × 40 = 1,200.',
        '1170': 'This is one minute short (39 minutes). 30 × 40 = 1,200.',
    },
    'A supervisor orders 2 ink cartridges at $27.00 each and 6 cases of paper towels at $39.25 each. What is the total cost of the order?': {
        '$54.00': '$54.00 is only the first part of the order (2 × $27.00). Add the second part, 6 × $39.25 = $235.50, for $289.50.',
        '$66.25': 'This adds the two unit prices and ignores the quantities. Multiply each price by its quantity first, then add: $289.50.',
        '$216.00': 'This charges all 8 items at the first price, $27.00. The two items have different prices: $54.00 + $235.50 = $289.50.',
    },
    'A team recorded these numbers of patients seen on 5 days: 155, 152, 153, 127, 83. What is the average per day?': {
        '670': '670 is the total for all 5 days. Divide by 5 to get the average: 134.',
        '136': 'This is 2 too high, likely an addition slip. The sum is 670, and 670 ÷ 5 = 134.',
        '168': 'This divides by 4 instead of 5. There are 5 days, so 670 ÷ 5 = 134.',
    },
    'A mix uses 2 parts cement to 3 parts sand. How many cups of sand go with 4 cups of cement?': {
        '8': 'This is too large. The recipe is scaled by 4 ÷ 2 = 2, so the other ingredient is 3 × 2 = 6.',
        '7': 'This adds the amounts (4 + 3). Ratios scale by multiplying: 4 ÷ 2 = 2 batches, and 3 × 2 = 6.',
        '24': 'This is too large. The recipe is scaled by 4 ÷ 2 = 2, so the other ingredient is 3 × 2 = 6.',
    },
    'A chair normally costs $78.00. It is on sale for 40% off. What is the sale price?': {
        '$31.20': '$31.20 is the discount (40% of $78.00), not the sale price. Subtract it: $78.00 − $31.20 = $46.80.',
        '$38.00': 'This subtracts 40 dollars instead of 40%. 40% of $78.00 is $31.20, so the sale price is $46.80.',
        '$109.20': 'This adds the discount instead of subtracting it. $78.00 − $31.20 = $46.80.',
    },
    'An employee paid $17.00 per hour works 7 hours 15 minutes. How much does the employee earn?': {
        '$121.55': 'This treats 15 minutes as 0.15 hour. An hour has 60 minutes, so 15 minutes = 0.25 hour, and 7.25 × $17.00 = $123.25.',
        '$119.00': 'This pays only the 7 whole hours and leaves out the 15 minutes (0.25 hour).',
        '$136.00': 'This rounds up to 8 full hours. The 15 minutes are only 0.25 hour: 7.25 × $17.00 = $123.25.',
    },
    'A crew used 1/8 of the 120 boxes of supplies on hand. How many boxes of supplies did the crew use?': {
        '105': '105 is the amount left over, not the amount used (15).',
        '960': 'This multiplies by the denominator. To find 1/8 of 120, divide by 8 and multiply by 1: 15.',
        '16': 'This is 1 too many. 120 ÷ 8 = 15, and 15 × 1 = 15.',
    },
    'A machine produces 12 pages per minute. How many pages does it produce in 20 minutes?': {
        '32': 'This adds the rate and the time. Total output is rate times time: 12 × 20 = 240.',
        '120': 'This is about half the output, as if the machine ran only 10 minutes. 12 × 20 = 240.',
        '228': 'This is one minute short (19 minutes). 12 × 20 = 240.',
    },
    'A supervisor orders 7 gallons of cleaner at $20.50 each and 3 rolls of tape at $10.25 each. What is the total cost of the order?': {
        '$143.50': '$143.50 is only the first part of the order (7 × $20.50). Add the second part, 3 × $10.25 = $30.75, for $174.25.',
        '$30.75': '$30.75 is only the second part of the order (3 × $10.25). Add the first part, 7 × $20.50 = $143.50, for $174.25.',
        '$205.00': 'This charges all 10 items at the first price, $20.50. The two items have different prices: $143.50 + $30.75 = $174.25.',
    },
    'A team recorded these numbers of orders shipped on 4 days: 106, 70, 79, 77. What is the average per day?': {
        '332': '332 is the total for all 4 days. Divide by 4 to get the average: 83.',
        '85': 'This is 2 too high, likely an addition slip. The sum is 332, and 332 ÷ 4 = 83.',
        '111': 'This divides by 3 instead of 4. There are 4 days, so 332 ÷ 4 = 83.',
    },
    'A mix uses 9 parts resin to 1 parts hardener. How many liters of hardener go with 45 liters of resin?': {
        '14': 'This is too large. The recipe is scaled by 45 ÷ 9 = 5, so the other ingredient is 1 × 5 = 5.',
        '46': 'This adds the amounts (45 + 1). Ratios scale by multiplying: 45 ÷ 9 = 5 batches, and 1 × 5 = 5.',
        '90': 'This is too large. The recipe is scaled by 45 ÷ 9 = 5, so the other ingredient is 1 × 5 = 5.',
    },
    'A printer normally costs $272.00. It is on sale for 15% off. What is the sale price?': {
        '$40.80': '$40.80 is the discount (15% of $272.00), not the sale price. Subtract it: $272.00 − $40.80 = $231.20.',
        '$257.00': 'This subtracts 15 dollars instead of 15%. 15% of $272.00 is $40.80, so the sale price is $231.20.',
        '$312.80': 'This adds the discount instead of subtracting it. $272.00 − $40.80 = $231.20.',
    },
    'An employee paid $20.00 per hour works 7 hours 30 minutes. How much does the employee earn?': {
        '$146.00': 'This treats 30 minutes as 0.3 hour. An hour has 60 minutes, so 30 minutes = 0.5 hour, and 7.5 × $20.00 = $150.00.',
        '$140.00': 'This pays only the 7 whole hours and leaves out the 30 minutes (0.5 hour).',
        '$160.00': 'This rounds up to 8 full hours. The 30 minutes are only 0.5 hour: 7.5 × $20.00 = $150.00.',
    },
    'A crew used 3/8 of the 200 pounds of flour on hand. How many pounds of flour did the crew use?': {
        '125': '125 is the amount left over, not the amount used (75).',
        '25': 'This is only 1/8 of the total. The crew used 3 parts: 25 × 3 = 75.',
        '533': 'This divides by the fraction instead of multiplying by it. 3/8 of 200 = 200 ÷ 8 × 3 = 75.',
    },
    'A machine produces 24 parts per minute. How many parts does it produce in 40 minutes?': {
        '64': 'This adds the rate and the time. Total output is rate times time: 24 × 40 = 960.',
        '480': 'This is about half the output, as if the machine ran only 20 minutes. 24 × 40 = 960.',
        '936': 'This is one minute short (39 minutes). 24 × 40 = 960.',
    },
    'A supervisor orders 8 bags of potting soil at $46.75 each and 3 boxes of screws at $35.00 each. What is the total cost of the order?': {
        '$374.00': '$374.00 is only the first part of the order (8 × $46.75). Add the second part, 3 × $35.00 = $105.00, for $479.00.',
        '$81.75': 'This adds the two unit prices and ignores the quantities. Multiply each price by its quantity first, then add: $479.00.',
        '$514.25': 'This charges all 11 items at the first price, $46.75. The two items have different prices: $374.00 + $105.00 = $479.00.',
    },
    'A team recorded these numbers of orders shipped on 5 days: 118, 93, 82, 83, 89. What is the average per day?': {
        '465': '465 is the total for all 5 days. Divide by 5 to get the average: 93.',
        '95': 'This is 2 too high, likely an addition slip. The sum is 465, and 465 ÷ 5 = 93.',
        '116': 'This divides by 4 instead of 5. There are 5 days, so 465 ÷ 5 = 93.',
    },
    'A mix uses 2 parts cement to 3 parts sand. How many liters of sand go with 4 liters of cement?': {
        '8': 'This is too large. The recipe is scaled by 4 ÷ 2 = 2, so the other ingredient is 3 × 2 = 6.',
        '7': 'This adds the amounts (4 + 3). Ratios scale by multiplying: 4 ÷ 2 = 2 batches, and 3 × 2 = 6.',
        '24': 'This is too large. The recipe is scaled by 4 ÷ 2 = 2, so the other ingredient is 3 × 2 = 6.',
    },
    'A space heater normally costs $174.00. It is on sale for 25% off. What is the sale price?': {
        '$43.50': '$43.50 is the discount (25% of $174.00), not the sale price. Subtract it: $174.00 − $43.50 = $130.50.',
        '$149.00': 'This subtracts 25 dollars instead of 25%. 25% of $174.00 is $43.50, so the sale price is $130.50.',
        '$217.50': 'This adds the discount instead of subtracting it. $174.00 − $43.50 = $130.50.',
    },
    'An employee paid $18.00 per hour works 9 hours 15 minutes. How much does the employee earn?': {
        '$164.70': 'This treats 15 minutes as 0.15 hour. An hour has 60 minutes, so 15 minutes = 0.25 hour, and 9.25 × $18.00 = $166.50.',
        '$162.00': 'This pays only the 9 whole hours and leaves out the 15 minutes (0.25 hour).',
        '$180.00': 'This rounds up to 10 full hours. The 15 minutes are only 0.25 hour: 9.25 × $18.00 = $166.50.',
    },
    'A crew used 2/3 of the 87 pounds of flour on hand. How many pounds of flour did the crew use?': {
        '29': '29 is the amount left over, not the amount used (58).',
        '130': 'This divides by the fraction instead of multiplying by it. 2/3 of 87 = 87 ÷ 3 × 2 = 58.',
        '60': 'This is 2 too many. 87 ÷ 3 = 29, and 29 × 2 = 58.',
    },
    'A machine produces 45 parts per minute. How many parts does it produce in 15 minutes?': {
        '60': 'This adds the rate and the time. Total output is rate times time: 45 × 15 = 675.',
        '337': 'This is about half the output, as if the machine ran only 7.5 minutes. 45 × 15 = 675.',
        '630': 'This is one minute short (14 minutes). 45 × 15 = 675.',
    },
    'A supervisor orders 6 safety vests at $5.00 each and 5 packs of batteries at $57.75 each. What is the total cost of the order?': {
        '$30.00': '$30.00 is only the first part of the order (6 × $5.00). Add the second part, 5 × $57.75 = $288.75, for $318.75.',
        '$62.75': 'This adds the two unit prices and ignores the quantities. Multiply each price by its quantity first, then add: $318.75.',
        '$55.00': 'This charges all 11 items at the first price, $5.00. The two items have different prices: $30.00 + $288.75 = $318.75.',
    },
    'A team recorded these numbers of units assembled on 4 days: 289, 313, 313, 317. What is the average per day?': {
        '1232': '1,232 is the total for all 4 days. Divide by 4 to get the average: 308.',
        '310': 'This is 2 too high, likely an addition slip. The sum is 1,232, and 1,232 ÷ 4 = 308.',
        '411': 'This divides by 3 instead of 4. There are 4 days, so 1,232 ÷ 4 = 308.',
    },
    'A mix uses 1 part bleach to 3 parts water. How many liters of water go with 6 liters of bleach?': {
        '19': 'This is one too many. 6 ÷ 1 = 6, and 3 × 6 = 18.',
        '9': 'This adds the amounts (6 + 3). Ratios scale by multiplying: 6 ÷ 1 = 6 batches, and 3 × 6 = 18.',
        '36': 'This is too large. The recipe is scaled by 6 ÷ 1 = 6, so the other ingredient is 3 × 6 = 18.',
    },
    'A printer normally costs $82.00. It is on sale for 15% off. What is the sale price?': {
        '$12.30': '$12.30 is the discount (15% of $82.00), not the sale price. Subtract it: $82.00 − $12.30 = $69.70.',
        '$67.00': 'This subtracts 15 dollars instead of 15%. 15% of $82.00 is $12.30, so the sale price is $69.70.',
        '$94.30': 'This adds the discount instead of subtracting it. $82.00 − $12.30 = $69.70.',
    },
    'An employee paid $20.00 per hour works 8 hours 30 minutes. How much does the employee earn?': {
        '$166.00': 'This treats 30 minutes as 0.3 hour. An hour has 60 minutes, so 30 minutes = 0.5 hour, and 8.5 × $20.00 = $170.00.',
        '$160.00': 'This pays only the 8 whole hours and leaves out the 30 minutes (0.5 hour).',
        '$180.00': 'This rounds up to 9 full hours. The 30 minutes are only 0.5 hour: 8.5 × $20.00 = $170.00.',
    },
    'A crew used 7/8 of the 184 feet of cable on hand. How many feet of cable did the crew use?': {
        '23': '23 is the amount left over, not the amount used (161).',
        '210': 'This divides by the fraction instead of multiplying by it. 7/8 of 184 = 184 ÷ 8 × 7 = 161.',
        '168': 'This is 7 too many. 184 ÷ 8 = 23, and 23 × 7 = 161.',
    },
    'Supplier A sells 25 batteries for $12.50. Supplier B sells 12 batteries for $5.28. Which supplier has the lower price per item, and what is that price (rounded to the nearest cent)?': {
        'Supplier A, $0.50 each': 'Supplier A costs $0.50 each, which is more than Supplier B at $0.44 each.',
        'Supplier B, $0.50 each': 'Supplier B is the cheaper one, but $0.50 is the price per item at Supplier A. Supplier B charges $0.44 each.',
        'Supplier B, $5.28 each': '$5.28 is the price of the whole pack. Divide by the number of items for the price of each: $0.44.',
    },
    'An HVAC contractor charges a $85 service call fee plus $90.00 per hour. What is the bill for a 3.5-hour job?': {
        '$315.00': 'This leaves out the $85.00 service call fee. $315.00 + $85.00 = $400.00.',
        '$612.50': 'This multiplies the fee by the hours too. The fee is charged once: $85.00 + $90.00 × 3.5 = $400.00.',
        '$178.50': 'This adds the fee, the rate and the hours. Multiply the rate by the hours first: $85.00 + $315.00 = $400.00.',
    },
    'A job needs 20 boxes of tile. Single boxes cost $36.00 each, or a pallet of 12 boxes costs $380.00. What is the lowest possible cost for at least 20 boxes?': {
        '$720.00': 'This buys all 20 boxes singly. One pallet plus 8 singles costs less: $380.00 + $288.00 = $668.00.',
        '$760.00': 'Two pallets give 24 boxes, more than needed, and cost $760.00. One pallet plus 8 singles is cheaper: $668.00.',
        '$704.00': 'This buys one single box too many. After one pallet of 12, only 8 more boxes are needed: $380.00 + 8 × $36.00 = $668.00.',
    },
    'A rectangular area 9 ft by 14 ft will be covered with sod that costs $2.75 per square foot. What is the cost of the sod?': {
        '$126.50': 'This uses the perimeter (46 ft) instead of the area. Covering a surface needs area: 9 × 14 = 126 sq ft, and 126 × $2.75 = $346.50.',
        '$63.25': 'This adds the length and width (23) instead of multiplying them. Area = 9 × 14 = 126 sq ft, and 126 × $2.75 = $346.50.',
        '$126.00': '126 is the area in square feet, not the cost. Multiply by the price: 126 × $2.75 = $346.50.',
    },
    'A fence will go around a yard 115 ft long and 45 ft wide, leaving a 4-ft opening for a gate. Fencing costs $9.00 per foot. What does the fencing cost?': {
        '$2,880.00': 'This fences the full 320 ft perimeter and forgets the 4-ft gate opening. 320 − 4 = 316 ft, and 316 × $9.00 = $2,844.00.',
        '$46,575.00': 'This uses the area (5,175 sq ft). A fence runs along the edges, so use the perimeter: 320 ft minus the gate = 316 ft, for $2,844.00.',
        '$1,404.00': 'This counts only one length and one width. The perimeter is 2 × (115 + 45) = 320 ft; minus 4 ft for the gate = 316 ft, for $2,844.00.',
    },
    'An item priced $440.00 is discounted 25%. Then 7% sales tax is added to the discounted price. What is the final cost?': {
        '$360.80': 'This nets the two percents (25% off, 7% on) as one change to the original price. Tax applies to the discounted price: $330.00 × 1.07 = $353.10.',
        '$330.00': '$330.00 is the discounted price before tax. Add 7% tax: $330.00 × 1.07 = $353.10.',
        '$470.80': 'This adds the tax but leaves out the 25% discount. $440.00 × 0.75 = $330.00, then × 1.07 = $353.10.',
    },
    'A carpenter cuts 3 boards, each 2 feet 9 inches long. What is their total length?': {
        '8 feet 7 inches': 'This turns the 27 inches into 2 feet 7 inches, as if a foot had 10 inches. A foot has 12 inches, so 27 inches = 2 feet 3 inches, for 8 feet 3 inches.',
        '6 feet 9 inches': 'This multiplies the feet by 3 but adds the 9 inches only once. Each board is 33 inches; 3 × 33 = 99 inches = 8 feet 3 inches.',
        '9 feet 3 inches': 'This is one foot too long. 3 × 33 inches = 99 inches, and 99 ÷ 12 = 8 feet 3 inches.',
    },
    'Supplier A sells 25 pens for $9.00. Supplier B sells 15 pens for $4.50. Which supplier has the lower price per item, and what is that price (rounded to the nearest cent)?': {
        'Supplier A, $0.36 each': 'Supplier A costs $0.36 each, which is more than Supplier B at $0.30 each.',
        'Supplier B, $0.36 each': 'Supplier B is the cheaper one, but $0.36 is the price per item at Supplier A. Supplier B charges $0.30 each.',
        'Supplier B, $4.50 each': '$4.50 is the price of the whole pack. Divide by the number of items for the price of each: $0.30.',
    },
    'A locksmith charges a $85 service call fee plus $70.00 per hour. What is the bill for a 3-hour job?': {
        '$210.00': 'This leaves out the $85.00 service call fee. $210.00 + $85.00 = $295.00.',
        '$465.00': 'This multiplies the fee by the hours too. The fee is charged once: $85.00 + $70.00 × 3 = $295.00.',
        '$158.00': 'This adds the fee, the rate and the hours. Multiply the rate by the hours first: $85.00 + $210.00 = $295.00.',
    },
    'A job needs 14 boxes of tile. Single boxes cost $52.00 each, or a pallet of 10 boxes costs $458.00. What is the lowest possible cost for at least 14 boxes?': {
        '$728.00': 'This buys all 14 boxes singly. One pallet plus 4 singles costs less: $458.00 + $208.00 = $666.00.',
        '$916.00': 'Two pallets give 20 boxes, more than needed, and cost $916.00. One pallet plus 4 singles is cheaper: $666.00.',
        '$718.00': 'This buys one single box too many. After one pallet of 10, only 4 more boxes are needed: $458.00 + 4 × $52.00 = $666.00.',
    },
    'Over one year, weekly deliveries rose from 875 to 980. What was the percent increase?': {
        '10.7%': 'This divides by the new amount (980). Percent change uses the original amount: 105 ÷ 875 ≈ 12%.',
        '105%': '105 is the amount of change, not the percent. Divide it by the original: 105 ÷ 875 ≈ 12%.',
        '17%': 'This does not match the calculation. The change is 105, and 105 ÷ 875 ≈ 12%.',
    },
    'A rectangular area 9 ft by 17 ft will be covered with rubber matting that costs $3.10 per square foot. What is the cost of the rubber matting?': {
        '$161.20': 'This uses the perimeter (52 ft) instead of the area. Covering a surface needs area: 9 × 17 = 153 sq ft, and 153 × $3.10 = $474.30.',
        '$80.60': 'This adds the length and width (26) instead of multiplying them. Area = 9 × 17 = 153 sq ft, and 153 × $3.10 = $474.30.',
        '$153.00': '153 is the area in square feet, not the cost. Multiply by the price: 153 × $3.10 = $474.30.',
    },
    'A fence will go around a yard 35 ft long and 80 ft wide, leaving a 10-ft opening for a gate. Fencing costs $8.50 per foot. What does the fencing cost?': {
        '$1,955.00': 'This fences the full 230 ft perimeter and forgets the 10-ft gate opening. 230 − 10 = 220 ft, and 220 × $8.50 = $1,870.00.',
        '$23,800.00': 'This uses the area (2,800 sq ft). A fence runs along the edges, so use the perimeter: 230 ft minus the gate = 220 ft, for $1,870.00.',
        '$892.50': 'This counts only one length and one width. The perimeter is 2 × (35 + 80) = 230 ft; minus 10 ft for the gate = 220 ft, for $1,870.00.',
    },
    'An item priced $480.00 is discounted 20%. Then 5% sales tax is added to the discounted price. What is the final cost?': {
        '$408.00': 'This nets the two percents (20% off, 5% on) as one change to the original price. Tax applies to the discounted price: $384.00 × 1.05 = $403.20.',
        '$384.00': '$384.00 is the discounted price before tax. Add 5% tax: $384.00 × 1.05 = $403.20.',
        '$504.00': 'This adds the tax but leaves out the 20% discount. $480.00 × 0.8 = $384.00, then × 1.05 = $403.20.',
    },
    'A carpenter cuts 6 boards, each 4 feet 5 inches long. What is their total length?': {
        '27 feet 0 inches': 'This turns the 30 inches into 3 feet 0 inches, as if a foot had 10 inches. A foot has 12 inches, so 30 inches = 2 feet 6 inches, for 26 feet 6 inches.',
        '24 feet 5 inches': 'This multiplies the feet by 6 but adds the 5 inches only once. Each board is 53 inches; 6 × 53 = 318 inches = 26 feet 6 inches.',
        '27 feet 6 inches': 'This is one foot too long. 6 × 53 inches = 318 inches, and 318 ÷ 12 = 26 feet 6 inches.',
    },
    'Supplier A sells 50 air filters for $80.50. Supplier B sells 40 air filters for $62.00. Which supplier has the lower price per item, and what is that price (rounded to the nearest cent)?': {
        'Supplier A, $1.61 each': 'Supplier A costs $1.61 each, which is more than Supplier B at $1.55 each.',
        'Supplier B, $1.61 each': 'Supplier B is the cheaper one, but $1.61 is the price per item at Supplier A. Supplier B charges $1.55 each.',
        'Supplier B, $62.00 each': '$62.00 is the price of the whole pack. Divide by the number of items for the price of each: $1.55.',
    },
    'A technician charges a $45 service call fee plus $90.00 per hour. What is the bill for a 2-hour job?': {
        '$180.00': 'This leaves out the $45.00 service call fee. $180.00 + $45.00 = $225.00.',
        '$270.00': 'This multiplies the fee by the hours too. The fee is charged once: $45.00 + $90.00 × 2 = $225.00.',
        '$137.00': 'This adds the fee, the rate and the hours. Multiply the rate by the hours first: $45.00 + $180.00 = $225.00.',
    },
    'A job needs 14 boxes of tile. Single boxes cost $45.00 each, or a pallet of 8 boxes costs $295.00. What is the lowest possible cost for at least 14 boxes?': {
        '$590.00': 'Two pallets give 16 boxes, more than needed, and cost $590.00. One pallet plus 6 singles is cheaper: $565.00.',
        '$630.00': 'This buys all 14 boxes singly. One pallet plus 6 singles costs less: $295.00 + $270.00 = $565.00.',
        '$610.00': 'This buys one single box too many. After one pallet of 8, only 6 more boxes are needed: $295.00 + 6 × $45.00 = $565.00.',
    },
    'A rectangular area 22 ft by 14 ft will be covered with laminate that costs $2.75 per square foot. What is the cost of the laminate?': {
        '$198.00': 'This uses the perimeter (72 ft) instead of the area. Covering a surface needs area: 22 × 14 = 308 sq ft, and 308 × $2.75 = $847.00.',
        '$99.00': 'This adds the length and width (36) instead of multiplying them. Area = 22 × 14 = 308 sq ft, and 308 × $2.75 = $847.00.',
        '$308.00': '308 is the area in square feet, not the cost. Multiply by the price: 308 × $2.75 = $847.00.',
    },
    'A fence will go around a yard 60 ft long and 30 ft wide, leaving a 12-ft opening for a gate. Fencing costs $14.75 per foot. What does the fencing cost?': {
        '$2,655.00': 'This fences the full 180 ft perimeter and forgets the 12-ft gate opening. 180 − 12 = 168 ft, and 168 × $14.75 = $2,478.00.',
        '$26,550.00': 'This uses the area (1,800 sq ft). A fence runs along the edges, so use the perimeter: 180 ft minus the gate = 168 ft, for $2,478.00.',
        '$1,150.50': 'This counts only one length and one width. The perimeter is 2 × (60 + 30) = 180 ft; minus 12 ft for the gate = 168 ft, for $2,478.00.',
    },
    'An item priced $525.00 is discounted 20%. Then 6% sales tax is added to the discounted price. What is the final cost?': {
        '$451.50': 'This nets the two percents (20% off, 6% on) as one change to the original price. Tax applies to the discounted price: $420.00 × 1.06 = $445.20.',
        '$420.00': '$420.00 is the discounted price before tax. Add 6% tax: $420.00 × 1.06 = $445.20.',
        '$556.50': 'This adds the tax but leaves out the 20% discount. $525.00 × 0.8 = $420.00, then × 1.06 = $445.20.',
    },
    'A carpenter cuts 3 boards, each 4 feet 10 inches long. What is their total length?': {
        '15 feet 0 inches': 'This turns the 30 inches into 3 feet 0 inches, as if a foot had 10 inches. A foot has 12 inches, so 30 inches = 2 feet 6 inches, for 14 feet 6 inches.',
        '12 feet 10 inches': 'This multiplies the feet by 3 but adds the 10 inches only once. Each board is 58 inches; 3 × 58 = 174 inches = 14 feet 6 inches.',
        '15 feet 6 inches': 'This is one foot too long. 3 × 58 inches = 174 inches, and 174 ÷ 12 = 14 feet 6 inches.',
    },
    'Supplier A sells 12 air filters for $36.72. Supplier B sells 25 air filters for $80.50. Which supplier has the lower price per item, and what is that price (rounded to the nearest cent)?': {
        'Supplier B, $3.22 each': 'Supplier B costs $3.22 each, which is more than Supplier A at $3.06 each.',
        'Supplier A, $3.22 each': 'Supplier A is the cheaper one, but $3.22 is the price per item at Supplier B. Supplier A charges $3.06 each.',
        'Supplier A, $36.72 each': '$36.72 is the price of the whole pack. Divide by the number of items for the price of each: $3.06.',
    },
    'An electrician charges a $60 service call fee plus $48.00 per hour. What is the bill for a 4-hour job?': {
        '$192.00': 'This leaves out the $60.00 service call fee. $192.00 + $60.00 = $252.00.',
        '$432.00': 'This multiplies the fee by the hours too. The fee is charged once: $60.00 + $48.00 × 4 = $252.00.',
        '$112.00': 'This adds the fee, the rate and the hours. Multiply the rate by the hours first: $60.00 + $192.00 = $252.00.',
    },
    'A job needs 12 boxes of tile. Single boxes cost $32.00 each, or a pallet of 8 boxes costs $225.00. What is the lowest possible cost for at least 12 boxes?': {
        '$384.00': 'This buys all 12 boxes singly. One pallet plus 4 singles costs less: $225.00 + $128.00 = $353.00.',
        '$450.00': 'Two pallets give 16 boxes, more than needed, and cost $450.00. One pallet plus 4 singles is cheaper: $353.00.',
        '$385.00': 'This buys one single box too many. After one pallet of 8, only 4 more boxes are needed: $225.00 + 4 × $32.00 = $353.00.',
    },
    'Over one year, weekly deliveries rose from 145 to 203. What was the percent increase?': {
        '28.6%': 'This divides by the new amount (203). Percent change uses the original amount: 58 ÷ 145 ≈ 40%.',
        '58%': '58 is the amount of change, not the percent. Divide it by the original: 58 ÷ 145 ≈ 40%.',
        '45%': 'This does not match the calculation. The change is 58, and 58 ÷ 145 ≈ 40%.',
    },
    'A rectangular area 9 ft by 15 ft will be covered with vinyl flooring that costs $4.25 per square foot. What is the cost of the vinyl flooring?': {
        '$204.00': 'This uses the perimeter (48 ft) instead of the area. Covering a surface needs area: 9 × 15 = 135 sq ft, and 135 × $4.25 = $573.75.',
        '$102.00': 'This adds the length and width (24) instead of multiplying them. Area = 9 × 15 = 135 sq ft, and 135 × $4.25 = $573.75.',
        '$135.00': '135 is the area in square feet, not the cost. Multiply by the price: 135 × $4.25 = $573.75.',
    },
    'A fence will go around a yard 85 ft long and 50 ft wide, leaving a 10-ft opening for a gate. Fencing costs $11.25 per foot. What does the fencing cost?': {
        '$3,037.50': 'This fences the full 270 ft perimeter and forgets the 10-ft gate opening. 270 − 10 = 260 ft, and 260 × $11.25 = $2,925.00.',
        '$47,812.50': 'This uses the area (4,250 sq ft). A fence runs along the edges, so use the perimeter: 270 ft minus the gate = 260 ft, for $2,925.00.',
        '$1,406.25': 'This counts only one length and one width. The perimeter is 2 × (85 + 50) = 270 ft; minus 10 ft for the gate = 260 ft, for $2,925.00.',
    },
    'An item priced $470.00 is discounted 15%. Then 6% sales tax is added to the discounted price. What is the final cost?': {
        '$427.70': 'This nets the two percents (15% off, 6% on) as one change to the original price. Tax applies to the discounted price: $399.50 × 1.06 = $423.47.',
        '$399.50': '$399.50 is the discounted price before tax. Add 6% tax: $399.50 × 1.06 = $423.47.',
        '$498.20': 'This adds the tax but leaves out the 15% discount. $470.00 × 0.85 = $399.50, then × 1.06 = $423.47.',
    },
    'A carpenter cuts 6 boards, each 2 feet 5 inches long. What is their total length?': {
        '15 feet 0 inches': 'This turns the 30 inches into 3 feet 0 inches, as if a foot had 10 inches. A foot has 12 inches, so 30 inches = 2 feet 6 inches, for 14 feet 6 inches.',
        '12 feet 5 inches': 'This multiplies the feet by 6 but adds the 5 inches only once. Each board is 29 inches; 6 × 29 = 174 inches = 14 feet 6 inches.',
        '15 feet 6 inches': 'This is one foot too long. 6 × 29 inches = 174 inches, and 174 ÷ 12 = 14 feet 6 inches.',
    },
    'Supplier A sells 24 pens for $45.84. Supplier B sells 25 pens for $42.00. Which supplier has the lower price per item, and what is that price (rounded to the nearest cent)?': {
        'Supplier A, $1.91 each': 'Supplier A costs $1.91 each, which is more than Supplier B at $1.68 each.',
        'Supplier B, $1.91 each': 'Supplier B is the cheaper one, but $1.91 is the price per item at Supplier A. Supplier B charges $1.68 each.',
        'Supplier B, $42.00 each': '$42.00 is the price of the whole pack. Divide by the number of items for the price of each: $1.68.',
    },
    'An electrician charges a $95 service call fee plus $55.00 per hour. What is the bill for a 4-hour job?': {
        '$220.00': 'This leaves out the $95.00 service call fee. $220.00 + $95.00 = $315.00.',
        '$600.00': 'This multiplies the fee by the hours too. The fee is charged once: $95.00 + $55.00 × 4 = $315.00.',
        '$154.00': 'This adds the fee, the rate and the hours. Multiply the rate by the hours first: $95.00 + $220.00 = $315.00.',
    },
    'A job needs 21 boxes of tile. Single boxes cost $45.00 each, or a pallet of 12 boxes costs $475.00. What is the lowest possible cost for at least 21 boxes?': {
        '$945.00': 'This buys all 21 boxes singly. One pallet plus 9 singles costs less: $475.00 + $405.00 = $880.00.',
        '$950.00': 'Two pallets give 24 boxes, more than needed, and cost $950.00. One pallet plus 9 singles is cheaper: $880.00.',
        '$925.00': 'This buys one single box too many. After one pallet of 12, only 9 more boxes are needed: $475.00 + 9 × $45.00 = $880.00.',
    },
    'Over one year, monthly orders fell from 336 to 300. What was the percent decrease (to the nearest whole percent)?': {
        '12%': 'This divides by the new amount (300). Percent change uses the original amount: 36 ÷ 336 ≈ 10.7%.',
        '36%': '36 is the amount of change, not the percent. Divide it by the original: 36 ÷ 336 ≈ 10.7%.',
        '14%': 'This does not match the calculation. The change is 36, and 36 ÷ 336 ≈ 10.7%.',
    },
    'A rectangular area 12 ft by 9 ft will be covered with carpet that costs $3.50 per square foot. What is the cost of the carpet?': {
        '$147.00': 'This uses the perimeter (42 ft) instead of the area. Covering a surface needs area: 12 × 9 = 108 sq ft, and 108 × $3.50 = $378.00.',
        '$73.50': 'This adds the length and width (21) instead of multiplying them. Area = 12 × 9 = 108 sq ft, and 108 × $3.50 = $378.00.',
        '$108.00': '108 is the area in square feet, not the cost. Multiply by the price: 108 × $3.50 = $378.00.',
    },
    'A fence will go around a yard 35 ft long and 40 ft wide, leaving a 10-ft opening for a gate. Fencing costs $9.00 per foot. What does the fencing cost?': {
        '$1,350.00': 'This fences the full 150 ft perimeter and forgets the 10-ft gate opening. 150 − 10 = 140 ft, and 140 × $9.00 = $1,260.00.',
        '$12,600.00': 'This uses the area (1,400 sq ft). A fence runs along the edges, so use the perimeter: 150 ft minus the gate = 140 ft, for $1,260.00.',
        '$585.00': 'This counts only one length and one width. The perimeter is 2 × (35 + 40) = 150 ft; minus 10 ft for the gate = 140 ft, for $1,260.00.',
    },
    'A $100 tool is marked 20% off, and at the register an extra 10% is taken off the sale price. What is the final price before tax?': {
        '$70.00': 'This adds the discounts to 30% off. The second discount comes off the sale price, so $80.00 × 0.9 = $72.00.',
        '$80.00': '$80.00 is the price after the first discount only. Take 10% off that: $72.00.',
        '$2.00': 'This multiplies the two discount rates by the price, which gives a tiny number. Multiply by what remains: $100.00 × 0.8 × 0.9 = $72.00.',
    },
    'After a 10% discount, a part costs $63.00. What was the original price?': {
        '$69.30': 'This adds 10% of the sale price. The 10% came off the original, so the sale price is 90% of it: $63.00 ÷ 0.9 = $70.00.',
        '$73.00': 'This adds 10 dollars instead of working with percents. $63.00 ÷ 0.9 = $70.00.',
        '$630.00': 'This divides by 10% instead of by 90%. The sale price is 90% of the original: $63.00 ÷ 0.9 = $70.00.',
    },
    'Carpet costs $22.00 per square yard. A room is 21 ft by 18 ft. What will the carpet cost? (1 square yard = 9 square feet)': {
        '$8,316.00': 'This prices square feet at the square-yard price. Convert first: 378 sq ft ÷ 9 = 42 sq yd, and 42 × $22.00 = $924.00.',
        '$2,772.00': 'This divides by 3, but 3 feet make a yard only in length. A square yard is 3 × 3 = 9 sq ft: 378 ÷ 9 = 42 sq yd, for $924.00.',
        '$42.00': '42 is the number of square yards, not the cost. 42 × $22.00 = $924.00.',
    },
    'A slab 18 ft by 9 ft will be poured 4 inches thick. Concrete costs $125 per cubic yard. To the nearest dollar, what is the cost of the concrete? (1 cubic yard = 27 cubic feet)': {
        '$3,000': 'This uses 4 feet of thickness instead of 4 inches. 4 inches = 0.333 ft, so the volume is 54 cu ft, about $250.',
        '$6,750': 'This prices cubic feet at the cubic-yard price. 54 cu ft ÷ 27 = 2 cu yd, for about $250.',
        '$750': 'This uses a thickness of 1 foot. The slab is only 4 inches (0.333 ft) thick, so the volume is 54 cu ft, about $250.',
    },
    'A tank holds 2 liters. About how many quarts is that? (1 liter ≈ 1.06 quarts)': {
        '1.89 quarts': 'This divides by 1.06. Each liter is a bit more than a quart, so multiply: 2 × 1.06 = 2.12 quarts.',
        '8.00 quarts': 'This uses 4, the number of quarts in a gallon. A liter is about 1.06 quarts: 2 × 1.06 = 2.12.',
        '3.20 quarts': 'This uses 1.6, the miles-to-kilometers factor. A liter is about 1.06 quarts: 2 × 1.06 = 2.12.',
    },
    'A cooler reads 41°F. What is that in degrees Celsius? (°C = 5/9 × (°F − 32))': {
        '22.78°C': 'This skips subtracting 32 first. 41 − 32 = 9, and 9 × 5/9 = 5°C.',
        '-9.22°C': 'This subtracts 32 after multiplying. The formula subtracts first: (41 − 32) × 5/9 = 5°C.',
        '16.2°C': 'This multiplies by 9/5, the factor for Celsius to Fahrenheit. Use 5/9: 9 × 5/9 = 5°C.',
    },
    'A worker earns $16.50 per hour and wants to earn $396.00 this pay period. How many hours must the worker work?': {
        '12': '12 hours would earn only $16.50 × 12 = $198.00, half the goal.',
        '6.53': 'This multiplies the wage by the goal and shifts the decimal point. Hours = goal ÷ wage = $396.00 ÷ $16.50 = 24.',
        '26': '26 hours would earn $429.00, more than the $396.00 goal. $396.00 ÷ $16.50 = 24 hours exactly.',
    },
    'Quality control found 48 defective parts, which was 8% of the parts inspected. How many parts were inspected?': {
        '384': 'This multiplies 48 by 8. The 48 parts are 8% of the total, so divide: 48 ÷ 0.08 = 600.',
        '300': 'Check it: 8% of 300 is 24, not 48. The total is 48 ÷ 0.08 = 600.',
        '660': 'Check it: 8% of 660 is 52.8, not 48. The total is 48 ÷ 0.08 = 600.',
    },
    'Of 500 job applicants, 80% passed the skills test. Of those who passed, 10% were hired. How many applicants were hired?': {
        '450': 'This is more than the 400 who passed, so it cannot be the number hired. 10% of 400 = 40.',
        '50': 'This takes 10% of all 500 applicants. The 10% applies only to the 400 who passed: 40.',
        '400': '400 is the number who passed the test. Only 10% of them were hired: 40.',
    },
    'A circular garden bed has a diameter of 12 feet. How many feet of edging go around it? (Use π ≈ 3.14 and C = π × d)': {
        '113.04 ft': 'This is the area (π × r²), not the distance around. C = π × d = 3.14 × 12 = 37.68 ft.',
        '18.84 ft': 'This uses the radius in C = π × d. Use the full diameter: 3.14 × 12 = 37.68 ft.',
        '75.36 ft': 'This doubles the diameter. C = π × d (or 2 × π × r): 3.14 × 12 = 37.68 ft.',
    },
    'A coworker calculated 18% of $420.00 and got $7.56. What is the correct amount?': {
        '$7.56': '$7.56 is the coworker’s wrong answer, which used 0.018 instead of 0.18. 0.18 × $420.00 = $75.60.',
        '$412.44': 'This subtracts the wrong amount from $420.00. The question asks for 18% of $420.00: 0.18 × $420.00 = $75.60.',
        '$23.33': 'This divides $420.00 by 18. To find 18%, multiply by 0.18: $75.60.',
    },
    'A trainee needs an average of 80 on four quizzes to finish a course. The first three scores are 72, 77 and 83. What score is needed on the fourth quiz?': {
        '80': 'Scoring the average itself is not enough, because the first three scores total only 232. 80 × 4 − 232 = 88.',
        '77': 'This is about the current average of the first three scores (232 ÷ 3). The fourth score must bring the total to 80 × 4 = 320: 88.',
        '84': 'Check it: (232 + 84) ÷ 4 = 79, not 80. The fourth score must be 80 × 4 − 232 = 88.',
    },
    'A $290 tool is marked 20% off, and at the register an extra 10% is taken off the sale price. What is the final price before tax?': {
        '$203.00': 'This adds the discounts to 30% off. The second discount comes off the sale price, so $232.00 × 0.9 = $208.80.',
        '$232.00': '$232.00 is the price after the first discount only. Take 10% off that: $208.80.',
        '$222.00': 'This subtracts 10 dollars from the sale price instead of 10%. 10% of $232.00 is $23.20, so the final price is $208.80.',
    },
    'After a 30% raise, a worker earns $31.20 per hour. What was the hourly wage before the raise?': {
        '$21.84': 'This takes 30% off the new wage. The raise was 30% of the old wage, so divide: $31.20 ÷ 1.3 = $24.00.',
        '$30.90': 'This subtracts 30 cents instead of 30%. $31.20 ÷ 1.3 = $24.00.',
        '$1.20': 'This subtracts 30 dollars instead of 30%. $31.20 ÷ 1.3 = $24.00.',
    },
    'Carpet costs $22.00 per square yard. A room is 12 ft by 18 ft. What will the carpet cost? (1 square yard = 9 square feet)': {
        '$4,752.00': 'This prices square feet at the square-yard price. Convert first: 216 sq ft ÷ 9 = 24 sq yd, and 24 × $22.00 = $528.00.',
        '$1,584.00': 'This divides by 3, but 3 feet make a yard only in length. A square yard is 3 × 3 = 9 sq ft: 216 ÷ 9 = 24 sq yd, for $528.00.',
        '$24.00': '24 is the number of square yards, not the cost. 24 × $22.00 = $528.00.',
    },
    'A slab 18 ft by 12 ft will be poured 6 inches thick. Concrete costs $115 per cubic yard. To the nearest dollar, what is the cost of the concrete? (1 cubic yard = 27 cubic feet)': {
        '$5,520': 'This uses 6 feet of thickness instead of 6 inches. 6 inches = 0.5 ft, so the volume is 108 cu ft, about $460.',
        '$12,420': 'This prices cubic feet at the cubic-yard price. 108 cu ft ÷ 27 = 4 cu yd, for about $460.',
        '$920': 'This uses a thickness of 1 foot. The slab is only 6 inches (0.5 ft) thick, so the volume is 108 cu ft, about $460.',
    },
    'A part is 90 cm long. How long is it in inches, to the nearest hundredth? (1 inch = 2.54 cm)': {
        '228.60 in': 'This multiplies by 2.54. An inch is longer than a centimeter, so the number of inches is smaller: 90 ÷ 2.54 = 35.43 in.',
        '9.00 in': 'This divides by 10, which changes millimeters to centimeters. Divide by 2.54: 35.43 in.',
        '36.43 in': 'This is one inch too long. 90 ÷ 2.54 = 35.43 in.',
    },
    'A cooler reads 95°F. What is that in degrees Celsius? (°C = 5/9 × (°F − 32))': {
        '52.78°C': 'This skips subtracting 32 first. 95 − 32 = 63, and 63 × 5/9 = 35°C.',
        '20.78°C': 'This subtracts 32 after multiplying. The formula subtracts first: (95 − 32) × 5/9 = 35°C.',
        '113.4°C': 'This multiplies by 9/5, the factor for Celsius to Fahrenheit. Use 5/9: 63 × 5/9 = 35°C.',
    },
    'A worker earns $18.00 per hour and wants to earn $720.00 this pay period. How many hours must the worker work?': {
        '20': '20 hours would earn only $18.00 × 20 = $360.00, half the goal.',
        '12.96': 'This multiplies the wage by the goal and shifts the decimal point. Hours = goal ÷ wage = $720.00 ÷ $18.00 = 40.',
        '42': '42 hours would earn $756.00, more than the $720.00 goal. $720.00 ÷ $18.00 = 40 hours exactly.',
    },
    'Quality control found 25 defective parts, which was 12.5% of the parts inspected. How many parts were inspected?': {
        '312': 'This multiplies 25 by 12.5. The 25 parts are 12.5% of the total, so divide: 25 ÷ 0.125 = 200.',
        '100': 'Check it: 12.5% of 100 is 12.5, not 25. The total is 25 ÷ 0.125 = 200.',
        '220': 'Check it: 12.5% of 220 is 27.5, not 25. The total is 25 ÷ 0.125 = 200.',
    },
    'Of 500 job applicants, 60% passed the skills test. Of those who passed, 25% were hired. How many applicants were hired?': {
        '425': 'This is more than the 300 who passed, so it cannot be the number hired. 25% of 300 = 75.',
        '125': 'This takes 25% of all 500 applicants. The 25% applies only to the 300 who passed: 75.',
        '300': '300 is the number who passed the test. Only 25% of them were hired: 75.',
    },
    'A coworker calculated 18% of $460.00 and got $8.28. What is the correct amount?': {
        '$8.28': '$8.28 is the coworker’s wrong answer, which used 0.018 instead of 0.18. 0.18 × $460.00 = $82.80.',
        '$451.72': 'This subtracts the wrong amount from $460.00. The question asks for 18% of $460.00: 0.18 × $460.00 = $82.80.',
        '$25.56': 'This divides $460.00 by 18. To find 18%, multiply by 0.18: $82.80.',
    },
    'A $430 tool is marked 20% off, and at the register an extra 15% is taken off the sale price. What is the final price before tax?': {
        '$279.50': 'This adds the discounts to 35% off. The second discount comes off the sale price, so $344.00 × 0.85 = $292.40.',
        '$344.00': '$344.00 is the price after the first discount only. Take 15% off that: $292.40.',
        '$329.00': 'This subtracts 15 dollars from the sale price instead of 15%. 15% of $344.00 is $51.60, so the final price is $292.40.',
    },
    'After a 25% raise, a worker earns $22.50 per hour. What was the hourly wage before the raise?': {
        '$16.88': 'This takes 25% off the new wage. The raise was 25% of the old wage, so divide: $22.50 ÷ 1.25 = $18.00.',
        '$22.25': 'This subtracts 25 cents instead of 25%. $22.50 ÷ 1.25 = $18.00.',
        '$-2.50': 'This subtracts 25 dollars instead of 25% (and a negative wage is impossible). $22.50 ÷ 1.25 = $18.00.',
    },
    'Carpet costs $36.00 per square yard. A room is 9 ft by 18 ft. What will the carpet cost? (1 square yard = 9 square feet)': {
        '$5,832.00': 'This prices square feet at the square-yard price. Convert first: 162 sq ft ÷ 9 = 18 sq yd, and 18 × $36.00 = $648.00.',
        '$1,944.00': 'This divides by 3, but 3 feet make a yard only in length. A square yard is 3 × 3 = 9 sq ft: 162 ÷ 9 = 18 sq yd, for $648.00.',
        '$18.00': '18 is the number of square yards, not the cost. 18 × $36.00 = $648.00.',
    },
    'A slab 10 ft by 15 ft will be poured 4 inches thick. Concrete costs $125 per cubic yard. To the nearest dollar, what is the cost of the concrete? (1 cubic yard = 27 cubic feet)': {
        '$2,778': 'This uses 4 feet of thickness instead of 4 inches. 4 inches = 0.333 ft, so the volume is 50 cu ft, about $231.',
        '$6,250': 'This prices cubic feet at the cubic-yard price. 50 cu ft ÷ 27 = 1.85 cu yd, for about $231.',
        '$694': 'This uses a thickness of 1 foot. The slab is only 4 inches (0.333 ft) thick, so the volume is 50 cu ft, about $231.',
    },
    'A part is 25 cm long. How long is it in inches, to the nearest hundredth? (1 inch = 2.54 cm)': {
        '63.50 in': 'This multiplies by 2.54. An inch is longer than a centimeter, so the number of inches is smaller: 25 ÷ 2.54 = 9.84 in.',
        '2.50 in': 'This divides by 10, which changes millimeters to centimeters. Divide by 2.54: 9.84 in.',
        '10.84 in': 'This is one inch too long. 25 ÷ 2.54 = 9.84 in.',
    },
    'A worker earns $22.50 per hour and wants to earn $945.00 this pay period. How many hours must the worker work?': {
        '21': '21 hours would earn only $22.50 × 21 = $472.50, half the goal.',
        '21.26': 'This multiplies the wage by the goal and shifts the decimal point. Hours = goal ÷ wage = $945.00 ÷ $22.50 = 42.',
        '44': '44 hours would earn $990.00, more than the $945.00 goal. $945.00 ÷ $22.50 = 42 hours exactly.',
    },
    'Of 1,200 job applicants, 50% passed the skills test. Of those who passed, 40% were hired. How many applicants were hired?': {
        '1,080': 'This is more than the 600 who passed, so it cannot be the number hired. 40% of 600 = 240.',
        '480': 'This takes 40% of all 1,200 applicants. The 40% applies only to the 600 who passed: 240.',
        '600': '600 is the number who passed the test. Only 40% of them were hired: 240.',
    },
    'A coworker calculated 15% of $740.00 and got $11.10. What is the correct amount?': {
        '$11.10': '$11.10 is the coworker’s wrong answer, which used 0.015 instead of 0.15. 0.15 × $740.00 = $111.00.',
        '$728.90': 'This subtracts the wrong amount from $740.00. The question asks for 15% of $740.00: 0.15 × $740.00 = $111.00.',
        '$49.33': 'This divides $740.00 by 15. To find 15%, multiply by 0.15: $111.00.',
    },
    'A trainee needs an average of 86 on four quizzes to finish a course. The first three scores are 81, 82 and 90. What score is needed on the fourth quiz?': {
        '86': 'Scoring the average itself is not enough, because the first three scores total only 253. 86 × 4 − 253 = 91.',
        '84': 'This is about the current average of the first three scores (253 ÷ 3). The fourth score must bring the total to 86 × 4 = 344: 91.',
        '87': 'Check it: (253 + 87) ÷ 4 = 85, not 86. The fourth score must be 86 × 4 − 253 = 91.',
    },
    'A $470 tool is marked 50% off, and at the register an extra 20% is taken off the sale price. What is the final price before tax?': {
        '$141.00': 'This adds the discounts to 70% off. The second discount comes off the sale price, so $235.00 × 0.8 = $188.00.',
        '$235.00': '$235.00 is the price after the first discount only. Take 20% off that: $188.00.',
        '$215.00': 'This subtracts 20 dollars from the sale price instead of 20%. 20% of $235.00 is $47.00, so the final price is $188.00.',
    },
    'After a 10% discount, a part costs $198.00. What was the original price?': {
        '$217.80': 'This adds 10% of the sale price. The 10% came off the original, so the sale price is 90% of it: $198.00 ÷ 0.9 = $220.00.',
        '$208.00': 'This adds 10 dollars instead of working with percents. $198.00 ÷ 0.9 = $220.00.',
        '$1,980.00': 'This divides by 10% instead of by 90%. The sale price is 90% of the original: $198.00 ÷ 0.9 = $220.00.',
    },
    'Carpet costs $36.00 per square yard. A room is 9 ft by 12 ft. What will the carpet cost? (1 square yard = 9 square feet)': {
        '$3,888.00': 'This prices square feet at the square-yard price. Convert first: 108 sq ft ÷ 9 = 12 sq yd, and 12 × $36.00 = $432.00.',
        '$1,296.00': 'This divides by 3, but 3 feet make a yard only in length. A square yard is 3 × 3 = 9 sq ft: 108 ÷ 9 = 12 sq yd, for $432.00.',
        '$12.00': '12 is the number of square yards, not the cost. 12 × $36.00 = $432.00.',
    },
    'A slab 12 ft by 15 ft will be poured 6 inches thick. Concrete costs $135 per cubic yard. To the nearest dollar, what is the cost of the concrete? (1 cubic yard = 27 cubic feet)': {
        '$5,400': 'This uses 6 feet of thickness instead of 6 inches. 6 inches = 0.5 ft, so the volume is 90 cu ft, about $450.',
        '$12,150': 'This prices cubic feet at the cubic-yard price. 90 cu ft ÷ 27 = 3.33 cu yd, for about $450.',
        '$900': 'This uses a thickness of 1 foot. The slab is only 6 inches (0.5 ft) thick, so the volume is 90 cu ft, about $450.',
    },
    'A dosing chart calls for 3 mg of a substance per 10 kilograms of body weight. How many mg is that for a person who weighs 165 pounds? (1 kg ≈ 2.2 pounds)': {
        '49.5 mg': 'This uses 165 pounds as if it were kilograms. Convert first: 165 ÷ 2.2 = 75 kg, so 22.5 mg.',
        '108.9 mg': 'This multiplies by 2.2. Kilograms are heavier than pounds, so divide: 165 ÷ 2.2 = 75 kg, giving 22.5 mg.',
        '25.5 mg': 'This does not match the steps: 165 ÷ 2.2 = 75 kg; 75 ÷ 10 = 7.5; × 3 = 22.5 mg.',
    },
    'A storage room must stay at 15°C. What is that in degrees Fahrenheit? (°F = 9/5 × °C + 32)': {
        '27°F': 'This leaves off the + 32. 15 × 9/5 = 27, and 27 + 32 = 59°F.',
        '84.6°F': 'This adds 32 before multiplying. Multiply first: 15 × 9/5 = 27, then + 32 = 59°F.',
        '40.33°F': 'This uses 5/9, the factor for Fahrenheit to Celsius. Use 9/5: 15 × 9/5 + 32 = 59°F.',
    },
    'A worker earns $16.50 per hour and wants to earn $594.00 this pay period. How many hours must the worker work?': {
        '18': '18 hours would earn only $16.50 × 18 = $297.00, half the goal.',
        '9.8': 'This multiplies the wage by the goal and shifts the decimal point. Hours = goal ÷ wage = $594.00 ÷ $16.50 = 36.',
        '38': '38 hours would earn $627.00, more than the $594.00 goal. $594.00 ÷ $16.50 = 36 hours exactly.',
    },
    'Working alone, the first of two pumps can finish a job in 3 hours and the second in 6 hours. Working together at the same rates, how long will the job take?': {
        '4.5 hours': 'This averages the two times. Working together is faster than either one alone: 1/3 + 1/6 = 0.5 job per hour, so 2 hours.',
        '9 hours': 'This adds the times, as if one worked after the other. Together they finish faster than either alone: 2 hours.',
        '3 hours': '3 hours is the faster one working alone. With help the job takes less time: 2 hours.',
    },
    'A bed 20 ft by 18 ft needs mulch 4 inches deep. Bagged mulch is 3 cubic feet per bag at $4.25 a bag. Bulk mulch is $34 per cubic yard plus a $40 delivery fee (1 cubic yard = 27 cubic feet). Which option is cheaper, and by how much?': {
        'Bulk, by $21.11': 'The amount is right, but the side is wrong. Bags cost $170.00 and bulk costs $151.11 + $40.00 delivery = $191.11, so bags are cheaper.',
        'Bags, by $18.89': 'This leaves out the $40.00 delivery fee (bulk mulch alone is $151.11, $18.89 away from the $170.00 bag cost). With the fee, bulk costs $191.11, so bags win by $21.11.',
        'Bags, by $61.11': 'This counts the $40.00 delivery fee twice. Bags $170.00 vs. bulk $191.11: the difference is $21.11.',
    },
    'A lab must transfer 4.5 liters of solution into bottles that hold 8 fluid ounces each. How many bottles are needed? (1 liter ≈ 33.8 fluid ounces)': {
        '19': '19 bottles hold only 152 fl oz, less than the 152.1 fl oz of solution. 152.1 ÷ 8 = 19.01, so round up to 20.',
        '57': '57 bottles hold 456 fl oz, more than needed. 20 bottles (160 fl oz) already hold all 152.1 fl oz.',
        '18': '18 bottles hold only 144 fl oz, less than the 152.1 fl oz of solution. 152.1 ÷ 8 = 19.01, so round up to 20.',
    },
    'Courier A charges $9.00 per package. Courier B charges $90 per day plus $4.00 per package. What is the smallest number of packages per day for which Courier B is cheaper?': {
        '18': 'At 18 packages the costs are equal ($162.00 each), so B is not yet cheaper.',
        '10': 'This divides the $90.00 daily fee by Courier A’s price and ignores B’s $4.00 per package. At 10 packages, A costs $90.00 and B costs $130.00, so A is still cheaper.',
        '22': 'This divides the $90.00 daily fee by Courier B’s $4.00 per package. Use the difference in per-package prices: $90.00 ÷ $5.00 = 18. B is cheaper at 22 packages, but it is already cheaper at 19 (A $171.00, B $166.00), which is the smallest number.',
    },
    'A cylindrical tank is 2 ft across and 4 ft tall. About how many gallons does it hold when full, to the nearest gallon? (V = π × r² × h, π ≈ 3.14, 1 cubic foot ≈ 7.48 gallons)': {
        '376 gallons': 'This uses the diameter (2 ft) as the radius. The radius is half: 1 ft, so V = 3.14 × 1 × 4 = 12.56 cu ft, about 94 gallons.',
        '13 gallons': 'This is the volume in cubic feet (12.56), not gallons. Multiply by 7.48: about 94 gallons.',
        '2 gallons': 'This divides by 7.48. Each cubic foot holds about 7.48 gallons, so multiply: 12.56 × 7.48 ≈ 94 gallons.',
    },
    'Supplier A: $3.00 per unit, free shipping. Supplier B: $2.80 per unit plus $45 shipping, with 8% off the unit cost on orders over 150 units. For 200 units, which supplier is cheaper and by how much?': {
        'A, by $39.80': 'The amount is right, but the side is wrong. A costs $600.00 and B costs $560.20, so B is cheaper.',
        'B, by $5.00': 'This leaves out B’s 8% discount (the order is over 150 units). Without it B would be $605.00; with it B is $560.20, cheaper than A’s $600.00 by $39.80.',
        'B, by $84.80': 'This leaves out B’s $45.00 shipping. $515.20 + $45.00 = $560.20, so B is cheaper by $39.80.',
    },
    'A test vehicle travels at 55 miles per hour. What is its speed in feet per second, to the nearest tenth? (1 mile = 5,280 feet)': {
        '4840.0 ft/s': 'This divides by 60, which gives feet per minute. An hour has 3,600 seconds: 55 × 5,280 ÷ 3,600 = 80.7 ft/s.',
        '37.5 ft/s': 'This flips the conversion (× 3,600 ÷ 5,280). Feet per second = 55 × 5,280 ÷ 3,600 = 80.7.',
        '806.7 ft/s': 'The decimal point is one place off. 55 × 5,280 = 290,400, and 290,400 ÷ 3,600 = 80.7 ft/s.',
    },
    'The four walls of a room 14 ft by 10 ft with 8-ft ceilings need 2 coats of paint. One gallon covers 400 sq ft, and paint costs $36 per gallon (whole gallons only). Ignoring doors and windows, what does the paint cost?': {
        '$36.00': '1 gallon covers only 400 sq ft, but two coats on 384 sq ft of wall need 768 sq ft. Buy 2 gallons: $72.00.',
        '$69.12': 'This pays for 1.92 gallons, but paint comes in whole gallons. 768 sq ft ÷ 400 = 1.92, so buy 2 gallons: $72.00.',
        '$108.00': 'This buys more paint than needed. 2 gallons cover 800 sq ft, enough for the 768 sq ft of two coats: $72.00.',
    },
    'A company can lease a machine for $900 per month, or buy it for $12,000 and pay $150 per month for maintenance. After how many whole months does buying become cheaper than leasing?': {
        '13': 'This divides the price by the lease payment and ignores the $150.00 monthly maintenance. At 13 months, leasing costs $11,700.00 and buying costs $13,950.00, so leasing is still cheaper.',
        '16': 'At 16 months the totals are equal ($14,400.00 each), so buying is not yet cheaper.',
        '80': 'This divides the price by the maintenance cost. Compare lease and buy totals month by month. Buying is cheaper by month 80, but it is already cheaper at month 17 (lease $15,300.00, buy $14,550.00).',
    },
    'Working alone, the first of two printers can finish a job in 4 hours and the second in 12 hours. Working together at the same rates, how long will the job take?': {
        '8 hours': 'This averages the two times. Working together is faster than either one alone: 1/4 + 1/12 = 0.3333 job per hour, so 3 hours.',
        '16 hours': 'This adds the times, as if one worked after the other. Together they finish faster than either alone: 3 hours.',
        '4 hours': '4 hours is the faster one working alone. With help the job takes less time: 3 hours.',
    },
    'A bed 20 ft by 9 ft needs mulch 3 inches deep. Bagged mulch is 3 cubic feet per bag at $3.75 a bag. Bulk mulch is $42 per cubic yard plus a $75 delivery fee (1 cubic yard = 27 cubic feet). Which option is cheaper, and by how much?': {
        'Bulk, by $88.75': 'The amount is right, but the side is wrong. Bags cost $56.25 and bulk costs $70.00 + $75.00 delivery = $145.00, so bags are cheaper.',
        'Bags, by $13.75': 'This leaves out the $75.00 delivery fee (bulk mulch alone is $70.00, $13.75 away from the $56.25 bag cost). With the fee, bulk costs $145.00, so bags win by $88.75.',
        'Bags, by $163.75': 'This counts the $75.00 delivery fee twice. Bags $56.25 vs. bulk $145.00: the difference is $88.75.',
    },
    'A lab must transfer 4.5 liters of solution into bottles that hold 12 fluid ounces each. How many bottles are needed? (1 liter ≈ 33.8 fluid ounces)': {
        '12': '12 bottles hold only 144 fl oz, less than the 152.1 fl oz of solution. 152.1 ÷ 12 = 12.67, so round up to 13.',
        '38': '38 bottles hold 456 fl oz, more than needed. 13 bottles (156 fl oz) already hold all 152.1 fl oz.',
        '15': '15 bottles hold 180 fl oz, more than needed. 13 bottles (156 fl oz) already hold all 152.1 fl oz.',
    },
    'Courier A charges $8.50 per package. Courier B charges $120 per day plus $3.25 per package. What is the smallest number of packages per day for which Courier B is cheaper?': {
        '22': 'At 22 packages, A costs $187.00 and B costs $191.50, so A is still cheaper.',
        '14': 'This divides the $120.00 daily fee by Courier A’s price and ignores B’s $3.25 per package. At 14 packages, A costs $119.00 and B costs $165.50, so A is still cheaper.',
        '37': 'This divides the $120.00 daily fee by Courier B’s $3.25 per package. Use the difference in per-package prices: $120.00 ÷ $5.25 = 22.86. B is cheaper at 37 packages, but it is already cheaper at 23 (A $195.50, B $194.75), which is the smallest number.',
    },
    'A cylindrical tank is 2 ft across and 6 ft tall. About how many gallons does it hold when full, to the nearest gallon? (V = π × r² × h, π ≈ 3.14, 1 cubic foot ≈ 7.48 gallons)': {
        '564 gallons': 'This uses the diameter (2 ft) as the radius. The radius is half: 1 ft, so V = 3.14 × 1 × 6 = 18.84 cu ft, about 141 gallons.',
        '19 gallons': 'This is the volume in cubic feet (18.84), not gallons. Multiply by 7.48: about 141 gallons.',
        '3 gallons': 'This divides by 7.48. Each cubic foot holds about 7.48 gallons, so multiply: 18.84 × 7.48 ≈ 141 gallons.',
    },
    'Supplier A: $2.40 per unit, free shipping. Supplier B: $2.00 per unit plus $35 shipping, with 5% off the unit cost on orders over 250 units. For 300 units, which supplier is cheaper and by how much?': {
        'A, by $115.00': 'The amount is right, but the side is wrong. A costs $720.00 and B costs $605.00, so B is cheaper.',
        'B, by $85.00': 'This leaves out B’s 5% discount (the order is over 250 units). Without it B would be $635.00; with it B is $605.00, cheaper than A’s $720.00 by $115.00.',
        'B, by $150.00': 'This leaves out B’s $35.00 shipping. $570.00 + $35.00 = $605.00, so B is cheaper by $115.00.',
    },
    'A test vehicle travels at 30 miles per hour. What is its speed in feet per second, to the nearest tenth? (1 mile = 5,280 feet)': {
        '2640.0 ft/s': 'This divides by 60, which gives feet per minute. An hour has 3,600 seconds: 30 × 5,280 ÷ 3,600 = 44 ft/s.',
        '20.5 ft/s': 'This flips the conversion (× 3,600 ÷ 5,280). Feet per second = 30 × 5,280 ÷ 3,600 = 44.',
        '440.0 ft/s': 'The decimal point is one place off. 30 × 5,280 = 158,400, and 158,400 ÷ 3,600 = 44 ft/s.',
    },
    'The four walls of a room 12 ft by 11 ft with 8-ft ceilings need 2 coats of paint. One gallon covers 350 sq ft, and paint costs $32 per gallon (whole gallons only). Ignoring doors and windows, what does the paint cost?': {
        '$64.00': '2 gallons cover only 700 sq ft, but two coats on 368 sq ft of wall need 736 sq ft. Buy 3 gallons: $96.00.',
        '$32.00': '1 gallon covers only 350 sq ft, but two coats on 368 sq ft of wall need 736 sq ft. Buy 3 gallons: $96.00.',
        '$67.29': 'This pays for 2.1 gallons, but paint comes in whole gallons. 736 sq ft ÷ 350 = 2.1, so buy 3 gallons: $96.00.',
    },
    'A company can lease a machine for $1,500 per month, or buy it for $12,000 and pay $150 per month for maintenance. After how many whole months does buying become cheaper than leasing?': {
        '8': 'At 8 months, leasing costs $12,000.00 and buying costs $13,200.00, so leasing is still cheaper.',
        '12': 'Buying is cheaper by month 12, but it is already cheaper at month 9 (lease $13,500.00, buy $13,350.00).',
        '80': 'This divides the price by the maintenance cost. Compare lease and buy totals month by month. Buying is cheaper by month 80, but it is already cheaper at month 9 (lease $13,500.00, buy $13,350.00).',
    },
    'Working alone, the first of two workers can finish a job in 3 hours and the second in 6 hours. Working together at the same rates, how long will the job take?': {
        '4.5 hours': 'This averages the two times. Working together is faster than either one alone: 1/3 + 1/6 = 0.5 job per hour, so 2 hours.',
        '9 hours': 'This adds the times, as if one worked after the other. Together they finish faster than either alone: 2 hours.',
        '3 hours': '3 hours is the faster one working alone. With help the job takes less time: 2 hours.',
    },
    'A bed 40 ft by 9 ft needs mulch 3 inches deep. Bagged mulch is 3 cubic feet per bag at $4.50 a bag. Bulk mulch is $38 per cubic yard plus a $55 delivery fee (1 cubic yard = 27 cubic feet). Which option is cheaper, and by how much?': {
        'Bulk, by $46.67': 'The amount is right, but the side is wrong. Bags cost $135.00 and bulk costs $126.67 + $55.00 delivery = $181.67, so bags are cheaper.',
        'Bags, by $8.33': 'This leaves out the $55.00 delivery fee (bulk mulch alone is $126.67, $8.33 away from the $135.00 bag cost). With the fee, bulk costs $181.67, so bags win by $46.67.',
        'Bags, by $101.67': 'This counts the $55.00 delivery fee twice. Bags $135.00 vs. bulk $181.67: the difference is $46.67.',
    },
    'A lab must transfer 6 liters of solution into bottles that hold 12 fluid ounces each. How many bottles are needed? (1 liter ≈ 33.8 fluid ounces)': {
        '16': '16 bottles hold only 192 fl oz, less than the 202.8 fl oz of solution. 202.8 ÷ 12 = 16.9, so round up to 17.',
        '50': '50 bottles hold 600 fl oz, more than needed. 17 bottles (204 fl oz) already hold all 202.8 fl oz.',
        '19': '19 bottles hold 228 fl oz, more than needed. 17 bottles (204 fl oz) already hold all 202.8 fl oz.',
    },
    'Courier A charges $12.00 per package. Courier B charges $150 per day plus $5.00 per package. What is the smallest number of packages per day for which Courier B is cheaper?': {
        '21': 'At 21 packages, A costs $252.00 and B costs $255.00, so A is still cheaper.',
        '12': 'This divides the $150.00 daily fee by Courier A’s price and ignores B’s $5.00 per package. At 12 packages, A costs $144.00 and B costs $210.00, so A is still cheaper.',
        '30': 'This divides the $150.00 daily fee by Courier B’s $5.00 per package. Use the difference in per-package prices: $150.00 ÷ $7.00 = 21.43. B is cheaper at 30 packages, but it is already cheaper at 22 (A $264.00, B $260.00), which is the smallest number.',
    },
    'Supplier A: $2.80 per unit, free shipping. Supplier B: $2.50 per unit plus $60 shipping, with 10% off the unit cost on orders over 150 units. For 250 units, which supplier is cheaper and by how much?': {
        'A, by $77.50': 'The amount is right, but the side is wrong. A costs $700.00 and B costs $622.50, so B is cheaper.',
        'B, by $15.00': 'This leaves out B’s 10% discount (the order is over 150 units). Without it B would be $685.00; with it B is $622.50, cheaper than A’s $700.00 by $77.50.',
        'B, by $137.50': 'This leaves out B’s $60.00 shipping. $562.50 + $60.00 = $622.50, so B is cheaper by $77.50.',
    },
    'The four walls of a room 16 ft by 10 ft with 8-ft ceilings need 2 coats of paint. One gallon covers 350 sq ft, and paint costs $42 per gallon (whole gallons only). Ignoring doors and windows, what does the paint cost?': {
        '$84.00': '2 gallons cover only 700 sq ft, but two coats on 416 sq ft of wall need 832 sq ft. Buy 3 gallons: $126.00.',
        '$42.00': '1 gallon covers only 350 sq ft, but two coats on 416 sq ft of wall need 832 sq ft. Buy 3 gallons: $126.00.',
        '$99.84': 'This pays for 2.38 gallons, but paint comes in whole gallons. 832 sq ft ÷ 350 = 2.38, so buy 3 gallons: $126.00.',
    },
    'A company can lease a machine for $900 per month, or buy it for $9,000 and pay $250 per month for maintenance. After how many whole months does buying become cheaper than leasing?': {
        '10': 'This divides the price by the lease payment and ignores the $250.00 monthly maintenance. At 10 months, leasing costs $9,000.00 and buying costs $11,500.00, so leasing is still cheaper.',
        '13': 'At 13 months, leasing costs $11,700.00 and buying costs $12,250.00, so leasing is still cheaper.',
        '36': 'This divides the price by the maintenance cost. Compare lease and buy totals month by month. Buying is cheaper by month 36, but it is already cheaper at month 14 (lease $12,600.00, buy $12,500.00).',
    },
    'Working alone, the first of two crews can finish a job in 3 hours and the second in 12 hours. Working together at the same rates, how long will the job take?': {
        '7.5 hours': 'This averages the two times. Working together is faster than either one alone: 1/3 + 1/12 = 0.4167 job per hour, so 2.4 hours.',
        '15 hours': 'This adds the times, as if one worked after the other. Together they finish faster than either alone: 2.4 hours.',
        '9 hours': 'This subtracts the times. Add the rates instead: 1/3 + 1/12, so the job takes 2.4 hours.',
    },
    'A bed 24 ft by 15 ft needs mulch 3 inches deep. Bagged mulch is 3 cubic feet per bag at $3.50 a bag. Bulk mulch is $30 per cubic yard plus a $55 delivery fee (1 cubic yard = 27 cubic feet). Which option is cheaper, and by how much?': {
        'Bulk, by $50.00': 'The amount is right, but the side is wrong. Bags cost $105.00 and bulk costs $100.00 + $55.00 delivery = $155.00, so bags are cheaper.',
        'Bags, by $5.00': 'This leaves out the $55.00 delivery fee (bulk mulch alone is $100.00, $5.00 away from the $105.00 bag cost). With the fee, bulk costs $155.00, so bags win by $50.00.',
        'Bags, by $105.00': 'This counts the $55.00 delivery fee twice. Bags $105.00 vs. bulk $155.00: the difference is $50.00.',
    },
    'A lab must transfer 3 liters of solution into bottles that hold 8 fluid ounces each. How many bottles are needed? (1 liter ≈ 33.8 fluid ounces)': {
        '12': '12 bottles hold only 96 fl oz, less than the 101.4 fl oz of solution. 101.4 ÷ 8 = 12.67, so round up to 13.',
        '38': '38 bottles hold 304 fl oz, more than needed. 13 bottles (104 fl oz) already hold all 101.4 fl oz.',
        '15': '15 bottles hold 120 fl oz, more than needed. 13 bottles (104 fl oz) already hold all 101.4 fl oz.',
    },
    'Courier A charges $9.00 per package. Courier B charges $120 per day plus $3.25 per package. What is the smallest number of packages per day for which Courier B is cheaper?': {
        '20': 'At 20 packages, A costs $180.00 and B costs $185.00, so A is still cheaper.',
        '13': 'This divides the $120.00 daily fee by Courier A’s price and ignores B’s $3.25 per package. At 13 packages, A costs $117.00 and B costs $162.25, so A is still cheaper.',
        '37': 'This divides the $120.00 daily fee by Courier B’s $3.25 per package. Use the difference in per-package prices: $120.00 ÷ $5.75 = 20.87. B is cheaper at 37 packages, but it is already cheaper at 21 (A $189.00, B $188.25), which is the smallest number.',
    },
    'A cylindrical tank is 4 ft across and 5 ft tall. About how many gallons does it hold when full, to the nearest gallon? (V = π × r² × h, π ≈ 3.14, 1 cubic foot ≈ 7.48 gallons)': {
        '1,879 gallons': 'This uses the diameter (4 ft) as the radius. The radius is half: 2 ft, so V = 3.14 × 4 × 5 = 62.8 cu ft, about 470 gallons.',
        '63 gallons': 'This is the volume in cubic feet (62.8), not gallons. Multiply by 7.48: about 470 gallons.',
        '8 gallons': 'This divides by 7.48. Each cubic foot holds about 7.48 gallons, so multiply: 62.8 × 7.48 ≈ 470 gallons.',
    },
    'Supplier A: $3.00 per unit, free shipping. Supplier B: $2.80 per unit plus $75 shipping, with 8% off the unit cost on orders over 200 units. For 250 units, which supplier is cheaper and by how much?': {
        'A, by $31.00': 'The amount is right, but the side is wrong. A costs $750.00 and B costs $719.00, so B is cheaper.',
        'B, by $25.00': 'This leaves out B’s 8% discount (the order is over 200 units). Without it B would be $775.00; with it B is $719.00, cheaper than A’s $750.00 by $31.00.',
        'B, by $106.00': 'This leaves out B’s $75.00 shipping. $644.00 + $75.00 = $719.00, so B is cheaper by $31.00.',
    },
    'The four walls of a room 16 ft by 11 ft with 9-ft ceilings need 2 coats of paint. One gallon covers 400 sq ft, and paint costs $36 per gallon (whole gallons only). Ignoring doors and windows, what does the paint cost?': {
        '$72.00': '2 gallons cover only 800 sq ft, but two coats on 486 sq ft of wall need 972 sq ft. Buy 3 gallons: $108.00.',
        '$36.00': '1 gallon covers only 400 sq ft, but two coats on 486 sq ft of wall need 972 sq ft. Buy 3 gallons: $108.00.',
        '$87.48': 'This pays for 2.43 gallons, but paint comes in whole gallons. 972 sq ft ÷ 400 = 2.43, so buy 3 gallons: $108.00.',
    },
}
