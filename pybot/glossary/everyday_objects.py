"""Everyday objects: school and office supplies, kitchen utensils, household items and simple
tools, for "what is X?", "what is X used for?" and "what does X do?". Format in
pybot/modules/glossary.py. Kitchen appliances and power tools live in home_life.py."""

TERMS = [
    # ---- school and office ----
    {"term": "stapler",
     "def": "A stapler is a small desk tool that fastens sheets of paper together by pushing a thin metal staple "
            "through them and bending its ends flat underneath.",
     "use": "A stapler is used to fasten sheets of paper together by driving a small metal staple through them and "
            "folding its ends flat. Some can also pin papers to a bulletin board."},
    {"term": "scissors", "aka": ["pair of scissors"], "no_plural": True,
     "def": "Scissors are a hand tool with two sharp blades joined at a pivot, so the blades slide past each other "
            "and cut when you squeeze the handles together.",
     "use": "Scissors are used to cut paper, cardboard, fabric, string, tape and hair. Kitchen scissors snip herbs "
            "and open packages, and kids use blunt-tipped safety scissors for crafts."},
    {"term": "calculator",
     "def": "A calculator is a small electronic device that does arithmetic for you: adding, subtracting, "
            "multiplying and dividing, and on scientific calculators square roots, powers and trigonometry.",
     "use": "A calculator is used to work out math problems quickly and accurately, from adding up a shopping bill "
            "to multiplying big numbers, finding percentages or square roots."},
    {"term": "magnifying glass", "aka": ["hand lens", "magnifier"],
     "def": "A magnifying glass is a curved, convex lens in a frame with a handle. It bends light so that things seen "
            "through it look bigger than they really are.",
     "use": "A magnifying glass is used to make small things look bigger, like reading fine print, looking closely at "
            "insects, leaves or rocks, or finding a splinter. It can also focus sunlight into a hot spot."},
    {"term": "pencil",
     "def": "A pencil is a writing tool with a thin core of graphite mixed with clay inside a wooden case. As you "
            "press it on paper, the graphite rubs off and leaves a gray mark that can be erased.",
     "use": "A pencil is used for writing, drawing and sketching, and because its marks can be erased it's ideal for "
            "math work, tests and rough drafts."},
    {"term": "eraser", "aka": ["rubber eraser"],
     "def": "An eraser is a small block of rubber or vinyl that removes pencil marks. Rubbing it on the paper picks "
            "up the graphite particles and rolls them away as crumbs.",
     "use": "An eraser is used to rub out pencil marks so you can fix mistakes in writing or drawing."},
    {"term": "pencil sharpener", "aka": ["sharpener"],
     "def": "A pencil sharpener is a tool with a sharp blade set at an angle inside a cone-shaped hole. Turning a "
            "pencil in it shaves off wood and graphite to make a new point.",
     "use": "A pencil sharpener is used to give a pencil a sharp point again by shaving away the wood around the "
            "graphite."},
    {"term": "glue stick",
     "def": "A glue stick is solid glue in a twist-up tube, like a lipstick. You rub it on paper and press the pieces "
            "together, and it dries clear.",
     "use": "A glue stick is used to stick paper, card and photos together for school projects and crafts, with less "
            "mess than liquid glue."},
    {"term": "glue",
     "def": "Glue is a sticky substance that joins things together by sticking to both surfaces and then hardening. "
            "White school glue is for paper, while super glue bonds plastic, metal and ceramic.",
     "use": "Glue is used to stick things together, like paper, cardboard, wood, fabric or broken pieces of a mug, "
            "depending on the kind of glue."},
    {"term": "tape", "aka": ["sticky tape", "scotch tape", "adhesive tape"], "no_plural": True,
     "sense": ["sticky", "stick", "paper", "wrap", "wrapping", "seal", "package", "box", "stuck", "adhesive",
               "scotch", "duct", "masking", "school", "office", "used"],
     "def": "Tape is a long strip of plastic, paper or cloth with a sticky adhesive on one side. Clear sticky tape "
            "holds paper, masking tape peels off cleanly, and duct tape is strong enough for repairs.",
     "use": "Tape is used to stick things together or to surfaces: sealing boxes and envelopes, wrapping gifts, "
            "hanging posters, mending torn paper and quick repairs."},
    {"term": "paper clip", "aka": ["paperclip"],
     "def": "A paper clip is a piece of steel wire bent into a looped shape that springs back to grip sheets of "
            "paper.",
     "use": "A paper clip is used to hold sheets of paper together without punching holes in them, and you can take "
            "it off and reuse it."},
    {"term": "envelope",
     "def": "An envelope is a flat paper wrapper with a flap that seals, made to hold a letter or card for mailing.",
     "use": "An envelope is used to hold and protect a letter, card or documents for sending in the mail; you write "
            "the address on the front and put a stamp in the top right corner."},
    {"term": "postage stamp", "aka": ["stamp"],
     "sense": ["mail", "letter", "letters", "post", "postage", "envelope", "envelopes", "send", "postcard", "used"],
     "def": "A postage stamp is a small printed sticker you buy from the post office and stick on mail to show that "
            "you've paid for its delivery.",
     "use": "A stamp is used to pay for sending a letter or package: you stick it on the top right corner of the "
            "envelope, and the post office then delivers it."},
    {"term": "highlighter",
     "def": "A highlighter is a marker with bright, see-through ink, usually yellow, pink or green, so you can color "
            "over printed words and still read them.",
     "use": "A highlighter is used to mark important words or lines in notes and books so they stand out when you "
            "review them."},
    {"term": "crayon",
     "def": "A crayon is a stick of colored wax used for drawing and coloring, popular with young children because "
            "it doesn't smudge or break easily.",
     "use": "Crayons are used for coloring and drawing on paper, especially by kids, and for rubbings of leaves and "
            "coins."},
    {"term": "marker", "aka": ["felt tip pen", "felt tip"],
     "sense": ["pen", "pens", "draw", "drawing", "color", "colour", "ink", "write", "writing", "whiteboard",
               "permanent", "used", "school", "art"],
     "def": "A marker is a pen with a felt or fiber tip soaked in ink, which draws bold, bright lines. Permanent "
            "markers write on almost anything, and dry-erase markers wipe off whiteboards.",
     "use": "Markers are used for coloring, drawing, labeling boxes and writing on whiteboards or posters in bold "
            "lines."},
    {"term": "pen",
     "sense": ["write", "writing", "ink", "paper", "ballpoint", "used", "school", "office", "pencil", "signature"],
     "def": "A pen is a writing tool that puts ink onto paper. Most are ballpoint pens, where a tiny rolling ball at "
            "the tip spreads ink as you write.",
     "use": "A pen is used to write and sign things in ink, which, unlike pencil, can't easily be erased."},
    {"term": "notebook",
     "sense": ["paper", "write", "writing", "notes", "school", "pages", "lined", "spiral", "used", "class"],
     "def": "A notebook is a book of blank or lined paper pages bound together, often with a spiral wire or glued "
            "spine.",
     "use": "A notebook is used for writing notes in class, homework, lists, diaries, sketches and ideas, all kept "
            "together in one place."},
    {"term": "backpack", "aka": ["school bag", "schoolbag", "rucksack", "book bag", "bookbag"],
     "def": "A backpack is a bag with two shoulder straps that you carry on your back, so the weight is spread "
            "evenly across your shoulders.",
     "use": "A backpack is used to carry books, school supplies, a lunch, a laptop or hiking gear while keeping your "
            "hands free."},
    {"term": "chalkboard", "aka": ["blackboard"],
     "def": "A chalkboard is a large dark board, once made of slate, that you write on with sticks of chalk and wipe "
            "clean with an eraser.",
     "use": "A chalkboard is used by teachers to write lessons, examples and notes for the whole class to see."},
    {"term": "whiteboard", "aka": ["dry erase board"],
     "def": "A whiteboard is a smooth white board that you write on with dry-erase markers and wipe clean with a "
            "cloth.",
     "use": "A whiteboard is used in classrooms and offices for writing lessons, notes, plans and diagrams that can "
            "be wiped off and redone."},
    {"term": "protractor",
     "def": "A protractor is a half-circle or full-circle measuring tool marked in degrees from 0 to 180 or 360.",
     "use": "A protractor is used to measure and draw angles in degrees, for example in geometry homework."},
    {"term": "compass for drawing circles", "aka": ["drawing compass", "pair of compasses"],
     "def": "A drawing compass is a tool with two hinged legs, one with a sharp point and one holding a pencil.",
     "use": "A drawing compass is used to draw circles and arcs: you fix the point in the center and swing the "
            "pencil leg around."},

    # ---- kitchen ----
    {"term": "ladle",
     "def": "A ladle is a large, deep spoon with a long handle, usually made of metal or plastic.",
     "use": "A ladle is used to scoop and serve soup, stew, sauce or punch from a pot or bowl into dishes without "
            "spilling."},
    {"term": "grater", "aka": ["cheese grater", "box grater"],
     "def": "A grater is a metal kitchen tool covered in small sharp-edged holes, often shaped like a box with a "
            "different hole size on each side.",
     "use": "A grater is used to shred cheese, carrots, potatoes, chocolate or citrus peel into small pieces by "
            "rubbing them against its sharp holes."},
    {"term": "peeler", "aka": ["vegetable peeler", "potato peeler"],
     "def": "A peeler is a small kitchen tool with a slotted blade that shaves off a thin layer as you pull it across "
            "food.",
     "use": "A peeler is used to remove the skin from vegetables and fruit like potatoes, carrots, cucumbers and "
            "apples, and to shave thin strips of cheese or chocolate."},
    {"term": "tongs", "aka": ["kitchen tongs"], "no_plural": True,
     "def": "Tongs are a tool made of two joined arms that you squeeze together to grip things.",
     "use": "Tongs are used to pick up, turn and serve food, like flipping meat on a grill, tossing salad or serving "
            "spaghetti, without touching it with your hands."},
    {"term": "funnel",
     "def": "A funnel is a cone-shaped tube that's wide at the top and narrow at the bottom.",
     "use": "A funnel is used to pour liquids or powders, like oil, juice or flour, into a container with a small "
            "opening without spilling."},
    {"term": "measuring cup", "aka": ["measuring cups"],
     "def": "A measuring cup is a cup marked with amounts, like cups and milliliters, for measuring ingredients.",
     "use": "Measuring cups are used to measure exact amounts of ingredients like flour, sugar, milk or water when "
            "cooking and baking."},
    {"term": "measuring spoon", "aka": ["measuring spoons"],
     "def": "Measuring spoons are a set of small spoons sized for exact amounts, like a teaspoon, a tablespoon and "
            "fractions of them.",
     "use": "Measuring spoons are used to measure small amounts of ingredients, like salt, baking powder, spices or "
            "vanilla, so recipes come out right."},
    {"term": "can opener", "aka": ["tin opener"],
     "def": "A can opener is a hand tool or small machine with a sharp cutting wheel that grips the rim of a can.",
     "use": "A can opener is used to cut open metal cans of food, like beans, soup or tomatoes, by slicing around "
            "the edge of the lid."},
    {"term": "oven mitt", "aka": ["oven glove", "oven mitts", "pot holder", "potholder"],
     "def": "An oven mitt is a thick, padded glove made of heat-resistant fabric.",
     "use": "An oven mitt is used to protect your hand from burns when you hold hot pans, baking trays and dishes "
            "from the oven or stove."},
    {"term": "apron",
     "def": "An apron is a piece of cloth worn over the front of your clothes and tied around your waist or neck.",
     "use": "An apron is used to keep your clothes clean from food, grease, paint or dirt while cooking, baking, "
            "crafting or gardening."},
    {"term": "refrigerator", "aka": ["fridge"],
     "def": "A refrigerator is an electric kitchen appliance that keeps food and drinks cold, usually around 4 C "
            "(40 F), by pumping heat out of an insulated box.",
     "use": "A refrigerator is used to keep food and drinks cold so they stay fresh and safe for longer, because cold "
            "slows the growth of the bacteria that spoil food."},
    {"term": "freezer",
     "def": "A freezer is an insulated appliance, or the colder part of a fridge, that keeps food frozen at about "
            "-18 C (0 F).",
     "use": "A freezer is used to freeze food and keep it frozen, so meat, vegetables, bread and leftovers last for "
            "months, and to make ice cubes."},
    {"term": "kettle", "aka": ["electric kettle", "tea kettle"],
     "def": "A kettle is a pot with a spout, lid and handle for boiling water, heated on a stove or by an electric "
            "element in its base.",
     "use": "A kettle is used to boil water quickly for tea, coffee, instant noodles, hot water bottles or cooking."},

    # ---- around the house ----
    {"term": "broom",
     "def": "A broom is a cleaning tool with a bundle of stiff bristles attached to a long handle.",
     "use": "A broom is used to sweep dust, dirt, crumbs and leaves off floors and paths, usually into a dustpan."},
    {"term": "dustpan",
     "def": "A dustpan is a flat scoop with a handle that you hold on the floor while sweeping.",
     "use": "A dustpan is used with a broom or brush to collect the dirt and crumbs you sweep up so you can tip them "
            "into the trash."},
    {"term": "mop",
     "def": "A mop is a cleaning tool with a head of absorbent strings, strips or a sponge on a long handle.",
     "use": "A mop is used to wash and dry hard floors like tile, wood or linoleum, usually dipped in a bucket of "
            "soapy water and wrung out."},
    {"term": "bucket", "aka": ["pail"],
     "def": "A bucket is an open container with a handle, usually round and made of plastic or metal.",
     "use": "A bucket is used to carry and hold water or other things, for mopping floors, washing the car, "
            "gardening or building sandcastles."},
    {"term": "sponge",
     "sense": ["wash", "washing", "dishes", "clean", "cleaning", "kitchen", "soak", "water", "soap", "used", "wipe"],
     "def": "A sponge is a soft, light block full of tiny holes that soaks up water, made from plastic foam or the "
            "skeleton of a sea animal.",
     "use": "A sponge is used to wash dishes, wipe counters, clean cars and soak up spills, because its tiny holes "
            "hold lots of water."},
    {"term": "plunger",
     "def": "A plunger is a rubber cup on a wooden or plastic handle.",
     "use": "A plunger is used to clear a blocked toilet or sink: you press the cup over the drain and pump it so "
            "the pressure pushes the clog through."},
    {"term": "umbrella",
     "def": "An umbrella is a folding canopy of waterproof fabric stretched over a frame of metal ribs on a central "
            "handle.",
     "use": "An umbrella is used to keep you dry in the rain by holding it over your head, and a sun umbrella or "
            "parasol gives shade on hot, sunny days."},
    {"term": "flashlight", "aka": ["torch"],
     "sense": ["light", "dark", "battery", "batteries", "power outage", "camping", "night", "used", "beam", "led"],
     "def": "A flashlight, called a torch in the UK, is a small battery-powered light you hold in your hand, with a "
            "bulb or LED and a reflector that focuses the beam.",
     "use": "A flashlight is used to see in the dark: during a power cut, camping, walking at night or looking into "
            "dark corners and cupboards."},
    {"term": "ladder",
     "def": "A ladder is a climbing tool made of two long side rails joined by evenly spaced steps called rungs.",
     "use": "A ladder is used to reach high places safely, like changing a light bulb, cleaning gutters, picking "
            "fruit or painting a ceiling."},
    {"term": "mirror",
     "def": "A mirror is a sheet of glass with a shiny metal coating on the back that reflects light, so you can see "
            "a clear image of yourself.",
     "use": "A mirror is used to see your reflection when getting ready, to see behind you in a car, and to make a "
            "room feel bigger and brighter."},
    {"term": "towel",
     "def": "A towel is a piece of thick, absorbent fabric, usually cotton with tiny loops, that soaks up water.",
     "use": "A towel is used to dry your body after a bath, shower or swim, your hands after washing, or dishes."},
    {"term": "pillow",
     "def": "A pillow is a soft cushion stuffed with feathers, foam or fiber that supports your head and neck when "
            "you lie down.",
     "use": "A pillow is used to support your head and neck while you sleep, keeping your spine in a comfortable, "
            "straight line."},
    {"term": "alarm clock",
     "def": "An alarm clock is a clock that makes a loud sound or plays music at a time you set.",
     "use": "An alarm clock is used to wake you up at a set time in the morning, or to remind you when it's time to "
            "do something."},
    {"term": "clock",
     "sense": ["time", "tell", "hands", "hour", "hours", "minute", "minutes", "wall", "used", "tick", "read"],
     "def": "A clock is a device that measures and shows the time, with an hour hand and a minute hand on a numbered "
            "face, or with digital numbers.",
     "use": "A clock is used to tell the time, so you know when to wake up, get to school, catch a bus or take "
            "something out of the oven."},
    {"term": "hourglass", "aka": ["sand timer", "sandglass"],
     "def": "An hourglass is two glass bulbs joined by a narrow neck, with sand that trickles from the top bulb to "
            "the bottom one in a fixed time.",
     "use": "An hourglass is used to measure a set amount of time, like a minute in a board game or three minutes for "
            "brushing teeth; you flip it over to start again."},
    {"term": "candle",
     "def": "A candle is a stick or block of wax with a string wick through the middle that burns slowly when lit, "
            "giving off light.",
     "use": "Candles are used for light during power cuts, for a cozy or scented atmosphere, on birthday cakes, and "
            "in religious and holiday celebrations."},
    {"term": "toothbrush",
     "def": "A toothbrush is a small brush with soft nylon bristles on a handle, made for cleaning teeth.",
     "use": "A toothbrush is used with toothpaste to scrub plaque and food off your teeth and gums; dentists suggest "
            "brushing twice a day and replacing it every three months."},
    {"term": "toothpaste",
     "def": "Toothpaste is a paste you put on a toothbrush, usually containing fluoride and a mild scrubbing powder.",
     "use": "Toothpaste is used with a toothbrush to clean teeth, freshen breath and strengthen enamel, because its "
            "fluoride helps prevent cavities."},
    {"term": "soap",
     "def": "Soap is a cleaning substance made from fats or oils and an alkali. Its molecules grab onto water at one "
            "end and grease at the other, lifting dirt and germs off your skin.",
     "use": "Soap is used to wash your hands, body, clothes and dishes, because it loosens grease, dirt and germs so "
            "water can rinse them away."},
    {"term": "hair dryer", "aka": ["hairdryer", "blow dryer", "hair drier"],
     "def": "A hair dryer is a handheld electric device with a fan and a heating coil that blows out warm air.",
     "use": "A hair dryer is used to dry and style wet hair quickly by blowing warm air over it."},

    # ---- tools and outdoors ----
    {"term": "saw",
     "sense": ["wood", "cut", "cutting", "tool", "tools", "blade", "teeth", "carpenter", "used", "metal", "branch"],
     "def": "A saw is a cutting tool with a blade lined with sharp teeth, which you push and pull back and forth.",
     "use": "A saw is used to cut wood, metal or plastic, such as cutting planks to length, trimming branches or "
            "cutting pipes."},
    {"term": "shovel", "aka": ["spade"],
     "def": "A shovel is a digging tool with a broad, curved metal blade on a long handle.",
     "use": "A shovel is used to dig holes, move soil, sand, gravel or snow, and plant trees and bushes."},
    {"term": "rake",
     "def": "A rake is a garden tool with a row of teeth or tines on a long handle.",
     "use": "A rake is used to gather leaves and grass cuttings into piles, and to smooth and loosen soil in the "
            "garden."},
    {"term": "wheelbarrow",
     "def": "A wheelbarrow is a small cart with one wheel at the front, two handles and two legs at the back.",
     "use": "A wheelbarrow is used to carry heavy loads like soil, bricks, sand or garden waste, because the wheel "
            "takes most of the weight; it works as a lever."},
    {"term": "watering can",
     "def": "A watering can is a container with a handle and a long spout, often with a sprinkler head on the end.",
     "use": "A watering can is used to water plants gently, so the water spreads out like rain instead of washing "
            "away the soil."},
    {"term": "binoculars", "no_plural": True,
     "def": "Binoculars are a pair of small telescopes joined side by side, one for each eye, with lenses and prisms "
            "that magnify faraway things.",
     "use": "Binoculars are used to see faraway things up close with both eyes, like birds, wildlife, ships, sports "
            "games and the night sky."},
    {"term": "helmet",
     "def": "A helmet is a hard, padded hat that protects your head from injury.",
     "use": "A helmet is used to protect your head and brain from a hard knock or fall when biking, skateboarding, "
            "skiing, horse riding, playing football or working on a building site."},
    {"term": "seat belt", "aka": ["seatbelt"],
     "def": "A seat belt is a strong strap in a car or plane that holds you in your seat.",
     "use": "A seat belt is used to hold you safely in your seat during a sudden stop or crash, so you aren't thrown "
            "forward; wearing one roughly halves the risk of serious injury in a crash."},
    {"term": "first aid kit",
     "def": "A first aid kit is a box or bag of basic medical supplies, like bandages, gauze, antiseptic wipes, tape, "
            "scissors and tweezers.",
     "use": "A first aid kit is used to treat small injuries like cuts, scrapes, burns and splinters, and to help "
            "someone until medical help arrives."},
    {"term": "bandage", "aka": ["band aid", "band aids", "adhesive bandage"],
     "sense": ["cut", "cuts", "wound", "scrape", "blood", "skin", "injury", "first aid", "used", "sore"],
     "def": "A bandage is a strip of material used to cover or support an injury; an adhesive bandage is a small "
            "sticky strip with a pad in the middle.",
     "use": "A bandage is used to cover a cut or scrape so it stays clean while it heals, or, as a stretchy wrap, to "
            "support a sprained wrist or ankle."},
    {"term": "tweezers", "no_plural": True,
     "def": "Tweezers are a small tool made of two thin metal arms joined at one end, which you squeeze to grip tiny "
            "things.",
     "use": "Tweezers are used to pick up or pull out tiny things, like splinters, stray hairs, ticks, or small parts "
            "in crafts and science experiments."},
    {"term": "needle", "aka": ["sewing needle"],
     "sense": ["sew", "sewing", "thread", "stitch", "fabric", "button", "used", "embroidery"],
     "def": "A sewing needle is a thin, sharp steel pin with a small hole, called the eye, at one end for thread.",
     "use": "A needle is used with thread to sew fabric, stitch up tears, sew on buttons and do embroidery."},
]
