"""Everyday asks the sets file under magnets, matter, chemistry basics, physics basics, forces,
the water cycle, light and colors: magnets and phones or cards, fridge magnets that slip, rust,
flat soda, foggy glasses, road salt, slime, soap, browning apples, why we lurch in a car, seat
belts, spinning tops, dew, sweating glasses, rainwater, reading light and color blindness
(task #267). Answer first, two to four sentences."""

_PETS = ["dog", "dogs", "dog's", "cat", "cats", "cat's", "puppy", "kitten", "pet", "pets"]

ENTRIES = [
    # ---- magnets ----
    {"id": "school.magnets.devices",
     "any": ["magnet", "magnets", "magnetic"],
     "also": [["phone", "iphone", "smartphone", "laptop", "computer", "tablet", "ipad", "hard drive", "tv", "screen",
               "phone case", "magsafe", "watch", "electronics"],
              ["damage", "hurt", "ruin", "harm", "bad for", "break", "erase", "safe", "mess up", "affect"]],
     "not": ["credit card", "credit cards", "debit card", "debit cards", "bank card", "bank cards", "key card",
             "key cards", "cards", "pacemaker"],
     "answers": ["Not usually: everyday magnets like fridge magnets, MagSafe chargers and magnetic phone mounts won't "
                 "harm a modern phone or laptop, because flash storage isn't affected by magnetism. A strong magnet "
                 "can briefly confuse the phone's compass, and right on the camera it can upset the lens "
                 "stabilizer. Old spinning hard drives and card stripes are what strong magnets can really damage."],
     "ask": ""},
    {"id": "school.magnets.cards",
     "any": ["magnet", "magnets", "magnetic"],
     "also": [["credit card", "credit cards", "debit card", "debit cards", "bank card", "bank cards", "key card",
               "key cards", "hotel key", "cards", "card"],
              ["erase", "damage", "ruin", "demagnetize", "demagnetise", "wipe", "stop working", "safe", "hurt",
               "mess up", "affect"]],
     "answers": ["It can, but only the magnetic stripe, and usually only a strong magnet held right against it, like a "
                 "magnetic wallet clasp or phone case over time; hotel key cards are the most sensitive. The chip and "
                 "contactless tap don't use magnetism, so the card keeps working for those, and your bank can send a "
                 "replacement if the stripe stops reading."],
     "ask": ""},
    {"id": "school.magnets.fridge_slip",
     "any": ["fridge magnets", "fridge magnet", "refrigerator magnets", "refrigerator magnet", "magnets keep falling",
             "magnet keeps falling", "magnets will not stick", "magnet will not stick", "magnets do not stick",
             "magnet does not stick", "magnets falling off", "magnet falling off", "magnets fall off",
             "magnets slide", "magnets slide down"],
     "not": ["make", "diy", "craft", "buy", "gift"],
     "answers": ["Usually it's the fridge: many newer stainless steel doors are made of a kind of steel that's barely "
                 "magnetic, or have a glass or plastic panel over the metal. Weak flexible magnets, too many papers "
                 "or a film of dust loosen the grip too. Stronger neodymium magnets help, or put things on the side "
                 "of the fridge, which is often ordinary steel."],
     "ask": ""},
    {"id": "school.magnets.make_one",
     "any": ["make a magnet", "making a magnet", "make magnets", "magnetize", "magnetise", "make my own magnet",
             "turn a nail into a magnet", "make an electromagnet", "build an electromagnet", "electromagnet",
             "magnetize a needle"],
     "also": [["how", "home", "can i", "make", "build", "project", "experiment", "simple"]],
     "answers": ["Stroke a steel needle or paper clip about 50 times in one direction with one end of a strong magnet, "
                 "lifting it away after each stroke, and it will pick up pins for a while. For an electromagnet, wrap "
                 "insulated copper wire tightly around an iron nail, about 50 turns, and touch the ends to a D "
                 "battery: the nail is a magnet while current flows. Disconnect it between tries, since the wire gets "
                 "warm."],
     "ask": ""},
    {"id": "school.magnets.bracelets",
     "any": ["magnetic bracelet", "magnetic bracelets", "magnet therapy", "magnetic therapy", "magnetic insoles",
             "magnets for pain", "magnetic jewelry", "copper bracelet", "copper bracelets", "magnets help with pain",
             "magnets really help"],
     "answers": ["No: careful studies have found that magnetic and copper bracelets don't relieve arthritis or other "
                 "pain any better than dummy bracelets, though some people feel better from the placebo effect. "
                 "They're harmless for most people, but anyone with a pacemaker or insulin pump should keep strong "
                 "magnets away. For joint pain, exercise, heat and over-the-counter pain relievers have real evidence "
                 "behind them."],
     "ask": ""},
    {"id": "school.magnets.everyday_uses",
     "any": ["magnets used for", "magnets do in", "uses of magnets", "uses for magnets", "magnets in everyday life",
             "magnets in our daily life", "magnets in daily life", "where are magnets used", "things that use magnets",
             "use magnets", "magnets used in", "how are magnets used", "what are magnets used"],
     "answers": ["Magnets are all around you: they hold fridge and cabinet doors shut, spin the motors in fans, "
                 "blenders and electric cars, and make the sound in speakers and headphones. Power-plant generators "
                 "use them to make electricity, card stripes and old hard drives store data with them, and MRI "
                 "scanners and maglev trains rely on huge ones. A compass is just a magnetized needle."],
     "ask": ""},
    {"id": "school.magnets.swallowed",
     "any": ["swallow magnets", "swallowed magnets", "swallowed a magnet", "swallow a magnet", "magnet swallowed",
             "ate a magnet", "ate magnets", "swallowing magnets", "swallowed some magnets"],
     "answers": ["Yes, it's an emergency when more than one magnet, or a magnet and a metal object, is swallowed: they "
                 "can pull together through the walls of the intestines and tear holes in them. Go to the ER right "
                 "away, even if your child seems fine, rather than waiting for symptoms. Keep small, strong magnets "
                 "from toys and desk sets well out of reach of young children."],
     "ask": ""},
    {"id": "school.magnets.animal_sense",
     "any": ["sense magnetism", "sense magnetic", "sense the earth's magnetic field", "sense earth's magnetic field",
             "sense the magnetic field", "sense magnetic fields", "magnetic field to navigate",
             "magnetic fields to navigate", "use magnetism", "detect magnetic", "detect the magnetic",
             "magnetoreception", "magnetic sense", "built in compass", "internal compass", "use the magnetic field",
             "use earth's magnetic field", "use the earth's magnetic field", "navigate using magnetic"],
     "also": [["animal", "animals", "birds", "bird", "turtles", "turtle", "fish", "bees", "salmon", "pigeons",
               "creatures", "species", "dogs", "cows", "foxes", "whales", "sharks", "insects"]],
     "answers": ["Yes, it's true: many animals can sense Earth's magnetic field and use it like a built-in compass. "
                 "Migrating birds such as robins, homing pigeons, sea turtles, salmon, honeybees and some bats "
                 "navigate partly this way, and studies even suggest dogs like to line up north-south when they "
                 "poop. Scientists think birds sense it with special proteins in their eyes, and other animals with "
                 "tiny magnetic crystals in their bodies."],
     "ask": ""},
    # ---- matter ----
    {"id": "school.matter.remove_rust",
     "any": ["remove rust", "removing rust", "get rust off", "rust off", "clean rust", "get rid of rust", "rusty tools",
             "rusty", "rust from", "rusted"],
     "also": [["how", "best way", "remove", "clean", "get", "tools", "what can i", "what should i", "fix"]],
     "not": ["car", "car's", "prevent", "why does", "why do", "what causes", "clothes", "laundry", "toilet",
             "shirt", "fabric", "carpet", "rusty at", "a bit rusty", "rusty on"],
     "answers": ["Soak small rusty tools in white vinegar overnight, then scrub with steel wool or a wire brush, rinse "
                 "and dry them right away. For light rust, a paste of baking soda and water scrubbed on with an old "
                 "toothbrush works, and a wire wheel on a drill speeds up big jobs. Afterward wipe on a thin coat of "
                 "oil, like WD-40 or mineral oil, and store tools dry so the rust doesn't come back."]},
    {"id": "school.matter.flat_soda",
     "any": ["soda go flat", "soda goes flat", "soda flat", "pop go flat", "pop goes flat", "drink go flat",
             "drinks go flat", "go flat", "goes flat", "lose its fizz", "lose fizz", "loses its fizz", "keep soda fizzy",
             "keep my soda fizzy", "stay fizzy", "soda fizzy", "going flat", "fizzy longer", "soda from going"],
     "not": ["tire", "tires", "tyre", "ball", "beer", "battery", "voice", "singing"],
     "answers": ["Soda is fizzy because carbon dioxide gas is dissolved in it under pressure. Once you open it, the "
                 "gas slowly escapes as bubbles until little is left, and faster when the drink is warm or shaken, "
                 "since warm liquid holds less gas. Keep it cold with the cap screwed on tight to make it last."],
     "ask": ""},
    {"id": "school.matter.foggy_glasses",
     "any": ["fog", "fog up", "fogs up", "fogging", "fogging up", "fogged", "foggy", "steam up", "steams up",
             "steaming up"],
     "also": [["glasses", "lenses", "goggles", "spectacles", "eyeglasses", "sunglasses"]],
     "not": ["windshield", "mirror", "car", "bathroom", "window", "windows", "camera"],
     "answers": ["When you come in from the cold, your lenses are colder than the warm, moist indoor air, so water "
                 "vapor touching them cools and condenses into tiny droplets, the way a cold drink sweats. It clears "
                 "as the lenses warm up. An anti-fog spray or wipe, or a drop of dish soap rubbed on and buffed off, "
                 "stops it, and with a face mask, pinch the nose wire so your breath doesn't rise into them."],
     "ask": ""},
    {"id": "school.matter.freezer_burst",
     "any": ["explode in the freezer", "exploded in the freezer", "burst in the freezer", "soda in the freezer",
             "can in the freezer", "bottle in the freezer", "cans explode", "can explode", "bottles burst",
             "water bottle in the freezer", "freeze a can", "cans burst", "bottle explode", "bottle burst"],
     "answers": ["Water expands by about 9% when it freezes, and soda is mostly water, so the growing ice pushes on the "
                 "sealed can until it bulges or bursts, helped by dissolved gas forced out of the liquid. That's why "
                 "a forgotten can of soda or beer can explode after an hour or two in the freezer. To chill a drink "
                 "fast, wrap it in a wet paper towel and freeze it for 15 minutes, with a timer."],
     "ask": ""},
    {"id": "school.matter.road_salt",
     "any": ["salt melt ice", "salt melts ice", "salt on the roads", "salt on roads", "salt the roads", "salt on icy",
             "salt on ice", "road salt", "salt the sidewalk", "salt on the sidewalk", "salt on the driveway",
             "salt to melt", "salt make ice melt", "salt makes ice melt"],
     "not": ["dog", "dogs", "paws", "car wash", "rust", "lawn", "plants"],
     "answers": ["Salt lowers the temperature at which water freezes: salty water stays liquid down to about -9 °C "
                 "(15 °F), while fresh water freezes at 0 °C (32 °F). Salt dissolves into the thin film of water on "
                 "the ice, and that brine melts more ice around it, so roads stay wet instead of icy. Below about "
                 "-10 °C (14 °F) plain salt works poorly, so crews switch to calcium chloride or add sand for grip."],
     "ask": ""},
    {"id": "school.matter.slime",
     "any": ["slime"],
     "also": [["make", "making", "recipe", "homemade", "diy", "without borax", "fluffy", "how do i"]],
     "not": ["slime mold", "snail*", "slug*", "pond", "dog", "dogs", "carpet", "out of", "off of", "get slime off",
             "remove", "clean", "hair", "clothes", "couch"],
     "answers": ["Mix half a cup (120 ml) of white PVA school glue with half a teaspoon of baking soda, add food "
                 "coloring or glitter, then stir in about a tablespoon of saline contact lens solution that contains "
                 "boric acid until it pulls away from the bowl. Knead it with your hands, adding a few more drops of "
                 "solution if it's sticky. Store it in a sealed container, and wash hands after playing."],
     "ask": ""},
    {"id": "school.matter.dissolve_hot",
     "any": ["dissolve faster", "dissolves faster", "dissolve quicker", "dissolves quicker", "dissolve better",
             "dissolves better", "dissolve in hot", "dissolves in hot", "dissolve more", "dissolve quickly",
             "dissolves quickly"],
     "answers": ["In hot water the molecules move faster and hit the crystals harder and more often, pulling sugar or "
                 "salt molecules off the surface and carrying them away sooner. Hot water also holds more sugar "
                 "before it stops dissolving, which is why iced tea is often sweetened with syrup. Stirring and using "
                 "fine crystals instead of cubes speed it up too."],
     "ask": ""},
    {"id": "school.matter.chocolate_melts",
     "any": ["chocolate melt in my hand", "chocolate melts in my hand", "chocolate melt in your hand",
             "chocolate melts in your hand", "chocolate melt in my mouth", "chocolate melts in my mouth",
             "chocolate melt in your mouth", "chocolate melts in your mouth", "chocolate melt so easily",
             "chocolate melts so easily", "temperature does chocolate melt", "chocolate melt at"],
     "answers": ["Cocoa butter, the fat in chocolate, melts at about 34 to 36 °C (93 to 97 °F), just below body "
                 "temperature, so chocolate stays solid at room temperature but softens in your hand and melts on "
                 "your tongue. Milk chocolate, with less cocoa butter holding it together, softens a little sooner "
                 "than dark."],
     "ask": ""},
    # ---- chemistry basics ----
    {"id": "school.chem.soap",
     "any": ["soap clean", "soap cleans", "soap work", "soap works", "does soap kill", "soap kill germs",
             "soap remove germs", "soap and water work", "soap get rid of germs", "soap better than",
             "soap kills germs", "soap actually work", "soap remove dirt", "soap remove grease"],
     "not": ["dog", "cat", "car", "dish soap for", "laundry"],
     "answers": ["Soap molecules have one end that clings to water and another that clings to oil and grease. When "
                 "you scrub, the oily ends grab dirt, oil and germs and break apart the fatty coat of many viruses, "
                 "and the water-loving ends let the rinse carry it all away. That's why 20 seconds of scrubbing with "
                 "soap beats water alone, which just slides over grease."],
     "ask": ""},
    {"id": "school.chem.browning",
     "any": ["apples turn brown", "apple turn brown", "apples go brown", "apple go brown", "apple slices brown",
             "browning apples", "apples brown", "apple brown", "avocado turn brown", "avocados turn brown",
             "avocado go brown", "avocados go brown", "bananas turn brown", "potatoes turn brown",
             "keep apples from turning brown", "stop apples from browning", "apples from browning",
             "cut fruit turn brown", "fruit turn brown", "fruit go brown"],
     "answers": ["Cutting an apple breaks its cells, so an enzyme inside meets oxygen in the air and turns natural "
                 "compounds called phenols into brown pigments, the same reaction that browns avocados, bananas and "
                 "potatoes. It's harmless. To slow it, dip the slices in lemon juice or lightly salted water (half a "
                 "teaspoon of salt in a cup), or keep them in an airtight bag in the fridge."],
     "ask": ""},
    {"id": "school.chem.bread_rises",
     "any": ["bread rise", "bread rises", "dough rise", "dough rises", "yeast make bread", "yeast do in bread",
             "yeast work", "yeast works", "makes bread rise", "make bread rise", "makes dough rise",
             "makes bread fluffy", "yeast do"],
     "also": [["why", "how", "what makes", "what does", "science", "makes"]],
     "not": ["did not rise", "not rising", "will not rise", "does not rise", "how long", "did not", "flat",
             "dense", "too much", "proof"],
     "answers": ["Yeast, a tiny living fungus, eats the sugars in flour and gives off carbon dioxide gas. Kneading "
                 "builds stretchy gluten strands that trap the gas in millions of little bubbles, so the dough puffs "
                 "up, and in the oven the bubbles expand once more before the bread sets. Quick breads and cakes rise "
                 "the same way using baking soda or baking powder instead of yeast."],
     "ask": ""},
    {"id": "school.chem.hard_water",
     "any": ["hard water stains", "hard water spots", "hard water marks", "hard water stain", "limescale",
             "lime scale", "calcium buildup", "calcium deposits", "mineral deposits", "mineral buildup",
             "white spots on my glasses", "water spots on my glasses", "water spots on glass", "cloudy glasses"],
     "not": _PETS + ["wood table", "car", "kettle", "coffee maker", "dishwasher"],
     "answers": ["Hard water stains are mineral deposits, mostly calcium, so an acid dissolves them: spray or wipe on "
                 "white vinegar, leave it 10 to 15 minutes, then scrub and rinse. For thick buildup, wrap faucets in a "
                 "vinegar-soaked cloth or tie a bag of vinegar around the showerhead for an hour, and use a paste of "
                 "baking soda and vinegar on glass shower doors. Squeegeeing after showers keeps it from coming "
                 "back."],
     "ask": ""},
    # ---- forces and physics basics ----
    {"id": "school.forces.lurch_in_car",
     "any": ["pushed back", "pressed back", "pushed into my seat", "pushed into the seat", "thrown forward",
             "jerk forward", "lurch forward", "jolted forward", "fly forward", "pushed forward", "pulled to the side",
             "pushed to the side", "pressed into my seat", "pushed back into", "pushed back in my seat",
             "thrown to the side", "slide to the side"],
     "also": [["car", "bus", "train", "plane", "roller coaster", "elevator", "speeds up", "accelerates",
               "accelerate", "brakes", "stops", "turns", "takes off"],
              ["why", "how come", "what makes", "explain"]],
     "answers": ["That's inertia: your body tends to keep doing what it was already doing. When the car speeds up, "
                 "the seat has to push you forward while your body \"wants\" to stay put, so you feel pressed back; "
                 "when it brakes, your body keeps going forward, which is why seat belts matter. On a turn you keep "
                 "heading straight while the car curves, so you feel pushed to the outside."],
     "ask": ""},
    {"id": "school.forces.seat_belts",
     "any": ["seat belt", "seat belts", "seatbelt", "seatbelts"],
     "also": [["how", "why", "keep you safe", "safe", "work", "works", "important", "save lives", "physics"]],
     "not": ["pregnan*", "baby", "car seat", "dog", "fix", "stuck", "law", "ticket", "fine", "how to wear",
             "how do i wear", "bus", "school bus", "plane", "airplane"],
     "answers": ["In a crash the car stops almost instantly, but your body keeps moving forward at the same speed. A "
                 "seat belt holds you to the seat, spreads the stopping force across the strong bones of your hips "
                 "and chest, and stretches slightly so you slow over a moment instead of all at once. Belts cut the "
                 "risk of death for people in the front seats by about half and keep you from being thrown from the "
                 "car."],
     "ask": ""},
    {"id": "school.forces.rolling_stops",
     "any": ["ball eventually stop", "ball stop rolling", "ball stops rolling", "rolling ball stop", "rolling ball stops",
             "things stop moving", "objects stop moving", "stop rolling", "eventually stop", "slow down and stop",
             "keep rolling forever", "roll forever", "keep moving forever", "move forever"],
     "not": ["bleeding", "crying", "hiccups", "car", "dog", "baby"],
     "answers": ["Friction: the ball and the ground squash slightly and rub where they touch, and the air pushes "
                 "against it, so these forces work against the motion and turn its energy into a little heat. That's "
                 "why a ball rolls farther on smooth tile than on carpet or grass. In space, with nothing to rub "
                 "against, it would keep going, just as Newton's first law says."],
     "ask": ""},
    {"id": "school.forces.slippery_shoes",
     "any": ["shoes are slippery", "shoes slippery", "slippery shoes", "slippery soles", "shoes slip", "my shoes slip",
             "slip on the floor", "slipping on the floor", "shoes keep slipping", "soles slippery", "soles are slippery",
             "new shoes slippery", "slip on tile", "slide on the floor"],
     "answers": ["Slipping means there isn't enough friction between your soles and the floor: new shoes often have "
                 "smooth, hard soles with a little factory coating, and smooth tile or wood gives little grip, "
                 "especially when wet or dusty. Scuff new soles on rough pavement or rub them with sandpaper, keep "
                 "floors dry, or add stick-on rubber sole grips. Softer rubber with deeper tread grips best."],
     "ask": ""},
    {"id": "school.forces.heavy_box",
     "any": ["push a heavy box", "move a heavy box", "push something heavy", "move something heavy", "heavy box",
             "heavy boxes", "move heavy furniture", "push heavy furniture", "slide heavy furniture", "drag a heavy",
             "push a heavy", "move a heavy dresser", "move a heavy couch", "move a heavy sofa", "move a heavy table"],
     "not": ["lift", "lifting", "ship", "shipping", "mail", "postage", "pack", "packing"],
     "answers": ["Cut the friction: put furniture sliders, a folded towel or flattened cardboard under the corners, and "
                 "it glides across carpet or hard floors with a fraction of the effort. Push low, near the bottom, "
                 "using your legs rather than your back so it slides instead of tipping, and use a dolly for anything "
                 "you have to move far. Empty heavy drawers and boxes first if you can."],
     "ask": ""},
    {"id": "school.physics.spinning_top",
     "any": ["spinning top", "spinning tops", "top stay up", "tops stay up", "top keep spinning", "gyroscope",
             "gyroscopes", "top spinning", "top balance"],
     "also": [["why", "how", "stay up", "balance", "work", "works", "fall"]],
     "answers": ["A spinning top stays up because of angular momentum: its fast-turning mass resists any change in the "
                 "direction of its axis, so instead of falling over it slowly wobbles in a circle, called precession. "
                 "Friction at the tip and the air gradually slow it, and once it spins too slowly to hold its axis, "
                 "it tips over. Gyroscopes in phones, planes and ships use the same effect."],
     "ask": ""},
    {"id": "school.physics.phone_heat",
     "any": ["phone get hot", "phone gets hot", "phone hot", "phone warm", "phone gets warm", "phone get warm",
             "phone overheat", "phone overheats", "phone overheating", "charger hot", "charger gets hot",
             "charger get hot", "battery gets hot", "battery get hot", "phone heat up", "phone heats up",
             "laptop get hot", "laptop gets hot", "laptop hot", "laptop overheat*", "tablet gets hot",
             "ipad gets hot", "ipad get hot", "laptop gets warm"],
     "also": [["charge", "charging", "charges", "plugged in", "charger"]],
     "answers": ["Charging pushes energy into the battery and some of it always turns into heat, more with fast "
                 "charging, while the device may be running apps or the screen too; wireless charging wastes even more "
                 "as heat. Warm is normal, but too hot to hold isn't: take the case off, don't charge under a pillow "
                 "or in the sun, and skip gaming while it charges. If one charger or cable makes it very hot, switch "
                 "to a certified one."],
     "ask": ""},
    {"id": "school.physics.inertia_mass",
     "any": ["harder to stop", "harder to push", "harder to start moving", "heavy cart", "heavy things harder",
             "heavier things harder", "heavier objects harder", "full cart", "heavy shopping cart"],
     "also": [["why", "how come", "explain", "what makes"]],
     "answers": ["That's inertia, and mass measures it: the more mass something has, the more force it takes to speed "
                 "it up or slow it down. A full shopping cart has much more momentum (mass times speed) than an empty "
                 "one at the same speed, so your arms must push harder, or for longer, to stop it. It's Newton's "
                 "second law: force equals mass times acceleration."],
     "ask": ""},
    {"id": "school.physics.bounce_lower",
     "any": ["bounce lower", "bounces lower", "bounce less", "bounces less", "stop bouncing", "stops bouncing",
             "lower each time", "lower every time", "bounce lower each time", "bounces get lower", "bounce get lower"],
     "also": [["why", "how come", "what makes", "explain", "energy", "ball"]],
     "answers": ["Each bounce loses some energy: when the ball squashes against the ground, part of its energy turns "
                 "into heat, sound and a little shaking of the floor instead of springing back, and air resistance "
                 "takes some too. With less energy left, it can't climb as high, so each bounce is lower until it "
                 "stops. A well-pumped ball on a hard floor loses the least, which is why it bounces best."],
     "ask": ""},
    # ---- water cycle ----
    {"id": "school.water.puddles",
     "any": ["puddles disappear", "puddles dry up", "puddles go away", "puddle disappear", "puddle dry up",
             "puddles go", "water evaporate", "water evaporates", "puddles dry", "puddle disappears",
             "puddles evaporate", "wet clothes dry", "where does the water go when"],
     "not": ["drain", "toilet", "flush", "sink", "basement", "pool"],
     "answers": ["The water evaporates: sunshine and warm air give water molecules at the surface enough energy to "
                 "escape into the air as invisible water vapor, and some soaks into the ground. Puddles vanish fastest "
                 "on hot, sunny, windy days when the air is dry, and that vapor later cools high up into clouds and "
                 "falls again as rain, which is the water cycle."],
     "ask": ""},
    {"id": "school.water.rainwater_safe",
     "any": ["rainwater", "rain water", "drink rain", "drinking rain"],
     "also": [["safe", "drink", "drinking", "clean", "okay", "ok", "pure"]],
     "not": _PETS + ["plants", "garden", "collect", "barrel", "harvest"],
     "answers": ["Not straight from a roof or barrel: rain starts out fairly clean, but it picks up bird droppings, "
                 "bacteria, dust and chemicals from roofs, gutters and polluted air, so it needs filtering and boiling "
                 "or disinfecting first. Rain caught directly in a clean container far from cities is safer, and in "
                 "an emergency, boiling it for a minute makes it drinkable. It's perfect for watering plants."],
     "ask": ""},
    {"id": "school.water.collect_rain",
     "any": ["collect rainwater", "collecting rainwater", "collect rain water", "rain barrel", "rain barrels",
             "harvest rainwater", "rainwater harvesting", "save rainwater", "catch rainwater", "collect rain",
             "rainwater for my garden", "rainwater for the garden"],
     "answers": ["The simplest way is a rain barrel under a downspout: give it a screen on top to keep out leaves and "
                 "mosquitoes, a spigot near the bottom for a hose or watering can, and an overflow pointed away from "
                 "the house, and raise it on blocks for better pressure. One inch of rain on a 1,000-square-foot roof "
                 "gives about 600 gallons, so a barrel fills fast. Check local rules first, since a few places limit "
                 "collection."],
     "ask": ""},
    {"id": "school.water.dew",
     "any": ["dew", "morning dew", "dew on the grass", "dew on grass", "dew form", "dew forms", "dew on my car"],
     "also": [["why", "how", "what causes", "what is", "where does", "come from", "morning", "form", "forms"]],
     "not": ["mountain dew", "dew point"],
     "answers": ["Dew forms on clear, calm nights: grass and cars lose heat to the open sky and cool below the "
                 "temperature at which the air's water vapor condenses, so droplets form on them, the way a cold "
                 "glass sweats. Cloudy or windy nights keep things warmer, so there's less dew. Once the morning Sun "
                 "warms them, the drops evaporate back into the air."],
     "ask": ""},
    {"id": "school.water.sweating_glass",
     "any": ["cold glass", "glass of water get wet", "glass gets wet", "glass sweat", "glass sweats", "cold drink sweat",
             "cold drink sweats", "can sweat", "can sweats", "outside of the glass", "outside of my glass",
             "outside of a cold", "glass get wet on the outside", "drops on the outside", "water on the outside"],
     "not": ["window", "windows", "walls", "pipes", "toilet", "car"],
     "answers": ["That water comes from the air, not the drink: air always holds some invisible water vapor, and when "
                 "it touches the cold glass it cools and condenses into droplets on the outside. It happens more on "
                 "humid days, and a coaster or an insulated cup stops the puddle."],
     "ask": ""},
    {"id": "school.water.mirror_fog",
     "any": ["mirror fog", "mirror fogs", "mirror fogging", "mirror foggy", "mirror steams", "mirror steaming",
             "mirror gets foggy", "mirror get foggy", "fogged up mirror", "foggy mirror", "steamy mirror",
             "mirror steam up", "mirror steams up", "mirror from fogging", "mirror fog up", "mirror fogs up"],
     "not": ["car", "rearview", "side mirror"],
     "answers": ["Steam from a hot shower is warm, moist air, and when it touches the cooler glass it condenses into "
                 "tiny droplets that scatter light, the way your breath fogs a window. Running the fan or opening a "
                 "window during and after the shower helps, and rubbing a drop of dish soap or shaving cream onto the "
                 "mirror and buffing it off leaves a thin film that keeps it clear for weeks."],
     "ask": ""},
    {"id": "school.water.drain",
     "any": ["down the drain", "goes down the drain", "after i flush", "when i flush", "flush the toilet",
             "where does sewage go", "wastewater", "sewage go", "water go after", "where does the water go after"],
     "also": [["what happens", "where does", "where do", "go", "goes"]],
     "not": ["clog*", "slow", "smell*", "unclog", "hair", "grease", "money", "fix", "leak", "ring", "jewelry"],
     "answers": ["It flows through your home's pipes into a sewer line under the street, or into a septic tank in many "
                 "rural homes. City sewers carry it to a treatment plant, where screens remove trash, solids settle "
                 "out and bacteria eat the dissolved waste; the cleaned water is disinfected and released into a "
                 "river, lake or the sea, or reused for irrigation. That's why only toilet paper should be flushed, "
                 "and grease never goes down the sink."],
     "ask": ""},
    {"id": "school.water.cycle_experiment",
     "any": ["water cycle"],
     "also": [["experiment", "experiments", "project", "activity", "activities", "demonstrate", "show my", "model",
               "in a bag", "science fair", "craft"]],
     "answers": ["Try a water cycle in a bag: draw a sun and clouds on a zip-top bag, add a quarter cup of water with "
                 "a drop of blue food coloring, seal it and tape it to a sunny window. Over a day or two you'll see "
                 "water evaporate, condense into droplets at the top like clouds and run back down like rain. A bowl "
                 "of warm water covered with plastic wrap, with ice on top, shows the same thing in minutes."],
     "ask": ""},
    # ---- light ----
    {"id": "school.light.reading_light",
     "any": ["light bulb", "light bulbs", "lightbulb", "lightbulbs", "bulb", "bulbs", "lamp", "lighting", "light"],
     "also": [["reading", "for reading", "to read", "studying", "desk"],
              ["best", "what kind", "which", "good", "what type", "color temperature", "brightness", "how bright"]],
     "not": ["grow light", "plants", "e-reader", "kindle", "car", "bike", "photo*", "video", "camera", "baby"],
     "answers": ["A bright LED with a neutral to cool white color, around 4000 to 5000K, and about 450 to 800 lumens "
                 "(like an old 40 to 60 watt bulb) is easiest for reading. Put it in an adjustable lamp beside or "
                 "slightly behind you, aimed at the page rather than your eyes, and look for a high color rendering "
                 "index (CRI 90+) so text looks crisp. In the evening, a warmer 2700 to 3000K bulb is gentler before "
                 "bed."],
     "ask": ""},
    {"id": "school.light.dim_reading",
     "any": ["dim light", "low light", "in the dark", "poor light", "bad light", "dark room", "bad lighting",
             "poor lighting", "dim lighting"],
     "also": [["reading", "read", "eyes", "eyesight", "vision"],
              ["bad", "hurt", "damage", "ruin", "harm", "harmful", "safe", "worse"]],
     "not": ["plants", "plant", "photo*", "camera", "grow", "cat", "cats", "dog", "glow"],
     "answers": ["No, it won't damage your eyes; that's an old myth. Reading in dim light just makes your eyes work "
                 "harder to focus, which can bring on tiredness, dryness, headaches or blurry vision that go away "
                 "after a rest. Good light, a break every 20 minutes to look at something far away, and remembering to "
                 "blink make reading more comfortable."],
     "ask": ""},
    {"id": "school.light.glow_sticks",
     "any": ["glow stick", "glow sticks", "glowsticks", "glow bracelet", "glow bracelets", "light sticks",
             "lightsticks"],
     "also": [["how", "why", "work", "works", "glow", "make", "last", "freeze", "freezer", "science"]],
     "answers": ["Bending a glow stick snaps a thin glass tube inside, so two chemicals mix: hydrogen peroxide and a "
                 "phenyl oxalate ester, which react and pass their energy to a fluorescent dye that gives off light "
                 "without heat, called chemiluminescence. Cold slows the reaction, so a glow stick in the freezer "
                 "dims but lasts longer, and warm water makes it brighter but shorter-lived."],
     "ask": ""},
    # ---- colors ----
    {"id": "school.colors.color_blind",
     "any": ["color blind", "colour blind", "color blindness", "colour blindness", "colorblind", "colourblind"],
     "also": [["test", "find out", "tell if", "know if", "check", "am i", "might be", "think i", "tested"]],
     "not": _PETS,
     "answers": ["The usual test is the Ishihara plates: circles of colored dots with a number hidden inside that "
                 "people with red-green color blindness can't see, and free online versions give a rough idea. An "
                 "optometrist or eye doctor can test you properly in a few minutes. It's far more common in men, "
                 "about 1 in 12, than in women, about 1 in 200, and special glasses like EnChroma help some "
                 "people."],
     "ask": ""},
    {"id": "school.colors.brand_colors",
     "any": ["logo", "brand", "branding", "website", "business card", "business cards", "company"],
     "also": [["color", "colors", "colour", "colours", "color scheme", "palette"],
              ["good", "best", "which", "what", "choose", "pick", "should"]],
     "not": ["paint", "wall", "room", "bedroom", "outfit", "wear", "hair", "car", "nails"],
     "answers": ["Pick colors for the feeling you want: blue reads as trustworthy and calm (banks and tech), green as "
                 "natural or healthy, red as bold and energetic (food and sales), yellow and orange as friendly, and "
                 "black as luxurious. Stick to one main color and one or two accents, make sure the design still works "
                 "in black and white, and check your competitors so you stand out instead of blending in."],
     "ask": ""},
    {"id": "school.colors.lighting_shift",
     "any": ["look different under", "looks different under", "look different in different light",
             "colors look different", "colours look different", "color look different", "colour look different",
             "colors change in different light", "change color under", "change colour under", "different lights",
             "different lighting", "look different at night", "look different in the store"],
     "also": [["color", "colors", "colour", "colours", "paint", "clothes", "shirt", "why", "fabric"]],
     "answers": ["An object's color depends on the light it reflects, so it can only show colors that are in the light "
                 "hitting it. Warm indoor bulbs have more red and yellow, daylight and cool LEDs more blue, and cheap "
                 "lights leave out parts of the spectrum, which shifts how paint and fabric look. That's why it's "
                 "worth checking paint samples on the wall at different times of day and taking clothes to a window "
                 "before you buy."],
     "ask": ""},
]
