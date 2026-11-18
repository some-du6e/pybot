"""Grade-school maths concepts asked as how-to questions: finding an average, the order of
operations, the area of a triangle, rectangle and circle, the volume of a box, and whether
there is a biggest number.

Definitions (fraction, percentage, variable, equation, place value) are glossary terms in
pybot/glossary/maths.py; mean/median/mode and area/perimeter are compare pairs; sums, products
and number patterns belong to task #133."""

_MEASURE_NOT = ["room", "house", "garden", "yard", "lawn", "carpet", "floor", "flooring", "tile*", "paint", "wall",
                "walls", "rug", "land", "acre*", "property", "pizza", "excel", "spreadsheet"]

ENTRIES = [
    {"id": "school.math.average",
     "any": ["find the average", "find an average", "find the mean", "calculate the average", "calculate an average",
             "calculate the mean", "work out the average", "work out the mean", "get the average", "compute the average",
             "figure out the average", "average of a set", "average of numbers", "average of some numbers",
             "average of a group", "how do you average", "how to average", "how do i average",
             "what is an average", "what does average mean", "what is the mean in math", "what is mean in math"],
     "not": ["grade point", "gpa", "salary", "speed", "pace", "income", "rent", "price", "cost", "temperature",
             "rainfall", "weight", "height", "steps", "sleep", "average person", "average american", "average adult",
             "average family", "average cost", "average price", "excel", "spreadsheet", "google sheets", "median",
             "mode", "weighted", "moving average"],
     "answers": ["To find the average (the mean), add up all the numbers and divide by how many numbers there are. "
                 "For 4, 7 and 10: 4 + 7 + 10 = 21, and 21 ÷ 3 = 7, so the average is 7. It gives one number that "
                 "sits in the middle of the group."]},
    {"id": "school.math.order_of_operations",
     "any": ["order of operations", "order of operation", "pemdas", "bodmas", "bidmas", "gemdas",
             "please excuse my dear aunt sally", "multiply or add first", "add or multiply first",
             "multiplication before addition", "multiply before you add", "multiply before adding",
             "divide before you add", "brackets first", "parentheses first"],
     "answers": ["The order of operations says which part of a math problem to do first: Parentheses, Exponents, "
                 "then Multiplication and Division from left to right, then Addition and Subtraction from left to "
                 "right (PEMDAS, or BODMAS in the UK). So 2 + 3 × 4 = 2 + 12 = 14, not 20."]},
    {"id": "school.math.triangle_area",
     "any": ["area of a triangle", "area of triangle", "area of a right triangle", "triangle area", "triangle's area",
             "area of the triangle", "area of triangles", "area of a right angled triangle"],
     "not": ["perimeter", "hypotenuse", "pythagor*", "angles", "equilateral triangle height"],
     "answers": ["The area of a triangle is half the base times the height: A = ½ × b × h. The height is the "
                 "straight-up distance from the base to the top corner, at a right angle to the base. A triangle "
                 "with a 6 cm base and 4 cm height has an area of ½ × 6 × 4 = 12 square centimeters."]},
    {"id": "school.math.rectangle_area",
     "any": ["area of a rectangle", "area of rectangle", "area of a square", "area of square", "rectangle area",
             "square area", "area of the rectangle", "area of rectangles", "area of a rectangular",
             "area of a shape", "how do you find area", "how do i find area", "how to find area",
             "how do you calculate area", "how to calculate area", "how do you work out area"],
     "not": _MEASURE_NOT + ["triangle*", "circle*", "perimeter", "square feet", "square foot", "square meters",
                            "square metres", "acreage"],
     "answers": ["To find the area of a rectangle, multiply its length by its width: a rectangle 5 cm long and 3 cm "
                 "wide has an area of 5 × 3 = 15 square centimeters. A square has equal sides, so you just multiply "
                 "the side by itself (4 × 4 = 16). Area is always in square units, like cm² or square feet."]},
    {"id": "school.math.circle_area",
     "any": ["area of a circle", "area of circle", "circle area", "area of the circle", "area of circles",
             "circumference of a circle", "circumference of circle", "circle circumference", "area of a round"],
     "not": _MEASURE_NOT,
     "answers": ["The area of a circle is pi times the radius squared: A = πr², with π about 3.14. For a circle with "
                 "a 3 cm radius, that's 3.14 × 3 × 3 ≈ 28.3 square centimeters. The distance around it, the "
                 "circumference, is 2πr, or π times the diameter."]},
    {"id": "school.math.box_volume",
     "any": ["volume of a cube", "volume of cube", "volume of a box", "volume of a rectangular prism",
             "volume of a cuboid", "volume of a rectangular", "how do you find volume", "how to find volume",
             "how do you calculate volume", "how to calculate volume", "volume of a shape"],
     "not": ["music", "sound", "speaker*", "tv", "phone", "headphone*", "hair", "lash*", "sales", "trading",
             "stock*", "cylinder*", "sphere*", "cone*", "pool", "tank", "aquarium"],
     "answers": ["To find the volume of a box (a rectangular prism), multiply length × width × height: a box 4 cm "
                 "long, 3 cm wide and 2 cm high holds 4 × 3 × 2 = 24 cubic centimeters. For a cube all three are "
                 "the same, so a 3 cm cube is 3 × 3 × 3 = 27 cm³. Volume is always in cubic units."]},
    # Asks about the biggest numbers people meet day to day want billions and trillions, not infinity.
    {"id": "school.math.biggest_everyday_number",
     "any": ["biggest number", "largest number", "highest number", "biggest numbers", "largest numbers"],
     "also": [["everyday", "every day", "day to day", "daily life", "real life", "normal life", "actually use",
               "we use", "people use", "used in", "commonly used", "in the news", "regular life"]],
     "not": ["lottery", "phone", "jersey", "dice", "powerball", "bingo", "card", "excel", "calculator", "sequence",
             "pattern", "list", "these numbers", "which number", "of these", "my numbers", "sudoku", "score"],
     "weight": 0.05,
     "answers": ["Day to day, the largest numbers most of us run into are billions and trillions: the world has "
                 "about 8 billion people, and national budgets and debts run into the trillions of dollars. Science "
                 "names bigger ones, like a quadrillion or a googol (1 followed by 100 zeros), but there's no largest "
                 "number at all."]},
    {"id": "school.math.biggest_number",
     "any": ["biggest number", "largest number", "highest number", "greatest number", "numbers ever end",
             "do numbers end", "numbers go on forever", "do numbers go on", "count forever", "count to infinity",
             "is there an end to numbers", "numbers stop"],
     "not": ["lottery", "phone", "jersey", "dice", "powerball", "bingo", "card", "excel", "calculator", "sequence",
             "pattern", "list", "these numbers", "which number", "of these", "my numbers", "sudoku", "score"],
     "answers": ["There is no biggest number: whatever number you think of, you can always add 1 to get a bigger one, "
                 "so numbers go on forever. That endlessness is what infinity means. Some huge numbers do have names, "
                 "like a googol, which is 1 followed by 100 zeros."]},

    {"id": "school.math.rounding",
     "any": ["round numbers", "round a number", "round off", "rounding numbers", "rounding off", "round to the nearest",
             "rounding to the nearest", "how do you round", "how to round", "how do i round", "round up or down",
             "round decimals", "rounding decimals", "what is rounding", "rounding in math"],
     "not": ["golf", "boxing", "round trip", "round of", "rounds of", "cocktail", "drinks", "bread", "dough",
             "meatball*", "face", "table", "corners", "edges", "shoulders", "hair"],
     "answers": ["To round a number, look at the digit just to the right of the place you're rounding to: if it's 5 or "
                 "more, round up; if it's 4 or less, round down. So 47 rounded to the nearest ten is 50, 43 becomes 40, "
                 "and 3.27 rounded to one decimal place is 3.3."]},
    {"id": "school.math.big_number_zeros",
     "any": ["zeros in a billion", "zeros in a million", "zeros in a trillion", "zeroes in a billion",
             "zeroes in a million", "zeroes in a trillion", "zeros does a billion", "zeros does a million",
             "zeros does a trillion", "zeros are in a", "zeros in a thousand", "how many zeros", "how many zeroes",
             "what comes after a trillion", "what comes after trillion", "what comes after a billion",
             "zeros are there in a"],
     "answers": ["A million has 6 zeros (1,000,000), a billion has 9 (1,000,000,000) and a trillion has 12. Each step up "
                 "is 1,000 times bigger, and after a trillion come a quadrillion (15 zeros) and a quintillion (18). A "
                 "googol has 100 zeros."]},
    {"id": "school.math.zero_even",
     "any": ["zero an even number", "zero even", "0 an even number", "0 even", "is zero odd", "is 0 odd",
             "zero odd or even", "zero even or odd", "0 odd or even", "0 even or odd"],
     "answers": ["Yes, zero is an even number. An even number is any whole number that divides by 2 with nothing left "
                 "over, and 0 ÷ 2 = 0 exactly. It also fits the pattern on the number line, where odd and even take "
                 "turns: -1 is odd, 0 is even and 1 is odd."]},
    {"id": "school.math.one_prime",
     "any": ["1 a prime number", "one a prime number", "1 a prime", "one a prime", "is 1 prime", "is one prime",
             "1 considered prime", "one considered prime", "1 not a prime", "one not a prime", "1 not prime",
             "one not prime", "smallest prime number", "smallest prime", "2 a prime number", "is 2 prime",
             "two a prime number", "only even prime", "1 is not prime", "1 is not a prime", "one is not prime",
             "one is not a prime", "1 count as prime", "1 count as a prime", "one count as a prime", "1 counts as prime",
             "1 counts as a prime", "1 counted as prime", "1 counted as a prime", "1 is a prime", "one is a prime"],
     "answers": ["1 is not a prime number, but 2 is. A prime has exactly two different factors, 1 and itself: 2 has 1 "
                 "and 2, while 1 has only one factor. So the smallest prime is 2, which is also the only even prime, and "
                 "after it come 3, 5, 7, 11 and 13."]},
    {"id": "school.math.add_fractions",
     "any": ["add fractions", "adding fractions", "add two fractions", "subtract fractions", "subtracting fractions",
             "adding and subtracting fractions", "add and subtract fractions", "fractions with different denominators",
             "common denominator"],
     "answers": ["To add fractions, first give them the same bottom number (a common denominator), then add the top "
                 "numbers and keep the bottom. For 1/2 + 1/3, change them to 3/6 + 2/6, which makes 5/6. If the bottoms "
                 "already match, just add the tops: 2/7 + 3/7 = 5/7. Subtracting works the same way."]},
    {"id": "school.math.multiply_fractions",
     "any": ["multiply fractions", "multiplying fractions", "multiply two fractions", "divide fractions",
             "dividing fractions", "times fractions", "multiply a fraction", "divide a fraction"],
     "answers": ["To multiply fractions, multiply the tops together and the bottoms together: 2/3 × 3/4 = 6/12, which "
                 "simplifies to 1/2. To divide, flip the second fraction upside down and multiply: 1/2 ÷ 1/4 = "
                 "1/2 × 4/1 = 2."]},
    {"id": "school.math.fraction_decimal_convert",
     "any": ["fraction to a decimal", "fraction into a decimal", "fractions to decimals", "fractions into decimals",
             "convert a fraction", "convert fractions", "change a fraction to a decimal", "turn a fraction into a decimal",
             "decimal to a fraction", "decimals to fractions", "decimal into a fraction", "convert a decimal"],
     "answers": ["To turn a fraction into a decimal, divide the top number by the bottom one: 3/4 is 3 ÷ 4 = 0.75, and "
                 "1/8 is 0.125. Going the other way, write the decimal over 10, 100 or 1,000 and simplify: 0.6 = 6/10 = "
                 "3/5."]},
    {"id": "school.math.angle_sums",
     "any": ["degrees in a triangle", "degrees are in a triangle", "angles in a triangle", "angles of a triangle add",
             "triangle add up to", "triangle's angles", "degrees in a circle", "degrees are in a circle",
             "degrees in a square", "degrees in a rectangle", "angles in a square", "angles add up to",
             "angles of a triangle", "angles in a quadrilateral"],
     "not": ["weather", "temperature", "oven", "bake", "college degree*", "university"],
     "answers": ["The three angles of any triangle always add up to 180 degrees, so if two are 90° and 60°, the third "
                 "must be 30°. Any four-sided shape, like a square or rectangle, adds up to 360°, and a full circle is "
                 "also 360°."]},
]
