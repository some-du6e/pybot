"""Owning and running a home, in the pool's shape ("I'm thinking about <plan>. <ask>?", task #49): what home
insurance covers, renting out a room, adding a pool, using a fireplace safely, cleaning an oven without harsh
chemicals, where to start cleaning, downsizing your own things, deck care and a musty closet."""

ENTRIES = [
    {"id": "home.own.insurance",
     "any": ["homeowners insurance", "homeowner's insurance", "homeowner insurance", "home insurance",
             "house insurance", "homeowners policy", "home insurance policy", "hazard insurance", "dwelling insurance",
             "buildings insurance"],
     "also": [["cover", "covers", "covered", "include", "includes", "what does", "what is", "how does", "need",
               "do i need", "should i", "get", "choose", "types", "explain", "looking for", "work", "know"]],
     "not": ["renters", "renter's", "car", "auto", "health", "pet", "travel", "life insurance", "cost", "how much",
             "cheap*", "quote*", "claim", "claims", "denied", "premium*"],
     "answers": ["A standard homeowners policy (an HO-3 in the US) covers four things: the house itself, other "
                 "structures like a garage or fence, your belongings, and liability if someone is hurt on your "
                 "property, plus extra living costs if you have to move out during repairs. It pays for sudden "
                 "damage like fire, storms, theft and burst pipes, but usually not floods, earthquakes, mold, pests, "
                 "wear and tear or slow leaks; flood insurance is a separate policy."]},
    {"id": "home.own.rent_out_room",
     "any": ["rent out a room", "renting out a room", "rent a room out", "rent out my spare room",
             "rent out our spare room", "rent my spare room", "renting my spare room", "take in a lodger",
             "taking in a lodger", "lodger", "rent out part of my house", "rent out my basement",
             "renting out my basement", "rent out a bedroom", "renting out a bedroom", "rent a room in my house",
             "renting a room in my house", "renting out rooms", "rent out rooms"],
     "not": ["looking for a room", "find a room", "renting a room from", "hotel", "dorm", "college"],
     "answers": ["Check your mortgage or lease, any HOA rules and local laws first, and tell your insurer, since many "
                 "home policies need a change when a lodger moves in. Screen anyone carefully with ID, references "
                 "and a background check, then put it in writing: rent, deposit, what's included (utilities, "
                 "Wi-Fi), shared spaces, guests, quiet hours and notice periods. The rent counts as taxable income, "
                 "though some countries give a tax-free allowance for a room in your own home."]},
    {"id": "home.own.pool",
     "any": ["pool", "swimming pool", "inground pool", "in ground pool", "above ground pool", "backyard pool",
             "plunge pool"],
     "also": [["add", "adding", "install*", "build", "building", "put in", "putting in", "get", "getting",
               "thinking", "considering", "worth it", "worth", "cost", "how much"],
              ["backyard", "yard", "garden", "house", "home", "property", "consider", "should i", "worth", "cost",
               "how much", "know"]],
     "not": ["pool table", "pool noodle*", "car pool", "carpool", "gene pool", "pool party", "swim lesson*",
             "swimming lesson*", "learn to swim", "laps", "workout", "exercise", "clean*", "chlorine", "chemical*",
             "green pool", "algae", "public pool", "hotel", "resort", "vacation", "cruise", "pool cover*", "safe",
             "safety", "safer", "drown*", "childproof*", "baby proof*",
             "pool float*", "pool toys", "pool shock", "betting pool", "office pool", "talent pool", "pool of",
             "pooling", "dog", "puppy"],
     "answers": ["Plan for the full cost: an in-ground pool usually costs about $35,000 to $100,000 or more to "
                 "install in the US, plus roughly $1,000 to $3,000 a year for chemicals, electricity and upkeep, and "
                 "it can raise your insurance and property taxes. Check local rules, which usually require a fence at "
                 "least 1.2 m (4 feet) high with a self-closing gate, and whether your yard has the space, slope and "
                 "access for diggers. An above-ground pool costs a fraction of that."]},
    {"id": "home.own.fireplace",
     "any": ["fireplace*", "wood stove*", "wood burning stove*", "wood burner*", "log burner*", "wood fire"],
     "also": [["safe", "safely", "safety", "use", "using", "light", "lighting", "start a fire", "build a fire",
               "first time", "tips", "how do i", "how to", "burn", "burning", "never used"]],
     "not": ["decor*", "decorat*", "mantel*", "paint*", "clean the glass", "glass doors", "electric fireplace*",
             "christmas", "stocking*", "santa", "how often", "sweep*", "tv above", "tv over", "mount*", "fake",
             "pilot", "remote", "camping", "campfire*", "fire pit*", "cook*", "pizza"],
     "answers": ["Have the chimney inspected and swept before you use it, then once a year, and open the damper "
                 "before you light a fire. Burn only dry, seasoned hardwood, never trash, cardboard, painted wood or "
                 "wrapping paper; use a sturdy screen, keep anything that burns at least 1 m (3 feet) away, and "
                 "never leave a fire unattended. Make sure your smoke and carbon monoxide alarms work, and put cooled "
                 "ashes in a metal can outside, since embers stay hot for days."]},
    {"id": "home.clean.oven_natural",
     "any": ["oven", "ovens", "oven racks", "oven door"],
     "also": [["clean", "cleaning", "clean it", "dirty", "grease", "greasy", "burnt", "burned on", "baked on", "grime",
               "gunk", "filthy", "spill*", "mess"],
              ["without chemicals", "without harsh chemicals", "natural*", "baking soda", "vinegar", "no chemicals",
               "non toxic", "nontoxic", "chemical free", "homemade", "how do i", "how can i", "best way", "how to",
               "easy", "easiest", "fumes", "safe", "tips"]],
     "not": ["microwave*", "toaster*", "dutch oven*", "pizza oven*", "self clean*", "recipe*", "roast*", "preheat*",
             "temperature", "convection", "air fryer*", "glass door", "stovetop", "stove top", "cooktop", "burner*"],
     "answers": ["Mix about half a cup of baking soda with a few tablespoons of water into a spreadable paste, coat "
                 "the inside of the cold oven (avoiding the heating elements), and leave it overnight. Wipe it out "
                 "with a damp cloth and a plastic scraper, then spray any white residue with vinegar, which fizzes "
                 "it loose, and wipe again. Soak the racks in a bathtub of hot water and dish soap for a few hours, "
                 "then scrub them."]},
    {"id": "home.clean.where_to_start",
     "any": ["where should i start", "where do i start", "where to start", "what should i clean first",
             "what to clean first", "which room first", "what order", "in what order", "where should i begin",
             "where do i begin"],
     "also": [["clean", "cleaning", "deep clean*", "tidy", "tidying", "scrub*"],
              ["house", "home", "apartment", "rooms", "holidays", "holiday", "guests", "place", "flat", "whole house",
               "christmas", "thanksgiving", "visitors", "party"]],
     "not": ["declutter*", "clutter", "organiz*", "after a death", "hoard*", "car", "office", "desk", "computer",
             "laptop", "phone", "teeth", "skin", "face", "diet", "eating", "detox", "fish tank", "aquarium", "pool",
             "spring clean*", "move out", "moving out", "move in", "moving in", "move into", "moving into",
             "moved in", "moved into", "garage"],
     "answers": ["Start with the rooms you use most, or the ones guests will see: the kitchen, bathroom, living room "
                 "and entryway. In each room, clear clutter into a basket first, then work top to bottom (high "
                 "shelves, fans and light fixtures, then counters and mirrors, then the floors) and from the far "
                 "corner toward the door. Save closets and big jobs like the windows and the oven for another day."]},
    {"id": "home.declutter.downsize_self",
     "any": ["downsiz*", "moving to a smaller", "moving into a smaller", "move to a smaller", "move into a smaller",
             "smaller place", "smaller home", "smaller house", "smaller apartment", "smaller flat"],
     "also": [["belongings", "stuff", "things", "furniture", "possessions", "how do i", "how to", "tips", "where",
               "start", "what to keep", "keep", "get rid", "decide", "declutter*", "sort", "advice", "help"]],
     "not": ["parent*", "mom", "mum", "dad", "mother", "father", "grandparent*", "grandma", "grandpa", "in law*",
             "company", "business", "staff", "layoff*", "car", "afford", "mortgage", "sell my house", "selling my house",
             "retire*"],
     "answers": ["Start a couple of months ahead: measure the new place and decide which furniture will actually fit, "
                 "then sort room by room into keep, sell, donate and toss, beginning with storage spaces like the "
                 "garage, attic and closets. Keep what you use and love, digitize photos and papers, offer heirlooms "
                 "to family, and sell big items on Facebook Marketplace or through a consignment shop. Move only "
                 "what has a place waiting for it."]},
    {"id": "home.yard.deck_care",
     "any": ["deck", "decking", "wooden deck", "wood deck", "composite deck*"],
     "also": [["take care", "care for", "maintain", "maintenance", "clean", "cleaning", "stain", "staining", "seal",
               "sealing", "protect", "refinish*", "power wash*", "pressure wash*", "keep it", "look after",
               "winteriz*", "weatherproof*", "upkeep"]],
     "not": ["card*", "tarot", "skateboard", "ship", "boat", "cruise", "slide deck", "pitch deck", "presentation",
             "powerpoint", "magic the gathering", "pokemon", "build*", "cost*", "permit*", "deck of", "top deck",
             "on deck", "tape deck", "cassette"],
     "answers": ["Sweep it often and don't leave leaves, mats or planters in one spot, then deep clean it every "
                 "spring with a deck cleaner or an oxygen bleach solution and a stiff brush (a pressure washer on a "
                 "low setting, held well back, works too). Once it's dry, reseal or restain wood every 2 to 3 "
                 "years, or whenever water stops beading on it, and check for loose boards and popped nails. "
                 "Composite decking just needs soap and water."]},
    {"id": "home.odor.musty_closet",
     "any": ["musty", "mildew*", "smell*", "stink*", "odor*", "odour*", "damp smell", "mold smell", "mould smell"],
     "also": [["closet", "closets", "wardrobe", "cupboard", "cupboards", "linen closet", "coat closet",
               "walk in closet", "armoire"]],
     "not": ["shoe*", "sneaker*", "feet", "boots", "gym bag", "cat", "dog", "litter", "pet*", "mouse", "mice", "dead",
             "laundry", "washing machine", "towels", "clothes smell", "my clothes", "shirts", "kitchen cupboard*",
             "spices", "food"],
     "answers": ["A musty closet means damp, still air. Empty it, wipe the walls, shelves and floor with equal parts "
                 "white vinegar and water, and leave the door open until it's completely dry. Then put a moisture "
                 "absorber like DampRid or silica gel inside, leave a little space between clothes for air to move, "
                 "and add cedar blocks or an open box of baking soda for the smell. If it keeps coming back, check "
                 "for a leak or run a small dehumidifier nearby."]},
]
