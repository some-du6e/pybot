"""Kitchen, laundry and floor-care machines by aspect, for pybot/modules/home_things.py (task #80).

Cells: care, problems, lifespan, clean. Leave a cell out when a knowledge entry already answers it
(dishwasher and washer care and cleaning, oven and fridge cleaning, disposal jams live in appliances.py
and plumbing.py).
"""

THINGS = [
    {"id": "fridge", "names": ["refrigerator", "fridge", "fridge freezer", "mini fridge"],
     "not": ["fridge magnet", "fridge magnets"],
     "care": "Vacuum the condenser coils under or behind the fridge once or twice a year, wipe the door seals with warm "
             "soapy water so they stay tight, and keep it at about 37 F (3 C) with the freezer at 0 F (-18 C). Change "
             "the water filter every six months if it has one, and leave a few inches behind it and some space "
             "inside so cold air can circulate.",
     "problems": "The most common fridge problems are not cooling (dusty condenser coils, a blocked vent inside or a "
                 "failing fan), water on the floor (a clogged defrost drain or a loose water line), loud humming or "
                 "clicking from the fan or compressor, and frost from a worn door seal. Check the temperature dial, "
                 "clean the coils and test the seal with a sheet of paper before you call for a repair.",
     "lifespan": "A refrigerator usually lasts about 10 to 15 years, simple top-freezer models at the long end and "
                 "French-door models with ice makers a bit shorter. If yours is past 10 and needs a compressor or "
                 "sealed-system repair, replacing it is usually the better buy, and a new Energy Star model uses far "
                 "less power.",
     "leak": "Water under a fridge usually comes from a clogged defrost drain (flush it with warm water and a turkey "
             "baster), a loose or cracked water line to the ice maker or dispenser, or a cracked drain pan underneath. "
             "Also check that the fridge tilts slightly back so the doors swing shut and seal, since a door that "
             "stays open lets frost build up and melt.",
     "buy": "Measure the space first, including height, depth and the doorways it has to pass through, and "
            "allow about 4 to 6 cubic feet per person in your household. Then pick a style: top-freezer is "
            "cheapest and most efficient, bottom-freezer and French door put fresh food at eye level, and "
            "side-by-side suits narrow kitchens. Decide whether you need an ice maker or water dispenser, which "
            "need a water line and are the parts that break most, and look for the Energy Star label."},
    {"id": "freezer", "names": ["freezer", "chest freezer", "deep freezer", "upright freezer"],
     "not": ["freezer burn", "freezer meal", "freezer meals", "freezer bag", "freezer bags", "freezer friendly",
             "freezer cooking"],
     "care": "Keep it at 0 F (-18 C) and fairly full, since a packed freezer holds its cold better. Defrost a chest or "
             "manual-defrost freezer once the frost is about a quarter inch (6 mm) thick, wipe the door seal, vacuum "
             "the coils once a year and leave a few inches of space around it for air.",
     "problems": "Common freezer problems are frost build-up (a worn door seal or a door left ajar), not freezing hard "
                 "enough (dusty coils, food blocking the vents, or a garage that gets too cold or too hot), and a loud "
                 "buzz from the fan or compressor. Check the setting and the seal first; one that runs nonstop but "
                 "stays warm needs a technician.",
     "lifespan": "A freezer typically lasts about 10 to 20 years: chest freezers often reach 20, while upright "
                 "frost-free models average closer to 10 to 15. Running loudly all the time, frost that keeps coming "
                 "back or a rising power bill are signs it's near the end.",
     "buy": "Decide between a chest freezer, which is cheaper, more efficient and stays cold longer in an "
            "outage, and an upright, which takes less floor space and is easier to organize. Allow about 1.5 "
            "cubic feet per person, check it's rated for a garage if it's going there, and choose manual "
            "defrost for efficiency or frost-free for convenience."},
    {"id": "oven", "names": ["oven", "wall oven", "electric oven", "gas oven", "convection oven"],
     "not": ["dutch oven", "toaster oven", "pizza oven", "oven mitt", "oven mitts", "microwave oven"],
     "care": "Wipe up spills once the oven has cooled so they don't bake on, clean it every few months with a baking "
             "soda paste instead of harsh sprays, and check that the door seal isn't torn. An oven thermometer shows "
             "whether it runs hot or cold, and don't line the bottom with foil, which blocks airflow and can damage "
             "the element.",
     "problems": "The usual oven problems are not heating (a burned-out bake element on an electric oven, or a weak "
                 "igniter on a gas one that glows or clicks but won't light), uneven baking (a faulty temperature "
                 "sensor, so check it with an oven thermometer) and a door that won't seal. If it's completely dead, "
                 "check the breaker first, and call a technician for anything involving gas.",
     "lifespan": "An oven or range usually lasts about 13 to 15 years, gas models often a little longer than electric. "
                 "Elements, igniters and sensors are cheap fixes, so it's usually worth repairing until the control "
                 "board or the oven cavity itself starts to fail.",
     "buy": "Start with fuel and fit: a gas range needs a gas line, electric is easiest to install, and "
            "induction heats fastest and is easiest to clean but needs magnetic pans. Most ranges are 30 inches "
            "wide; then weigh features like convection for even baking, a self-cleaning cycle, a double oven "
            "and a high-power burner for how you cook."},
    {"id": "stove", "names": ["stove", "stovetop", "stove top", "cooktop", "hob", "gas stove", "electric stove",
                              "glass top stove", "induction cooktop", "gas range", "electric range"],
     "not": ["camp stove", "camping stove", "wood stove", "wood burning stove", "pellet stove", "stove top stuffing",
             "rocket stove", "backpacking stove"],
     "care": "Wipe the cooktop once it cools after each use with a little dish soap, and use a cooktop cleaner or a "
             "baking soda paste for burnt-on spots. On a gas stove, soak the grates and burner caps in hot soapy water "
             "now and then and clear the burner holes with a pin; on glass or induction, skip abrasive pads and lift "
             "heavy pots instead of dragging them.",
     "problems": "On a gas stove, a burner that clicks but won't light usually has a wet or clogged burner or a "
                 "misplaced cap, so dry it, clear the holes with a pin and reseat the cap. On an electric coil stove a "
                 "dead burner is often a loose connection, which you can test by swapping it with a working one. If "
                 "you ever smell gas, turn it off, open the windows and call your gas company.",
     "lifespan": "A stove usually lasts about 13 to 15 years, gas ranges often a bit longer than electric ones. "
                 "Burners, igniters and switches are cheap to replace, so repair it unless the control board fails or "
                 "the glass top cracks on an older model.",
     "buy": "Start with fuel: gas gives instant flame control, a smooth electric top is cheap and easy to wipe, "
            "and induction is the fastest, safest and most efficient but needs magnetic pans. Most ranges are "
            "30 inches wide; then look at the burner layout (a high-power burner for searing, a low simmer "
            "burner), a convection oven and self-cleaning."},
    {"id": "microwave", "names": ["microwave", "microwave oven", "over the range microwave"],
     "not": ["microwave popcorn", "microwave meal", "microwave meals", "microwave safe", "microwave dinner"],
     "care": "Wipe it out once a week, cover food with a lid or paper towel so it doesn't splatter, and never run it "
             "empty or with metal or foil inside. Keep the vents clear, and on an over-the-range model clean the "
             "grease filter and replace the charcoal filter every few months.",
     "problems": "A microwave that runs but doesn't heat usually has a failed diode, magnetron or door switch, and "
                 "since it stores a dangerous charge, that's a job for a technician or a reason to replace it. A "
                 "turntable that won't spin usually needs its roller ring cleaned or the coupler reseated, sparking "
                 "means metal inside or a damaged waveguide cover, and a dead one may just need the outlet or breaker "
                 "checked.",
     "lifespan": "A microwave usually lasts about 7 to 10 years, over-the-range models a little longer. Since a new "
                 "countertop one is cheap, replacing it usually makes more sense than repairing it once it stops "
                 "heating.",
     "clean": "Microwave a bowl of water with a few lemon slices or two tablespoons of vinegar on high for about 5 "
              "minutes, leave the door shut a few minutes more so the steam loosens the grime, then wipe the inside "
              "with a damp cloth. Wash the turntable in hot soapy water and wipe the door and keypad last.",
     "buy": "First pick the type: countertop is cheapest and easiest, over-the-range saves counter space and "
            "doubles as a vent hood, and built-in or drawer models suit a remodel. For most homes 1.0 to 1.6 "
            "cubic feet and 900 to 1,200 watts is plenty; check the turntable fits your biggest dish, and "
            "sensor cooking or an inverter reheats more evenly."},
    {"id": "range_hood", "names": ["range hood", "cooker hood", "stove hood", "vent hood", "extractor hood",
                                   "kitchen exhaust fan", "kitchen extractor fan"],
     "care": "Soak the metal grease filters in hot water with baking soda and degreasing dish soap every month or two, "
             "or run them through the dishwasher, and replace the charcoal filters on a ductless hood every three to "
             "six months. Wipe the outside with a degreaser, and run the fan every time you cook, plus about 10 "
             "minutes after.",
     "problems": "A range hood that's weak or noisy usually has clogged grease filters, so clean those first. If the "
                 "fan won't run, check the breaker and the switch; a rattle often means a loose filter or a damper flap "
                 "stuck in the duct, and a motor that hums but won't spin needs replacing.",
     "lifespan": "A range hood usually lasts about 10 to 15 years, and often longer, since the fan motor is the "
                 "main part that wears out. Cleaning the grease filters regularly keeps the motor from "
                 "straining.",
     "buy": "Choose a hood at least as wide as your cooktop, ideally a few inches wider, and ducted outside if "
            "you can, since ductless hoods only filter and recirculate the air. Aim for about 100 CFM of "
            "airflow per 10 inches of cooktop width (more for a powerful gas range), check the noise rating in "
            "sones (under 3 is quiet), and pick washable metal baffle filters."},
    {"id": "disposal", "names": ["garbage disposal", "garbage disposer", "waste disposal", "food disposal",
                                 "garbage disposal unit", "insinkerator", "garburator"],
     "care": "Run cold water before, during and for about 15 seconds after using it, and feed food in a little at a "
             "time. Keep out grease, bones, fruit pits, coffee grounds, pasta and stringy scraps like celery and onion "
             "skins, and grind a few ice cubes and a lemon wedge now and then to clean the blades and freshen it.",
     "lifespan": "A garbage disposal usually lasts about 8 to 15 years, stainless steel models at the longer end. A "
                 "leak from the bottom of the unit or constant jamming on an older one means it's time to replace it, "
                 "which costs about $150 to $300 for the unit.",
     "clean": "With cold water running, grind a cup of ice cubes and a handful of coarse salt to scour the chamber. "
              "Then cut the power and scrub the rubber splash guard with an old toothbrush and dish soap, since that's "
              "where most of the smell lives, and finish with half a cup of baking soda and a cup of vinegar, flushed "
              "with hot water after 10 minutes.",
     "buy": "Look at the motor first: 1/3 horsepower is fine for light use, 1/2 HP suits most households, and "
            "3/4 to 1 HP handles heavy use with less jamming. Continuous-feed models are cheapest and easiest "
            "to use, batch-feed ones only run with the lid in, and stainless steel grinding parts and good "
            "sound insulation are worth paying a little more for. Check that it's septic-safe if you're on a "
            "septic system."},
    {"id": "dishwasher", "names": ["dishwasher", "dish washer"],
     "not": ["dishwasher job", "as a dishwasher", "dishwasher safe", "work as a dishwasher", "working as a dishwasher"],
     "problems": "Most dishwasher problems come down to a few causes: a clogged filter (dirty dishes, standing water or "
                 "a bad smell), a kinked drain hose or a disposal knockout plug that was never removed (won't drain), "
                 "hard water (cloudy glasses, so add rinse aid) and blocked spray arm holes. If it won't start, check "
                 "the door latch, the child lock and the breaker.",
     "lifespan": "A dishwasher usually lasts about 9 to 12 years. Once it's past 10 and needs a pump, motor or control "
                 "board costing more than half the price of a new one, replacing it usually makes more sense.",
     "leak": "A leaking dishwasher usually has a worn or dirty door gasket, a loose drain or supply connection "
             "underneath, or the wrong detergent making suds spill out (use only dishwasher detergent). Check that "
             "it's level so water doesn't run toward the door, and with the kick plate off, watch for a dripping "
             "hose while it runs."},
    {"id": "washer", "names": ["washing machine", "washer", "clothes washer", "front loader", "top loader",
                               "front load washer", "top load washer"],
     "not": ["pressure washer", "power washer", "window washer", "washer fluid", "faucet", "tap washer",
             "rubber washer", "bolt", "bolts", "screw", "screws"],
     "problems": "The most common washer problems are not draining (a clogged drain pump filter or kinked hose), "
                 "shaking during the spin (an unbalanced load or uneven feet), a musty smell (mildew in the door seal or "
                 "detergent drawer) and leaks (a loose fill hose or torn door seal). If it won't start, check the lid "
                 "or door lock, the child lock and the breaker before calling a technician.",
     "lifespan": "A washing machine usually lasts about 10 to 14 years, top-loaders often a little longer than "
                 "front-loaders. If yours is past 8 to 10 years and needs a big repair like the drum bearings, "
                 "transmission or control board, replacing it is usually the better value.",
     "leak": "Check the fill hoses on the back first, since loose or cracked hoses cause most washer leaks; replace "
             "them with braided steel ones every five years. On a front-loader look for a torn door seal or a clogged "
             "drain pump filter, too much detergent can make suds overflow, and water that only appears while it "
             "drains points to the drain hose.",
     "buy": "Start with space and capacity: about 4 to 4.5 cubic feet suits most families. Front-loaders clean "
            "best and use the least water and energy but cost more and need their door seal wiped, while "
            "top-loaders are cheaper and easier to load, and impeller models are gentler on clothes than "
            "agitator ones. Look for the Energy Star label and the cycles you'll really use, like steam or "
            "allergen."},
    {"id": "dryer", "names": ["dryer", "clothes dryer", "tumble dryer", "tumble drier", "gas dryer", "electric dryer"],
     "not": ["hair dryer", "hairdryer", "blow dryer", "blowdryer", "hand dryer", "hair drier", "dryer sheet",
             "dryer sheets", "nail dryer", "shoe dryer", "salad"],
     "care": "Clean the lint screen before every load and wash it with soapy water every few months, since dryer-sheet "
             "residue clogs it. Have the vent duct cleaned out once a year, check that the outside flap opens when "
             "it runs, keep the space behind it clear, and don't overload it so clothes dry evenly.",
     "problems": "The commonest dryer problems are taking too long to dry (a clogged lint screen or vent duct, by far "
                 "the most likely), not heating (a blown thermal fuse or heating element on an electric dryer, a "
                 "worn igniter on gas), squeaking or thumping (worn drum rollers or belt) and not starting (the door "
                 "switch or the breaker). A crushed or lint-packed vent is also a fire risk, so check it first.",
     "lifespan": "A clothes dryer usually lasts about 10 to 13 years. Belts, rollers, thermal fuses and heating "
                 "elements are cheap fixes, so it's usually worth repairing until the motor or control board fails on "
                 "an older machine.",
     "clean": "Pull out the lint screen and wash it in warm soapy water with a soft brush, then vacuum the slot it "
              "sits in with a crevice tool or a long lint brush. Wipe the drum with a damp cloth and a little vinegar, "
              "and once a year disconnect the vent hose and clear it with a dryer vent brush kit.",
     "buy": "First match your hookup: an electric dryer needs a 240-volt outlet and a gas one a gas line, and "
            "gas costs a little more up front but less to run. Pick a capacity about twice your washer's, "
            "around 7 cubic feet for most families, look for a moisture sensor that stops when clothes are dry, "
            "and consider a heat pump or ventless model if you can't vent outside."},
    {"id": "vacuum", "names": ["vacuum", "vacuum cleaner", "hoover", "upright vacuum", "stick vacuum",
                               "cordless vacuum", "canister vacuum", "shop vac"],
     "not": ["vacuum sealer", "vacuum seal", "vacuum sealed", "vacuum packed", "in a vacuum", "vacuum of space",
             "vacuum tube", "vacuum chamber", "vacuum storage"],
     "care": "Empty the bin or change the bag at about two-thirds full, since suction drops well before it's packed. "
             "Wash or replace the filters every one to three months (let washable ones dry for a full day), cut hair "
             "and string off the brush roll every couple of weeks, and check the hose for clogs if it starts losing "
             "power.",
     "problems": "Lost suction is almost always a full bin or bag, a clogged filter or a blockage in the hose or wand, "
                 "so empty it, clean the filters and drop a coin through the hose to find the clog. If the brush won't "
                 "spin, cut off wrapped hair and check the belt; a burning smell usually means a snapped belt or a "
                 "jammed roller, and a cordless one that dies fast needs a new battery.",
     "lifespan": "A vacuum cleaner usually lasts about 5 to 8 years, well-kept uprights and canisters often longer, "
                 "while a cordless stick is limited by its battery, which typically needs replacing after 3 to 5 "
                 "years.",
     "clean": "Empty the bin and wash it in warm soapy water, rinse or tap out the filters (let washable ones dry for "
              "24 hours) and cut the hair off the brush roll with scissors. Wipe down the hose and attachments, and "
              "check the hose for clogs by dropping a coin through it.",
     "buy": "Match it to your floors and home: an upright or canister handles lots of carpet, a cordless stick "
            "is easiest for quick daily cleans and hard floors, and a robot keeps up between proper cleans. "
            "Look for strong suction, a sealed HEPA filter if anyone has allergies, a tangle-free brush roll if "
            "you have pets or long hair, and at least 30 to 40 minutes of real battery life on a cordless one."},
    {"id": "robot_vacuum", "names": ["robot vacuum", "robotic vacuum", "robovac", "roomba", "robot hoover",
                                     "robot mop", "robot vacuum cleaner"],
     "care": "Empty the bin after every run or two, cut hair off the main and side brushes weekly, and wipe the "
             "sensors and charging contacts with a dry cloth so it doesn't get lost or stop charging. Rinse or "
             "replace the filter every couple of months, and swap the brushes and filter roughly every 6 to 12 "
             "months.",
     "problems": "If a robot vacuum keeps getting stuck, pick up cords, socks and rug tassels and block tricky spots "
                 "with no-go zones in the app. Wipe dusty cliff sensors and charging contacts if it stops mid-room or "
                 "won't dock, clean tangled brushes if it leaves dirt behind, and a battery that dies after a few "
                 "minutes usually needs replacing after 2 to 3 years.",
     "clean": "Empty the bin, pull out the main brush and cut away tangled hair, then pop off the side brushes and "
              "clear their axles. Tap out or rinse the filter, and wipe the cliff sensors underneath, the bumper and "
              "the charging contacts with a dry microfiber cloth.",
     "lifespan": "A robot vacuum usually lasts about 4 to 6 years, and often longer if you replace the battery, "
                 "which typically fades after 2 to 3 years, and keep the brushes and filter fresh. Batteries, "
                 "brushes and wheels are cheap to swap, so it's usually worth keeping until the main board or "
                 "motor fails.",
     "buy": "Look for lidar or camera mapping so it cleans in neat rows and lets you set no-go zones, a "
            "self-emptying base if you don't want to empty it daily, and rubber or tangle-free brushes if you "
            "have pets. Check that it's low enough to fit under your sofa and bed, that the battery covers your "
            "floor area, and whether you want a mop combo for hard floors."},
]
