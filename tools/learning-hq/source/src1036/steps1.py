# Worked, step-by-step solutions for math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    'If 5 notebooks cost $7.50, how much do 12 notebooks cost?': [
        'Find the unit price: $7.50 ÷ 5 = $1.50 per notebook.',
        'Multiply by 12: 12 × $1.50.',
        '= $18.00.',
],
    'What is the 10th term of the arithmetic sequence 4, 7, 10, ...?': [
        'Arithmetic sequence: aₙ = a₁ + (n − 1)d, with a₁ = 4 and d = 3.',
        'a₁₀ = 4 + 9(3) = 4 + 27.',
        '= 31.',
],
    'A 20-foot ramp rises at an angle of 12° with the ground. Which expression gives its height?': [
        'The ramp is the hypotenuse (20); the height is the side opposite the 12° angle.',
        'sin θ = opposite/hypotenuse, so opposite = hypotenuse × sin θ.',
        'Height = 20 sin 12°.',
],
    'What is the center of the circle (x − 2)² + (y + 5)² = 36?': [
        'The standard form is (x − h)² + (y − k)² = r² with center (h, k).',
        'x − 2 gives h = 2; y + 5 = y − (−5) gives k = −5.',
        'Center (2, −5).',
],
    'Simplify √98.': [
        'Find the largest perfect-square factor of 98: 49.',
        '√98 = √(49 × 2) = √49 × √2.',
        '= 7√2.',
],
    'Factor x² − 7x + 12.': [
        'Find two numbers that multiply to 12 and add to −7: −3 and −4.',
        'x² − 7x + 12 = (x − 3)(x − 4).',
],
    'Solve −3x + 4 < 19.': [
        'Subtract 4: −3x < 15.',
        'Divide by −3 and flip the inequality sign: x > −5.',
],
    'What is the amplitude of y = 4 cos(3x)?': [
        'For y = a cos(bx), the amplitude is |a|.',
        'Here a = 4.',
        'Amplitude = 4.',
],
    'What is 5π/6 radians in degrees?': [
        'Multiply by 180/π.',
        '(5π/6)(180/π) = 5 × 30.',
        '= 150°.',
],
    'A car travels 150 miles in 2.5 hours. At the same rate, how far does it travel in 4 hours?': [
        'Rate = 150 ÷ 2.5 = 60 miles per hour.',
        'Distance in 4 hours = 60 × 4.',
        '= 240 miles.',
],
    'A line is perpendicular to y = −4x + 1. What is its slope?': [
        'The given slope is −4.',
        'Perpendicular slope = negative reciprocal = −1/(−4).',
        '= 1/4.',
],
    'Which values satisfy |x − 2| ≤ 4?': [
        '|x − 2| ≤ 4 means x − 2 is between −4 and 4.',
        '−4 ≤ x − 2 ≤ 4.',
        'Add 2: −2 ≤ x ≤ 6.',
],
    'What is 35% of 240?': [
        '35% = 0.35.',
        '0.35 × 240 = 84.',
],
    'In a right triangle, sin θ = 3/5. What is tan θ for the acute angle θ?': [
        'sin θ = opposite/hypotenuse = 3/5.',
        'Find the adjacent side: √(5² − 3²) = √16 = 4.',
        'tan θ = opposite/adjacent = 3/4.',
],
    'If 2x + y = 11 and x − y = 1, what is y?': [
        'Add the equations: 3x = 12, so x = 4.',
        'Substitute into x − y = 1: 4 − y = 1.',
        'y = 3.',
],
    'A price increases 10% and then decreases 10%. Compared with the original, the final price is': [
        'A 10% increase multiplies by 1.10; a 10% decrease multiplies by 0.90.',
        '1.10 × 0.90 = 0.99.',
        'The final price is 99% of the original: 1% lower.',
],
    'A bag has 4 red and 6 blue marbles. Two are drawn without replacement. What is the probability both are red?': [
        'First draw: P(red) = 4/10.',
        'Second draw (one red gone): 3/9.',
        '(4/10)(3/9) = 12/90.',
        '= 2/15.',
],
    "A sector has a central angle of 90° in a circle of radius 8. What is the sector's area?": [
        'Circle area = πr² = 64π.',
        '90° is 1/4 of the circle.',
        'Sector = (1/4)(64π) = 16π.',
],
    'What is the domain of f(x) = √(x − 5)?': [
        'A square root needs a nonnegative input: x − 5 ≥ 0.',
        'x ≥ 5.',
],
    'What is the y-intercept of 3x + 2y = 12?': [
        'The y-intercept is where x = 0.',
        '3(0) + 2y = 12, so 2y = 12.',
        'y = 6.',
],
    'The graph of y = f(x − 3) + 2 is the graph of y = f(x) shifted': [
        'Inside the function, x − 3 shifts the graph 3 units right (opposite the sign).',
        'Outside, + 2 shifts it 2 units up.',
        '3 right and 2 up.',
],
    'A circle has diameter 10. What is its area?': [
        'Radius = diameter ÷ 2 = 5.',
        'Area = πr² = π(5²).',
        '= 25π.',
],
    'What is the midpoint of (2, −3) and (8, 5)?': [
        'Midpoint = ((x₁ + x₂)/2, (y₁ + y₂)/2).',
        '((2 + 8)/2, (−3 + 5)/2) = (10/2, 2/2).',
        '= (5, 1).',
],
    'A system of two linear equations has lines with the same slope and different y-intercepts. How many solutions does it have?': [
        'Same slope and different intercepts means the lines are parallel.',
        'Parallel lines never meet.',
        'No solutions.',
],
    'What is the volume of a cylinder with radius 3 and height 10?': [
        'Cylinder volume = πr²h.',
        'π(3²)(10) = π(9)(10).',
        '= 90π.',
],
    'The mean of 6 numbers is 10. One number, 25, is removed. What is the mean of the remaining numbers?': [
        'Sum of 6 numbers = 6 × 10 = 60.',
        'Remove 25: 60 − 25 = 35, and 5 numbers remain.',
        'New mean = 35 ÷ 5 = 7.',
],
    'How many 3-letter arrangements can be made from 5 different letters if letters are not repeated?': [
        "Order matters and letters don't repeat.",
        '5 choices for the first letter, 4 for the second, 3 for the third.',
        '5 × 4 × 3 = 60.',
],
    "A student's scores are 82, 90 and 88. What must she score on the fourth test to average 87?": [
        'Total needed for an average of 87 on 4 tests: 4 × 87 = 348.',
        'Current total: 82 + 90 + 88 = 260.',
        'Fourth score = 348 − 260 = 88.',
],
    'A taxi charges $3 plus $2.25 per mile. How many miles can you ride for $21?': [
        'Cost: 3 + 2.25m = 21.',
        '2.25m = 18.',
        'm = 8 miles.',
],
    'Two angles of a triangle measure 48° and 67°. What is the third?': [
        'The angles of a triangle add to 180°.',
        '180 − 48 − 67 = 65.',
        'Third angle = 65°.',
],
    'What is the measure of each interior angle of a regular octagon?': [
        'Sum of interior angles = (n − 2) × 180 = 6 × 180 = 1,080°.',
        'A regular octagon has 8 equal angles.',
        '1,080 ÷ 8 = 135°.',
],
    'Solve for x: x/3 + 2 = 7.': [
        'Subtract 2: x/3 = 5.',
        'Multiply by 3: x = 15.',
],
    "A shirt's price drops from $40 to $30. What is the percent decrease?": [
        'Decrease = 40 − 30 = 10.',
        'Percent decrease = 10 ÷ 40 (divide by the original).',
        '= 0.25 = 25%.',
],
    'What is 2/5 divided by 4/15?': [
        'Dividing by a fraction means multiplying by its reciprocal.',
        '(2/5) × (15/4) = 30/20.',
        'Simplify: 3/2.',
],
    'What is 3/4 + 2/3?': [
        'Common denominator: 12.',
        '3/4 = 9/12 and 2/3 = 8/12.',
        '9/12 + 8/12 = 17/12.',
],
    'What is the area of a trapezoid with bases 8 and 12 and height 5?': [
        'Trapezoid area = (1/2)(b₁ + b₂)h.',
        '(1/2)(8 + 12)(5) = (1/2)(20)(5).',
        '= 50.',
],
    'What is log₃ 81?': [
        'log₃ 81 asks: 3 to what power is 81?',
        '3⁴ = 81.',
        'log₃ 81 = 4.',
],
    "Two similar triangles have a scale factor of 3. The smaller has area 10. What is the larger's area?": [
        'Areas of similar figures scale by the square of the scale factor.',
        '3² = 9.',
        'Larger area = 9 × 10 = 90.',
],
    'If f(x) = x² − 3x, what is f(−2)?': [
        'Substitute x = −2: (−2)² − 3(−2).',
        '= 4 + 6.',
        '= 10.',
],
    'What are the solutions of x² − 16 = 0?': [
        'Add 16: x² = 16.',
        'x = 4 or x = −4. (Or factor: (x − 4)(x + 4) = 0.)',
],
    'Solve 4(x − 3) = 2x + 6.': [
        'Distribute: 4x − 12 = 2x + 6.',
        'Subtract 2x: 2x − 12 = 6.',
        'Add 12: 2x = 18.',
        'x = 9.',
],
    'What is 27^(2/3)?': [
        '27^(2/3): the denominator 3 means cube root, the numerator 2 means square.',
        '∛27 = 3.',
        '3² = 9.',
],
    'How many real solutions does x² + 2x + 5 = 0 have?': [
        'Discriminant = b² − 4ac = 2² − 4(1)(5) = 4 − 20 = −16.',
        'A negative discriminant means no real solutions.',
        '0 real solutions.',
],
    'A population of 500 doubles every 3 years. What is it after 9 years?': [
        '9 years ÷ 3 = 3 doublings.',
        '500 × 2³ = 500 × 8.',
        '= 4,000.',
],
    'What is the slope of the line through (−1, 3) and (3, 11)?': [
        'Slope = (11 − 3)/(3 − (−1)).',
        '= 8/4.',
        '= 2.',
],
    'What is the x-coordinate of the vertex of y = 2x² − 12x + 7?': [
        'Vertex x = −b/(2a), with a = 2 and b = −12.',
        'x = 12/(2 × 2) = 12/4.',
        'x = 3.',
],
    'What is (3 + 2i)(1 − i), where i² = −1?': [
        'FOIL: 3(1) + 3(−i) + 2i(1) + 2i(−i) = 3 − 3i + 2i − 2i².',
        'Replace i² with −1: −2i² = +2.',
        'Combine: (3 + 2) + (−3i + 2i) = 5 − i.',
],
    'In a 45-45-90 triangle, each leg is 6. What is the hypotenuse?': [
        'In a 45-45-90 triangle, hypotenuse = leg × √2.',
        '6 × √2.',
        '= 6√2.',
],
    'What is the distance between (1, 2) and (7, 10)?': [
        'Distance = √((x₂ − x₁)² + (y₂ − y₁)²).',
        '√((7 − 1)² + (10 − 2)²) = √(36 + 64).',
        '√100 = 10.',
],
    'Simplify (x³)(x⁴).': [
        'Multiply powers with the same base by adding exponents.',
        '3 + 4 = 7.',
        'x⁷.',
],
    'What is the least common multiple of 12 and 18?': [
        'Multiples of 18: 18, 36, 54, ...',
        'Check each for divisibility by 12: 18 no, 36 yes.',
        'LCM = 36.',
],
    'If f(x) = 2x + 1 and g(x) = x − 4, what is g(f(5))?': [
        'Work from the inside: f(5) = 2(5) + 1 = 11.',
        'g(11) = 11 − 4 = 7.',
        'g(f(5)) = 7.',
],
    'Two angles are supplementary. One measures 65°. What does the other measure?': [
        'Supplementary angles add to 180°.',
        '180 − 65 = 115°.',
],
    'A right triangle has legs 9 and 12. What is the hypotenuse?': [
        '9-12-15 is 3 × (3-4-5).',
        'Check: 9² + 12² = 81 + 144 = 225 = 15².',
        'Hypotenuse = 15.',
],
    'The data set is 3, 7, 7, 9, 14. What is the median?': [
        'The data is already in order: 3, 7, 7, 9, 14.',
        'With 5 values, the median is the 3rd.',
        'Median = 7.',
],
    'The interior angles of a hexagon sum to': [
        'Sum of interior angles = (n − 2) × 180.',
        '(6 − 2) × 180 = 720°.',
],
    'What are the solutions of 2x² + 3x − 2 = 0?': [
        'Multiply a × c = 2 × (−2) = −4. Find numbers that multiply to −4 and add to 3: 4 and −1.',
        'Split: 2x² + 4x − x − 2 = 2x(x + 2) − 1(x + 2) = (2x − 1)(x + 2).',
        '2x − 1 = 0 gives x = 1/2; x + 2 = 0 gives x = −2.',
],
    'Two angles are supplementary. One is 4 times the other. What is the smaller angle?': [
        'Let the smaller angle be x; the other is 4x.',
        'x + 4x = 180, so 5x = 180.',
        'x = 36°.',
],
    'If f(x) = 2x + 1 and g(x) = x², what is f(g(3))?': [
        'Inside first: g(3) = 3² = 9.',
        'f(9) = 2(9) + 1 = 19.',
        'f(g(3)) = 19.',
],
    'What is the equation of a circle with center (2, −3) and radius 4?': [
        'Circle equation: (x − h)² + (y − k)² = r².',
        'h = 2, k = −3, r = 4, so r² = 16.',
        '(x − 2)² + (y + 3)² = 16.',
],
    'Evaluate 2³ · 2⁻⁵.': [
        'Multiplying powers with the same base: add exponents.',
        '3 + (−5) = −2, so 2⁻².',
        '2⁻² = 1/2² = 1/4.',
],
    'A menu has 3 appetizers, 4 entrées and 2 desserts. How many 3-course meals with one of each are possible?': [
        'Multiply the number of choices for each course (counting principle).',
        '3 × 4 × 2 = 24.',
],
    'What is 5/6 − 1/4?': [
        'Common denominator: 12.',
        '5/6 = 10/12 and 1/4 = 3/12.',
        '10/12 − 3/12 = 7/12.',
],
    'What is the mean of 4, 8, 10, 12, 16?': [
        'Sum = 4 + 8 + 10 + 12 + 16 = 50.',
        'Mean = 50 ÷ 5 = 10.',
],
    'What is the volume of a cube with surface area 54?': [
        'A cube has 6 square faces: 6s² = 54.',
        's² = 9, so s = 3.',
        'Volume = s³ = 27.',
],
    'The mean of five numbers is 20. Four of them are 15, 18, 22 and 25. What is the fifth?': [
        'Total of all five = 5 × 20 = 100.',
        'Sum of the four = 15 + 18 + 22 + 25 = 80.',
        'Fifth number = 100 − 80 = 20.',
],
    'A line has slope 3 and passes through (1, 2). Which is its equation?': [
        'Use y = 3x + b and substitute (1, 2): 2 = 3(1) + b.',
        'b = −1.',
        'y = 3x − 1.',
],
    'Which line is perpendicular to y = 2x + 3?': [
        'The given slope is 2.',
        'Perpendicular slope = −1/2.',
        'Only y = −½x + 1 has slope −1/2.',
],
    'Convert 150° to radians.': [
        'Multiply by π/180.',
        '150π/180.',
        'Simplify by 30: 5π/6.',
],
    'A jacket costs $80 and is on sale for 15% off. What is the sale price?': [
        '15% off leaves 85%.',
        '$80 × 0.85.',
        '= $68.',
],
    'What is the 10th term of the arithmetic sequence 3, 7, 11, …?': [
        'aₙ = a₁ + (n − 1)d with a₁ = 3 and d = 4.',
        'a₁₀ = 3 + 9(4) = 3 + 36.',
        '= 39.',
],
    'Two fair coins are flipped. What is the probability of getting exactly one head?': [
        'List the 4 equally likely outcomes: HH, HT, TH, TT.',
        'Exactly one head: HT and TH, 2 outcomes.',
        'Probability = 2/4 = 1/2.',
],
    'What is the amplitude of y = −3cos x + 1?': [
        'For y = a cos x + d, the amplitude is |a|.',
        "|−3| = 3. (The + 1 shifts the graph up but doesn't change amplitude.)",
],
    'What is the period of y = sin(2x)?': [
        'For y = sin(bx), the period is 2π/b.',
        'b = 2.',
        'Period = 2π/2 = π.',
],
    'What is the slope of the line through (2, 5) and (6, −3)?': [
        'Slope = (y₂ − y₁)/(x₂ − x₁).',
        '(−3 − 5)/(6 − 2) = −8/4.',
        '= −2.',
],
    'In a right triangle, tan θ = 5/12. What is sin θ?': [
        'tan θ = opposite/adjacent = 5/12.',
        'Hypotenuse = √(5² + 12²) = √169 = 13.',
        'sin θ = opposite/hypotenuse = 5/13.',
],
    'Two dice are rolled. What is the probability that the sum is 7?': [
        'Two dice give 6 × 6 = 36 equally likely outcomes.',
        "Sum 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1), that's 6.",
        'Probability = 6/36 = 1/6.',
],
    'What is 1.2 × 0.15?': [
        'Ignore the decimals: 12 × 15 = 180.',
        'Count decimal places: 1.2 has 1, 0.15 has 2, total 3.',
        '0.180 = 0.18.',
],
    'What is the 6th term of the geometric sequence 2, 6, 18, …?': [
        'Geometric sequence: aₙ = a₁ · r^(n − 1), with a₁ = 2 and r = 3.',
        'a₆ = 2 · 3⁵ = 2 · 243.',
        '= 486.',
],
    'Matrix A = [[1, 2], [3, 4]]. What is its determinant?': [
        'For [[a, b], [c, d]], the determinant is ad − bc.',
        '(1)(4) − (2)(3) = 4 − 6.',
        '= −2.',
],
    'What is log₂ 32?': [
        'log₂ 32 asks: 2 to what power is 32?',
        '2⁵ = 32.',
        'log₂ 32 = 5.',
],
    'A rectangle is 12 by 5. What is the length of its diagonal?': [
        'The diagonal is the hypotenuse of a right triangle with legs 12 and 5.',
        '√(12² + 5²) = √(144 + 25) = √169.',
        '= 13.',
],
    'What is the greatest common factor of 48 and 72?': [
        'Prime factors: 48 = 2⁴ × 3 and 72 = 2³ × 3².',
        'Take the lower power of each shared prime: 2³ × 3.',
        'GCF = 8 × 3 = 24.',
],
    'What is i⁴, where i² = −1?': [
        'i⁴ = (i²)².',
        '= (−1)².',
        '= 1.',
],
    'The ratio of boys to girls in a class is 3:4. If there are 28 students, how many are girls?': [
        'Boys : girls = 3 : 4, so there are 3 + 4 = 7 parts.',
        'Each part = 28 ÷ 7 = 4 students.',
        'Girls = 4 × 4 = 16.',
],
    'If f(x) = 2x + 1 and g(x) = x², what is g(f(3))?': [
        'Inside first: f(3) = 2(3) + 1 = 7.',
        'g(7) = 7² = 49.',
        'g(f(3)) = 49.',
],
    'What is the vertex of y = x² − 6x + 1?': [
        'Vertex x = −b/(2a) = 6/2 = 3.',
        'y = 3² − 6(3) + 1 = 9 − 18 + 1 = −8.',
        'Vertex (3, −8).',
],
    'If y varies directly with x and y = 12 when x = 4, what is y when x = 10?': [
        'Direct variation: y = kx. 12 = k(4), so k = 3.',
        'y = 3x.',
        'When x = 10, y = 30.',
],
    'Simplify (12x⁵)/(4x²).': [
        'Divide the coefficients: 12 ÷ 4 = 3.',
        'Subtract exponents: x^(5 − 2) = x³.',
        '3x³.',
],
    'Solve 3x − 7 = 2x + 5.': [
        'Subtract 2x: x − 7 = 5.',
        'Add 7: x = 12.',
],
    'A circle has circumference 18π. What is its area?': [
        'Circumference = 2πr = 18π, so r = 9.',
        'Area = πr² = π(81).',
        '= 81π.',
],
    'If f(x) = 3x² − 2x, what is f(−2)?': [
        'Substitute x = −2: 3(−2)² − 2(−2).',
        '= 3(4) + 4.',
        '= 16.',
],
    'Solve the system: 2x + y = 7 and x − y = 2.': [
        'Add the equations: 3x = 9, so x = 3.',
        'Substitute: 3 − y = 2.',
        'y = 1. Solution: (3, 1).',
],
    'Solve 5 − 2x ≥ 11.': [
        'Subtract 5: −2x ≥ 6.',
        'Divide by −2 and flip the sign: x ≤ −3.',
],
    'What is the area of a triangle with base 10 and height 7?': [
        'Triangle area = (1/2) × base × height.',
        '(1/2)(10)(7).',
        '= 35.',
],
    'If y varies inversely with x and y = 6 when x = 4, what is y when x = 8?': [
        'Inverse variation: xy = k. 4 × 6 = 24.',
        'When x = 8: 8y = 24.',
        'y = 3.',
],
    'Factor x² − 9x + 20.': [
        'Find two numbers that multiply to 20 and add to −9: −4 and −5.',
        'x² − 9x + 20 = (x − 4)(x − 5).',
],
    'How many different 2-person committees can be chosen from 6 people?': [
        "Order doesn't matter in a committee, so use combinations.",
        '6C2 = (6 × 5)/(2 × 1).',
        '= 15.',
],
    'Solve the system: x + y = 10 and x − y = 4.': [
        'Add the equations: 2x = 14, so x = 7.',
        'Substitute: 7 + y = 10.',
        'y = 3. Solution: (7, 3).',
],
    'Solve 3^(x + 1) = 81.': [
        'Write 81 as a power of 3: 81 = 3⁴.',
        'So x + 1 = 4.',
        'x = 3.',
],
    'In a 45-45-90 triangle with legs of 6, the hypotenuse is': [
        'In a 45-45-90 triangle, hypotenuse = leg × √2.',
        '6√2.',
],
    'What is the inverse of f(x) = 3x − 6?': [
        'Write y = 3x − 6, then swap x and y: x = 3y − 6.',
        'Solve for y: x + 6 = 3y.',
        'y = (x + 6)/3, so f⁻¹(x) = (x + 6)/3.',
],
    'What is 18 as a percent of 72?': [
        'Percent = part ÷ whole = 18 ÷ 72.',
        '= 0.25.',
        '= 25%.',
],
    'What is (2x²y)³?': [
        'Raise each factor to the 3rd power.',
        '2³ = 8; (x²)³ = x⁶; y³.',
        '8x⁶y³.',
],
    'What are the solutions of x² − 2x − 15 = 0?': [
        'Find two numbers that multiply to −15 and add to −2: −5 and 3.',
        '(x − 5)(x + 3) = 0.',
        'x = 5 or x = −3.',
],
    'What is the midpoint of (−4, 6) and (8, −2)?': [
        'Midpoint = ((−4 + 8)/2, (6 + (−2))/2).',
        '= (4/2, 4/2).',
        '= (2, 2).',
],
    'What is the vertex of y = (x − 3)² + 2?': [
        'Vertex form y = (x − h)² + k has vertex (h, k).',
        'h = 3 and k = 2.',
        'Vertex (3, 2).',
],
    'What is the distance between (−2, 3) and (4, 11)?': [
        'Distance = √((4 − (−2))² + (11 − 3)²).',
        '= √(6² + 8²) = √(36 + 64).',
        '= √100 = 10.',
],
    'What is the y-intercept of 3x − 4y = 12?': [
        'The y-intercept is where x = 0.',
        '3(0) − 4y = 12, so −4y = 12.',
        'y = −3.',
],
    'Solve |x − 4| = 9.': [
        '|x − 4| = 9 means x − 4 = 9 or x − 4 = −9.',
        'x = 13 or x = −5.',
],
    'What is the volume of a cylinder with radius 3 and height 5?': [
        'Cylinder volume = πr²h.',
        'π(3²)(5) = π(9)(5).',
        '= 45π.',
],
    'In a right triangle, the legs are 8 and 15. What is the hypotenuse?': [
        'Pythagorean theorem: c² = 8² + 15² = 64 + 225 = 289.',
        'c = √289 = 17.',
],
    'In a 30-60-90 triangle, the shortest side is 5. What is the hypotenuse?': [
        'In a 30-60-90 triangle, the hypotenuse is twice the shortest side.',
        '2 × 5 = 10.',
],
    'Factor 4x² − 25.': [
        '4x² = (2x)² and 25 = 5².',
        'Difference of squares: (2x − 5)(2x + 5).',
],
    'How many ways can 5 books be arranged on a shelf?': [
        'Arranging all 5 different books: 5 choices for the first spot, then 4, 3, 2, 1.',
        '5! = 5 × 4 × 3 × 2 × 1.',
        '= 120.',
],
    'What is √50 + √18?': [
        '√50 = √25 × √2 = 5√2.',
        '√18 = √9 × √2 = 3√2.',
        'Like radicals add: 5√2 + 3√2 = 8√2.',
],
    'A car travels 210 miles in 3.5 hours. What is its average speed?': [
        'Average speed = distance ÷ time.',
        '210 ÷ 3.5.',
        '= 60 mph.',
],
    'In right triangle ABC with right angle C, if sin A = 3/5, what is cos A?': [
        'sin A = opposite/hypotenuse = 3/5.',
        'Adjacent side = √(5² − 3²) = √16 = 4.',
        'cos A = adjacent/hypotenuse = 4/5.',
],
    'How many real solutions does x² + 4x + 5 = 0 have?': [
        'Discriminant = b² − 4ac = 4² − 4(1)(5) = 16 − 20 = −4.',
        'Negative, so no real solutions.',
        '0 real solutions.',
],
    'A bag has 4 red, 6 blue and 10 green marbles. What is the probability of drawing a blue marble?': [
        'Total marbles: 4 + 6 + 10 = 20.',
        'Blue: 6.',
        'Probability = 6/20 = 3/10.',
],
    'A population of 2,000 grows 5% per year. What is it after 2 years?': [
        '5% growth multiplies by 1.05 each year.',
        'After 2 years: 2,000 × 1.05² = 2,000 × 1.1025.',
        '= 2,205.',
],
    'What is |−7| − |3 − 10|?': [
        '|−7| = 7.',
        '|3 − 10| = |−7| = 7.',
        '7 − 7 = 0.',
],
    'If 3/x = 12/20, what is x?': [
        'Cross-multiply: 3 × 20 = 12 × x.',
        '60 = 12x.',
        'x = 5.',
],
    'What is the median of 3, 9, 2, 7, 5, 11?': [
        'Order the data: 2, 3, 5, 7, 9, 11.',
        'Six values: the median is the average of the 3rd and 4th, 5 and 7.',
        '(5 + 7)/2 = 6.',
],
    'Solve for y: 4x + 2y = 10.': [
        'Subtract 4x from both sides: 2y = 10 − 4x.',
        'Divide by 2: y = 5 − 2x.',
],
    'Solve 2(x + 4) = 5x − 1.': [
        'Distribute: 2x + 8 = 5x − 1.',
        'Subtract 2x: 8 = 3x − 1.',
        'Add 1: 9 = 3x.',
        'x = 3.',
],
    'What is 16^(3/4)?': [
        '16^(3/4): the 4 means fourth root, the 3 means cube.',
        '⁴√16 = 2.',
        '2³ = 8.',
],
    'A population grows from 200 to 250. What is the percent increase?': [
        'Change = 250 − 200 = 50.',
        'Percent increase = 50 ÷ 200 = 0.25.',
        '= 25%.',
],
    'Simplify √50.': [
        'The largest perfect-square factor of 50 is 25.',
        '√50 = √25 × √2.',
        '= 5√2.',
],
    'What is the slope of the line 4x − 2y = 8?': [
        'Solve for y: −2y = −4x + 8.',
        'Divide by −2: y = 2x − 4.',
        'Slope = 2.',
],
    'If x + y = 12 and x − y = 2, what is x?': [
        'Add the equations: 2x = 14.',
        'x = 7.',
],
    'What are the solutions of x² − 9x + 20 = 0?': [
        'Find two numbers that multiply to 20 and add to −9: −4 and −5.',
        '(x − 4)(x − 5) = 0.',
        'x = 4 or x = 5.',
],
    'If f(x) = 3x − 2 and g(x) = x², what is f(g(3))?': [
        'Inside first: g(3) = 3² = 9.',
        'f(9) = 3(9) − 2 = 25.',
        'f(g(3)) = 25.',
],
    'The graph of y = (x − 2)² + 5 has its vertex at': [
        'Vertex form a(x − h)² + k has vertex (h, k).',
        'h = 2, k = 5.',
        'Vertex (2, 5).',
],
    'What is the sum of the interior angles of a hexagon?': [
        'Sum = (n − 2) × 180.',
        '(6 − 2) × 180 = 720°.',
],
    'A circle has area 36π. What is its circumference?': [
        'Area = πr² = 36π, so r = 6.',
        'Circumference = 2πr = 2π(6).',
        '= 12π.',
],
    'In a 30-60-90 triangle, the hypotenuse is 10. How long is the side opposite 30°?': [
        'In a 30-60-90 triangle, the side opposite 30° is half the hypotenuse.',
        '10 ÷ 2 = 5.',
],
    'In a right triangle, the side opposite θ is 8 and the hypotenuse is 17. What is cos θ?': [
        'Find the adjacent side: √(17² − 8²) = √(289 − 64) = √225 = 15.',
        'cos θ = adjacent/hypotenuse.',
        '= 15/17.',
],
    'How many radians are in 135°?': [
        'Multiply by π/180.',
        '135π/180.',
        'Simplify by 45: 3π/4.',
],
    'What is the period of y = 3 sin(2x)?': [
        'For y = a sin(bx), the period is 2π/b.',
        'b = 2.',
        'Period = π. (The 3 changes amplitude, not period.)',
],
    'The mean of 4 numbers is 15. A fifth number makes the mean 17. What is the fifth number?': [
        'Sum of 4 numbers = 4 × 15 = 60.',
        'Sum of 5 numbers = 5 × 17 = 85.',
        'Fifth number = 85 − 60 = 25.',
],
    'A fair die is rolled twice. What is the probability of rolling two sixes?': [
        'Each roll is independent with P(six) = 1/6.',
        'Multiply: (1/6)(1/6).',
        '= 1/36.',
],
    'How many ways can a 2-person team be chosen from 6 people?': [
        "Order doesn't matter, so use combinations: 6C2.",
        '(6 × 5)/(2 × 1) = 30/2.',
        '= 15.',
],
    'If y is inversely proportional to x and y = 10 when x = 2, what is y when x = 5?': [
        'Inverse variation: xy = k. 2 × 10 = 20.',
        'When x = 5: 5y = 20.',
        'y = 4.',
],
    'A cyclist rides 30 miles at 15 mph and returns 30 miles at 10 mph. What is the average speed for the round trip?': [
        'Average speed = total distance ÷ total time, not the average of the speeds.',
        'Time out: 30 ÷ 15 = 2 hours. Time back: 30 ÷ 10 = 3 hours.',
        'Total: 60 miles in 5 hours.',
        'Average speed = 12 mph.',
],
    'How many cubic feet are in one cubic yard?': [
        '1 yard = 3 feet.',
        'A cubic yard is 3 ft × 3 ft × 3 ft.',
        '= 27 cubic feet.',
],
    'In the model C = 40 + 12h for a repair bill, what does 12 represent?': [
        'In C = 40 + 12h, 40 is the fixed fee and 12 multiplies the hours.',
        'So 12 is the cost per hour.',
],
    'What is the value of −4²?': [
        'Order of operations: exponents come before the negative sign.',
        '−4² = −(4²) = −(16).',
        '= −16. (Only (−4)² equals 16.)',
],
    'If 2x + 3 = 11, what is 4x + 6?': [
        'Notice 4x + 6 = 2(2x + 3).',
        '2 × 11 = 22.',
],
}
