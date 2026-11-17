"""Everyday asks the sets file under numbers, basic math concepts, measurement, shapes, simple
machines and everyday objects: working out a tip or a discount, percentages, long division,
mental math, reading big numbers, measuring height, rings, waists and rooms, reading a ruler,
polygon sides, ramps, levers and pulleys, can openers and light bulbs (task #267).

Answer first, two to four sentences. Help requests that need the user's own problem ("Can you
help with my geometry homework?") say yes and ask for it."""

_KIDS = ["my son", "my daughter", "my kid", "my kids", "my child", "my children", "kids", "parent", "parents"]

# sides of the flat shapes (school.shapes.sides_count)
_SIDES = [("triangle", 3), ("square", 4), ("rectangle", 4), ("rhombus", 4), ("trapezoid", 4), ("trapezium", 4),
          ("parallelogram", 4), ("quadrilateral", 4), ("kite", 4), ("pentagon", 5), ("hexagon", 6),
          ("heptagon", 7), ("septagon", 7), ("octagon", 8), ("nonagon", 9), ("decagon", 10), ("hendecagon", 11),
          ("dodecagon", 12)]
_SIDE_NOTES = {
    "triangle": "the fewest sides any flat shape with straight edges can have",
    "pentagon": "like the outline of a simple house with a pointed roof, or the Pentagon building in Washington",
    "hexagon": "like a honeycomb cell or the head of a bolt",
    "octagon": "like a stop sign",
    "square": "all four the same length, with four right angles",
    "rectangle": "with four right angles and opposite sides equal",
}
# faces, edges and corners of the solid shapes
_SOLIDS = [("cube", "6 square faces, 12 edges and 8 corners (vertices)"),
           ("cuboid", "6 rectangular faces, 12 edges and 8 corners (vertices)"),
           ("rectangular prism", "6 rectangular faces, 12 edges and 8 corners (vertices)"),
           ("triangular prism", "5 faces (2 triangles and 3 rectangles), 9 edges and 6 corners"),
           ("square pyramid", "5 faces (a square base and 4 triangles), 8 edges and 5 corners"),
           ("pyramid", "5 faces when it has a square base (the base and 4 triangles), 8 edges and 5 corners"),
           ("cylinder", "2 flat circular faces and 1 curved surface, 2 curved edges and no corners"),
           ("cone", "1 flat circular face and 1 curved surface, 1 curved edge and 1 point at the top"),
           ("sphere", "1 curved surface and no edges or corners")]


def _article(word):
    return "An" if word[0] in "aeiou" else "A"


def _sides(turn, ctx):
    padded = " " + turn.text + " "
    for name, faces in _SOLIDS:
        if " " + name + " " in padded or " " + name + "s " in padded:
            return "%s %s has %s." % (_article(name), name, faces)
    for name, n in _SIDES:
        if " " + name + " " in padded or " " + name + "s " in padded:
            note = _SIDE_NOTES.get(name)
            return "%s %s has %d straight sides and %d corners (angles)%s." % (
                _article(name), name, n, n, ", " + note if note else "")
    if " circle " in padded or " oval " in padded:
        return ("A circle has no straight sides and no corners: it's one curved line, every point the same "
                "distance from the center.")
    return ""


