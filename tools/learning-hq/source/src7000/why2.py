# Why each wrong choice is wrong, for bank2.py (Graphic Literacy). Reasons were computed from each graphic's own data and checked.
WHY = {
    'In the customer calls by day chart for Summit, what is the value for Thu?': {
        '120': '120 is the Mon bar. Find Thu on the axis labels; its bar reaches 125.',
        '100': '100 is the Tue bar. Find Thu on the axis labels; its bar reaches 125.',
        '115': '115 is the Wed bar. Find Thu on the axis labels; its bar reaches 125.',
    },
    'In the customer calls by day chart for Summit, which has the lowest value?': {
        'Mon': 'Mon is at 120, which is higher than Fri at 70.',
        'Tue': 'Tue is at 100, which is higher than Fri at 70.',
        'Wed': 'Wed is at 115, which is higher than Fri at 70.',
    },
    'In the customer calls by day chart for Summit, how many more calls does Thu show than Fri?': {
        '195': 'This adds the two bars (125 + 70). "How many more" means subtract: 125 − 70 = 55.',
        '125': '125 is the Thu bar by itself. Subtract the Fri bar: 125 − 70 = 55.',
        '5': '5 matches the gap between Mon and Wed, not Thu and Fri. Thu − Fri = 125 − 70 = 55.',
    },
    'In the customer calls by day chart for Summit, what is the total for all five bars?': {
        '545': 'This is 15 too high, an addition slip. 120 + 100 + 115 + 125 + 70 = 530.',
        '405': 'This leaves out the Thu bar (125). Add all five: 120 + 100 + 115 + 125 + 70 = 530.',
        '106': 'This is about the average (530 ÷ 5), not the total. Add all five bars: 530.',
    },
    'In the pallets received by day chart for Maple Avenue, what is the value for Wed?': {
        '44': '44 is the Mon bar. Find Wed on the axis labels; its bar reaches 51.',
        '22': '22 is the Tue bar. Find Wed on the axis labels; its bar reaches 51.',
        '52': '52 is the Thu bar. Find Wed on the axis labels; its bar reaches 51.',
    },
    'In the pallets received by day chart for Maple Avenue, which has the lowest value?': {
        'Mon': 'Mon is at 44, which is higher than Tue at 22.',
        'Wed': 'Wed is at 51, which is higher than Tue at 22.',
        'Thu': 'Thu is at 52, which is higher than Tue at 22.',
    },
    'In the pallets received by day chart for Maple Avenue, how many more pallets does Thu show than Tue?': {
        '74': 'This adds the two bars (52 + 22). "How many more" means subtract: 52 − 22 = 30.',
        '52': '52 is the Thu bar by itself. Subtract the Tue bar: 52 − 22 = 30.',
        '12': '12 matches the gap between Wed and Fri, not Thu and Tue. Thu − Tue = 52 − 22 = 30.',
    },
    'In the pallets received by day chart for Maple Avenue, what is the total for all five bars?': {
        '211': 'This is 3 too high, an addition slip. 44 + 22 + 51 + 52 + 39 = 208.',
        '157': 'This leaves out the Wed bar (51). Add all five: 44 + 22 + 51 + 52 + 39 = 208.',
        '42': 'This is about the average (208 ÷ 5), not the total. Add all five bars: 208.',
    },
    'In the patients seen by clinic hour chart for Lakeview, what is the value for 9 am?': {
        '29': '29 is the 8 am bar. Find 9 am on the axis labels; its bar reaches 16.',
        '22': '22 is the 10 am bar. Find 9 am on the axis labels; its bar reaches 16.',
        '13': '13 is the 11 am bar. Find 9 am on the axis labels; its bar reaches 16.',
    },
    'In the patients seen by clinic hour chart for Lakeview, which has the lowest value?': {
        '8 am': '8 am is at 29, which is higher than 11 am at 13.',
        '9 am': '9 am is at 16, which is higher than 11 am at 13.',
        '10 am': '10 am is at 22, which is higher than 11 am at 13.',
    },
    'In the patients seen by clinic hour chart for Lakeview, how many more patients does 8 am show than 11 am?': {
        '42': 'This adds the two bars (29 + 13). "How many more" means subtract: 29 − 13 = 16.',
        '29': '29 is the 8 am bar by itself. Subtract the 11 am bar: 29 − 13 = 16.',
        '3': '3 matches the gap between 9 am and 11 am, not 8 am and 11 am. 8 am − 11 am = 29 − 13 = 16.',
    },
    'In the patients seen by clinic hour chart for Lakeview, what is the total for all five bars?': {
        '100': 'This is 3 too high, an addition slip. 29 + 16 + 22 + 13 + 17 = 97.',
        '81': 'This leaves out the 9 am bar (16). Add all five: 29 + 16 + 22 + 13 + 17 = 97.',
        '19': 'This is about the average (97 ÷ 5), not the total. Add all five bars: 97.',
    },
    'In the online orders by region chart for Westfield, what is the value for North?': {
        '395': '395 is the South bar. Find North on the axis labels; its bar reaches 350.',
        '130': '130 is the East bar. Find North on the axis labels; its bar reaches 350.',
        '390': '390 is the West bar. Find North on the axis labels; its bar reaches 350.',
    },
    'In the online orders by region chart for Westfield, which has the lowest value?': {
        'North': 'North is at 350, which is higher than East at 130.',
        'South': 'South is at 395, which is higher than East at 130.',
        'West': 'West is at 390, which is higher than East at 130.',
    },
    'In the online orders by region chart for Westfield, how many more orders does South show than East?': {
        '525': 'This adds the two bars (395 + 130). "How many more" means subtract: 395 − 130 = 265.',
        '395': '395 is the South bar by itself. Subtract the East bar: 395 − 130 = 265.',
        '45': '45 matches the gap between South and North, not South and East. South − East = 395 − 130 = 265.',
    },
    'In the online orders by region chart for Westfield, what is the total for all five bars?': {
        '1,660': 'This is 15 too high, an addition slip. 350 + 395 + 130 + 390 + 380 = 1,645.',
        '1,295': 'This leaves out the North bar (350). Add all five: 350 + 395 + 130 + 390 + 380 = 1,645.',
        '329': 'This is about the average (1,645 ÷ 5), not the total. Add all five bars: 1,645.',
    },
    'In the work orders closed by technician chart for Pine Ridge, what is the value for Ali?': {
        '37': '37 is the Beth bar. Find Ali on the axis labels; its bar reaches 23.',
        '36': '36 is the Chen bar. Find Ali on the axis labels; its bar reaches 23.',
        '39': '39 is the Dora bar. Find Ali on the axis labels; its bar reaches 23.',
    },
    'In the work orders closed by technician chart for Pine Ridge, which has the lowest value?': {
        'Ali': 'Ali is at 23, which is higher than Ed at 14.',
        'Beth': 'Beth is at 37, which is higher than Ed at 14.',
        'Chen': 'Chen is at 36, which is higher than Ed at 14.',
    },
    'In the work orders closed by technician chart for Pine Ridge, how many more work orders does Dora show than Ed?': {
        '53': 'This adds the two bars (39 + 14). "How many more" means subtract: 39 − 14 = 25.',
        '39': '39 is the Dora bar by itself. Subtract the Ed bar: 39 − 14 = 25.',
        '22': '22 matches the gap between Chen and Ed, not Dora and Ed. Dora − Ed = 39 − 14 = 25.',
    },
    'In the work orders closed by technician chart for Pine Ridge, what is the total for all five bars?': {
        '152': 'This is 3 too high, an addition slip. 23 + 37 + 36 + 39 + 14 = 149.',
        '126': 'This leaves out the Ali bar (23). Add all five: 23 + 37 + 36 + 39 + 14 = 149.',
        '30': 'This is about the average (149 ÷ 5), not the total. Add all five bars: 149.',
    },
    'In the units sold by product chart for Northgate, what is the value for Model A?': {
        '90': '90 is the Model B bar. Find Model A on the axis labels; its bar reaches 185.',
        '135': '135 is the Model C bar. Find Model A on the axis labels; its bar reaches 185.',
        '120': '120 is the Model D bar. Find Model A on the axis labels; its bar reaches 185.',
    },
    'In the units sold by product chart for Northgate, which has the lowest value?': {
        'Model A': 'Model A is at 185, which is higher than Model E at 60.',
        'Model B': 'Model B is at 90, which is higher than Model E at 60.',
        'Model C': 'Model C is at 135, which is higher than Model E at 60.',
    },
    'In the units sold by product chart for Northgate, how many more units does Model A show than Model E?': {
        '245': 'This adds the two bars (185 + 60). "How many more" means subtract: 185 − 60 = 125.',
        '185': '185 is the Model A bar by itself. Subtract the Model E bar: 185 − 60 = 125.',
        '95': '95 matches the gap between Model A and Model B, not Model A and Model E. Model A − Model E = 185 − 60 = 125.',
    },
    'In the units sold by product chart for Northgate, what is the total for all five bars?': {
        '605': 'This is 15 too high, an addition slip. 185 + 90 + 135 + 120 + 60 = 590.',
        '405': 'This leaves out the Model A bar (185). Add all five: 185 + 90 + 135 + 120 + 60 = 590.',
        '118': 'This is about the average (590 ÷ 5), not the total. Add all five bars: 590.',
    },
    'In the overtime hours by department chart for Bayside, what is the value for Maintenance?': {
        '22': '22 is the Shipping bar. Find Maintenance on the axis labels; its bar reaches 27.',
        '43': '43 is the Receiving bar. Find Maintenance on the axis labels; its bar reaches 27.',
        '18': '18 is the Assembly bar. Find Maintenance on the axis labels; its bar reaches 27.',
    },
    'In the overtime hours by department chart for Bayside, which has the lowest value?': {
        'Shipping': 'Shipping is at 22, which is higher than Packing at 7.',
        'Receiving': 'Receiving is at 43, which is higher than Packing at 7.',
        'Assembly': 'Assembly is at 18, which is higher than Packing at 7.',
    },
    'In the overtime hours by department chart for Bayside, how many more hours does Receiving show than Packing?': {
        '50': 'This adds the two bars (43 + 7). "How many more" means subtract: 43 − 7 = 36.',
        '43': '43 is the Receiving bar by itself. Subtract the Packing bar: 43 − 7 = 36.',
        '4': '4 matches the gap between Shipping and Assembly, not Receiving and Packing. Receiving − Packing = 43 − 7 = 36.',
    },
    'In the overtime hours by department chart for Bayside, what is the total for all five bars?': {
        '120': 'This is 3 too high, an addition slip. 22 + 43 + 18 + 7 + 27 = 117.',
        '90': 'This leaves out the Maintenance bar (27). Add all five: 22 + 43 + 18 + 7 + 27 = 117.',
        '23': 'This is about the average (117 ÷ 5), not the total. Add all five bars: 117.',
    },
    'In the visitors by month chart for Fairview, what is the value for Jan?': {
        '715': '715 is the Feb bar. Find Jan on the axis labels; its bar reaches 860.',
        '550': '550 is the Mar bar. Find Jan on the axis labels; its bar reaches 860.',
        '470': '470 is the Apr bar. Find Jan on the axis labels; its bar reaches 860.',
    },
    'In the visitors by month chart for Fairview, which has the lowest value?': {
        'Jan': 'Jan is at 860, which is higher than Apr at 470.',
        'Feb': 'Feb is at 715, which is higher than Apr at 470.',
        'Mar': 'Mar is at 550, which is higher than Apr at 470.',
    },
    'In the visitors by month chart for Fairview, how many more visitors does Jan show than Apr?': {
        '1330': 'This adds the two bars (860 + 470). "How many more" means subtract: 860 − 470 = 390.',
        '860': '860 is the Jan bar by itself. Subtract the Apr bar: 860 − 470 = 390.',
        '105': '105 matches the gap between Feb and May, not Jan and Apr. Jan − Apr = 860 − 470 = 390.',
    },
    'In the visitors by month chart for Fairview, what is the total for all five bars?': {
        '3,220': 'This is 15 too high, an addition slip. 860 + 715 + 550 + 470 + 610 = 3,205.',
        '2,345': 'This leaves out the Jan bar (860). Add all five: 860 + 715 + 550 + 470 + 610 = 3,205.',
        '641': 'This is about the average (3,205 ÷ 5), not the total. Add all five bars: 3,205.',
    },
    'In the cleaning supply price list from Harbor, what is the price of floor cleaner?': {
        '$42.60': '$42.60 is the price in the Glass cleaner row. The Floor cleaner row shows $54.00.',
        '$38.40': '$38.40 is the price in the Hand soap row. The Floor cleaner row shows $54.00.',
        '$46.80': '$46.80 is the price in the Disinfectant wipes row. The Floor cleaner row shows $54.00.',
    },
    'Using the cleaning supply price list from Harbor, what do 3 of floor cleaner and 4 of disinfectant wipes cost in all?': {
        '$100.80': 'This adds one of each ($54.00 + $46.80) and ignores the quantities. 3 × $54.00 + 4 × $46.80 = $349.20.',
        '$356.40': 'This swaps the quantities (4 of floor cleaner and 3 of disinfectant wipes). 3 × $54.00 + 4 × $46.80 = $349.20.',
        '$403.20': 'This counts one extra pack of floor cleaner ($54.00). 3 × $54.00 = $162.00; 4 × $46.80 = $187.20; total $349.20.',
    },
    'Using the cleaning supply price list from Harbor, how many cases or packs of floor cleaner must be ordered to get at least 23 units?': {
        '5': '5 would give only 20 units, short of 23. Round up to 6.',
        '7': '7 gives 28 units, more than needed. 6 already gives 24, at least 23.',
        '23': '23 is the number of units, not cases. Each holds 4, so 23 ÷ 4 = 5.75; round up to 6.',
    },
    'In the cleaning supply price list from Harbor, which item has the lowest price per single unit?': {
        'Glass cleaner': 'Glass cleaner: $42.60 ÷ 12 = $3.55 each, more than Paper towels at $2.63 each.',
        'Floor cleaner': 'Floor cleaner: $54.00 ÷ 4 = $13.50 each, more than Paper towels at $2.63 each.',
        'Hand soap': 'Hand soap: $38.40 ÷ 8 = $4.80 each, more than Paper towels at $2.63 each.',
    },
    'In the office supply price list from Hillcrest, what is the price of copy paper?': {
        '$6.20': '$6.20 is the price in the Ballpoint pens row. The Copy paper row shows $8.75.',
        '$9.60': '$9.60 is the price in the Sticky notes row. The Copy paper row shows $8.75.',
        '$14.25': '$14.25 is the price in the File folders row. The Copy paper row shows $8.75.',
    },
    'Using the office supply price list from Hillcrest, what do 2 of copy paper and 2 of file folders cost in all?': {
        '$23.00': 'This adds one of each ($8.75 + $14.25) and ignores the quantities. 2 × $8.75 + 2 × $14.25 = $46.00.',
        '$54.75': 'This counts one extra pack of copy paper ($8.75). 2 × $8.75 = $17.50; 2 × $14.25 = $28.50; total $46.00.',
        '$35.00': 'This prices all 4 at the copy paper price ($8.75). 2 × $8.75 + 2 × $14.25 = $46.00.',
    },
    'Using the office supply price list from Hillcrest, how many cases or packs of file folders must be ordered to get at least 340 units?': {
        '3': '3 would give only 300 units, short of 340. Round up to 4.',
        '5': '5 gives 500 units, more than needed. 4 already gives 400, at least 340.',
        '340': '340 is the number of units, not cases. Each holds 100, so 340 ÷ 100 = 3.4; round up to 4.',
    },
    'In the office supply price list from Hillcrest, which item has the lowest price per single unit?': {
        'Copy paper': 'Copy paper: $8.75 ÷ 1 = $8.75 each, more than File folders at $0.14 each.',
        'Ballpoint pens': 'Ballpoint pens: $6.20 ÷ 12 = $0.52 each, more than File folders at $0.14 each.',
        'Sticky notes': 'Sticky notes: $9.60 ÷ 12 = $0.80 each, more than File folders at $0.14 each.',
    },
    'In the hardware price list from Brookfield, what is the price of drywall anchors?': {
        '$11.40': '$11.40 is the price in the Wood screws row. The Drywall anchors row shows $7.80.',
        '$23.50': '$23.50 is the price in the Hex bolts row. The Drywall anchors row shows $7.80.',
        '$4.60': '$4.60 is the price in the Washers row. The Drywall anchors row shows $7.80.',
    },
    'Using the hardware price list from Brookfield, what do 6 of drywall anchors and 4 of washers cost in all?': {
        '$12.40': 'This adds one of each ($7.80 + $4.60) and ignores the quantities. 6 × $7.80 + 4 × $4.60 = $65.20.',
        '$58.80': 'This swaps the quantities (4 of drywall anchors and 6 of washers). 6 × $7.80 + 4 × $4.60 = $65.20.',
        '$73.00': 'This counts one extra pack of drywall anchors ($7.80). 6 × $7.80 = $46.80; 4 × $4.60 = $18.40; total $65.20.',
    },
    'Using the hardware price list from Brookfield, how many cases or packs of drywall anchors must be ordered to get at least 252 units?': {
        '5': '5 would give only 250 units, short of 252. Round up to 6.',
        '7': '7 gives 350 units, more than needed. 6 already gives 300, at least 252.',
        '252': '252 is the number of units, not cases. Each holds 50, so 252 ÷ 50 = 5.04; round up to 6.',
    },
    'In the hardware price list from Brookfield, which item has the lowest price per single unit?': {
        'Wood screws': 'Wood screws: $11.40 ÷ 100 = $0.11 each, more than Washers at $0.05 each.',
        'Drywall anchors': 'Drywall anchors: $7.80 ÷ 50 = $0.16 each, more than Washers at $0.05 each.',
        'Hex bolts': 'Hex bolts: $23.50 ÷ 25 = $0.94 each, more than Washers at $0.05 each.',
    },
    'In the food service order guide from Eastside, what is the price of plastic forks?': {
        '$27.60': '$27.60 is the price in the Burger buns row. The Plastic forks row shows $18.00.',
        '$44.00': '$44.00 is the price in the Paper cups 16 oz row. The Plastic forks row shows $18.00.',
        '$32.40': '$32.40 is the price in the Napkins row. The Plastic forks row shows $18.00.',
    },
    'Using the food service order guide from Eastside, what do 5 of plastic forks and 5 of takeout boxes cost in all?': {
        '$76.50': 'This adds one of each ($18.00 + $58.50) and ignores the quantities. 5 × $18.00 + 5 × $58.50 = $382.50.',
        '$400.50': 'This counts one extra pack of plastic forks ($18.00). 5 × $18.00 = $90.00; 5 × $58.50 = $292.50; total $382.50.',
        '$180.00': 'This prices all 10 at the plastic forks price ($18.00). 5 × $18.00 + 5 × $58.50 = $382.50.',
    },
    'Using the food service order guide from Eastside, how many cases or packs of takeout boxes must be ordered to get at least 33 units?': {
        '3': '3 would give only 30 units, short of 33. Round up to 4.',
        '5': '5 gives 50 units, more than needed. 4 already gives 40, at least 33.',
        '33': '33 is the number of units, not cases. Each holds 10, so 33 ÷ 10 = 3.3; round up to 4.',
    },
    'In the food service order guide from Eastside, which item has the lowest price per single unit?': {
        'Burger buns': 'Burger buns: $27.60 ÷ 12 = $2.30 each, more than Napkins at $1.35 each.',
        'Paper cups 16 oz': 'Paper cups 16 oz: $44.00 ÷ 20 = $2.20 each, more than Napkins at $1.35 each.',
        'Takeout boxes': 'Takeout boxes: $58.50 ÷ 10 = $5.85 each, more than Napkins at $1.35 each.',
    },
    "In the units produced by line graph for Cedar Park, what is Line B's value in Apr?": {
        '372': "372 is the Line A bar in Apr. Use the legend to pick Line B's bar: 470.",
        '343': "343 is Line B's value in Jan, not Line B's value in Apr (470).",
        '464': "464 is Line B's value in Feb, not Line B's value in Apr (470).",
    },
    'In the units produced by line graph for Cedar Park, in which period was Line B highest?': {
        'Jan': 'Line B was at 343 in Jan, below its high of 470 in Apr.',
        'Feb': 'Line B was at 464 in Feb, below its high of 470 in Apr.',
        'Mar': 'Line B was at 377 in Mar, below its high of 470 in Apr.',
    },
    'In the units produced by line graph for Cedar Park, in which period was the gap between Line A and Line B largest?': {
        'Jan': 'The gap in Jan is only 65 (408 vs. 343). The largest gap is 138 in Feb.',
        'Mar': 'The gap in Mar is only 62 (315 vs. 377). The largest gap is 138 in Feb.',
        'Apr': 'The gap in Apr is only 98 (372 vs. 470). The largest gap is 138 in Feb.',
    },
    'In the units produced by line graph for Cedar Park, how much greater is the four-period total for Line B than for Line A?': {
        '3075': 'This adds the two totals (1,654 + 1,421). "How much greater" means subtract: 1,654 − 1,421 = 233.',
        '1654': "1654 is Line B's total by itself. Subtract Line A's total (1,421): 233.",
        '66': 'This does not match the totals. Line B: 1,654; Line A: 1,421; difference 233.',
    },
    "In the sales by store graph for Oak Street, what is Store 2's value in Q2?": {
        '118': "118 is the Store 1 bar in Q2. Use the legend to pick Store 2's bar: 45.",
        '46': "46 is Store 2's value in Q1, not Store 2's value in Q2 (45).",
        '47': "47 is Store 2's value in Q3, not Store 2's value in Q2 (45).",
    },
    'In the sales by store graph for Oak Street, in which period was Store 2 highest?': {
        'Q1': 'Store 2 was at 46 in Q1, below its high of 62 in Q4.',
        'Q2': 'Store 2 was at 45 in Q2, below its high of 62 in Q4.',
        'Q3': 'Store 2 was at 47 in Q3, below its high of 62 in Q4.',
    },
    'In the sales by store graph for Oak Street, in which period was the gap between Store 1 and Store 2 largest?': {
        'Q1': 'The gap in Q1 is only 39 (85 vs. 46). The largest gap is 73 in Q2.',
        'Q3': 'The gap in Q3 is only 1 (48 vs. 47). The largest gap is 73 in Q2.',
        'Q4': 'The gap in Q4 is only 16 (78 vs. 62). The largest gap is 73 in Q2.',
    },
    'In the sales by store graph for Oak Street, how much greater is the four-period total for Store 1 than for Store 2?': {
        '529': 'This adds the two totals (329 + 200). "How much greater" means subtract: 329 − 200 = 129.',
        '329': "329 is Store 1's total by itself. Subtract Store 2's total (200): 129.",
        '40': 'This does not match the totals. Store 1: 329; Store 2: 200; difference 129.',
    },
    "In the applications received graph for Granite City, what is Night shift's value in Week 4?": {
        '39': "39 is the Day shift bar in Week 4. Use the legend to pick Night shift's bar: 49.",
        '21': "21 is Night shift's value in Week 1, not Night shift's value in Week 4 (49).",
        '27': "27 is Night shift's value in Week 2, not Night shift's value in Week 4 (49).",
    },
    'In the applications received graph for Granite City, in which period was Night shift highest?': {
        'Week 1': 'Night shift was at 21 in Week 1, below its high of 49 in Week 4.',
        'Week 2': 'Night shift was at 27 in Week 2, below its high of 49 in Week 4.',
        'Week 3': 'Night shift was at 43 in Week 3, below its high of 49 in Week 4.',
    },
    'In the applications received graph for Granite City, in which period was the gap between Day shift and Night shift largest?': {
        'Week 1': 'The gap in Week 1 is only 20 (41 vs. 21). The largest gap is 31 in Week 2.',
        'Week 3': 'The gap in Week 3 is only 18 (25 vs. 43). The largest gap is 31 in Week 2.',
        'Week 4': 'The gap in Week 4 is only 10 (39 vs. 49). The largest gap is 31 in Week 2.',
    },
    'In the applications received graph for Granite City, how much greater is the four-period total for Day shift than for Night shift?': {
        '303': 'This adds the two totals (163 + 140). "How much greater" means subtract: 163 − 140 = 23.',
        '163': "163 is Day shift's total by itself. Subtract Night shift's total (140): 23.",
        '21': 'This does not match the totals. Day shift: 163; Night shift: 140; difference 23.',
    },
    "In the shipments by carrier graph for Riverside, what is Carrier Y's value in Thu?": {
        '40': "40 is the Carrier X bar in Thu. Use the legend to pick Carrier Y's bar: 50.",
        '38': "38 is Carrier Y's value in Mon, not Carrier Y's value in Thu (50).",
        '89': "89 is Carrier Y's value in Tue, not Carrier Y's value in Thu (50).",
    },
    'In the shipments by carrier graph for Riverside, in which period was Carrier Y highest?': {
        'Mon': 'Carrier Y was at 38 in Mon, below its high of 89 in Tue.',
        'Wed': 'Carrier Y was at 86 in Wed, below its high of 89 in Tue.',
        'Thu': 'Carrier Y was at 50 in Thu, below its high of 89 in Tue.',
    },
    'In the shipments by carrier graph for Riverside, in which period was the gap between Carrier X and Carrier Y largest?': {
        'Mon': 'The gap in Mon is only 35 (73 vs. 38). The largest gap is 63 in Wed.',
        'Tue': 'The gap in Tue is only 22 (67 vs. 89). The largest gap is 63 in Wed.',
        'Thu': 'The gap in Thu is only 10 (40 vs. 50). The largest gap is 63 in Wed.',
    },
    'In the shipments by carrier graph for Riverside, how much greater is the four-period total for Carrier Y than for Carrier X?': {
        '466': 'This adds the two totals (263 + 203). "How much greater" means subtract: 263 − 203 = 60.',
        '263': "263 is Carrier Y's total by itself. Subtract Carrier X's total (203): 60.",
        '36': 'This does not match the totals. Carrier Y: 263; Carrier X: 203; difference 60.',
    },
    "In the energy use by building graph for Summit, what is Building 2's value in Aug?": {
        '50': "50 is the Building 1 bar in Aug. Use the legend to pick Building 2's bar: 85.",
        '88': "88 is Building 2's value in Jun, not Building 2's value in Aug (85).",
        '38': "38 is Building 2's value in Jul, not Building 2's value in Aug (85).",
    },
    'In the energy use by building graph for Summit, in which period was Building 2 highest?': {
        'Jul': 'Building 2 was at 38 in Jul, below its high of 88 in Jun.',
        'Aug': 'Building 2 was at 85 in Aug, below its high of 88 in Jun.',
        'Sep': 'Building 2 was at 32 in Sep, below its high of 88 in Jun.',
    },
    'In the energy use by building graph for Summit, in which period was the gap between Building 1 and Building 2 largest?': {
        'Jun': 'The gap in Jun is only 39 (49 vs. 88). The largest gap is 51 in Jul.',
        'Aug': 'The gap in Aug is only 35 (50 vs. 85). The largest gap is 51 in Jul.',
        'Sep': 'The gap in Sep is only 28 (60 vs. 32). The largest gap is 51 in Jul.',
    },
    'In the energy use by building graph for Summit, how much greater is the four-period total for Building 1 than for Building 2?': {
        '491': 'This adds the two totals (248 + 243). "How much greater" means subtract: 248 − 243 = 5.',
        '248': "248 is Building 1's total by itself. Subtract Building 2's total (243): 5.",
        '40': 'This does not match the totals. Building 1: 248; Building 2: 243; difference 5.',
    },
    'In the average wait time at the service desk graph for Maple Avenue, what is the value at 11 am?': {
        '7': '7 is the point at 8 am. The point at 11 am is at 9.',
        '18': '18 is the point at 9 am. The point at 11 am is at 9.',
        '3': '3 is the point at 10 am. The point at 11 am is at 9.',
    },
    'In the average wait time at the service desk graph for Maple Avenue, between which two consecutive points was the largest increase?': {
        '9 am to 10 am': 'From 9 am to 10 am the value fell by 15. The largest increase is 8 am to 9 am (+11).',
        '10 am to 11 am': 'From 10 am to 11 am the value rose by 6. The largest increase is 8 am to 9 am (+11).',
        '11 am to 12 pm': 'From 11 am to 12 pm the value rose by 7. The largest increase is 8 am to 9 am (+11).',
    },
    'In the average wait time at the service desk graph for Maple Avenue, by about what percent did the value change from 8 am to 1 pm?': {
        'fell about 214%': 'The size is right, but the direction is wrong. The value went from 7 to 22, so it rose.',
        'rose about 15%': '15 is the change in the value (7 to 22), not the percent. 15 ÷ 7 ≈ 214.3%.',
        'rose about 68%': 'This divides by the ending value (22). Percent change divides by the starting value: 15 ÷ 7 ≈ 214.3%.',
    },
    'Which statement is supported by the average wait time at the service desk graph for Maple Avenue?': {
        'The highest value was at 10 am': 'The point at 10 am is 3, below the high of 22 at 1 pm.',
        'The value fell from 8 am to 1 pm': 'The value went from 7 at 8 am to 22 at 1 pm, so it rose, not fell.',
        'The value changed by the same amount every period': 'The changes from point to point differ (+11, -15, +6, +7, +6), so the line is not straight.',
    },
    'In the monthly fuel cost for the fleet graph for Lakeview, what is the value at May?': {
        '57': '57 is the point at Jan. The point at May is at 60.',
        '68': '68 is the point at Feb. The point at May is at 60.',
        '51': '51 is the point at Mar. The point at May is at 60.',
    },
    'In the monthly fuel cost for the fleet graph for Lakeview, between which two consecutive points was the largest increase?': {
        'Jan to Feb': 'From Jan to Feb the value rose by 11. The largest increase is May to Jun (+33).',
        'Feb to Mar': 'From Feb to Mar the value fell by 17. The largest increase is May to Jun (+33).',
        'Mar to Apr': 'From Mar to Apr the value rose by 2. The largest increase is May to Jun (+33).',
    },
    'In the monthly fuel cost for the fleet graph for Lakeview, by about what percent did the value change from Jan to Jun?': {
        'fell about 63%': 'The size is right, but the direction is wrong. The value went from 57 to 93, so it rose.',
        'rose about 36%': '36 is the change in the value (57 to 93), not the percent. 36 ÷ 57 ≈ 63.2%.',
        'rose about 39%': 'This divides by the ending value (93). Percent change divides by the starting value: 36 ÷ 57 ≈ 63.2%.',
    },
    'Which statement is supported by the monthly fuel cost for the fleet graph for Lakeview?': {
        'The highest value was at Mar': 'The point at Mar is 51, below the high of 93 at Jun.',
        'The value fell from Jan to Jun': 'The value went from 57 at Jan to 93 at Jun, so it rose, not fell.',
        'The value changed by the same amount every period': 'The changes from point to point differ (+11, -17, +2, +7, +33), so the line is not straight.',
    },
    'In the weekly first-pass yield graph for Westfield, what is the value at Wk 4?': {
        '99': '99 is the point at Wk 1. The point at Wk 4 is at 87.',
        '90': '90 is the point at Wk 2. The point at Wk 4 is at 87.',
        '82': '82 is the point at Wk 3. The point at Wk 4 is at 87.',
    },
    'In the weekly first-pass yield graph for Westfield, between which two consecutive points was the largest increase?': {
        'Wk 1 to Wk 2': 'From Wk 1 to Wk 2 the value fell by 9. The largest increase is Wk 5 to Wk 6 (+10).',
        'Wk 2 to Wk 3': 'From Wk 2 to Wk 3 the value fell by 8. The largest increase is Wk 5 to Wk 6 (+10).',
        'Wk 3 to Wk 4': 'From Wk 3 to Wk 4 the value rose by 5. The largest increase is Wk 5 to Wk 6 (+10).',
    },
    'In the weekly first-pass yield graph for Westfield, by about what percent did the value change from Wk 1 to Wk 6?': {
        'rose about 6%': 'The size is right, but the direction is wrong. The value went from 99 to 93, so it fell.',
        'fell about 9%': 'This does not match the graph. From 99 to 93 is a change of -6, and 6 ÷ 99 ≈ 6.1%, so it fell about 6%.',
        'fell about 16%': 'This does not match the graph. From 99 to 93 is a change of -6, and 6 ÷ 99 ≈ 6.1%, so it fell about 6%.',
    },
    'Which statement is supported by the weekly first-pass yield graph for Westfield?': {
        'The highest value was at Wk 3': 'The point at Wk 3 is 82, below the high of 99 at Wk 1.',
        'The value rose from Wk 1 to Wk 6': 'The value went from 99 at Wk 1 to 93 at Wk 6, so it fell, not rose.',
        'The value changed by the same amount every period': 'The changes from point to point differ (-9, -8, +5, -4, +10), so the line is not straight.',
    },
    'In the website visits per day graph for Pine Ridge, what is the value at Sat?': {
        '19': '19 is the point at Mon. The point at Sat is at 54.',
        '14': '14 is the point at Tue. The point at Sat is at 54.',
        '23': '23 is the point at Wed. The point at Sat is at 54.',
    },
    'In the website visits per day graph for Pine Ridge, between which two consecutive points was the largest increase?': {
        'Mon to Tue': 'From Mon to Tue the value fell by 5. The largest increase is Wed to Thu (+27).',
        'Tue to Wed': 'From Tue to Wed the value rose by 9. The largest increase is Wed to Thu (+27).',
        'Thu to Fri': 'From Thu to Fri the value rose by 1. The largest increase is Wed to Thu (+27).',
    },
    'In the website visits per day graph for Pine Ridge, by about what percent did the value change from Mon to Sat?': {
        'fell about 184%': 'The size is right, but the direction is wrong. The value went from 19 to 54, so it rose.',
        'rose about 35%': '35 is the change in the value (19 to 54), not the percent. 35 ÷ 19 ≈ 184.2%.',
        'rose about 65%': 'This divides by the ending value (54). Percent change divides by the starting value: 35 ÷ 19 ≈ 184.2%.',
    },
    'Which statement is supported by the website visits per day graph for Pine Ridge?': {
        'The highest value was at Tue': 'The point at Tue is 14, below the high of 54 at Sat.',
        'The value fell from Mon to Sat': 'The value went from 19 at Mon to 54 at Sat, so it rose, not fell.',
        'The value changed by the same amount every period': 'The changes from point to point differ (-5, +9, +27, +1, +3), so the line is not straight.',
    },
    'In the warehouse temperature graph for Northgate, what is the value at 10 am?': {
        '81': '81 is the point at 6 am. The point at 10 am is at 64.',
        '69': '69 is the point at 8 am. The point at 10 am is at 64.',
        '58': '58 is the point at 12 pm. The point at 10 am is at 64.',
    },
    'In the warehouse temperature graph for Northgate, between which two consecutive points was the largest increase?': {
        '6 am to 8 am': 'From 6 am to 8 am the value fell by 12. The largest increase is 2 pm to 4 pm (+20).',
        '8 am to 10 am': 'From 8 am to 10 am the value fell by 5. The largest increase is 2 pm to 4 pm (+20).',
        '10 am to 12 pm': 'From 10 am to 12 pm the value fell by 6. The largest increase is 2 pm to 4 pm (+20).',
    },
    'In the warehouse temperature graph for Northgate, by about what percent did the value change from 6 am to 4 pm?': {
        'rose about 1%': 'The size is right, but the direction is wrong. The value went from 81 to 80, so it fell.',
        'fell about 4%': 'This does not match the graph. From 81 to 80 is a change of -1, and 1 ÷ 81 ≈ 1.2%, so it fell about 1%.',
        'fell about 11%': 'This does not match the graph. From 81 to 80 is a change of -1, and 1 ÷ 81 ≈ 1.2%, so it fell about 1%.',
    },
    'Which statement is supported by the warehouse temperature graph for Northgate?': {
        'The highest value was at 12 pm': 'The point at 12 pm is 58, below the high of 81 at 6 am.',
        'The value rose from 6 am to 4 pm': 'The value went from 81 at 6 am to 80 at 4 pm, so it fell, not rose.',
        'The value changed by the same amount every period': 'The changes from point to point differ (-12, -5, -6, +2, +20), so the line is not straight.',
    },
    'In the open help desk tickets graph for Bayside, what is the value at Thu?': {
        '40': '40 is the point at Mon. The point at Thu is at 59.',
        '25': '25 is the point at Tue. The point at Thu is at 59.',
        '56': '56 is the point at Wed. The point at Thu is at 59.',
    },
    'In the open help desk tickets graph for Bayside, between which two consecutive points was the largest increase?': {
        'Mon to Tue': 'From Mon to Tue the value fell by 15. The largest increase is Tue to Wed (+31).',
        'Wed to Thu': 'From Wed to Thu the value rose by 3. The largest increase is Tue to Wed (+31).',
        'Thu to Fri': 'From Thu to Fri the value rose by 1. The largest increase is Tue to Wed (+31).',
    },
    'In the open help desk tickets graph for Bayside, by about what percent did the value change from Mon to Mon 2?': {
        'fell about 5%': 'The size is right, but the direction is wrong. The value went from 40 to 42, so it rose.',
        'rose about 2%': '2 is the change in the value (40 to 42), not the percent. 2 ÷ 40 ≈ 5%.',
        'rose about 8%': 'This does not match the graph. From 40 to 42 is a change of 2, and 2 ÷ 40 ≈ 5%, so it rose about 5%.',
    },
    'Which statement is supported by the open help desk tickets graph for Bayside?': {
        'The highest value was at Tue': 'The point at Tue is 25, below the high of 60 at Fri.',
        'The value fell from Mon to Mon 2': 'The value went from 40 at Mon to 42 at Mon 2, so it rose, not fell.',
        'The value changed by the same amount every period': 'The changes from point to point differ (-15, +31, +3, +1, -18), so the line is not straight.',
    },
    'In the monthly budget chart for Fairview, what percent is Rent?': {
        '40%': '40% is the Payroll slice. The Rent slice is labeled 15%.',
        '10%': '10% is the Inventory slice. The Rent slice is labeled 15%.',
        '5%': '5% is the Utilities slice. The Rent slice is labeled 15%.',
    },
    'In the monthly budget chart for Fairview, how much is Rent in actual dollars?': {
        '$9,000': 'This is the amount for Other (30%), not Rent. 15% of $30,000 = $4,500.',
        '$15': 'This uses the percent (15) as the amount. 15% of $30,000 = $4,500.',
        '$25,500': 'This is everything except Rent ($30,000 − $4,500). 15% of $30,000 = $4,500.',
    },
    'In the monthly budget chart for Fairview, what percent do Rent and Other make up together?': {
        '55%': 'This is the rest of the chart (100% − 45%). Rent 15% + Other 30% = 45%.',
        '15%': 'This is Rent alone. Add both slices: 15% + 30% = 45%.',
        '50%': 'This does not match the slices. Rent 15% + Other 30% = 45%.',
    },
    'In the monthly budget chart for Fairview, how much more is Payroll than Utilities, in dollars?': {
        '$35': 'This is the difference in percent (40% − 5% = 35%), not in dollars. 35% of $30,000 = $10,500.',
        '$12,000': '$12,000 is the full amount for Payroll. Subtract the amount for Utilities ($1,500): $10,500.',
        '$13,500': 'This adds the two slices (40% + 5%). "How much more" means subtract: 40% − 5% = 35%, which is $10,500.',
    },
    'In the causes of shipping delays chart for Harbor, what percent is Wrong address?': {
        '40%': '40% is the Weather slice. The Wrong address slice is labeled 10%.',
        '30%': '30% is the Missing paperwork slice. The Wrong address slice is labeled 10%.',
        '15%': '15% is the Carrier delay slice. The Wrong address slice is labeled 10%.',
    },
    'In the causes of shipping delays chart for Harbor, how much is Wrong address in actual delays?': {
        '60 delays': 'This is the amount for Missing paperwork (30%), not Wrong address. 10% of 200 delays = 20 delays.',
        '10 delays': 'This uses the percent (10) as the amount. 10% of 200 delays = 20 delays.',
        '180 delays': 'This is everything except Wrong address (200 delays − 20 delays). 10% of 200 delays = 20 delays.',
    },
    'In the causes of shipping delays chart for Harbor, what percent do Wrong address and Missing paperwork make up together?': {
        '60%': 'This is the rest of the chart (100% − 40%). Wrong address 10% + Missing paperwork 30% = 40%.',
        '20%': 'This does not match the slices. Wrong address 10% + Missing paperwork 30% = 40%.',
        '45%': 'This does not match the slices. Wrong address 10% + Missing paperwork 30% = 40%.',
    },
    'In the causes of shipping delays chart for Harbor, how much more is Weather than Wrong address, in delays?': {
        '30 delays': 'This is the difference in percent (40% − 10% = 30%), not in delays. 30% of 200 delays = 60 delays.',
        '80 delays': '80 delays is the full amount for Weather. Subtract the amount for Wrong address (20 delays): 60 delays.',
        '100 delays': 'This adds the two slices (40% + 10%). "How much more" means subtract: 40% − 10% = 30%, which is 60 delays.',
    },
    'In the time spent on tasks in a 40-hour week chart for Hillcrest, what percent is Customer calls?': {
        '25%': '25% is the Email slice. The Customer calls slice is labeled 45%.',
        '15%': '15% is the Meetings slice. The Customer calls slice is labeled 45%.',
        '5%': '5% is the Data entry slice. The Customer calls slice is labeled 45%.',
    },
    'In the time spent on tasks in a 40-hour week chart for Hillcrest, how much is Customer calls in actual hours?': {
        '6 hours': 'This is the amount for Meetings (15%), not Customer calls. 45% of 40 hours = 18 hours.',
        '45 hours': 'This uses the percent (45) as the amount. 45% of 40 hours = 18 hours.',
        '22 hours': 'This is everything except Customer calls (40 hours − 18 hours). 45% of 40 hours = 18 hours.',
    },
    'In the time spent on tasks in a 40-hour week chart for Hillcrest, what percent do Customer calls and Meetings make up together?': {
        '40%': 'This is the rest of the chart (100% − 60%). Customer calls 45% + Meetings 15% = 60%.',
        '30%': 'This does not match the slices. Customer calls 45% + Meetings 15% = 60%.',
        '65%': 'This does not match the slices. Customer calls 45% + Meetings 15% = 60%.',
    },
    'In the time spent on tasks in a 40-hour week chart for Hillcrest, how much more is Customer calls than Data entry, in hours?': {
        '40 hours': 'This is the difference in percent (45% − 5% = 40%), not in hours. 40% of 40 hours = 16 hours.',
        '18 hours': '18 hours is the full amount for Customer calls. Subtract the amount for Data entry (2 hours): 16 hours.',
        '20 hours': 'This adds the two slices (45% + 5%). "How much more" means subtract: 45% − 5% = 40%, which is 16 hours.',
    },
    'In the injury types reported chart for Brookfield, what percent is Other?': {
        '35%': '35% is the Strains slice. The Other slice is labeled 10%.',
        '30%': '30% is the Cuts slice. The Other slice is labeled 10%.',
        '20%': '20% is the Slips and falls slice. The Other slice is labeled 10%.',
    },
    'In the injury types reported chart for Brookfield, how much is Other in actual reports?': {
        '32 reports': 'This is the amount for Slips and falls (20%), not Other. 10% of 160 reports = 16 reports.',
        '10 reports': 'This uses the percent (10) as the amount. 10% of 160 reports = 16 reports.',
        '144 reports': 'This is everything except Other (160 reports − 16 reports). 10% of 160 reports = 16 reports.',
    },
    'In the injury types reported chart for Brookfield, what percent do Other and Slips and falls make up together?': {
        '70%': 'This is the rest of the chart (100% − 30%). Other 10% + Slips and falls 20% = 30%.',
        '10%': 'This is Other alone. Add both slices: 10% + 20% = 30%.',
        '35%': 'This does not match the slices. Other 10% + Slips and falls 20% = 30%.',
    },
    'In the injury types reported chart for Brookfield, how much more is Strains than Burns, in reports?': {
        '30 reports': 'This is the difference in percent (35% − 5% = 30%), not in reports. 30% of 160 reports = 48 reports.',
        '56 reports': '56 reports is the full amount for Strains. Subtract the amount for Burns (8 reports): 48 reports.',
        '64 reports': 'This adds the two slices (35% + 5%). "How much more" means subtract: 35% − 5% = 30%, which is 48 reports.',
    },
    'In the sources of revenue chart for Eastside, what percent is Product sales?': {
        '15%': '15% is the Service plans slice. The Product sales slice is labeled 40%.',
        '10%': '10% is the Repairs slice. The Product sales slice is labeled 40%.',
        '5%': '5% is the Training fees slice. The Product sales slice is labeled 40%.',
    },
    'In the sources of revenue chart for Eastside, how much is Product sales in actual dollars?': {
        '$7,500': 'This is the amount for Service plans (15%), not Product sales. 40% of $50,000 = $20,000.',
        '$40': 'This uses the percent (40) as the amount. 40% of $50,000 = $20,000.',
        '$30,000': 'This is everything except Product sales ($50,000 − $20,000). 40% of $50,000 = $20,000.',
    },
    'In the sources of revenue chart for Eastside, what percent do Product sales and Service plans make up together?': {
        '45%': 'This is the rest of the chart (100% − 55%). Product sales 40% + Service plans 15% = 55%.',
        '25%': 'This does not match the slices. Product sales 40% + Service plans 15% = 55%.',
        '60%': 'This does not match the slices. Product sales 40% + Service plans 15% = 55%.',
    },
    'In the sources of revenue chart for Eastside, how much more is Product sales than Training fees, in dollars?': {
        '$35': 'This is the difference in percent (40% − 5% = 35%), not in dollars. 35% of $50,000 = $17,500.',
        '$20,000': '$20,000 is the full amount for Product sales. Subtract the amount for Training fees ($2,500): $17,500.',
        '$22,500': 'This adds the two slices (40% + 5%). "How much more" means subtract: 40% − 5% = 35%, which is $17,500.',
    },
    'In the supplier comparison for Cedar Park, which suppliers meet every condition in the note?': {
        'Bay Supply, Delta Parts': 'Bay Supply has a minimum of 100 cases, more than the 45 ordered. Delta Parts takes 6 days (limit 4). It also leaves out North Co. and Keystone, which both pass every check.',
        'North Co., Bay Supply, Keystone': 'Bay Supply has a minimum of 100 cases, more than the 45 ordered.',
        'North Co., Bay Supply, Delta Parts, Keystone': 'Bay Supply has a minimum of 100 cases, more than the 45 ordered. Delta Parts takes 6 days (limit 4).',
    },
    'In the supplier comparison for Cedar Park, what is the total cost of the order from the best choice that meets every condition?': {
        '$1,824.75': 'This is the cost from Bay Supply, which is cheaper but fails the note: it has a minimum of 100 cases, more than the 45 ordered.',
        '$3,755.25': 'This is the cost from Keystone, which qualifies but costs more per case ($83.45 vs. $61.10).',
        '$61.10': '$61.10 is the price per case, not the order total. 45 × $61.10 = $2,749.50.',
    },
    'In the supplier comparison for Cedar Park, why is Delta Parts ruled out?': {
        'Because its price is too high': 'Price is not one of the conditions in the note. Delta Parts is ruled out because it takes 6 days (limit 4).',
        'Because it is the newest supplier': 'The table says nothing about how new a supplier is. Delta Parts is ruled out because it takes 6 days (limit 4).',
        'Because its minimum is too low': 'A low minimum never rules a choice out; only a minimum above the order size does. Delta Parts takes 6 days (limit 4).',
    },
    "In the supplier comparison for Cedar Park, how much would choosing Keystone instead of North Co. add to the order's cost?": {
        '$22.35': '$22.35 is the difference per case. Multiply by the 45 cases: $1,005.75.',
        '$3,755.25': '$3,755.25 is the full cost from Keystone, not the extra amount. $3,755.25 − $2,749.50 = $1,005.75.',
        '$6,504.75': 'This adds the two order totals ($3,755.25 + $2,749.50). The extra cost is the difference: $1,005.75.',
    },
    'In the contractor bids for Oak Street, which contractors meet every condition in the note?': {
        'Brightline, Corner Crew': 'Brightline takes 7 days (limit 3) and has a customer rating of 90% (needs 95%). It also leaves out Allied Build, which passes every check.',
        'Allied Build, Corner Crew, Evergreen': 'Evergreen has a minimum of 20 hours, more than the 16 ordered.',
        'Corner Crew': 'It leaves out Allied Build, which passes every check.',
    },
    'In the contractor bids for Oak Street, what is the total cost of the order from the best choice that meets every condition?': {
        '$1,184.00': 'This is the cost from Brightline, which is cheaper but fails the note: it takes 7 days (limit 3) and has a customer rating of 90% (needs 95%).',
        '$1,416.00': 'This is the cost from Allied Build, which qualifies but costs more per hour ($88.50 vs. $74.50).',
        '$74.50': '$74.50 is the price per hour, not the order total. 16 × $74.50 = $1,192.00.',
    },
    'In the contractor bids for Oak Street, why is Dynamo ruled out?': {
        'Because its price is too high': 'Price is not one of the conditions in the note. Dynamo is ruled out because it takes 7 days (limit 3) and has a customer rating of 94% (needs 95%) and has a minimum of 20 hours, more than the 16 ordered.',
        'Because it is the newest contractor': 'The table says nothing about how new a contractor is. Dynamo is ruled out because it takes 7 days (limit 3) and has a customer rating of 94% (needs 95%) and has a minimum of 20 hours, more than the 16 ordered.',
        'Because its minimum is too low': 'A low minimum never rules a choice out; only a minimum above the order size does. Dynamo takes 7 days (limit 3) and has a customer rating of 94% (needs 95%) and has a minimum of 20 hours, more than the 16 ordered.',
    },
    "In the contractor bids for Oak Street, how much would choosing Allied Build instead of Corner Crew add to the order's cost?": {
        '$14.00': '$14.00 is the difference per hour. Multiply by the 16 hours: $224.00.',
        '$1,416.00': '$1,416.00 is the full cost from Allied Build, not the extra amount. $1,416.00 − $1,192.00 = $224.00.',
        '$2,608.00': 'This adds the two order totals ($1,416.00 + $1,192.00). The extra cost is the difference: $224.00.',
    },
    'In the equipment rental options for Granite City, which companies meet every condition in the note?': {
        'RentAll, LiftPro': 'RentAll takes 7 days (limit 5). LiftPro has an uptime guarantee of 92% (needs 95%). It also leaves out ToolTown and Prime Rentals, which both pass every check.',
        'LiftPro, Gear Hub, ToolTown, Prime Rentals': 'LiftPro has an uptime guarantee of 92% (needs 95%). Gear Hub has a minimum of 7 days, more than the 6 ordered.',
        'RentAll, Gear Hub, ToolTown, Prime Rentals': 'RentAll takes 7 days (limit 5). Gear Hub has a minimum of 7 days, more than the 6 ordered.',
    },
    'In the equipment rental options for Granite City, what is the total cost of the order from the best choice that meets every condition?': {
        '$744.00': 'This is the cost from RentAll, which is cheaper but fails the note: it takes 7 days (limit 5).',
        '$1,203.00': 'This is the cost from Prime Rentals, which qualifies but costs more per day ($200.50 vs. $190.50).',
        '$190.50': '$190.50 is the price per day, not the order total. 6 × $190.50 = $1,143.00.',
    },
    'In the equipment rental options for Granite City, why is Gear Hub ruled out?': {
        'Because its price is too high': 'Price is not one of the conditions in the note. Gear Hub is ruled out because it has a minimum of 7 days, more than the 6 ordered.',
        'Because it is the newest company': 'The table says nothing about how new a company is. Gear Hub is ruled out because it has a minimum of 7 days, more than the 6 ordered.',
        'Because its minimum is too low': 'A low minimum never rules a choice out; only a minimum above the order size does. Gear Hub has a minimum of 7 days, more than the 6 ordered.',
    },
    "In the equipment rental options for Granite City, how much would choosing Prime Rentals instead of ToolTown add to the order's cost?": {
        '$10.00': '$10.00 is the difference per day. Multiply by the 6 days: $60.00.',
        '$1,203.00': '$1,203.00 is the full cost from Prime Rentals, not the extra amount. $1,203.00 − $1,143.00 = $60.00.',
        '$2,346.00': 'This adds the two order totals ($1,203.00 + $1,143.00). The extra cost is the difference: $60.00.',
    },
    'In the training vendor quotes for Riverside, which vendors meet every condition in the note?': {
        'TrainRight, Learnwell, SkillUp': 'TrainRight has a completion rate of 92% (needs 93%). It also leaves out Apex Academy, which passes every check.',
        'SkillUp, Learnwell, TrainRight, Apex Academy, CoreSkills': 'TrainRight has a completion rate of 92% (needs 93%). CoreSkills has a minimum of 25 seats, more than the 20 ordered.',
        'SkillUp, Learnwell, Apex Academy, CoreSkills': 'CoreSkills has a minimum of 25 seats, more than the 20 ordered.',
    },
    'In the training vendor quotes for Riverside, what is the total cost of the order from the best choice that meets every condition?': {
        '$2,740.00': 'This is the cost from TrainRight, which is cheaper but fails the note: it has a completion rate of 92% (needs 93%).',
        '$2,960.00': 'This is the cost from SkillUp, which qualifies but costs more per seat ($148.00 vs. $139.00).',
        '$139.00': '$139.00 is the price per seat, not the order total. 20 × $139.00 = $2,780.00.',
    },
    'In the training vendor quotes for Riverside, why is CoreSkills ruled out?': {
        'Because its price is too high': 'Price is not one of the conditions in the note. CoreSkills is ruled out because it has a minimum of 25 seats, more than the 20 ordered.',
        'Because it is the newest vendor': 'The table says nothing about how new a vendor is. CoreSkills is ruled out because it has a minimum of 25 seats, more than the 20 ordered.',
        'Because its minimum is too low': 'A low minimum never rules a choice out; only a minimum above the order size does. CoreSkills has a minimum of 25 seats, more than the 20 ordered.',
    },
    "In the training vendor quotes for Riverside, how much would choosing SkillUp instead of Learnwell add to the order's cost?": {
        '$9.00': '$9.00 is the difference per seat. Multiply by the 20 seats: $180.00.',
        '$2,960.00': '$2,960.00 is the full cost from SkillUp, not the extra amount. $2,960.00 − $2,780.00 = $180.00.',
        '$5,740.00': 'This adds the two order totals ($2,960.00 + $2,780.00). The extra cost is the difference: $180.00.',
    },
    'In the freight carrier rates for Summit, which carriers meet every condition in the note?': {
        'Swift Freight, Blue Line': 'Swift Freight has a minimum of 10 pallets, more than the 8 ordered. Blue Line has a minimum of 10 pallets, more than the 8 ordered. It also leaves out Rapid Haul and Coastal Cargo, which both pass every check.',
        'Swift Freight, Blue Line, Rapid Haul, Coastal Cargo': 'Swift Freight has a minimum of 10 pallets, more than the 8 ordered. Blue Line has a minimum of 10 pallets, more than the 8 ordered.',
        'Rapid Haul': 'It leaves out Coastal Cargo, which passes every check.',
    },
    'In the freight carrier rates for Summit, what is the total cost of the order from the best choice that meets every condition?': {
        '$364.00': 'This is the cost from Swift Freight, which is cheaper but fails the note: it has a minimum of 10 pallets, more than the 8 ordered.',
        '$786.00': 'This is the cost from Coastal Cargo, which qualifies but costs more per pallet ($98.25 vs. $84.25).',
        '$84.25': '$84.25 is the price per pallet, not the order total. 8 × $84.25 = $674.00.',
    },
    'In the freight carrier rates for Summit, why is Swift Freight ruled out?': {
        'Because its price is too high': 'Price is not one of the conditions in the note. Swift Freight is ruled out because it has a minimum of 10 pallets, more than the 8 ordered.',
        'Because it is the newest carrier': 'The table says nothing about how new a carrier is. Swift Freight is ruled out because it has a minimum of 10 pallets, more than the 8 ordered.',
        'Because its minimum is too low': 'A low minimum never rules a choice out; only a minimum above the order size does. Swift Freight has a minimum of 10 pallets, more than the 8 ordered.',
    },
    "In the freight carrier rates for Summit, how much would choosing Coastal Cargo instead of Rapid Haul add to the order's cost?": {
        '$14.00': '$14.00 is the difference per pallet. Multiply by the 8 pallets: $112.00.',
        '$786.00': '$786.00 is the full cost from Coastal Cargo, not the extra amount. $786.00 − $674.00 = $112.00.',
        '$1,460.00': 'This adds the two order totals ($786.00 + $674.00). The extra cost is the difference: $112.00.',
    },
    'In the cleaning service bids for Maple Avenue, which companies meet every condition in the note?': {
        'CleanTeam, Sparkle Pro': 'CleanTeam takes 8 days (limit 5) and has a minimum of 12 visits, more than the 10 ordered. Sparkle Pro has a minimum of 24 visits, more than the 10 ordered. It also leaves out Shine Co. and PureSpace, which both pass every check.',
        'Sparkle Pro, Shine Co., PureSpace': 'Sparkle Pro has a minimum of 24 visits, more than the 10 ordered.',
        'Sparkle Pro, CleanTeam, Fresh Start, Shine Co., PureSpace': 'Sparkle Pro has a minimum of 24 visits, more than the 10 ordered. CleanTeam takes 8 days (limit 5) and has a minimum of 12 visits, more than the 10 ordered. Fresh Start takes 7 days (limit 5).',
    },
    'In the cleaning service bids for Maple Avenue, what is the total cost of the order from the best choice that meets every condition?': {
        '$1,060.00': 'This is the cost from CleanTeam, which is cheaper but fails the note: it takes 8 days (limit 5) and has a minimum of 12 visits, more than the 10 ordered.',
        '$1,990.00': 'This is the cost from PureSpace, which qualifies but costs more per visit ($199.00 vs. $165.00).',
        '$165.00': '$165.00 is the price per visit, not the order total. 10 × $165.00 = $1,650.00.',
    },
    'In the cleaning service bids for Maple Avenue, why is Sparkle Pro ruled out?': {
        'Because its price is too high': 'Price is not one of the conditions in the note. Sparkle Pro is ruled out because it has a minimum of 24 visits, more than the 10 ordered.',
        'Because it is the newest company': 'The table says nothing about how new a company is. Sparkle Pro is ruled out because it has a minimum of 24 visits, more than the 10 ordered.',
        'Because its minimum is too low': 'A low minimum never rules a choice out; only a minimum above the order size does. Sparkle Pro has a minimum of 24 visits, more than the 10 ordered.',
    },
    "In the cleaning service bids for Maple Avenue, how much would choosing PureSpace instead of Shine Co. add to the order's cost?": {
        '$34.00': '$34.00 is the difference per visit. Multiply by the 10 visits: $340.00.',
        '$1,990.00': '$1,990.00 is the full cost from PureSpace, not the extra amount. $1,990.00 − $1,650.00 = $340.00.',
        '$3,640.00': 'This adds the two order totals ($1,990.00 + $1,650.00). The extra cost is the difference: $340.00.',
    },
    "In the defects per 1,000 parts by machine graph for Lakeview, what was Machine 1's rate in week 2?": {
        '11': "11 is Machine 2's point in week 2. Machine 1's week 2 point is 6.",
        '13': "13 is Machine 1's point in week 1. Machine 1's week 2 point is 6.",
        '5': "5 is Machine 1's point in week 3. Machine 1's week 2 point is 6.",
    },
    'Using both graphics for Lakeview, how many defective parts did Machine 1 have in week 4?': {
        '16': '16 is the rate per 1,000, not the count. Multiply by the volume: 16 × 6,000 ÷ 1,000 = 96.',
        '112': "This uses Machine 2's volume (7,000). Machine 1 handled 6,000: 16 × 6,000 ÷ 1,000 = 96.",
        '28': "28 is Machine 2's count in week 4, not Machine 1's. 16 × 6,000 ÷ 1,000 = 96.",
    },
    'Using both graphics for Lakeview, which source had more defective parts in week 4, and how many more?': {
        'Machine 2, 68 more': 'Machine 2 had fewer: 28 vs. 96 for Machine 1.',
        'Machine 1, 12 more': 'This compares the rates (16 vs. 4), not the counts. Counts: Machine 1 96, Machine 2 28, a difference of 68.',
        'They had the same number': 'The counts differ: Machine 1 96 and Machine 2 28.',
    },
    'Which statement about the defects per 1,000 parts by machine for Lakeview is supported?': {
        'Machine 1 handled more parts than Machine 2 every week': 'The table shows the opposite: Machine 1 handles 6,000 parts a week and Machine 2 handles 7,000.',
        "Machine 2's rate fell every week": "Machine 2's rate was 11 in both week 1 and week 2, so it did not fall every week (11, 11, 10, 4).",
        'Machine 1 needs to be replaced': 'The graphics show defect rates, not whether a machine should be replaced. That conclusion goes beyond the data.',
    },
    "In the returns per 100 orders by store graph for Westfield, what was Store A's rate in week 2?": {
        '11': "11 is Store A's point in week 1. Store A's week 2 point is 14.",
        '9': "9 is Store A's point in week 3. Store A's week 2 point is 14.",
        '15': "15 is Store A's point in week 4. Store A's week 2 point is 14.",
    },
    'Using both graphics for Westfield, how many returns did Store A have in week 4?': {
        '15': '15 is the rate per 100, not the count. Multiply by the volume: 15 × 600 ÷ 100 = 90.',
        '45': "This uses Store B's volume (300). Store A handled 600: 15 × 600 ÷ 100 = 90.",
        '42': "42 is Store B's count in week 4, not Store A's. 15 × 600 ÷ 100 = 90.",
    },
    'Using both graphics for Westfield, which source had more returns in week 4, and how many more?': {
        'Store B, 48 more': 'Store B had fewer: 42 vs. 90 for Store A.',
        'Store A, 1 more': 'This compares the rates (15 vs. 14), not the counts. Counts: Store A 90, Store B 42, a difference of 48.',
        'They had the same number': 'The counts differ: Store A 90 and Store B 42.',
    },
    'Which statement about the returns per 100 orders by store for Westfield is supported?': {
        'Store A handled fewer orders than Store B every week': 'The table shows the opposite: Store A handles 600 orders a week and Store B handles 300.',
        "Store B's rate fell every week": "Store B's rate went 14, 14, 16, 14. It stayed level and then rose, so it did not fall every week.",
        'Store A needs to be replaced': 'The graphics show return rates, not whether a store should be replaced. That conclusion goes beyond the data.',
    },
    "In the late deliveries per 100 shipments by carrier graph for Pine Ridge, what was Carrier X's rate in week 2?": {
        '6': "6 is Carrier Y's point in week 2. Carrier X's week 2 point is 14.",
        '12': "12 is Carrier X's point in week 3. Carrier X's week 2 point is 14.",
        '15': 'No point on the graph matches 15 for Carrier X in week 2. Its week 2 point is 14.',
    },
    'Using both graphics for Pine Ridge, how many late deliveries did Carrier X have in week 4?': {
        '11': '11 is the rate per 100, not the count. Multiply by the volume: 11 × 800 ÷ 100 = 88.',
        '33': "This uses Carrier Y's volume (300). Carrier X handled 800: 11 × 800 ÷ 100 = 88.",
        '42': "42 is Carrier Y's count in week 4, not Carrier X's. 11 × 800 ÷ 100 = 88.",
    },
    'Using both graphics for Pine Ridge, which source had more late deliveries in week 4, and how many more?': {
        'Carrier Y, 46 more': 'Carrier Y had fewer: 42 vs. 88 for Carrier X.',
        'Carrier X, 3 more': 'This compares the rates (11 vs. 14), not the counts. Counts: Carrier X 88, Carrier Y 42, a difference of 46.',
        'They had the same number': 'The counts differ: Carrier X 88 and Carrier Y 42.',
    },
    'Which statement about the late deliveries per 100 shipments by carrier for Pine Ridge is supported?': {
        'Carrier X handled fewer shipments than Carrier Y every week': 'The table shows the opposite: Carrier X handles 800 shipments a week and Carrier Y handles 300.',
        "Carrier Y's rate fell every week": "Carrier Y's rate went 7, 6, 8, 14. It rose in weeks 3 and 4, so it did not fall every week.",
        'Carrier X needs to be replaced': 'The graphics show late-delivery rates, not whether a carrier should be replaced. That conclusion goes beyond the data.',
    },
    'In the bus route schedule for Northgate, at what time does route 12 reach the "Stop 2" column?': {
        '8:05 am': '8:05 am is in the Stop 1 column. Move one column right to Stop 2: 9:30 am.',
        '10:25 am': '10:25 am is in the Returns column. The Stop 2 column for route 12 shows 9:30 am.',
        '7:30 am': '7:30 am is when route 12 leaves the depot. The Stop 2 column shows 9:30 am.',
    },
    'In the bus route schedule for Northgate, how long is route 12 out from "Leaves depot" to "Returns"?': {
        '3 h 25 min': '3 h 25 min is route 14’s time (6:45 am to 10:10 am). Route 12 runs 7:30 am to 10:25 am: 2 h 55 min.',
        '2 h 40 min': 'This miscounts the minutes. From 7:30 am to 10:30 am is 3 hours; 10:25 is 5 minutes earlier, so 2 h 55 min.',
        '2 h': '2 h is from leaving the depot (7:30 am) to Stop 2 (9:30 am). The question asks until Returns, 10:25 am: 2 h 55 min.',
    },
    'In the bus route schedule for Northgate, which route has the longest time from "Leaves depot" to "Returns"?': {
        '12': 'Route 12 is out 2 h 55 min, shorter than route 17’s 5 h (9:00 am to 2:00 pm).',
        '14': 'Route 14 is out 3 h 25 min, shorter than route 17’s 5 h.',
        '21': 'Route 21 is out 3 h 35 min, shorter than route 17’s 5 h.',
    },
    'In the bus route schedule for Northgate, a manager needs every route that is finished ("Returns") by 1:00 pm. Which ones qualify?': {
        '17': 'Route 17 returns at 2:00 pm, after 1:00 pm, so it is the one route that does not qualify.',
        'All of them': 'Route 17 returns at 2:00 pm, after the 1:00 pm cutoff. Only 12, 14 and 21 qualify.',
        '12, 14, 17, 21': 'This includes route 17, which returns at 2:00 pm, after 1:00 pm. Only 12, 14 and 21 qualify.',
    },
    'In the delivery truck schedule for Bayside, at what time does truck T4 reach the "Last drop" column?': {
        '7:45 am': '7:45 am is T4’s First drop. The Last drop column shows 9:25 am.',
        '10:45 am': '10:45 am is when T4 is back at the dock. The Last drop column shows 9:25 am.',
        '6:30 am': '6:30 am is when T4 departs. The Last drop column shows 9:25 am.',
    },
    'In the delivery truck schedule for Bayside, how long is truck T4 out from "Departs" to "Back at dock"?': {
        '4 h 45 min': 'This miscounts the minutes. From 6:30 am to 10:30 am is 4 hours, plus 15 minutes to 10:45 am: 4 h 15 min.',
        '4 h': 'This subtracts only the hours (10 − 6) and drops the minutes. 6:30 am to 10:45 am is 4 h 15 min.',
        '2 h 55 min': '2 h 55 min is from Departs (6:30 am) to Last drop (9:25 am). The question asks until Back at dock, 10:45 am: 4 h 15 min.',
    },
    'In the delivery truck schedule for Bayside, which truck has the longest time from "Departs" to "Back at dock"?': {
        'T2': 'T2 is out 3 h 35 min (7:30 am to 11:05 am), shorter than T1’s 5 h 05 min.',
        'T3': 'T3 is out 4 h 35 min (8:45 am to 1:20 pm), shorter than T1’s 5 h 05 min.',
        'T4': 'T4 is out 4 h 15 min (6:30 am to 10:45 am), shorter than T1’s 5 h 05 min.',
    },
    'In the delivery truck schedule for Bayside, a manager needs every truck that is finished ("Back at dock") by 11:45 am. Which ones qualify?': {
        'T1, T3': 'These are the two trucks that miss the cutoff: T1 is back at 12:05 pm and T3 at 1:20 pm, both after 11:45 am.',
        'All of them': 'T1 (12:05 pm) and T3 (1:20 pm) are back after 11:45 am. Only T2 and T4 qualify.',
        'T1, T2, T4': 'T1 is back at 12:05 pm, after 11:45 am. Only T2 and T4 qualify.',
    },
    'In the shift coverage schedule for Fairview, at what time does employee Avery reach the "Lunch" column?': {
        '8:30 am': '8:30 am is Avery’s Break. The Lunch column shows 10:50 am.',
        '12:50 pm': '12:50 pm is when Avery’s shift ends. The Lunch column shows 10:50 am.',
        '7:00 am': '7:00 am is when Avery starts. The Lunch column shows 10:50 am.',
    },
    'In the shift coverage schedule for Fairview, how long is employee Avery out from "Starts" to "Ends"?': {
        '6 h 20 min': 'This is 30 minutes too long. 7:00 am to 12:00 pm is 5 hours, plus 50 minutes to 12:50 pm: 5 h 50 min.',
        '5 h 35 min': 'This miscounts the minutes. 7:00 am to 12:00 pm is 5 hours, plus 50 minutes: 5 h 50 min.',
        '3 h 50 min': '3 h 50 min is from Starts (7:00 am) to Lunch (10:50 am). The question asks until Ends, 12:50 pm: 5 h 50 min.',
    },
    'In the shift coverage schedule for Fairview, which employee has the longest time from "Starts" to "Ends"?': {
        'Blake': 'Blake works 3 h 45 min (6:30 am to 10:15 am), less than Avery’s 5 h 50 min.',
        'Casey': 'Casey works 4 h 55 min (8:45 am to 1:40 pm), less than Avery’s 5 h 50 min.',
        'Drew': 'Drew works 5 h 25 min (9:00 am to 2:25 pm), less than Avery’s 5 h 50 min.',
    },
    'In the shift coverage schedule for Fairview, a manager needs every employee that is finished ("Ends") by 1:00 pm. Which ones qualify?': {
        'Casey, Drew': 'These two end after the cutoff: Casey at 1:40 pm and Drew at 2:25 pm. Only Avery (12:50 pm) and Blake (10:15 am) qualify.',
        'All of them': 'Casey (1:40 pm) and Drew (2:25 pm) end after 1:00 pm. Only Avery and Blake qualify.',
        'Avery, Blake, Casey, Drew': 'This lists everyone, but Casey and Drew end after 1:00 pm. Only Avery and Blake qualify.',
    },
    'Using the returns flowchart, what does a customer with a receipt, a 10-day-old purchase and an unopened item receive?': {
        'Store credit': 'Store credit comes from step 6, which is only for customers without a receipt or past 30 days. This customer has a receipt and is within 30 days.',
        'A refund minus a 15% restocking fee': 'The restocking fee is in step 5, for opened items that are not defective. This item is unopened, so step 4 gives a full refund.',
        'An exchange only': 'No step offers an exchange only. Step 4 gives an unopened item a full refund to the original payment.',
    },
    'Using the returns flowchart, a customer has a receipt, bought the item 12 days ago, opened it, and it works fine. What happens?': {
        'A full refund': 'A full refund needs an unopened item (step 4) or a defective one (step 5). This item is opened and works, so the restocking fee applies.',
        'Store credit at the lowest recent price': 'Store credit is in step 6, for no receipt or a purchase over 30 days. This customer has a receipt from 12 days ago.',
        'The return is declined': 'Declining happens only in step 6, when the item is no longer sold. This customer never reaches step 6.',
    },
    'Using the returns flowchart, a customer without a receipt returns an item the store still sells. What happens?': {
        'A full refund': 'Without a receipt, step 2 sends the customer straight to step 6, which never gives a full refund.',
        'The return is declined': 'Step 6 declines only when the store no longer sells the item. This item is still sold, so the customer gets store credit.',
        'Refund minus a 15% restocking fee': 'The restocking fee is in step 5, which needs a receipt. With no receipt, the customer goes to step 6.',
    },
    'Using the returns flowchart, which customer is offered a manager review?': {
        'A customer with a receipt and a defective item bought last week': 'A receipt and a purchase last week lead to step 4 or 5, which end in a full refund or an exchange. No manager review.',
        'A customer with a receipt and an unopened item bought yesterday': 'Receipt and within 30 days lead to step 4: an unopened item gets a full refund. No manager review.',
        'A customer without a receipt for an item the store still sells': 'No receipt leads to step 6; the item is still sold, so the customer gets store credit, not a manager review.',
    },
    'Using the fault flowchart, what is the first thing to do when a machine shows a fault light and no one is hurt?': {
        'Call maintenance': 'Calling maintenance is step 7, which comes later (and only if the fault is not a quick fix or comes back). First, step 3: stop the machine.',
        'Follow the quick-fix card': 'The quick-fix card is step 5. Step 3 comes first: press stop and wait for a complete stop.',
        'Apply lockout/tagout': 'Lockout/tagout is step 7. The first action after step 2 is step 3: press stop and wait for a complete stop.',
    },
    'Using the fault flowchart, the code is E3. After the quick fix and restart, the light does not come back. What is the last step?': {
        'Call maintenance': 'Maintenance is called in step 7, which is reached only if the code is not E1 to E4 or the light comes back. Here the fix worked.',
        'Apply lockout/tagout': 'Lockout/tagout is step 7. The light did not return within 10 minutes, so step 6 ends with logging the fix.',
        'Call the supervisor': 'The supervisor is called only in step 2, when someone is hurt or there is smoke or fire.',
    },
    'Using the fault flowchart, the code is E7. What should the operator do after stopping the machine?': {
        'Follow the quick-fix card for E7': 'Quick-fix cards cover only codes E1 to E4. E7 sends step 4 to step 7.',
        'Restart the machine': 'Restarting is part of step 5, the quick fix. E7 is not on the quick-fix list, so the machine is locked out instead.',
        'Call 911': '911 is called only in step 2, when someone is hurt or there is smoke or fire.',
    },
    'Using the fault flowchart, a quick fix for code E2 works, but the light returns 6 minutes after restart. What happens next?': {
        'Repeat the quick fix': 'The flowchart has no step to repeat the fix. If the light returns within 10 minutes, step 6 sends you to step 7.',
        'Log the fix and keep running': 'Logging and running is the path when the light does not come back. It came back after 6 minutes, within the 10-minute window.',
        'Press the emergency stop and call 911': 'That is step 2, only for an injury, smoke or fire. Here the light came back, so step 7 applies.',
    },
    'In the mileage between service sites for Harbor, how many miles is it from Depot to Carver?': {
        '22': '22 is the Depot to Ashby distance. The Depot row, Carver column shows 28.',
        '59': '59 is the Depot to Brook distance. The Depot row, Carver column shows 28.',
        '43': '43 is the Depot to Dunmore distance. The Depot row, Carver column shows 28.',
    },
    'In the mileage between service sites for Harbor, how long is the trip Depot → Ashby → Brook → Depot?': {
        '44 miles': 'This adds Depot to Ashby (22) and Ashby to Brook (22) but leaves out the trip back from Brook to Depot (59). Total 103.',
        '81 miles': 'This adds Depot to Ashby (22) and Brook to Depot (59) but skips the Ashby to Brook leg (22). Total 103.',
        '206 miles': 'This doubles the trip. The mileage is already one way per leg: 22 + 22 + 59 = 103.',
    },
    'In the mileage between service sites for Harbor, a van must visit Ashby, Brook and Carver once each, starting and ending at Depot. Which order gives the shortest trip?': {
        'Depot → Ashby → Carver → Brook → Depot (120 miles)': '22 + 17 + 22 + 59 = 120 miles, longer than the 94-mile order.',
        'Depot → Brook → Carver → Ashby → Depot (120 miles)': '59 + 22 + 17 + 22 = 120 miles (the same route as Ashby → Carver → Brook, reversed), longer than 94.',
        'Depot → Brook → Ashby → Carver → Depot (126 miles)': '59 + 22 + 17 + 28 = 126 miles. This is the longest order, not the shortest.',
    },
    'In the mileage between service sites for Harbor, how much more is the driver paid for the longest possible order of those three stops than for the shortest?': {
        '$84.42': '$84.42 is the pay for the whole 126-mile order (126 × $0.67). The extra pay is for the 32-mile difference: $21.44.',
        '$32.00': '32 is the difference in miles, not dollars. 32 × $0.67 = $21.44.',
        '$62.98': '$62.98 is the pay for the 94-mile order (94 × $0.67). The question asks for the difference: 32 × $0.67 = $21.44.',
    },
    'In the mileage between warehouses for Hillcrest, how many miles is it from Hub to Glenn?': {
        '46': '46 is the Hub to Elton distance. The Hub row, Glenn column shows 15.',
        '33': '33 is the Hub to Fairlee distance. The Hub row, Glenn column shows 15.',
        '59': '59 is the Hub to Hartwell distance. The Hub row, Glenn column shows 15.',
    },
    'In the mileage between warehouses for Hillcrest, how long is the trip Hub → Elton → Fairlee → Hub?': {
        '70 miles': 'This adds Hub to Elton (46) and Elton to Fairlee (24) but leaves out the trip back from Fairlee to Hub (33). Total 103.',
        '79 miles': 'This adds Hub to Elton (46) and Fairlee to Hub (33) but skips the Elton to Fairlee leg (24). Total 103.',
        '206 miles': 'This doubles the trip. The mileage is already one way per leg: 46 + 24 + 33 = 103.',
    },
    'In the mileage between warehouses for Hillcrest, a van must visit Elton, Fairlee and Glenn once each, starting and ending at Hub. Which order gives the shortest trip?': {
        'Hub → Elton → Fairlee → Glenn → Hub (102 miles)': '46 + 24 + 17 + 15 = 102 miles, longer than the 83-mile order.',
        'Hub → Glenn → Fairlee → Elton → Hub (102 miles)': '15 + 17 + 24 + 46 = 102 miles (the same route reversed), longer than 83.',
        'Hub → Elton → Glenn → Fairlee → Hub (107 miles)': '46 + 11 + 17 + 33 = 107 miles. This is the longest order, not the shortest.',
    },
    'In the mileage between warehouses for Hillcrest, how much more is the driver paid for the longest possible order of those three stops than for the shortest?': {
        '$71.69': '$71.69 is the pay for the whole 107-mile order (107 × $0.67). The extra pay is for the 24-mile difference: $16.08.',
        '$24.00': '24 is the difference in miles, not dollars. 24 × $0.67 = $16.08.',
        '$55.61': '$55.61 is the pay for the 83-mile order (83 × $0.67). The question asks for the difference: 24 × $0.67 = $16.08.',
    },
}
