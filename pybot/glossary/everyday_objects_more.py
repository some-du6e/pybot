"""More everyday objects for "what is X used for?", "what does X do?" and "what is X?": around
the house, kitchen and table, clothes and accessories, school and office, play and outdoors.
Plain entries here give the household meaning of words that other tables keep for a subject
sense (a door key, not a musical key). Format in pybot/modules/glossary.py."""


def _obj(term, use, define=None, aka=None, sense=None, no_plural=False):
    t = {"term": term, "def": define or use, "use": use}
    if aka:
        t["aka"] = aka
    if sense:
        t["sense"] = sense
    if no_plural:
        t["no_plural"] = True
    return t


TERMS = [
    # ---- around the house ----
    _obj("lamp", "A lamp is used to light up a room or a small area, like a desk for reading or a bedside table, "
                 "using an electric bulb under a shade that softens the glare.", aka=["desk lamp", "table lamp", "floor lamp"]),
    _obj("key", "A key is used to open and lock a door, padlock, car or cabinet: its cut edges line up the pins inside "
                "the lock so it can turn.", aka=["house key", "door key", "car key"]),
    _obj("lock", "A lock is used to keep a door, gate, locker or bike closed so only someone with the right key or code "
                 "can open it.", sense=["door", "doors", "key", "keys", "padlock", "locker", "bike", "gate", "used",
                                        "security", "safe", "combination"]),
    _obj("padlock", "A padlock is used to lock a gate, locker, shed or bike chain; its curved metal shackle snaps shut "
                    "and opens only with a key or combination."),
    _obj("doorbell", "A doorbell is used by visitors to let the people inside know someone is at the door: pressing "
                     "the button rings a bell or chime inside the house."),
    _obj("mailbox", "A mailbox is used to receive letters and packages at your home, or, in the case of a public "
                    "mailbox, to post letters for the mail carrier to collect.", aka=["letterbox", "post box"]),
    _obj("trash can", "A trash can is used to collect garbage and waste in one place until it's emptied into the "
                      "trash collection, keeping homes and streets clean.",
         aka=["garbage can", "rubbish bin", "trash bin", "wastebasket", "waste bin", "dustbin"]),
    _obj("recycling bin", "A recycling bin is used to collect paper, cardboard, cans, glass and plastic separately "
                          "from trash so they can be made into new products.", aka=["recycle bin"]),
    _obj("fan", "A fan is used to move air to cool people down or freshen a room: its spinning blades push air "
                "across your skin, which helps sweat evaporate.",
         aka=["electric fan", "ceiling fan", "desk fan"],
         sense=["cool", "cooling", "air", "hot", "room", "electric", "ceiling", "blades", "used", "summer", "breeze"]),
    _obj("air conditioner", "An air conditioner is used to cool a room or building on hot days, pumping heat from the "
                            "indoor air outside and blowing cooler, drier air back in.", aka=["ac unit", "aircon"]),
    _obj("heater", "A heater is used to warm a room or building when it's cold, using electricity, gas or oil to "
                   "make heat.", aka=["space heater", "electric heater"]),
    _obj("television", "A television is used to watch shows, movies, news, sports and videos, received from broadcast "
                       "signals, cable or the internet.", aka=["tv", "tv set", "telly"]),
    _obj("radio", "A radio is used to listen to music, news, talk shows and sports broadcasts sent through the air as "
                  "radio waves, and two-way radios let people talk over a distance."),
    _obj("remote control", "A remote control is used to operate a TV or other device from across the room, sending "
                           "invisible infrared or radio signals when you press its buttons.", aka=["remote", "tv remote"]),
    _obj("light switch", "A light switch is used to turn lights on and off by opening or closing the electric circuit "
                         "that runs to the bulb."),
    _obj("extension cord", "An extension cord is used to bring power from an outlet to a device that's too far away "
                           "to plug in directly.", aka=["extension lead", "power strip"]),
    _obj("charger", "A charger is used to refill the battery of a phone, tablet, laptop or other device by feeding it "
                    "electricity from an outlet.", aka=["phone charger"]),
    _obj("camera", "A camera is used to take photos and record videos by focusing light through a lens onto a sensor "
                   "or film.", aka=["digital camera"]),
    _obj("headphones", "Headphones are used to listen to music, calls or videos privately, with small speakers that sit "
                       "on or in your ears.", aka=["earphones"], no_plural=True),
    _obj("microphone", "A microphone is used to pick up sound, like a voice or instrument, and turn it into an "
                       "electrical signal that can be made louder, recorded or sent.", aka=["mic"]),
    _obj("computer keyboard", "A keyboard is used to type letters, numbers and commands into a computer, tablet or "
                              "phone.", aka=["keyboard"]),
    _obj("printer", "A printer is used to put text and pictures from a computer or phone onto paper."),
    _obj("watch", "A watch is used to tell the time wherever you go; it's a small clock worn on your wrist, and "
                  "smartwatches also count steps and show messages.", aka=["wristwatch"],
         sense=["time", "wrist", "wear", "clock", "used", "tell", "hands"]),
    _obj("calendar", "A calendar is used to keep track of the days, weeks and months, and to plan and remember dates "
                     "like birthdays, appointments, holidays and school events.", aka=["wall calendar"]),
    _obj("chair", "A chair is used to sit on: a seat for one person, usually with four legs and a back to lean on."),
    _obj("table", "A table is used to hold things off the floor at a handy height, for eating meals, working, playing "
                  "games or doing homework.",
         sense=["eat", "eating", "dinner", "kitchen", "dining", "furniture", "chairs", "legs", "used", "wood"]),
    _obj("desk", "A desk is used as a work surface for writing, studying or using a computer, often with drawers for "
                 "supplies."),
    _obj("bed", "A bed is used to sleep and rest on, with a mattress on a frame, plus pillows and blankets for "
                "comfort.", sense=["sleep", "sleeping", "mattress", "bedroom", "used", "furniture", "pillow"]),
    _obj("mattress", "A mattress is used to give you a soft, supportive surface to sleep on, laid on a bed frame."),
    _obj("blanket", "A blanket is used to keep you warm in bed or on the couch: a large piece of soft, thick fabric you "
                    "pull over yourself.", aka=["quilt", "comforter", "duvet"]),
    _obj("sofa", "A sofa is used for sitting and relaxing: a long, padded seat with a back and arms that fits two or "
                 "more people.", aka=["couch"]),
    _obj("shelf", "A shelf is used to store and display things like books, dishes or plants off the floor, on a flat "
                  "board fixed to a wall or inside a cabinet.", aka=["shelves", "bookshelf", "bookcase"]),
    _obj("drawer", "A drawer is used to store things out of sight: a box that slides in and out of a desk, dresser or "
                   "cabinet.", aka=["drawers"]),
    _obj("cabinet", "A cabinet is used to store things like dishes, food, tools or files behind doors, keeping them "
                    "tidy and out of the way.", aka=["cupboard", "cupboards", "cabinets"],
         sense=["kitchen", "store", "storage", "dishes", "doors", "used", "furniture", "files", "bathroom"]),
    _obj("closet", "A closet is used to store clothes, shoes and other things, often hanging on a rail behind a door.",
         aka=["wardrobe"]),
    _obj("curtain", "Curtains are used to cover windows, blocking light and keeping a room private, and they also add "
                    "warmth and decoration.", aka=["curtains", "drapes", "blinds"]),
    _obj("rug", "A rug is used to cover part of a floor, adding warmth, softness and color to a room and protecting the "
                "floor underneath.", aka=["carpet", "area rug"]),
    _obj("doormat", "A doormat is used to wipe dirt and mud off your shoes before you go inside."),
    _obj("vase", "A vase is used to hold cut flowers in water, or to decorate a room on its own."),
    _obj("picture frame", "A picture frame is used to hold and protect a photo or artwork behind glass so you can hang "
                          "it on a wall or stand it on a shelf.", aka=["photo frame"]),
    _obj("hanger", "A hanger is used to hang clothes like shirts, dresses and jackets in a closet so they stay neat and "
                   "unwrinkled.", aka=["coat hanger", "clothes hanger"]),
    _obj("ironing board", "An ironing board is used as a padded, heat-proof surface for ironing clothes flat."),
    _obj("laundry basket", "A laundry basket is used to collect dirty clothes and carry them to and from the washing "
                           "machine.", aka=["hamper", "laundry hamper"]),
    _obj("clothespin", "A clothespin is used to pin wet laundry to a clothesline so it can dry in the air.",
         aka=["clothes peg", "clothes pin"]),
    _obj("clothesline", "A clothesline is used to hang wet laundry outside or indoors to dry in the air and sun, "
                        "saving energy.", aka=["washing line"]),
    _obj("washing machine", "A washing machine is used to clean clothes, towels and bedding by tumbling them in water "
                            "with detergent, then rinsing and spinning them.", aka=["clothes washer"]),
    _obj("dryer", "A clothes dryer is used to dry laundry quickly by tumbling it in warm air.", aka=["tumble dryer",
                                                                                                  "clothes dryer"]),
    _obj("sewing machine", "A sewing machine is used to stitch fabric together much faster and more evenly than sewing "
                           "by hand, for making and mending clothes, curtains and quilts."),
    _obj("thimble", "A thimble is used to protect your fingertip when you push a needle through fabric while sewing."),
    _obj("safety pin", "A safety pin is used to fasten fabric together for a while, like holding a torn hem or pinning "
                       "on a badge, with a covered point so it won't prick you."),
    _obj("button", "A button is used to fasten clothes: it slips through a slit called a buttonhole to hold two pieces "
                   "of fabric together.", sense=["shirt", "coat", "clothes", "sew", "sewing", "fabric", "used", "jacket"]),
    _obj("tissue", "A tissue is used to blow or wipe your nose, cover a sneeze or wipe up a small spill; it's soft, thin "
                   "paper you throw away after one use.", aka=["tissues", "facial tissue", "kleenex"]),
    _obj("toilet paper", "Toilet paper is used to wipe yourself clean after using the toilet; it's soft paper made to "
                         "break down in water.", aka=["toilet roll"]),
    _obj("paper towel", "A paper towel is used to wipe up spills, dry hands and clean surfaces, then thrown away.",
         aka=["paper towels", "kitchen roll"]),
    _obj("napkin", "A napkin is used at meals to wipe your mouth and fingers and to protect your clothes from spills.",
         aka=["serviette"]),
    _obj("bathtub", "A bathtub is used for taking baths: a large tub you fill with water to wash your body or soak.",
         aka=["bath tub", "tub"]),
    _obj("sink", "A sink is used for washing hands, dishes and food, with a faucet for water and a drain that carries "
                 "dirty water away.", sense=["kitchen", "bathroom", "wash", "washing", "faucet", "tap", "water", "used",
                                             "dishes", "hands"]),
    _obj("faucet", "A faucet is used to turn running water on and off and control how much flows into a sink or tub.",
         aka=["tap", "water tap"]),
    _obj("toilet", "A toilet is used to get rid of urine and poop: it flushes them away with water through pipes to the "
                   "sewer or a septic tank."),
    _obj("comb", "A comb is used to untangle, smooth and style hair, with a row of teeth you pull through it."),
    _obj("hairbrush", "A hairbrush is used to brush out tangles and smooth and style hair, with bristles set in a "
                      "handle.", aka=["hair brush"]),
    _obj("shampoo", "Shampoo is used to wash your hair and scalp, removing oil, sweat and dirt."),
    _obj("dental floss", "Dental floss is used to clean between your teeth and under the gumline, where a toothbrush "
                         "can't reach, removing food and plaque.", aka=["floss"]),
    _obj("razor", "A razor is used to shave hair off the face, legs or other parts of the body with a very sharp "
                  "blade."),
    _obj("nail clippers", "Nail clippers are used to trim fingernails and toenails short and neat.",
         aka=["nail clipper"], no_plural=True),
    _obj("cotton swab", "A cotton swab is used to clean small areas, apply ointment or makeup, and in crafts; doctors "
                        "advise against putting one inside your ear canal.", aka=["q tip", "cotton bud"]),

    # ---- kitchen and table ----
    _obj("mug", "A mug is used to drink hot drinks like coffee, tea and hot chocolate; it's a sturdy cup with a handle "
                "that keeps your fingers away from the heat.", aka=["coffee mug"]),
    _obj("cup", "A cup is used to drink from: a small, open container for water, juice, tea or coffee.",
         sense=["drink", "drinks", "drinking", "tea", "coffee", "water", "used", "kitchen", "saucer"]),
    _obj("teapot", "A teapot is used to brew and serve tea: you put tea leaves or bags inside, pour in hot water and "
                   "pour the tea out through its spout."),
    _obj("pitcher", "A pitcher is used to hold and pour drinks like water, juice or lemonade, with a handle and a "
                    "spout.", aka=["jug"], sense=["water", "juice", "pour", "drinks", "lemonade", "used", "kitchen",
                                                  "milk"]),
    _obj("plate", "A plate is used to hold and serve food at meals: a flat dish you eat from.",
         sense=["food", "eat", "eating", "dinner", "kitchen", "dish", "dishes", "used", "meal", "table"]),
    _obj("bowl", "A bowl is used to hold soup, cereal, salad, rice and other food that would slide off a plate, or for "
                 "mixing ingredients.", sense=["soup", "cereal", "food", "eat", "kitchen", "dish", "used", "mixing",
                                               "salad"]),
    _obj("fork", "A fork is used to pick up food and hold it steady while you cut it, with pointed prongs called "
                 "tines.", sense=["eat", "eating", "food", "knife", "spoon", "kitchen", "used", "table", "cutlery"]),
    _obj("spoon", "A spoon is used to eat soup, cereal and other soft or runny food, and to stir and measure in "
                  "cooking.", sense=["eat", "eating", "food", "soup", "fork", "kitchen", "used", "table", "stir"]),
    _obj("knife", "A knife is used to cut food, from slicing bread and chopping vegetables to cutting meat on your "
                  "plate; its sharp edge should always point away from you.", aka=["kitchen knife", "table knife"],
         sense=["cut", "cutting", "food", "fork", "kitchen", "used", "chop", "slice", "table", "bread"]),
    _obj("chopsticks", "Chopsticks are used to pick up and eat food, a pair of thin sticks held in one hand, "
                       "traditional in China, Japan, Korea and Vietnam.", no_plural=True),
    _obj("tray", "A tray is used to carry several things at once, like plates, cups or snacks, on one flat surface "
                 "with raised edges.", aka=["serving tray"]),
    _obj("coaster", "A coaster is used under a drink to protect a table from rings, heat and spills."),
    _obj("placemat", "A placemat is used under a plate at the table to protect the surface and catch spills.",
         aka=["place mat"]),
    _obj("tablecloth", "A tablecloth is used to cover a table at meals, protecting it from spills and making it look "
                       "nicer.", aka=["table cloth"]),
    _obj("jar", "A jar is used to store food like jam, pickles, honey, sauces and leftovers, a glass or plastic "
                "container with a wide mouth and a lid."),
    _obj("bottle", "A bottle is used to hold and carry liquids like water, milk, juice or oil, with a narrow neck that "
                   "makes pouring easy and a cap to seal it.", aka=["water bottle"]),
    _obj("lunchbox", "A lunchbox is used to carry a packed lunch and snacks to school or work, keeping food together "
                     "and protected.", aka=["lunch box", "lunch bag"]),
    _obj("cooler", "A cooler is used to keep food and drinks cold away from a fridge, on picnics, road trips, camping "
                   "or at the beach, with insulated walls and ice packs.", aka=["cool box", "ice chest"]),
    _obj("pot", "A pot is used to cook food on the stove, like boiling pasta, potatoes or eggs, and making soup, stew "
                "or rice; it's deep with straight sides and a lid.", aka=["cooking pot", "stockpot", "saucepan"],
         sense=["cook", "cooking", "boil", "boiling", "soup", "stove", "kitchen", "pasta", "used", "pan", "stew"]),
    _obj("frying pan", "A frying pan is used to fry, sear and saute food, like eggs, pancakes, vegetables and meat, in "
                       "a little oil over high heat.", aka=["fry pan", "skillet"]),
    _obj("baking dish", "A baking dish is used to bake food in the oven, like casseroles, lasagna, roasted vegetables "
                        "and brownies.", aka=["casserole dish"]),
    _obj("mixing bowl", "A mixing bowl is used to stir and combine ingredients, like cake batter, dough or salad, with "
                        "deep sides that stop things spilling."),
    _obj("cookie cutter", "A cookie cutter is used to cut rolled-out dough into shapes, like stars, hearts or animals, "
                          "before baking."),
    _obj("muffin tin", "A muffin tin is used to bake muffins and cupcakes in neat cups, and also mini quiches and "
                       "egg bites.", aka=["muffin pan", "cupcake tin"]),
    _obj("cake pan", "A cake pan is used to bake cake batter into a cake of the right shape in the oven.",
         aka=["cake tin"]),
    _obj("corkscrew", "A corkscrew is used to pull corks out of wine bottles: you twist its spiral into the cork and "
                      "lever it out."),
    _obj("bottle opener", "A bottle opener is used to pry metal caps off glass bottles."),
    _obj("pizza cutter", "A pizza cutter is used to slice pizza quickly with a rolling round blade."),
    _obj("garlic press", "A garlic press is used to crush peeled garlic cloves into a fine paste by squeezing them "
                         "through small holes."),
    _obj("juicer", "A juicer is used to squeeze or extract juice from fruit and vegetables, like oranges, lemons, "
                   "carrots and apples."),
    _obj("coffee maker", "A coffee maker is used to brew coffee by dripping hot water through ground coffee in a "
                         "filter.", aka=["coffee machine"]),
    _obj("rice cooker", "A rice cooker is used to cook rice automatically: it boils the water and switches to keep-warm "
                        "when the rice is done."),
    _obj("waffle iron", "A waffle iron is used to cook waffles between two hot, patterned plates.",
         aka=["waffle maker"]),
    _obj("oven", "An oven is used to bake, roast and heat food in an enclosed hot box, like cakes, bread, roast "
                 "chicken, casseroles and pizza.", sense=["bake", "baking", "roast", "cook", "cooking", "kitchen",
                                                          "food", "used", "heat"]),
    _obj("stove", "A stove is used to cook food in pots and pans on its burners, by boiling, frying and simmering.",
         aka=["stovetop", "cooktop", "hob"]),
    _obj("aluminum foil", "Aluminum foil is used to wrap and cover food, line baking trays and keep leftovers fresh; "
                          "it's thin metal sheet that can go in the oven but not the microwave.",
         aka=["tin foil", "aluminium foil", "foil"]),
    _obj("plastic wrap", "Plastic wrap is used to cover bowls and wrap food tightly to keep it fresh in the fridge.",
         aka=["cling film", "saran wrap", "cling wrap"]),
    _obj("dish rack", "A dish rack is used to hold washed dishes, cups and cutlery upright so they can drip-dry.",
         aka=["drying rack", "dish drainer"]),

    # ---- clothes and accessories ----
    _obj("belt", "A belt is used to hold up your pants or skirt at the waist, and to finish an outfit.",
         sense=["pants", "trousers", "jeans", "waist", "wear", "clothes", "used", "buckle", "leather"]),
    _obj("scarf", "A scarf is used to keep your neck and face warm in cold weather, or worn lightly as a fashion "
                  "accessory."),
    _obj("gloves", "Gloves are used to keep your hands warm in cold weather or to protect them while gardening, "
                   "cleaning, cooking or doing sports.", aka=["mittens", "glove"], no_plural=True),
    _obj("raincoat", "A raincoat is used to keep you dry in the rain; it's a coat made of waterproof material, often "
                     "with a hood.", aka=["rain jacket"]),
    _obj("sunglasses", "Sunglasses are used to protect your eyes from bright sunlight and harmful UV rays and to cut "
                       "glare.", no_plural=True),
    _obj("hat", "A hat is used to protect your head from sun, rain or cold, and as part of an outfit or uniform."),
    _obj("wallet", "A wallet is used to carry money, cards and ID together in a small, flat folding case that fits in a "
                   "pocket or bag."),
    _obj("purse", "A purse is used to carry everyday things like a wallet, phone, keys and makeup; in the UK, a purse is "
                  "a small wallet for coins and cards.", aka=["handbag"]),
    _obj("suitcase", "A suitcase is used to pack and carry clothes and belongings when you travel, a sturdy case with a "
                     "handle and often wheels.", aka=["luggage"]),

    # ---- school and office ----
    _obj("hole punch", "A hole punch is used to punch neat, evenly spaced holes in sheets of paper so they fit into a "
                       "ring binder or folder.", aka=["paper punch"]),
    _obj("rubber band", "A rubber band is used to hold things together, like a stack of cards, papers or pencils, or to "
                        "close a bag, by stretching around them.", aka=["elastic band"]),
    _obj("binder", "A binder is used to keep loose papers organized in one cover, with metal rings that open so you can "
                   "add or remove hole-punched pages.", aka=["ring binder"],
         sense=["paper", "papers", "notes", "school", "rings", "folder", "used", "organize", "class"]),
    _obj("folder", "A folder is used to keep loose papers together and organized, a folded piece of card or plastic "
                   "that holds sheets inside.", sense=["paper", "papers", "documents", "school", "used", "organize",
                                                       "homework", "file"]),
    _obj("clipboard", "A clipboard is used to hold paper firmly on a stiff board with a clip at the top, so you can "
                      "write while standing or walking.",
         sense=["paper", "papers", "write", "writing", "clip", "board", "used", "office", "school", "form", "forms"]),
    _obj("bookmark", "A bookmark is used to mark your place in a book so you can find the page again.",
         sense=["book", "books", "page", "reading", "read", "used", "paper"]),
    _obj("chalk", "Chalk is used to write and draw on chalkboards and sidewalks; it's soft white limestone or a "
                  "similar powder pressed into sticks."),
    _obj("paintbrush", "A paintbrush is used to put paint onto paper, canvas or walls; artists use different sizes and "
                       "shapes of bristles for fine lines or wide strokes.", aka=["paint brush"]),
    _obj("easel", "An easel is used to hold a canvas or drawing board upright at a comfortable height while an artist "
                  "paints or draws."),
    _obj("palette", "A palette is used by painters to hold and mix their paints, a flat board or tray they hold or rest "
                    "beside them.", sense=["paint", "painting", "artist", "mix", "colors", "colours", "used", "art"]),
    _obj("sketchbook", "A sketchbook is used to draw, sketch and plan artwork, a book of blank, thick paper.",
         aka=["sketch book"]),
    _obj("modeling clay", "Modeling clay is used to shape models, sculptures and pottery with your hands; some kinds "
                          "harden in the air or in a kiln.", aka=["play dough", "playdough", "plasticine"]),
    _obj("scanner", "A scanner is used to copy a paper document or photo into a digital image on a computer.",
         sense=["paper", "document", "documents", "photo", "photos", "computer", "printer", "used", "office"]),
    _obj("projector", "A projector is used to shine a big picture of a computer screen, slides or a movie onto a wall or "
                      "screen, so a whole class or room can see it."),
    _obj("laminator", "A laminator is used to seal paper inside a thin plastic coating so it's stiff, waterproof and "
                      "lasts longer."),
    _obj("paper shredder", "A paper shredder is used to cut documents into tiny strips so private information, like "
                           "bank details, can't be read.", aka=["shredder"]),
    _obj("filing cabinet", "A filing cabinet is used to store and organize paper files and documents in labeled "
                           "drawers.", aka=["file cabinet"]),
    _obj("sticky note", "A sticky note is used to jot down a reminder or message and stick it where you'll see it; its "
                        "light glue lets it peel off cleanly.", aka=["post it", "post it note", "sticky notes"]),

    # ---- play, sports and outdoors ----
    _obj("kite", "A kite is used for flying in the wind for fun: a light frame covered with fabric or paper, held on a "
                 "long string."),
    _obj("ball", "A ball is used in games and sports, for throwing, catching, kicking, hitting or bouncing, from soccer "
                 "and basketball to tennis.", sense=["play", "game", "games", "sport", "sports", "kick", "throw", "used"]),
    _obj("racket", "A racket is used to hit the ball or shuttlecock in sports like tennis, badminton and squash, with "
                   "strings stretched across an oval frame.", aka=["racquet"]),
    _obj("skateboard", "A skateboard is used for riding and doing tricks: a narrow board on four small wheels that you "
                       "stand on and push along with one foot."),
    _obj("scooter", "A kick scooter is used to ride short distances for fun or to get around, by standing on its deck "
                    "and pushing off the ground; electric scooters have a motor.", aka=["kick scooter"]),
    _obj("wagon", "A wagon is used to carry heavy loads, toys or small children, a cart with four wheels pulled by a "
                  "handle.", sense=["pull", "carry", "toys", "kids", "children", "used", "wheels", "garden", "red"]),
    _obj("sled", "A sled is used to slide down snowy hills for fun or to carry loads over snow.", aka=["sledge",
                                                                                                      "toboggan"]),
    _obj("frisbee", "A frisbee is used to throw and catch for fun or in games like ultimate frisbee; its spinning disc "
                    "shape lets it glide through the air.", aka=["flying disc"]),
    _obj("tent", "A tent is used as a portable shelter when camping, a sheet of fabric held up by poles and pegs that "
                 "keeps out rain, wind and bugs."),
    _obj("sleeping bag", "A sleeping bag is used to sleep warmly outdoors or on the floor, a padded, zip-up bag lined "
                         "with insulation."),
    _obj("lantern", "A lantern is used to give light outdoors or during a power cut, a portable lamp with a handle and "
                    "a case around the light or flame."),
    _obj("matches", "Matches are used to light a fire, candle or gas stove: striking the chemical tip on a rough strip "
                    "makes it burst into flame.", aka=["matchstick", "matchsticks"], no_plural=True),
    _obj("lighter", "A lighter is used to make a small flame to light candles, stoves, grills or fireplaces.",
         sense=["fire", "flame", "candle", "candles", "light", "used", "gas", "grill"]),
    _obj("hose", "A garden hose is used to carry water from an outdoor tap to water plants, wash cars or fill pools.",
         aka=["garden hose"]),
    _obj("sprinkler", "A sprinkler is used to water lawns and gardens by spraying water over a wide area.",
         aka=["lawn sprinkler"]),
    _obj("lawn mower", "A lawn mower is used to cut grass to an even height, with spinning blades under a frame you push "
                       "or ride.", aka=["lawnmower", "mower"]),
    _obj("nail", "A nail is used to fasten pieces of wood or other materials together, or to hang things on a wall, by "
                 "hammering its sharp point in.", sense=["hammer", "wood", "wall", "hang", "used", "tool", "tools",
                                                         "screw"]),
    _obj("sandpaper", "Sandpaper is used to smooth and shape wood, metal or plastic, or to remove old paint, with "
                      "rough grit glued to paper."),
    _obj("paint roller", "A paint roller is used to paint walls and ceilings quickly and evenly with a spongy cylinder "
                         "that rolls on paint."),
    _obj("stethoscope", "A stethoscope is used by doctors and nurses to listen to sounds inside the body, like the "
                        "heartbeat, breathing and digestion."),
    _obj("stroller", "A stroller is used to push a baby or toddler around in a seat on wheels.",
         aka=["pram", "pushchair"]),
    _obj("crib", "A crib is used as a safe bed for a baby, with high barred sides that stop it from falling out.",
         aka=["cot"]),
    _obj("high chair", "A high chair is used to seat a baby or toddler at table height for meals, with a tray and a "
                       "safety strap.", aka=["highchair"]),
    _obj("car seat", "A car seat is used to keep a baby or child safe in a car, strapped in and sized for their age, "
                     "height and weight.", aka=["booster seat"]),
]