ENTRIES = [
    # ---- money math ----
    {"id": "school.math.tip_math",
     "any": ["tip", "tip on", "the tip", "a tip", "tipping"],
     "also": [["figure out", "calculate", "calculating", "work out", "math", "percent", "quick way", "easy way",
               "in my head", "shortcut"]],
     "not": ["tips", "tip of", "tip over", "tipping point", "felt tip", "tip jar", "q tip", "cue tip"],
     "answers": ["Move the decimal point one place left to get 10% (on a $46 bill, $4.60), then double it for 20%: "
                 "$9.20. For 15%, add half of that 10% to itself ($4.60 + $2.30 = $6.90), and for 18%, round the 20% "
                 "down a little. Most phone calculators and card readers also show the tip amounts for you."],
     "ask": ""},
    {"id": "school.math.percentage_how",
     "any": ["calculate a percentage", "calculate percentage", "calculate percentages", "work out a percentage",
             "work out percentages", "figure out a percentage", "figure out percentages", "find a percentage",
             "find the percentage", "percentage of a number", "percent of a number", "calculate percent",
             "do percentages", "understand percentages", "percentages work", "percentages", "a percentage"],
     "also": [["how", "easiest way", "easy way", "best way", "explain", "help", "trouble", "understand", "quick"]],
     "not": ["body fat", "battery", "alcohol", "abv", "grade", "grades", "gpa", "interest rate", "apr", "humidity",
             "chance of rain", "tip"],
     "answers": ["To find a percentage of a number, turn the percent into a decimal by dividing by 100 and multiply: "
                 "15% of 80 is 0.15 x 80 = 12. To find what percent one number is of another, divide and multiply "
                 "by 100: 12 out of 80 is 12 / 80 = 0.15, or 15%. Shortcut: 10% is the number with the decimal point "
                 "moved one place left, so 5% is half of that."],
     "ask": ""},
    {"id": "school.math.discount_math",
     "any": ["percent off", "discount", "sale price", "off the price", "save with a"],
     "also": [["how much", "calculate", "work out", "figure out", "final price", "what will i pay", "how do i",
               "math"]],
     "not": ["student discount", "military discount", "senior discount", "get a discount", "coupon", "code",
             "where", "best deals", "black friday", "negotiate", "ask for", "discount store", "discount airline*"],
     "answers": ["Multiply the price by the percent as a decimal to get what you save, then subtract: 30% off $60 "
                 "saves 0.30 x 60 = $18, so you pay $42. A quicker way is to multiply by what's left: 70% of $60 is "
                 "$42. For two discounts in a row, like 20% and then another 10% off, apply them one after the "
                 "other: that's 28% off in total, not 30%."],
     "ask": ""},
    # ---- school math help ----
    {"id": "school.math.long_division",
     "any": ["long division"],
     "also": [["help", "struggling", "trouble", "teach", "explain", "how do", "how does", "understand", "learn",
               "hard", "steps", "stuck"]],
     "answers": ["Long division repeats four steps, often remembered as \"Does McDonald's Sell Burgers\": Divide, "
                 "Multiply, Subtract, Bring down. For 156 ÷ 12: 12 goes into 15 once, 1 x 12 = 12, 15 - 12 = 3, bring "
                 "down the 6 to make 36, and 12 goes into 36 three times, so the answer is 13. Knowing the times "
                 "tables well makes each divide step easier, and graph paper keeps the columns lined up."]},
    {"id": "school.math.fractions_help",
     "any": ["fractions", "fraction"],
     "also": [["trouble", "struggling", "help me", "can you help", "confused", "confusing", "do not understand",
               "do not get", "hard", "hate", "stuck"]],
     "not": _KIDS,
     "answers": ["Sure! Send me a problem you're stuck on and we'll work through it step by step. The key ideas: the "
                 "bottom number is how many equal parts the whole is cut into and the top is how many you have, so "
                 "3/4 is 3 of 4 parts. To add or subtract, first give the fractions the same bottom number; to "
                 "multiply, multiply tops and bottoms; to divide, flip the second fraction and multiply."]},
    {"id": "school.math.homework_help",
     "any": ["math homework", "maths homework", "geometry homework", "algebra homework", "math problem",
             "math problems", "geometry problem", "geometry problems", "algebra problem", "algebra problems",
             "word problem", "word problems", "math question", "math questions", "homework problem",
             "calculus homework", "trigonometry homework"],
     "also": [["help", "can you help", "trouble", "stuck", "struggling", "solve", "explain", "hard time",
               "do not understand"]],
     "not": _KIDS + ["when i do not remember"],
     "answers": ["Sure! Type out the problem, or the part that's confusing you, and what you've tried so far, and "
                 "I'll walk you through it step by step. Writing down what you know and what you need to find, and "
                 "sketching the problem for word problems or geometry, often makes the next step clear."]},
    {"id": "school.math.teach_counting",
     "any": ["count", "counting"],
     "also": [["teach", "teaching", "help", "learn", "learning", "practice"],
              ["child", "kid", "kids", "son", "daughter", "toddler", "toddlers", "preschool*", "year old",
               "children", "little one", "kindergarten*"]],
     "not": ["in spanish", "in french", "in german", "in japanese", "in chinese", "in italian", "cards", "calories",
             "sheep", "money", "cash", "change", "macros", "count on", "carbs", "steps", "blood count"],
     "answers": ["Count real things every day: stairs as you climb, apples into the bag, toys at clean-up time, "
                 "touching each one as you say the number so they learn one number per object. Counting songs like "
                 "\"Five Little Monkeys\" and board games with dice like Chutes and Ladders help too. Most children "
                 "count to 10 around age 3 to 4 and to 20 by about 5."]},
    {"id": "school.math.mental_math",
     "any": ["math in my head", "maths in my head", "mental math", "mental maths", "faster at math",
             "quicker at math", "faster at maths", "math faster", "calculate in my head", "add in my head",
             "multiply in my head", "sums in my head", "numbers in my head", "arithmetic in my head"],
     "answers": ["Break numbers into easy parts: 47 + 38 is 47 + 40 - 2 = 85, and 6 x 24 is 6 x 20 + 6 x 4 = 144. "
                 "Round to friendly numbers and adjust, work from left to right, and know your times tables to 10 "
                 "cold, since they speed up everything else. A few minutes a day, like adding up prices at the "
                 "store, builds speed fast."]},
    {"id": "school.math.read_big_numbers",
     "any": ["read a big number", "read big numbers", "read large numbers", "read a large number",
             "read a really big number", "say a big number", "say big numbers", "say large numbers",
             "read numbers like", "read a number like", "read long numbers", "write big numbers in words",
             "write a big number in words", "big numbers in words"],
     "answers": ["Split the digits into groups of three from the right, marked by commas, and read each group with "
                 "its place name: 3,450,000 is \"three million, four hundred fifty thousand.\" The groups go ones, "
                 "thousands, millions, billions, then trillions, so 12,045,300 is \"twelve million, forty-five "
                 "thousand, three hundred.\""],
     "ask": ""},
    # ---- measurement ----
    {"id": "school.measure.height_at_home",
     "any": ["measure my height", "measure your height", "measure height at home", "measure my child's height",
             "measure my kid's height", "measure how tall", "check my height", "measure someone's height",
             "measure my son's height", "measure my daughter's height"],
     "also": [["height", "tall"]],
     "answers": ["Stand barefoot with your back, heels and head against a wall, look straight ahead, and have "
                 "someone lay a hardback book flat on your head and mark the wall where its bottom edge meets it. "
                 "Then measure from the floor to the mark with a tape measure. You're about 1 cm taller in the "
                 "morning than at night, so measure at the same time of day to compare."],
     "ask": ""},
    {"id": "school.measure.no_measuring_cup",
     "any": ["without a measuring cup", "without measuring cups", "without a measuring spoon",
             "without measuring spoons", "no measuring cup", "no measuring cups", "without a scale",
             "without a kitchen scale", "measure ingredients without", "measure flour without",
             "measure sugar without", "measure without a", "do not have a measuring cup",
             "do not have measuring cups", "do not have a scale"],
     "not": ["weigh myself", "my weight", "body weight", "luggage", "suitcase", "baby"],
     "answers": ["Use everyday stand-ins: a standard coffee mug holds about 1 to 1.5 cups, so check yours once with "
                 "a water bottle (500 ml is about 2 cups), a dinner spoon is roughly a tablespoon, and a small "
                 "teaspoon is about a teaspoon. A US stick of butter is half a cup, and many packages list grams per "
                 "serving. For baking, where accuracy matters most, a cheap digital scale is worth getting."],
     "ask": ""},
    {"id": "school.measure.screen_size",
     "any": ["size of a tv", "size of my tv", "tv size", "tv sizes", "measure a tv", "measure my tv", "measure the tv",
             "tv measured", "screen size", "screen sizes", "measure a screen", "measure a monitor",
             "monitor size", "measure my monitor", "measure my laptop screen", "laptop screen size"],
     "also": [["measure", "measured", "how is", "how are", "how do", "how big", "what does", "inch", "inches"]],
     "not": ["what size tv should", "what size tv do", "how far", "distance", "best", "buy", "recommend",
             "room", "mount", "wall"],
     "answers": ["TV and monitor sizes are measured diagonally across the screen, from one corner to the opposite "
                 "corner, not counting the frame. So a 55-inch TV is about 48 inches wide and 27 inches tall. To "
                 "check yours, run a tape measure corner to corner across the glass."],
     "ask": ""},
    {"id": "school.measure.ring_size",
     "any": ["ring size", "my ring size", "measure my finger", "measure finger size", "finger size",
             "ring sizes", "size a ring", "size for a ring"],
     "not": ["resize", "resizing", "too big", "too small", "boxing", "onion"],
     "answers": ["Wrap a thin strip of paper or string around the base of your finger, mark where it overlaps, and "
                 "measure that length in millimeters: about 52 mm is a US size 6, 57 mm a size 8 and 62 mm a size "
                 "10, with each size adding about 2.5 mm. Measure at the end of the day, when fingers are largest, "
                 "and make sure it would slide over your knuckle. A jeweler will size you for free, which is the "
                 "most accurate."],
     "ask": ""},
    {"id": "school.measure.read_ruler",
     "any": ["read a ruler", "reading a ruler", "use a ruler", "using a ruler", "read a tape measure",
             "reading a tape measure", "use a tape measure", "using a tape measure", "read a measuring tape",
             "lines on a ruler", "marks on a ruler", "lines on a tape measure", "marks on a tape measure",
             "read inches on a ruler", "read the ruler", "read the tape measure"],
     "answers": ["Sure. On the inch side, the longest lines are whole inches, the next longest half inches, then "
                 "quarters, then eighths, and the shortest marks are sixteenths: 3 inches plus 5 short marks is 3 "
                 "5/16. On the metric side, each numbered line is a centimeter and each small mark a millimeter. On "
                 "a tape measure, the loose metal hook at the end slides on purpose so it reads true both hooked "
                 "and pushed against a wall."],
     "ask": ""},
    {"id": "school.measure.body_measurements",
     "any": ["measure my waist", "measure your waist", "measure my waist size", "measure my hips",
             "measure for jeans", "measure myself for", "take my measurements", "measure my inseam", "inseam",
             "measure my chest", "measure my bust", "my waist size", "measure waist"],
     "not": ["lose", "losing", "reduce", "slim", "shrink", "trim", "smaller", "healthy waist", "belly fat",
             "dog", "cat", "baby"],
     "answers": ["Wrap a soft tape measure around your natural waist, the narrowest part just above your belly "
                 "button, snug but not tight and level all the way around, and breathe out normally. For jeans, "
                 "which sit lower, measure where you'd wear them, near the top of your hips, or lay a pair that fits "
                 "well flat and double the width of the waistband. Inseam runs from the crotch seam to your ankle "
                 "bone along the inside of the leg."],
     "ask": ""},
    {"id": "school.measure.room_area",
     "any": ["measure a room", "measure the room", "measure my room", "measure a floor", "measure the floor",
             "square footage", "how much carpet", "how much flooring", "measure for carpet", "measure for flooring",
             "measure for new carpet", "how many square feet", "square meters of", "area of a room",
             "area of my room"],
     "not": ["paint", "wallpaper", "furniture", "sofa", "couch", "rug size", "air conditioner", "ac unit",
             "btu", "heater", "dehumidifier"],
     "answers": ["Measure the length and width of the room at the longest points, wall to wall, and multiply them for "
                 "the area: a 12 by 15 foot room is 180 square feet. Split an L-shaped room into rectangles and add "
                 "them, include closets and doorways the carpet runs into, and buy about 10% extra for seams and "
                 "trimming. Carpet usually comes in 12-foot-wide rolls, so the installer plans the seams around "
                 "that."],
     "ask": ""},
    # ---- shapes ----
    {"id": "school.shapes.teach_young",
     "any": ["teach my toddler shapes", "teach my child shapes", "teach my kid shapes", "teach shapes",
             "teaching shapes", "learn shapes", "learning shapes", "learn their shapes", "learn about shapes",
             "learn the shapes", "shapes to my toddler", "shapes to my child", "shapes for toddlers",
             "shape games", "shapes activities"],
     "also": [["toddler", "toddlers", "child", "kid", "kids", "son", "daughter", "preschool*", "year old",
               "children", "baby", "little one", "fun", "games", "activities", "ideas"]],
     "answers": ["Point out shapes everywhere: a round plate, a square window, a triangle slice of pizza, a rectangle "
                 "door. Shape sorters, puzzles and blocks let toddlers feel the difference, and you can cut shapes "
                 "from paper or sandwiches, draw them in sand, or play \"find something round.\" Start with circle, "
                 "square and triangle around age 2, then add rectangle, oval, star and heart."]},
    {"id": "school.shapes.stop_sign",
     "any": ["stop sign", "stop signs"],
     "also": [["shape", "shaped", "sides", "octagon", "why", "what color"]],
     "answers": ["A stop sign is an octagon, with eight equal sides, and it's red with white letters because red "
                 "stands out and already meant danger and stop. The eight-sided shape, used by no other common road "
                 "sign, lets drivers recognize it even from behind or when it's covered in snow."],
     "ask": ""},
    {"id": "school.shapes.honeycomb",
     "any": ["honeycomb", "honeycombs", "hexagon", "hexagons", "beehive cells", "honeycomb cells", "bees build"],
     "also": [["why", "shape", "shaped", "how come", "what makes", "six sided", "six-sided"]],
     "not": ["cereal", "candy", "toffee", "recipe", "tile", "tiles"],
     "answers": ["Hexagons fit together with no gaps, like squares and triangles do, but they hold the most space "
                 "for the least wall, so bees use the least wax, which takes a lot of energy to make, to store the "
                 "most honey. The six-sided cells also share walls with their neighbors, which makes the comb "
                 "strong."],
     "ask": ""},
    {"id": "school.shapes.sides_count",
     "any": ["how many sides", "how many corners", "how many angles", "how many edges", "how many vertices",
             "how many faces", "number of sides", "how many straight sides"],
     "also": [[name for name, _ in _SIDES] + [name + "s" for name, _ in _SIDES] + [name for name, _ in _SOLIDS]
              + ["circle", "oval"]],
     "not": ["dice", "die", "coin", "stop sign"],
     "answers": [_sides],
     "ask": ""},
    {"id": "school.shapes.manhole_round",
     "any": ["manhole cover", "manhole covers", "manholes", "manhole"],
     "also": [["round", "circle", "circular", "why", "shape"]],
     "answers": ["Mostly because a round cover can't fall through its own hole: a circle is the same width in every "
                 "direction, while a square cover turned on its diagonal would slip right in. Round covers are also "
                 "easy to roll, fit without lining up, and sit on round shafts, which are strong and simple to dig."],
     "ask": ""},
    {"id": "school.shapes.solid_shapes",
     "any": ["3d shapes", "3 d shapes", "three dimensional shapes", "three-dimensional shapes", "solid shapes",
             "3d shape", "solid figures"],
     "also": [["know", "learn", "kid", "kids", "child", "school", "name", "names", "list", "what are", "examples",
               "teach", "main", "types", "kinds", "common"]],
     "answers": ["The main 3D shapes children learn are the cube (a dice), the cuboid or rectangular prism (a cereal "
                 "box), the sphere (a ball), the cylinder (a can), the cone (an ice cream cone), the pyramid and the "
                 "triangular prism (a tent). They also count faces, edges and corners: a cube has 6 faces, 12 edges "
                 "and 8 corners."],
     "ask": ""},
    # ---- simple machines ----
    {"id": "school.machines.ramp",
     "any": ["ramp", "ramps"],
     "also": [["how long", "length", "steep", "slope", "angle", "build", "building", "make", "making"],
              ["move", "moving", "furniture", "wheelchair", "dolly", "hand truck", "truck", "van", "shed",
               "lawn mower", "heavy", "load", "loading", "piano", "appliance*", "trailer"]],
     "not": ["skate*", "bike ramp", "dog ramp", "boat ramp", "highway", "on ramp", "off ramp"],
     "answers": ["The longer the ramp, the less force it takes to push a load up, so go as long as you have room "
                 "for. For moving furniture on a dolly, aim for about 3 to 4 feet of ramp for each foot of rise; a "
                 "wheelchair ramp needs a much gentler slope, 12 feet of length per foot of rise under US rules. "
                 "Make it wide and strong enough for the load, with a non-slip surface and a lip that sits firmly."],
     "ask": ""},
    {"id": "school.machines.wheelbarrow",
     "any": ["wheelbarrow", "wheelbarrows"],
     "also": [["how", "why", "easier", "lever", "simple machine", "work", "works"]],
     "not": ["buy", "best", "tire", "flat", "fix", "repair", "paint"],
     "answers": ["A wheelbarrow is a lever: the wheel's axle is the pivot, the load sits in between, and you lift at "
                 "the far ends of the long handles, so your effort is multiplied and a heavy load feels much "
                 "lighter. The wheel rolls instead of dragging, which cuts friction. Loading it toward the front, "
                 "over the wheel, makes it lighter still to lift."],
     "ask": ""},
    {"id": "school.machines.door_leverage",
     "any": ["door", "doors"],
     "also": [["easier", "harder"], ["handle", "knob", "hinge", "hinges", "edge", "far from", "near the"]],
     "not": ["stuck", "sticking", "squeak*", "lock*", "jam*", "will not", "broken", "fix", "swollen", "humid",
             "slam*", "draft", "car", "fridge", "garage door"],
     "answers": ["A door is a lever that turns on its hinges: the farther from the hinges you push, the more turning "
                 "force you get from the same push, so pushing at the handle is easy and pushing right next to the "
                 "hinges takes several times the effort. That's why handles go on the side away from the hinges."],
     "ask": ""},
    {"id": "school.machines.lever_lift",
     "any": ["lever", "levers", "crowbar", "pry bar"],
     "also": [["lift", "lifting", "move", "heavy", "help", "easier", "raise"]],
     "not": ["toilet", "faucet", "tap", "handle", "door", "gear lever", "brake lever", "what is a lever",
             "what are levers", "types of levers", "classes of levers"],
     "answers": ["Slide a strong bar under the edge of the heavy object, rest it on a sturdy block close to the load "
                 "(the fulcrum), and push down on the far end. The closer the fulcrum is to the load and the longer "
                 "your side of the bar, the less force you need, though you push the bar farther. A crowbar, or a "
                 "long plank on a brick, works well for raising a corner to slide something underneath."],
     "ask": ""},
    {"id": "school.machines.pulley_use",
     "any": ["pulley", "pulleys", "block and tackle"],
     "also": [["lift", "lifting", "garage", "hoist", "heavy", "use", "set up", "install", "hang"]],
     "not": ["project", "science", "experiment", "school", "class", "what is a pulley", "gym", "cable machine",
             "clothesline", "flag"],
     "answers": ["A single pulley fixed to a ceiling beam only changes the direction, so you pull down to lift up, "
                 "but a block and tackle, with pulleys on the load as well, cuts the effort: two rope sections holding "
                 "the load halve the force and four cut it to a quarter, though you pull more rope. For a garage, a "
                 "ceiling hoist kit rated for the weight and bolted into a joist, not drywall, is the easy way to lift "
                 "bikes, kayaks or storage."],
     "ask": ""},
    {"id": "school.machines.pulley_project",
     "any": ["pulley", "pulleys", "simple pulley", "pulley for a science project", "pulley for a school project",
             "pulley project", "pulley experiment", "homemade pulley", "make a pulley", "build a pulley"],
     "also": [["project", "science fair", "experiment", "make", "build", "homemade", "simple pulley"]],
     "not": ["garage", "hoist", "install"],
     "answers": ["Put a pencil or a straightened coat hanger through an empty thread spool, rest it between two "
                 "chairs, run a string over the spool, and tie a small cup of coins or marbles to one end: pulling "
                 "the other end lifts the cup. To test it, measure the pull with a rubber band or spring scale "
                 "lifting the cup directly and then with the pulley, and add a second, movable spool on the cup to "
                 "see the force drop by about half."],
     "ask": ""},
    {"id": "school.machines.scissors",
     "any": ["scissors"],
     "also": [["simple machine", "simple machines", "lever", "levers", "wedge", "wedges", "how do scissors work",
               "how scissors work", "physics"]],
     "answers": ["Scissors are two simple machines in one: each blade is a lever, with the screw in the middle as the "
                 "pivot, so cardboard cuts most easily deep in the blades, close to the pivot, where your grip is "
                 "multiplied most. The sharp edges are wedges that split the material as the blades close."],
     "ask": ""},
    # ---- everyday objects ----
    {"id": "school.objects.can_opener",
     "any": ["can opener", "tin opener", "can openers"],
     "also": [["how", "use", "using", "work", "works", "open"]],
     "not": ["electric", "best", "buy", "clean", "broken", "rust*"],
     "answers": ["Open the handles of a standard handheld opener, set the cutting wheel just inside the rim on top of "
                 "the can with the gear wheel under the lip, and squeeze the handles to pierce the lid. Then turn the "
                 "key, and the opener rolls around the rim. Lift the lid off with the opener or a spoon, since its "
                 "edge is sharp."],
     "ask": ""},
    {"id": "school.objects.sharpen_scissors",
     "any": ["sharpen scissors", "sharpen my scissors", "sharpening scissors", "dull scissors",
             "scissors are dull", "scissors sharp", "scissors sharper", "sharpen a pair of scissors",
             "blunt scissors", "scissors are blunt"],
     "answers": ["For a quick touch-up, cut through a folded sheet of aluminum foil 8 to 10 times, or snip a few times "
                 "through fine sandpaper. For really dull blades, open the scissors and stroke each blade's beveled "
                 "edge along a sharpening stone at its original angle, from the pivot to the tip, then wipe off the "
                 "metal filings. Good fabric scissors are worth a professional sharpening every year or two."],
     "ask": ""},
    {"id": "school.objects.change_bulb",
     "any": ["change a light bulb", "change the light bulb", "changing a light bulb", "replace a light bulb",
             "replace the light bulb", "replacing a light bulb", "change a lightbulb", "replace a lightbulb",
             "change the lightbulb", "replace the lightbulb", "change a bulb", "replace a bulb", "light bulb safely",
             "lightbulb safely", "broken light bulb", "broken bulb"],
     "not": ["car", "headlight*", "brake light*", "tail light*", "oven", "fridge", "refrigerator", "microwave",
             "christmas", "projector", "how many"],
     "answers": ["Turn off the switch, and if the bulb was on, give it a few minutes to cool. Stand on a sturdy step "
                 "stool, not a chair, unscrew the old bulb counterclockwise and screw in the new one clockwise just "
                 "until it's snug. Use the same base and no more than the maximum wattage printed inside the "
                 "fixture; an LED bulb gives the same light for far less power."],
     "ask": ""},
]
