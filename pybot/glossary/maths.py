"""Maths terms: numbers and operations, fractions and statistics, geometry and shapes,
measurement units and time."""

_MATH = ["math", "maths", "mathematics", "number", "numbers", "statistics", "data", "set", "average", "median",
         "mean", "mode", "values", "class", "homework"]

TERMS = [
    # numbers
    {"term": "prime number", "aka": ["prime"],
     "def": "A prime number is a whole number greater than 1 whose only factors are 1 and itself. 2, 3, 5, 7, 11 and "
            "13 are primes; 9 isn't, because 3 × 3 = 9, and 2 is the only even prime."},
    {"term": "composite number",
     "def": "A composite number is a whole number greater than 1 that has more factors than just 1 and itself. 4, 6, "
            "8, 9 and 12 are composite, because 12, for example, can be divided evenly by 2, 3, 4 and 6."},
    {"term": "even number",
     "def": "An even number is any whole number that can be divided by 2 with nothing left over, like 2, 4, 6, 10 and "
            "100. Even numbers always end in 0, 2, 4, 6 or 8."},
    {"term": "odd number",
     "def": "An odd number is a whole number that leaves a remainder of 1 when divided by 2, like 1, 3, 5, 7 and 99. "
            "Odd numbers always end in 1, 3, 5, 7 or 9."},
    {"term": "whole number",
     "def": "Whole numbers are the counting numbers plus zero: 0, 1, 2, 3 and so on, with no fractions, decimals or "
            "negatives."},
    {"term": "integer",
     "def": "An integer is any whole number, positive, negative or zero, with no fraction or decimal part. -3, 0, 7 "
            "and 250 are integers, but 2.5 and ½ aren't."},
    {"term": "negative number",
     "def": "A negative number is a number less than zero, written with a minus sign, like -5. You see them in "
            "temperatures below freezing (-10 °C) and bank balances in overdraft."},
    {"term": "natural number", "aka": ["counting number", "counting numbers"],
     "def": "Natural numbers are the numbers we count with: 1, 2, 3, 4 and so on (some definitions include 0). They "
            "never include fractions, decimals or negative numbers."},
    {"term": "rational number",
     "def": "A rational number is any number that can be written as a fraction of two integers, like ½, -3 (which is "
            "-3/1) or 0.75 (which is 3/4). Numbers like pi and the square root of 2 can't, so they're irrational."},
    {"term": "irrational number",
     "def": "An irrational number can't be written as a simple fraction, and its decimals go on forever without "
            "repeating. Pi (3.14159...) and the square root of 2 (1.41421...) are irrational."},
    {"term": "digit",
     "def": "A digit is one of the ten symbols we use to write numbers: 0, 1, 2, 3, 4, 5, 6, 7, 8 and 9. The number "
            "507 has three digits."},
    {"term": "place value",
     "def": "Place value is the value a digit has because of where it sits in a number. In 352, the 3 means 3 "
            "hundreds, the 5 means 5 tens and the 2 means 2 ones."},
    {"term": "zero",
     "def": "Zero is the number that means none at all, and it's the only number that's neither positive nor "
            "negative. Adding zero to a number leaves it the same, multiplying by zero always gives zero, and you "
            "can't divide by zero."},
    {"term": "infinity",
     "def": "Infinity is the idea of something with no end: bigger than any number you can name. You can always add 1 "
            "to any number, so the counting numbers go on forever; its symbol is ∞."},
    {"term": "roman numerals", "aka": ["roman numeral"], "no_plural": True,
     "def": "Roman numerals are the number system of ancient Rome, using letters: I = 1, V = 5, X = 10, L = 50, "
            "C = 100, D = 500 and M = 1,000. A smaller numeral before a bigger one subtracts, so IV is 4 and IX is 9, "
            "and 2024 is MMXXIV."},
    {"term": "factor", "sense": _MATH + ["multiply", "divide", "divided", "evenly", "prime", "multiplication"],
     "def": "In math, a factor is a number that divides into another number exactly, with no remainder. The factors "
            "of 12 are 1, 2, 3, 4, 6 and 12."},
    {"term": "multiple", "sense": _MATH + ["multiply", "times", "table", "tables", "multiplication", "common"],
     "def": "A multiple is what you get when you multiply a number by a whole number. The multiples of 4 are 4, 8, 12, "
            "16 and so on, which is just the 4 times table."},
    {"term": "least common multiple", "aka": ["lowest common multiple", "lcm"],
     "def": "The least common multiple (LCM) of two numbers is the smallest number that both divide into evenly. For "
            "4 and 6 it's 12, since 12 is the first number in both the 4 and 6 times tables."},
    {"term": "greatest common factor", "aka": ["highest common factor", "greatest common divisor", "gcf", "hcf",
                                               "gcd"],
     "def": "The greatest common factor (GCF) of two numbers is the biggest number that divides into both evenly. For "
            "12 and 18 it's 6, which is handy for simplifying fractions like 12/18 to 2/3."},
    {"term": "sum", "sense": _MATH + ["add", "adding", "addition", "plus", "total"],
     "def": "The sum is the answer you get when you add numbers together. The sum of 4 and 5 is 9."},
    {"term": "product", "sense": _MATH + ["multiply", "multiplying", "multiplication", "times"],
     "def": "In math, the product is the answer you get when you multiply numbers. The product of 6 and 7 is 42."},
    {"term": "quotient",
     "def": "The quotient is the answer to a division problem. In 20 ÷ 4 = 5, the quotient is 5."},
    {"term": "remainder",
     "def": "A remainder is the amount left over when one number doesn't divide into another evenly. 17 ÷ 5 is 3 with "
            "a remainder of 2, because 5 × 3 = 15 and 2 is left."},
    {"term": "addition",
     "def": "Addition is combining numbers to find their total, shown with the plus sign (+). 3 + 4 = 7, and the order "
            "doesn't matter: 4 + 3 is also 7."},
    {"term": "subtraction",
     "def": "Subtraction is taking one number away from another to find the difference, shown with the minus sign "
            "(-). 10 - 4 = 6, and you can check it by adding back: 6 + 4 = 10."},
    {"term": "multiplication",
     "def": "Multiplication is a quick way of adding the same number over and over, shown with × or *. 4 × 3 means "
            "three groups of four, 4 + 4 + 4, which is 12."},
    {"term": "division",
     "sense": _MATH + ["divide", "dividing", "share", "split", "groups", "equal", "equally", "multiplication"],
     "def": "Division is splitting a number into equal groups, shown with ÷ or /. 12 ÷ 3 = 4 means 12 shared into 3 "
            "equal groups gives 4 in each; it's the opposite of multiplication."},
    {"term": "equation",
     "def": "An equation is a math statement showing that two things are equal, with an equals sign between them. "
            "2 + 3 = 5 is an equation, and so is x + 4 = 10, which you solve to find x = 6."},
    {"term": "variable", "sense": _MATH + ["algebra", "equation", "equations", "letter", "experiment", "science",
                                           "x", "unknown", "solve"],
     "def": "In math, a variable is a letter, like x or y, that stands for an unknown or changing number. In x + 3 = 8 "
            "the variable x is 5; in a science experiment, the variable is the thing you change or measure."},
    {"term": "algebra",
     "def": "Algebra is the part of math that uses letters and symbols, like x and y, to stand for unknown numbers and "
            "describe relationships. Solving 2x + 3 = 11 to find that x = 4 is algebra."},
    {"term": "geometry",
     "def": "Geometry is the branch of math about shapes, sizes, angles and space: points, lines, triangles, circles, "
            "cubes and how to measure them. Working out the area of a room or the angles of a triangle is geometry."},
    {"term": "exponent", "aka": ["power of a number"],
     "def": "An exponent is the small raised number that says how many times to multiply a number by itself. In 2³ "
            "the exponent is 3, so it means 2 × 2 × 2 = 8."},
    {"term": "square root",
     "def": "The square root of a number is the value that, multiplied by itself, gives that number. The square root "
            "of 25 is 5, because 5 × 5 = 25, and it's written with the √ symbol."},
    {"term": "square number", "aka": ["perfect square"],
     "def": "A square number is what you get when you multiply a whole number by itself: 1, 4, 9, 16, 25 and so on. "
            "They're called square because that many dots can be arranged into a perfect square."},
    {"term": "fraction",
     "def": "A fraction shows part of a whole, written as one number over another. In ¾, the bottom number (the "
            "denominator) says the whole is split into 4 equal parts, and the top (the numerator) says you have 3 of "
            "them."},
    {"term": "numerator",
     "def": "The numerator is the top number of a fraction; it tells you how many parts you have. In ⅗, the numerator "
            "is 3."},
    {"term": "denominator",
     "def": "The denominator is the bottom number of a fraction; it tells you how many equal parts the whole is split "
            "into. In ⅗, the denominator is 5."},
    {"term": "equivalent fractions", "aka": ["equivalent fraction"], "no_plural": True,
     "def": "Equivalent fractions look different but have the same value, like ½, 2/4 and 4/8. You make one by "
            "multiplying or dividing the top and bottom by the same number."},
    {"term": "improper fraction",
     "def": "An improper fraction has a numerator bigger than or equal to its denominator, like 7/4. It's worth one "
            "whole or more, and 7/4 can also be written as the mixed number 1¾."},
    {"term": "mixed number",
     "def": "A mixed number is a whole number and a fraction together, like 2½ (two and a half). It can be rewritten "
            "as an improper fraction: 2½ = 5/2."},
    {"term": "decimal", "aka": ["decimal number"],
     "def": "A decimal is a way of writing a number that has a part smaller than one, using a decimal point. 0.5 is "
            "the same as ½, and in 3.25 the digits after the point mean 2 tenths and 5 hundredths."},
    {"term": "percentage", "aka": ["percent"],
     "def": "A percentage is a number out of 100, shown with the % sign. 25% means 25 out of every 100, the same as "
            "¼; to find 25% of 80, multiply 80 by 0.25 to get 20."},
    {"term": "ratio",
     "def": "A ratio compares two amounts, showing how much of one there is for each of the other. If a recipe uses 2 "
            "cups of flour for every 1 cup of sugar, the ratio is 2:1."},
    {"term": "proportion", "sense": _MATH + ["ratio", "ratios", "equal", "fractions"],
     "def": "A proportion is a statement that two ratios are equal, like 1/2 = 4/8. If 2 tickets cost $10, a "
            "proportion tells you 6 tickets cost $30."},
    {"term": "probability",
     "def": "Probability is how likely something is to happen, from 0 (impossible) to 1 (certain). A coin toss has a "
            "probability of ½, or 50%, of landing on heads, and rolling a 6 on a die has a probability of 1/6."},
    {"term": "mean", "aka": ["average", "arithmetic mean"],
     "sense": _MATH + ["calculate", "find", "add", "divide", "scores", "test", "grades"],
     "def": "The mean, or average, is the total of a set of numbers divided by how many numbers there are. For 2, 4 "
            "and 9, the mean is (2 + 4 + 9) ÷ 3 = 5."},
    {"term": "median", "sense": _MATH + ["middle", "order", "income", "price", "average", "salary"],
     "def": "The median is the middle number when a set of numbers is put in order. For 3, 7 and 9 the median is 7; "
            "with an even count, like 2, 4, 6 and 8, it's the mean of the two middle numbers, 5."},
    {"term": "mode", "sense": _MATH + ["often", "most", "frequent", "common", "average", "median"],
     "def": "The mode is the number that appears most often in a set of data. In 2, 3, 3, 5 and 7 the mode is 3; a "
            "set can have more than one mode, or none."},
    {"term": "range", "sense": _MATH + ["highest", "lowest", "smallest", "largest", "subtract", "difference"],
     "def": "In math, the range is the difference between the largest and smallest numbers in a set. For 4, 9 and 15 "
            "the range is 15 - 4 = 11."},
    {"term": "graph", "sense": _MATH + ["chart", "bar", "line", "axis", "plot", "show", "science", "pie"],
     "def": "A graph is a picture that shows data or the relationship between numbers. Bar graphs compare amounts, "
            "line graphs show change over time, and pie charts show parts of a whole."},
    {"term": "bar graph", "aka": ["bar chart"],
     "def": "A bar graph uses rectangular bars of different lengths to compare amounts. A bar graph of favorite fruits "
            "might show a tall bar for apples and a short one for kiwis, making it easy to see which is most "
            "popular."},
    {"term": "pie chart", "aka": ["pie graph", "circle graph"],
     "def": "A pie chart is a circle divided into slices, where each slice shows a part of the whole. If half a class "
            "likes pizza best, the pizza slice fills half the circle."},
    {"term": "line graph",
     "def": "A line graph shows how something changes over time by plotting points and joining them with a line. It's "
            "great for showing a city's temperature month by month or a plant's growth day by day."},
    {"term": "pi",
     "def": "Pi (π) is the number you get when you divide any circle's circumference by its diameter, about 3.14159. "
            "Its decimals go on forever without repeating, and it's used to find a circle's area (πr²) and "
            "circumference (2πr)."},
    # geometry and shapes
    {"term": "shape", "sense": ["geometry", "math", "maths", "2d", "3d", "sides", "flat", "solid"],
     "def": "A shape is the outline or form of something. Flat 2D shapes like circles, triangles and squares have "
            "length and width, while 3D shapes like cubes, spheres and cones also have depth."},
    {"term": "polygon",
     "def": "A polygon is a flat, closed shape made of straight sides. Triangles (3 sides), squares (4), pentagons (5), "
            "hexagons (6) and octagons (8) are polygons; circles aren't, because they have no straight sides."},
    {"term": "triangle",
     "def": "A triangle is a flat shape with three straight sides and three corners, and its angles always add up to "
            "180 degrees. Triangles can be equilateral (all sides equal), isosceles (two equal) or scalene (none)."},
    {"term": "equilateral triangle",
     "def": "An equilateral triangle has three equal sides and three equal angles, each 60 degrees."},
    {"term": "isosceles triangle",
     "def": "An isosceles triangle has two sides of equal length, and the two angles opposite those sides are equal "
            "too."},
    {"term": "scalene triangle",
     "def": "A scalene triangle has three sides of different lengths and three different angles."},
    {"term": "right triangle", "aka": ["right angled triangle", "right-angled triangle"],
     "def": "A right triangle has one 90-degree angle, like the corner of a square. Its longest side, opposite the "
            "right angle, is the hypotenuse, and the Pythagorean theorem a² + b² = c² links its sides."},
    {"term": "square", "sense": ["shape", "shapes", "geometry", "math", "maths", "sides", "rectangle", "angles",
                                 "polygon", "quadrilateral"],
     "def": "A square is a flat shape with four equal sides and four right angles (90 degrees each). It's a special "
            "kind of rectangle, and its area is one side times itself."},
    {"term": "rectangle",
     "def": "A rectangle is a flat shape with four sides and four right angles, where opposite sides are equal and "
            "parallel. A door, a phone screen and a sheet of paper are rectangles; its area is length times width."},
    {"term": "circle",
     "sense": ["shape", "shapes", "geometry", "math", "maths", "radius", "diameter", "round", "area", "center"],
     "def": "A circle is a perfectly round flat shape where every point on the edge is the same distance from the "
            "center. That distance is the radius, twice the radius is the diameter, and the distance around is the "
            "circumference."},
    {"term": "oval",
     "def": "An oval is a rounded shape like a stretched circle or an egg outline. In math, a precise oval is called "
            "an ellipse, and planets orbit the Sun in ellipses."},
    {"term": "quadrilateral",
     "def": "A quadrilateral is any flat shape with four straight sides and four corners, and its angles add up to "
            "360 degrees. Squares, rectangles, rhombuses, trapezoids and parallelograms are all quadrilaterals."},
    {"term": "parallelogram",
     "def": "A parallelogram is a four-sided shape whose opposite sides are parallel and equal in length, like a "
            "rectangle pushed over to one side. Rectangles, squares and rhombuses are special parallelograms."},
    {"term": "rhombus",
     "def": "A rhombus is a four-sided shape with all four sides the same length, like a diamond. Its opposite sides "
            "are parallel, and a square is a rhombus with right angles."},
    {"term": "trapezoid", "aka": ["trapezium"],
     "def": "A trapezoid (called a trapezium in British English) is a four-sided shape with exactly one pair of "
            "parallel sides, like a triangle with its top cut off."},
    {"term": "pentagon",
     "def": "A pentagon is a flat shape with five straight sides and five angles. A regular pentagon has equal sides "
            "and angles of 108 degrees, and the US Department of Defense headquarters is named after its shape."},
    {"term": "hexagon",
     "def": "A hexagon is a flat shape with six straight sides and six angles. Honeycomb cells and the tiles on many "
            "bathroom floors are hexagons, because they fit together with no gaps."},
    {"term": "octagon",
     "def": "An octagon is a flat shape with eight straight sides and eight angles. A stop sign is the most famous "
            "octagon."},
    {"term": "cube",
     "def": "A cube is a 3D shape with six identical square faces, 12 equal edges and 8 corners (vertices). Dice and "
            "sugar cubes are cubes."},
    {"term": "sphere",
     "def": "A sphere is a perfectly round 3D shape, like a ball, where every point on its surface is the same "
            "distance from the center. Balls, bubbles and planets are roughly spherical."},
    {"term": "cylinder",
     "def": "A cylinder is a 3D shape with two identical circular ends joined by one curved surface, like a soup can "
            "or a toilet paper tube."},
    {"term": "cone",
     "sense": ["shape", "shapes", "geometry", "math", "maths", "3d", "solid", "base", "faces", "volume", "point"],
     "def": "A cone is a 3D shape with a flat circular base that narrows to a point at the top, called the apex. Ice "
            "cream cones and traffic cones are everyday examples."},
    {"term": "pyramid",
     "sense": ["shape", "shapes", "geometry", "math", "maths", "3d", "solid", "base", "faces", "triangle",
               "triangular", "square"],
     "def": "In geometry, a pyramid is a 3D shape with a flat base, usually a square or triangle, and triangular sides "
            "that meet at a point at the top. A square pyramid has 5 faces, 8 edges and 5 vertices."},
    {"term": "vertex", "aka": ["vertices"], "no_plural": True,
     "def": "A vertex is a corner where two or more edges or lines meet. A triangle has 3 vertices, and a cube has 8."},
    {"term": "edge", "sense": ["shape", "shapes", "geometry", "math", "maths", "3d", "cube", "faces", "vertices",
                               "solid"],
     "def": "In geometry, an edge is the line where two faces of a 3D shape meet. A cube has 12 edges."},
    {"term": "face", "sense": ["shape", "shapes", "geometry", "math", "maths", "3d", "cube", "edges", "vertices",
                               "solid", "flat"],
     "def": "In geometry, a face is a flat surface of a 3D shape. A cube has 6 square faces, and a triangular pyramid "
            "has 4 triangular faces."},
    {"term": "angle",
     "def": "An angle is the amount of turn between two lines that meet at a point, measured in degrees. A right angle "
            "is 90 degrees, like the corner of a book; smaller angles are acute and bigger ones up to 180 degrees are "
            "obtuse."},
    {"term": "right angle",
     "def": "A right angle is an angle of exactly 90 degrees, a quarter turn, like the corner of a square or a sheet "
            "of paper. It's often marked with a little square in the corner."},
    {"term": "acute angle",
     "def": "An acute angle is any angle smaller than 90 degrees, sharper than the corner of a square, like the tip "
            "of a slice of pizza."},
    {"term": "obtuse angle",
     "def": "An obtuse angle is bigger than 90 degrees but smaller than 180 degrees, wider than a square corner, like "
            "a reclining chair leaning back."},
    {"term": "straight angle",
     "def": "A straight angle is exactly 180 degrees: its two arms point in opposite directions and form a straight "
            "line."},
    {"term": "protractor",
     "def": "A protractor is a half-circle (or full-circle) measuring tool marked from 0 to 180 degrees, used to "
            "measure and draw angles."},
    {"term": "parallel lines",
     "def": "Parallel lines are lines on a flat surface that always stay the same distance apart and never meet, like "
            "railroad tracks or the opposite edges of a ruler."},
    {"term": "perpendicular lines", "aka": ["perpendicular"],
     "def": "Perpendicular lines cross each other at a right angle (90 degrees), like the lines of a plus sign or the "
            "corner where a wall meets the floor."},
    {"term": "symmetry", "aka": ["line of symmetry", "lines of symmetry", "symmetrical"],
     "def": "Symmetry is when one half of a shape is a mirror image of the other half. The line dividing them is the "
            "line of symmetry: a butterfly has one, and a square has four."},
    {"term": "tessellation",
     "def": "A tessellation is a repeating arrangement of tiles or shapes covering a flat surface completely, with no "
            "gaps or overlaps. "
            "Honeycombs, brick walls, checkerboards and many floor tiles are tessellations, and the artist M. C. "
            "Escher made famous ones with interlocking animals."},
    {"term": "perimeter",
     "def": "The perimeter is the total distance around the outside of a flat shape. Add up all the sides: a "
            "rectangle 5 m long and 3 m wide has a perimeter of 5 + 3 + 5 + 3 = 16 m."},
    {"term": "area",
     "sense": ["shape", "shapes", "geometry", "math", "maths", "square", "rectangle", "triangle", "circle",
               "perimeter", "length", "width", "calculate", "find", "units", "measure", "measurement"],
     "def": "Area is the amount of flat space a shape covers, measured in square units like square meters. For a "
            "rectangle it's length times width, so a 4 m by 3 m room has an area of 12 square meters."},
    {"term": "radius",
     "def": "The radius of a circle is the distance from its center to any point on its edge. It's half the "
            "diameter, so a circle 10 cm across has a radius of 5 cm."},
    {"term": "diameter",
     "def": "The diameter of a circle is the distance straight across it through the center. It's twice the radius; "
            "a pizza 30 cm across has a diameter of 30 cm."},
    {"term": "circumference",
     "def": "The circumference is the distance around the edge of a circle, its perimeter. You find it by multiplying "
            "the diameter by pi (about 3.14), so a circle 10 cm across has a circumference of about 31.4 cm."},
    {"term": "pythagorean theorem", "aka": ["pythagoras theorem", "pythagoras' theorem", "pythagorean theory"],
     "def": "The Pythagorean theorem says that in a right triangle, the squares of the two shorter sides add up to "
            "the square of the longest side: a² + b² = c². With sides of 3 and 4, the longest side is 5, because "
            "9 + 16 = 25."},
    # measurement
    {"term": "measurement",
     "def": "Measurement is finding the size, amount or degree of something using standard units. We measure length "
            "in centimeters or inches, mass in grams or pounds, volume in liters or cups, and time in seconds."},
    {"term": "metric system",
     "def": "The metric system is the decimal system of measurement used by most of the world and in science. Its "
            "units go up in tens: 10 millimeters make a centimeter, 100 centimeters make a meter and 1,000 meters "
            "make a kilometer."},
    {"term": "imperial system", "aka": ["imperial units", "customary units", "us customary system"],
     "def": "The imperial (or US customary) system uses units like inches, feet, yards, miles, ounces, pounds and "
            "gallons. The US still uses it every day, while most other countries use the metric system."},
    {"term": "meter", "aka": ["metre"],
     "sense": ["length", "measure", "measurement", "unit", "units", "metric", "centimeter", "centimeters", "long",
               "distance", "math", "science", "yard", "feet"],
     "def": "A meter is the basic metric unit of length, a little over 3 feet (about 39 inches). It's roughly the "
            "length of a long stride, and 1,000 meters make a kilometer."},
    {"term": "centimeter", "aka": ["centimetre", "cm"],
     "def": "A centimeter is a metric unit of length equal to one hundredth of a meter, about the width of a "
            "fingernail. There are about 2.54 centimeters in an inch."},
    {"term": "kilometer", "aka": ["kilometre", "km"],
     "def": "A kilometer is 1,000 meters, about 0.62 miles. A brisk walk covers a kilometer in roughly 10 to 12 "
            "minutes."},
    {"term": "kilogram", "aka": ["kilo"],
     "def": "A kilogram is the basic metric unit of mass, equal to 1,000 grams or about 2.2 pounds. A liter of water "
            "weighs about one kilogram."},
    {"term": "gram",
     "def": "A gram is a small metric unit of mass, one thousandth of a kilogram. A paperclip weighs about 1 gram."},
    {"term": "liter", "aka": ["litre"],
     "def": "A liter is a metric unit of volume, mostly used for liquids. It's about the size of a big water bottle, "
            "equal to 1,000 milliliters or a bit more than a US quart."},
    {"term": "inch",
     "def": "An inch is a small imperial measure of length, exactly 2.54 centimeters, roughly the width of an adult's "
            "thumb. Twelve inches make a foot."},
    {"term": "foot", "sense": ["inches", "inch", "yard", "measure", "measurement", "unit", "length", "feet",
                               "meters", "long", "tall", "height"],
     "def": "A foot is an imperial unit of length equal to 12 inches, or about 30.5 centimeters. Three feet make a "
            "yard."},
    {"term": "yard", "sense": ["inches", "feet", "foot", "measure", "measurement", "unit", "length", "meter",
                               "meters", "long", "distance"],
     "def": "A yard is an imperial unit of length equal to 3 feet or 36 inches, a little shorter than a meter (about "
            "0.91 m). American football fields are measured in yards."},
    {"term": "mile",
     "def": "A mile is an imperial unit of distance equal to 5,280 feet, or about 1.6 kilometers. Walking a mile "
            "takes most people around 15 to 20 minutes."},
    {"term": "pound", "sense": ["weight", "weigh", "ounces", "ounce", "kilogram", "kilograms", "measure", "unit",
                                "units", "mass", "heavy", "lbs"],
     "def": "A pound (lb) is an imperial unit of weight equal to 16 ounces, or about 0.45 kilograms. A loaf of bread "
            "weighs roughly a pound."},
    {"term": "ounce", "aka": ["oz"],
     "def": "An ounce is a small imperial unit of weight, one sixteenth of a pound, or about 28 grams. A fluid ounce "
            "is a separate unit of volume, about 30 milliliters."},
    {"term": "gallon",
     "def": "A gallon is a unit of liquid volume. A US gallon is about 3.8 liters (4 quarts), the size of a big jug of "
            "milk, and the British imperial gallon is a bit bigger, about 4.5 liters."},
    {"term": "celsius", "aka": ["centigrade", "degrees celsius"],
     "def": "Celsius is the metric temperature scale, where water freezes at 0 °C and boils at 100 °C. A comfortable "
            "room is about 20 to 22 °C, and normal body temperature is about 37 °C."},
    {"term": "fahrenheit", "aka": ["degrees fahrenheit"],
     "def": "Fahrenheit is the temperature scale used mainly in the US, where water freezes at 32 °F and boils at "
            "212 °F. Normal body temperature is about 98.6 °F; to convert to Celsius, subtract 32 and multiply by 5/9."},
    {"term": "ruler",
     "def": "A ruler is a flat strip of wood, plastic or metal marked in units like centimeters and inches, used to "
            "measure lengths and draw straight lines.",
     "use": "A ruler is used to measure short lengths, in centimeters and millimeters or inches, and to draw straight "
            "lines. Most school rulers are 30 cm (12 inches) long."},
    {"term": "scale", "sense": ["map", "maps", "distance", "drawing", "model"],
     "def": "A map's scale shows how distances on the map compare to real distances. A scale of 1:100,000 means 1 cm "
            "on the map is 1 km on the ground."},
    {"term": "unit of measurement", "aka": ["units of measurement", "unit of measure", "standard unit"],
     "def": "A unit of measurement is a standard amount used to measure things, so everyone gets the same result. "
            "Meters and inches measure length, kilograms and pounds measure mass, liters and gallons measure volume, "
            "and seconds measure time."},
    {"term": "accuracy",
     "def": "Accuracy is how close a measurement is to the true value. If a box really weighs 5 kg and your scale "
            "says 5.1 kg, that's quite accurate; precision, by contrast, is how close repeated measurements are to "
            "each other."},
    {"term": "precision",
     "def": "Precision is how close repeated measurements are to each other, or how finely something is measured. "
            "Readings of 5.31, 5.32 and 5.31 kg are precise; whether they're accurate depends on how close they are "
            "to the true weight."},
    # time
    {"term": "time", "no_plural": True,
     "def": "Time is the ongoing sequence of events from the past through the present into the future. We measure it "
            "in seconds, minutes, hours, days and years, based on regular cycles like Earth spinning once a day and "
            "orbiting the Sun once a year."},
    {"term": "second", "sense": ["time", "minute", "minutes", "clock", "unit", "measure", "seconds", "long"],
     "def": "A second is the basic unit of time, about one heartbeat at rest. There are 60 seconds in a minute and "
            "3,600 in an hour, and scientists define it precisely using vibrations of cesium atoms."},
    {"term": "leap year",
     "def": "A leap year has 366 days instead of 365, with an extra day added on February 29. It comes almost every "
            "four years, because Earth takes about 365¼ days to orbit the Sun, and the extra day keeps the calendar "
            "in step with the seasons."},
    {"term": "decade",
     "def": "A decade is a period of 10 years, such as 2011 to 2020, or the 1990s."},
    {"term": "century",
     "def": "A century is a period of 100 years. The 21st century runs from 2001 to 2100, which is why the years we "
            "live in start with 20."},
    {"term": "millennium", "aka": ["millennia"], "no_plural": True,
     "def": "A millennium is a period of 1,000 years. The current, third millennium began on January 1, 2001."},
    {"term": "time zone",
     "def": "A time zone is a region of the world that uses the same clock time. There are about 24 main zones, each "
            "roughly an hour apart, because Earth turns 15 degrees every hour; when it's noon in London, it's 7 a.m. "
            "in New York."},
    {"term": "daylight saving time", "aka": ["daylight savings time", "daylight savings", "daylight saving", "dst"],
     "def": "Daylight saving time is the practice of moving the clocks forward one hour in spring and back one hour in "
            "autumn (\"spring forward, fall back\"), so evenings have more daylight in summer. Many countries, but "
            "not all, do it."},
    {"term": "calendar",
     "sense": ["days", "months", "year", "years", "dates", "gregorian", "time", "week", "weeks", "history", "leap"],
     "def": "A calendar is a system for organizing days into weeks, months and years. Most of the world uses the "
            "Gregorian calendar, with 12 months and 365 days (366 in leap years), based on Earth's trip around the "
            "Sun."},
    {"term": "sundial",
     "def": "A sundial is an ancient clock that tells time by the Sun. A raised pointer casts a shadow on a marked "
            "dial, and as the Sun moves across the sky, the shadow moves to show the hour."},
    {"term": "am and pm", "aka": ["a m and p m", "am", "pm", "a m", "p m"],
     "sense": ["time", "clock", "morning", "afternoon", "noon", "midnight", "mean", "stand", "hour", "hours"],
     "def": "a.m. stands for ante meridiem, Latin for \"before midday\", and covers midnight to noon; p.m. stands for "
            "post meridiem, \"after midday\", and covers noon to midnight. So 7 a.m. is morning and 7 p.m. is "
            "evening."},

    {"term": "slope", "aka": ["gradient", "slope of a line"],
     "sense": ["line", "lines", "graph", "graphing", "math", "maths", "algebra", "rise", "run", "equation", "steep",
               "coordinate", "linear", "formula", "y", "x", "calculate", "find"],
     "def": "In math, the slope of a line measures how steep it is: the rise (change in y) divided by the run (change "
            "in x). A line going from (0, 0) to (2, 6) rises 6 over a run of 2, so its slope is 3; lines going up to "
            "the right have positive slopes and lines going down have negative ones."},
    {"term": "geometric shapes", "aka": ["geometric shape", "2d shapes", "3d shapes", "basic shapes",
                                         "two dimensional shapes", "three dimensional shapes"], "no_plural": True,
     "def": "Geometric shapes are figures defined by points, lines, curves and angles. Flat 2D shapes include circles, "
            "triangles, squares, rectangles and hexagons; solid 3D shapes include cubes, spheres, cylinders, cones and "
            "pyramids."},
    {"term": "coordinate plane", "aka": ["coordinate grid", "cartesian plane", "x and y axis", "x axis", "y axis"],
     "def": "A coordinate plane is a grid formed by a horizontal x-axis and a vertical y-axis crossing at the origin "
            "(0, 0). Every point is named by an ordered pair, like (3, 2): 3 steps right, then 2 steps up."},
    {"term": "linear equation",
     "def": "A linear equation is an equation whose graph is a straight line, often written y = mx + b, where m is the "
            "slope and b is where the line crosses the y-axis. y = 2x + 1, for example, rises 2 for every 1 step "
            "right."},
    {"term": "inequality", "sense": ["math", "maths", "algebra", "greater", "less", "symbol", "solve", "equation",
                                     "number", "numbers"],
     "def": "In math, an inequality compares two values that aren't equal, using symbols like < (less than), > (greater "
            "than), ≤ and ≥. x + 2 > 5 means x must be bigger than 3."},
    {"term": "statistics",
     "def": "Statistics is the branch of math about collecting, organizing and interpreting data, using tools like "
            "averages, graphs and probability to spot patterns and make decisions."},
    {"term": "long division",
     "def": "Long division is a step-by-step method for dividing large numbers by hand: divide, multiply, subtract and "
            "bring down the next digit, repeating until no digits are left. Whatever is left over at the end is the "
            "remainder."},
    {"term": "times tables", "aka": ["times table", "multiplication table", "multiplication tables"],
     "no_plural": True,
     "def": "Times tables are lists of the multiples of a number, like the 7 times table: 7, 14, 21, 28 and so on up to "
            "7 × 12 = 84. Knowing them by heart makes multiplication, division and fractions much faster."},
]
