# Why-not rationales generated from bank6.py.
WHY = {
'A recipe uses 3 cups of flour for every 2 cups of sugar. How much sugar is needed with 12 cups of flour?': {
  '6 cups': 'Halves the flour; the ratio is 3:2.',
  '9 cups': 'Subtracts 3.',
  '18 cups': 'Inverts the ratio.',
},
'A map scale is 1 inch : 25 miles. Two towns are 3.4 inches apart. How far apart are they?': {
  '75 miles': 'Uses 3 inches only.',
  '28.4 miles': 'Adds instead of multiplying.',
  '100 miles': 'Uses 4 inches.',
},
'A car uses 12 gallons to travel 384 miles. How many gallons are needed for 512 miles?': {
  '14': 'At 32 mpg, 512 ÷ 32 = 16.',
  '18': 'At 32 mpg, 512 ÷ 32 = 16.',
  '20': 'At 32 mpg, 512 ÷ 32 = 16.',
},
'Convert 90 kilometers per hour to meters per second.': {
  '15 m/s': '90,000 m ÷ 3,600 s = 25.',
  '36 m/s': 'Not the conversion.',
  '1.5 m/s': 'That is km per minute.',
},
'There are 3 feet in a yard. How many square feet are in 5 square yards?': {
  '15': 'A square yard is 9 square feet, not 3.',
  '25': 'Uses 5², not 5 x 9.',
  '75': 'Not the conversion.',
},
'A store marks up a $60 item by 30%, then offers 30% off the marked price. What is the final price?': {
  '$60.00': 'A 30% cut of a larger price does not cancel the markup.',
  '$57.00': '78 x 0.7 = 54.60.',
  '$42.00': 'Applies only the discount.',
},
'A price rose from $80 to $92. What was the percent increase?': {
  '12%': 'That is the dollar increase.',
  '13%': 'Divides by the new price.',
  '8%': 'Not the percent.',
},
'After a 20% discount, a coat costs $96. What was the original price?': {
  '$115.20': 'Adds 20% to $96.',
  '$116': 'Adds $20.',
  '$76.80': 'Takes 20% off $96.',
},
'40% of a number is 34. What is 60% of the number?': {
  '85': 'That is the number itself.',
  '54': 'Adds 20.',
  '20.4': 'That is 60% of 34.',
},
"A town's population grew from 12,000 to 15,000. Then it fell 10%. What is the final population?": {
  '13,000': '15,000 x 0.9 = 13,500.',
  '14,000': '15,000 x 0.9 = 13,500.',
  '12,600': 'Takes 10% off a different number.',
},
'The mean of 6 numbers is 15. When a seventh number is added, the mean becomes 16. What is the seventh number?': {
  '16': 'That is the new mean.',
  '21': 'New total 112 - 90 = 22.',
  '18': 'New total 112 - 90 = 22.',
},
'Data set: 2, 4, 4, 5, 7, 9, 30. Which measure of center is most affected by the value 30?': {
  'Median': 'The median barely moves.',
  'Mode': 'The mode does not change.',
  'All equally': 'The mean moves most.',
},
'Data set A: 10, 10, 10, 10. Data set B: 4, 8, 12, 16. Which statement is true?': {
  'A has a larger standard deviation': 'A has no spread.',
  'B has a larger mean': 'Both means are 10.',
  'Both have the same spread': 'B is more spread out.',
},
'If every value in a data set is increased by 5, the standard deviation': {
  'Increases by 5': 'Shifting values does not change spread.',
  'Doubles': 'Adding does not double spread.',
  'Decreases by 5': 'Spread does not shrink.',
},
'If every value in a data set is multiplied by 3, the range': {
  'Stays the same': 'It changes.',
  'Increases by 3': 'It is multiplied, not shifted.',
  'Is divided by 3': 'It grows.',
},
'The median of 12, 15, 9, 20, 15, 11 is': {
  '15': 'That is the mode.',
  '12': 'One middle value only.',
  '13': 'Not the average of 12 and 15.',
},
'Survey: 120 of 400 randomly selected voters support a measure. Based on this, about how many of 50,000 voters support it?': {
  '12,000': '30% of 50,000 is 15,000.',
  '30,000': 'That would be 60%.',
  '4,800': 'Multiplies 120 x 40.',
},
'A survey reports 54% support with a margin of error of ±4%. Which conclusion is most appropriate?': {
  'Exactly 54% support': 'The margin shows a range, not an exact value.',
  'Support is certainly above 55%': '55% is not certain.',
  'The survey is invalid': 'A margin of error does not invalidate it.',
},
'To reduce the margin of error in a survey, a researcher should': {
  'Survey only friends': 'Biased sample.',
  'Decrease the sample size': 'A smaller sample raises the error.',
  'Ask leading questions': 'Biased questions.',
},
'A study randomly assigns 200 volunteers to a new diet or a standard diet. The new-diet group loses more weight. What can be concluded?': {
  'The diet works for everyone in the world': 'Volunteers do not represent everyone.',
  'No conclusion is possible': 'Random assignment allows a causal conclusion.',
  'Weight loss is unrelated to diet': 'The study shows a link.',
},
'A researcher surveys students in a library about how much they read. Why might the results be biased?': {
  'The sample is random': 'The sample is not random.',
  'The questions are short': 'Not a bias.',
  'Reading is measurable': 'Not a bias.',
},
'A scatterplot shows a strong negative linear association. As x increases, y': {
  'Tends to increase': 'That is positive association.',
  'Stays constant': 'The values change.',
  'Varies randomly': 'The association is strong.',
},
'The line of best fit for data is y = 2.5x + 10. What does 2.5 represent?': {
  'The value of y when x = 0': 'That is the intercept.',
  'The correlation': 'Slope is not correlation.',
  'The number of data points': 'Not the count.',
},
'Using y = 2.5x + 10, predict y when x = 8.': {
  '20': 'Forgets the +10.',
  '28': '2.5(8) + 10 = 30.',
  '35': 'Adds 5.',
},
'A data point lies far above a line of best fit. Its residual is': {
  'Negative': 'Below the line is negative.',
  'Zero': 'Zero is on the line.',
  'Undefined': 'It is defined.',
},
'Table: Of 200 students, 120 play a sport. Of those, 45 also play an instrument. What fraction of sport players play an instrument?': {
  '9/40': '45 of 200 students, not of sport players.',
  '45/200': 'Uses all 200 students.',
  '3/5': 'That is the share who play a sport.',
},
'Table: 60 juniors and 40 seniors; 18 juniors and 22 seniors drive to school. If a driver is chosen at random, what is the probability it is a senior?': {
  '11/50': 'Divides by all students.',
  '22/100': 'Uses all 100 students.',
  '2/5': 'That is the senior share of students.',
},
'A bag has 5 red and 3 blue marbles. Two are drawn without replacement. What is the probability both are red?': {
  '25/64': 'Assumes replacement.',
  '5/8': 'One draw only.',
  '5/16': '(5/8)(4/7) = 5/14.',
},
'A spinner has 4 equal sections: red, blue, green, yellow. What is the probability of landing on red or blue?': {
  '1/4': 'One color only.',
  '3/4': 'Three colors.',
  '1/8': 'Not the count.',
},
'A number is chosen at random from 1 to 20. What is the probability it is a multiple of 3?': {
  '1/3': '20 is not divisible by 3; there are 6 multiples.',
  '1/4': 'There are 6 multiples.',
  '7/20': 'Counts 7.',
},
'An exponential model and a linear model start at 100. The linear adds 10 per year; the exponential grows 8% per year. After 1 year, which is larger?': {
  'The exponential model': '108 < 110.',
  'They are equal': '108 ≠ 110.',
  'Cannot be determined': 'Both can be computed.',
},
'A data set has mean 50 and standard deviation 5. A value of 60 is how many standard deviations above the mean?': {
  '10': 'That is the difference, not in SDs.',
  '1': '10 ÷ 5 = 2.',
  '5': 'That is the SD.',
},
'The density of a metal is 8 g/cm³. What is the mass of a 25 cm³ block?': {
  '3.125 g': 'Divides instead of multiplying.',
  '33 g': 'Adds.',
  '250 g': '8 x 25 = 200.',
},
'A worker earns $18 per hour and 1.5 times that rate for overtime beyond 40 hours. What does she earn for 46 hours?': {
  '$828': 'Pays no overtime rate.',
  '$1,242': 'Pays all hours at the overtime rate.',
  '$864': 'Overtime is $27 x 6 = $162.',
},
'Simple interest of 5% per year on $2,000 for 3 years is': {
  '$315.25': 'That is compound interest.',
  '$100': 'One year only.',
  '$3,000': 'Not the interest.',
},
'What is the area of a trapezoid with bases 8 and 14 and height 5?': {
  '110': 'Forgets the 1/2.',
  '40': 'Uses the short base only.',
  '70': 'Uses the long base only.',
},
'A circle has radius 6. What is the length of an arc subtending a central angle of 60°?': {
  '6π': 'Half the circumference.',
  'π': '60/360 x 12π = 2π.',
  '12π': 'That is the circumference.',
},
'A circle has radius 10. What is the area of a sector with central angle 72°?': {
  '100π': 'The whole circle.',
  '10π': '72/360 x 100π = 20π.',
  '40π': 'Doubles the area.',
},
'A central angle of 2π/3 radians in a circle of radius 9 subtends an arc of length': {
  '3π': '9 x 2π/3 = 6π.',
  '9π': 'That is 9 x π.',
  '18π': 'That is the circumference.',
},
'The equation of a circle is x² + y² − 6x + 4y − 12 = 0. What is its radius?': {
  '√12': 'Ignores completing the square.',
  '25': 'That is r².',
  '4': 'r² = 25.',
},
'The equation of a circle is x² + y² − 6x + 4y − 12 = 0. What is its center?': {
  '(−3, 2)': 'Signs flipped.',
  '(6, −4)': 'Coefficients not halved.',
  '(−6, 4)': 'Not halved, signs flipped.',
},
'Two similar triangles have corresponding sides 4 and 10. If the smaller has area 12, the larger has area': {
  '30': 'Uses the scale factor, not its square.',
  '60': 'Area scales by 6.25.',
  '150': 'Area scales by 6.25.',
},
'In triangle ABC, angle A = 50° and angle B = 70°. What is angle C?': {
  '70°': '180 - 120 = 60.',
  '50°': '180 - 120 = 60.',
  '120°': 'That is A + B.',
},
'Two parallel lines are cut by a transversal. One interior angle on the same side is 115°. What is the other?': {
  '115°': 'Same-side interior angles are supplementary.',
  '75°': '180 - 115 = 65.',
  '25°': '180 - 115 = 65.',
},
'An exterior angle of a triangle measures 130°. The two remote interior angles are equal. What is each?': {
  '50°': 'That is the adjacent interior angle.',
  '130°': 'That is the exterior angle.',
  '25°': 'Half of 50.',
},
'A right triangle has hypotenuse 13 and one leg 5. What is the other leg?': {
  '8': 'Subtracts lengths.',
  '√194': 'Adds the squares.',
  '18': 'Adds lengths.',
},
'A ladder 10 feet long leans against a wall with its base 6 feet from the wall. How high does it reach?': {
  '4 feet': 'Subtracts lengths.',
  '√136 feet': 'Adds the squares.',
  '16 feet': 'Adds lengths.',
},
'In right triangle ABC with right angle C, cos A = 0.6. What is sin B?': {
  '0.8': 'That is sin A.',
  '0.4': 'Not a trig value here.',
  '1.6': 'Sine cannot exceed 1.',
},
'If sin x = cos(40°) and x is acute, what is x?': {
  '40°': 'sin x = cos(90° - x).',
  '140°': 'Supplement, not complement.',
  '45°': '90 - 40 = 50.',
},
'In a right triangle, the side opposite angle θ is 7 and the hypotenuse is 25. What is tan θ?': {
  '24/7': 'That is cotangent.',
  '7/25': 'That is sine.',
  '25/7': 'That is cosecant.',
},
'An equilateral triangle has side 8. What is its height?': {
  '8√3': 'Doubles the height.',
  '4': 'Half the side.',
  '4√2': 'Wrong ratio.',
},
'What is the area of an equilateral triangle with side 6?': {
  '18√3': 'Forgets the 1/2.',
  '36': 'That is the side squared.',
  '6√3': 'Not the formula.',
},
'A square has diagonal 10. What is its area?': {
  '100': 'That is the diagonal squared.',
  '25': 'Too small.',
  '10√2': 'Not the area.',
},
'A cone has radius 3 and height 4. What is its volume?': {
  '36π': 'That is a cylinder.',
  '16π': '(1/3)π(9)(4) = 12π.',
  '48π': 'Not the formula.',
},
'A sphere has radius 3. What is its volume?': {
  '27π': 'Missing 4/3.',
  '12π': 'Not the formula.',
  '108π': 'Missing the 1/3 in 4/3.',
},
'A rectangular prism is 4 by 5 by 6. What is its surface area?': {
  '120': 'That is the volume.',
  '74': 'Half the surface area.',
  '240': 'Not the formula.',
},
'If the radius of a cylinder is doubled and the height is unchanged, its volume is multiplied by': {
  '2': 'Volume depends on r², not r.',
  '8': 'Not r³.',
  '6': 'Not the scale.',
},
'If each edge of a cube is tripled, its volume is multiplied by': {
  '9': 'That is the area factor.',
  '3': 'That is the edge factor.',
  '81': '3^4, not 3³.',
},
'Convert 3π/4 radians to degrees.': {
  '45°': 'That is π/4.',
  '270°': 'That is 3π/2.',
  '120°': 'That is 2π/3.',
},
'Convert 210° to radians.': {
  '5π/6': 'That is 150°.',
  '7π/4': 'That is 315°.',
  '4π/3': 'That is 240°.',
},
'On the unit circle, what is cos(π/3)?': {
  '√3/2': 'That is cos(π/6).',
  '√2/2': 'That is cos(π/4).',
  '0': 'That is cos(π/2).',
},
'On the unit circle, what is sin(π/6)?': {
  '√3/2': 'That is sin(π/3).',
  '1': 'That is sin(π/2).',
  '0': 'That is sin(0).',
},
'Points A(1, 1), B(4, 1) and C(4, 5) form a triangle. What is its area?': {
  '12': 'Forgets the 1/2.',
  '10': 'Legs are 3 and 4, area 6.',
  '7.5': 'Legs are 3 and 4, area 6.',
},
'Points A(1, 1), B(4, 1) and C(4, 5) form a triangle. What is AC?': {
  '7': 'Adds the legs.',
  '√7': 'Not the distance.',
  '25': 'That is AC².',
},
'A regular octagon has each interior angle equal to': {
  '120°': 'That is a hexagon.',
  '144°': 'That is a decagon.',
  '1080°': 'That is the angle sum.',
},
'Inscribed angle ABC intercepts an arc of 100°. What is angle ABC?': {
  '100°': 'That is the arc.',
  '200°': 'Doubles the arc.',
  '80°': 'Half of 100 is 50.',
},
'A tangent line to a circle meets the radius at the point of tangency at an angle of': {
  '45°': 'A tangent is perpendicular to the radius.',
  '180°': 'Not a straight angle.',
  '60°': 'Not 60°.',
},
'A cylinder-shaped tank has radius 2 m and height 5 m. How many liters does it hold? (1 m³ = 1,000 L, use π ≈ 3.14)': {
  '6,280 L': 'Off by a factor of ten.',
  '31,400 L': 'Halves the volume.',
  '20,000 L': 'Leaves out π.',
},
"A rectangle's perimeter is 36 and its length is twice its width. What is its area?": {
  '96': 'Width 6, length 12, area 72.',
  '54': 'Width 6, length 12, area 72.',
  '108': 'Width 6, length 12, area 72.',
},
'Triangle with sides 7, 24 and 25 is': {
  'Acute': '7² + 24² = 25², so it is right.',
  'Obtuse': '7² + 24² = 25².',
  'Not a triangle': 'The sides satisfy the triangle inequality.',
},
'Can a triangle have sides 3, 4 and 8?': {
  'Yes': '3 + 4 < 8.',
  'Only if it is a right triangle': 'No triangle at all.',
  'Only if it is isosceles': 'No triangle at all.',
},
'A model car is built at a 1:24 scale. The model is 7.5 inches long. How long is the real car in feet?': {
  '180 feet': 'Forgets to convert inches to feet.',
  '18 feet': '180 in = 15 ft.',
  '7.5 feet': 'The model length.',
},
'An investment of $1,000 earns 6% interest compounded annually. Which expression gives its value after 5 years?': {
  '1,000(0.06)^5': 'Keeps only the interest rate.',
  '1,000 + 0.06(5)': 'Linear and wrong.',
  '1,000(1.6)^5': 'Uses 1.6 instead of 1.06.',
},
'A sample of 50 apples has a mean weight of 150 g. The farm has 20,000 apples. Estimate their total weight.': {
  '300 kg': 'Off by a factor of ten.',
  '7,500 kg': '150 g x 20,000 = 3,000 kg.',
  '30,000 kg': 'Off by a factor of ten.',
},
'Two-way table: 30 of 50 cats and 20 of 50 dogs are indoor-only. What percent of all pets are indoor-only?': {
  '60%': 'That is cats only.',
  '40%': 'That is dogs only.',
  '25%': '50 of 100 pets.',
},
'Which situation is best modeled by a linear function?': {
  'A bacteria colony doubles each day': 'Doubling is exponential.',
  'A car loses 15% of its value each year': 'Percent decay is exponential.',
  'A savings account earns compound interest': 'Compound interest is exponential.',
},
'Which situation is best modeled by an exponential function?': {
  'A worker earns $15 per hour': 'Constant rate is linear.',
  'A tank drains 5 liters per minute': 'Constant rate is linear.',
  'A taxi charges $2 per mile': 'Constant rate is linear.',
},
"A data set's interquartile range is Q3 − Q1. If Q1 = 22 and Q3 = 38, what is the IQR?": {
  '60': 'Adds.',
  '30': 'The midpoint, not IQR.',
  '8': 'Half of the IQR.',
},
'Using the 1.5 × IQR rule with Q1 = 22, Q3 = 38, which value is an outlier?': {
  '60': 'Upper fence is 38 + 24 = 62.',
  '55': 'Below 62.',
  '10': 'Above the lower fence of -2.',
},
"A circle's area is 49π. What is its circumference?": {
  '7π': 'Uses the radius as half.',
  '49π': 'That is the area.',
  '98π': 'Doubles the area.',
},
"A triangle's vertices are (0, 0), (6, 0) and (0, 8). What is the length of its longest side?": {
  '14': 'Adds the legs.',
  '8': 'That is a leg.',
  '√28': '√(36 + 64) = 10.',
},
'Two complementary angles differ by 20°. What is the larger angle?': {
  '35°': 'That is the smaller.',
  '100°': 'That is for supplementary angles.',
  '80°': '55 + 35 = 90.',
},
}
