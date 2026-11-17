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
    {"id": "school.math.biggest_number",
     "any": ["biggest number", "largest number", "highest number", "greatest number", "numbers ever end",
             "do numbers end", "numbers go on forever", "do numbers go on", "count forever", "count to infinity",
             "is there an end to numbers", "numbers stop"],
     "not": ["lottery", "phone", "jersey", "dice", "powerball", "bingo", "card", "excel", "calculator", "sequence",
             "pattern", "list", "these numbers", "which number", "of these", "my numbers", "sudoku", "score"],
     "answers": ["There is no biggest number: whatever number you think of, you can always add 1 to get a bigger one, "
                 "so numbers go on forever. That endlessness is what infinity means. Some huge numbers do have names, "
                 "like a googol, which is 1 followed by 100 zeros."]},
]
