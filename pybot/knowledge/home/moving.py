"""Renting and moving: touring a rental, lease questions, deposits, landlord repairs, renters insurance,
decorating a rental, packing, movers, moving day, the first days in a new place, address changes and
first-home news. Rent-vs-buy is the compare module's (home.rent_buy)."""

from .words import PLACE

_MOVE_PLACE = ["house", "home", "apartment", "flat", "new place", "new city", "new town", "across the country",
               "cross country", "another city", "another state", "boxes", "pack", "packing", "movers",
               "moving day", "moving house", "relocat*", "next month", "next week", "this summer", "condo"]

ENTRIES = [
    {"id": "home.renting.viewing",
     "any": ["touring an apartment", "tour an apartment", "touring apartments", "tour apartments",
             "apartment tour*", "touring a house", "tour a house", "touring houses", "touring a rental",
             "viewing an apartment", "view an apartment", "apartment viewing*", "viewing a flat", "flat viewing*",
             "viewing a house", "house viewing*", "viewing a rental", "look at an apartment", "looking at apartments",
             "looking at a house", "looking at houses", "apartment hunting", "apartment hunt", "house hunting",
             "flat hunting", "look for in an apartment", "look for in a rental", "look for in a house",
             "look for when renting", "check when renting", "check before renting", "check before signing",
             "inspect an apartment", "see an apartment", "visit an apartment", "red flags in an apartment",
             "red flags when renting", "choose an apartment", "choosing an apartment", "pick an apartment",
             "find a good apartment", "look at a flat", "looking at flats"],
     "not": ["airbnb", "hotel", "vacation", "holiday"],
     "answers": ["Run the shower to check the water pressure and how fast hot water comes, flush the toilet, and open "
                 "windows, cupboards and appliances to see they work. Look for mold, leaks, pest droppings and "
                 "drafts, count the outlets and test your phone signal, and ask what utilities cost and how repairs "
                 "are handled. Visit the street at night too, and photograph any damage before you sign."]},
    {"id": "home.renting.lease_questions",
     "any": ["before signing", "before i sign", "sign a lease", "signing a lease", "sign the lease",
             "signing the lease", "ask a landlord", "ask the landlord", "ask my landlord", "ask a property manager",
             "ask the property manager", "questions to ask", "lease agreement", "rental agreement",
             "tenancy agreement", "read the lease", "in a lease", "in the lease"],
     "also": [["lease", "landlord", "rent", "rental", "renting", "apartment", "flat", "property manager", "tenancy",
               "tenant"]],
     "not": ["car", "lease a car", "car lease", "vehicle", "job", "interview", "employer"],
     "answers": ["Ask what the rent includes (water, heat, parking, internet), how much it can rise at renewal, and "
                 "what the deposit and any fees are. Find out how repairs and emergencies are handled and how fast, "
                 "the rules on pets, guests, subletting and painting, and the penalty for breaking the lease early. "
                 "Read the whole lease, and get any promises, like new carpet, written into it."]},
    {"id": "home.renting.deposit",
     "any": ["security deposit*", "deposit back", "rental deposit*", "damage deposit*", "bond back",
             "my deposit", "the deposit", "full deposit", "rental bond", "keep my deposit", "kept my deposit",
             "lose my deposit", "losing my deposit", "deductions from my deposit"],
     "not": ["bank", "check", "cheque", "direct deposit", "mobile deposit", "atm", "car", "wedding", "venue",
             "puppy", "breeder", "decorat*", "paint*", "nail holes"],
     "answers": ["Photograph or video every room when you move in and again when you leave, and fix small things like "
                 "nail holes and scuffs before you go. Deep clean, including inside the oven, fridge and cabinets, "
                 "return all the keys and give your landlord a forwarding address in writing. Ask for a walk-through, "
                 "and know that most places require the deposit, or an itemized list of deductions, within a set "
                 "time, often 14 to 30 days."]},
    {"id": "home.renting.landlord_repairs",
     "any": ["landlord", "landlords", "property manager", "letting agent", "building manager", "super", "management company"],
     "also": [["will not fix", "not fixing", "refuses to fix", "refuse to fix", "refusing to fix", "ignoring",
               "ignores", "not responding", "will not respond", "does not respond", "will not repair",
               "does not fix", "has not fixed", "never fixes", "still has not", "repair*", "fix", "fixed",
               "maintenance", "broken", "mold", "mould", "no heat", "heating", "hot water", "leak*", "pests",
               "roaches", "mice", "bed bugs"]],
     "not": ["become a landlord", "becoming a landlord", "being a landlord", "as a landlord", "i am a landlord",
             "my tenant*", "tenant is", "tenants are", "super bowl", "super mario", "superhero", "rent increase",
             "raise the rent", "raising my rent"],
     "answers": ["Put the request in writing, by email or letter, with photos and the date, and keep copies of "
                 "everything. Landlords generally have to fix essentials like heat, hot water, leaks and safety "
                 "problems within a reasonable time. If nothing happens, contact your local housing or code "
                 "enforcement office or a tenants' rights group, and check your local rules before withholding "
                 "rent."]},
    {"id": "home.renting.insurance",
     "any": ["renters insurance", "renter's insurance", "tenant insurance", "tenants insurance",
             "tenant's insurance", "contents insurance", "rental insurance", "home contents insurance",
             "renter insurance"],
     "answers": ["Yes, it's usually worth it. Renters insurance typically costs about $15 to $25 a month and covers "
                 "your belongings against theft, fire and water damage, plus liability if someone is hurt in your "
                 "home or you accidentally damage the building. Your landlord's policy covers the building, not your "
                 "stuff. Pick replacement-cost coverage and check the deductible."]},
    {"id": "home.renting.decorate",
     "any": ["rental", "rentals", "renting", "renter", "renters", "rented", "landlord", "lease", "deposit",
             "rented apartment", "rental apartment"],
     "also": [["decorat*", "personaliz*", "personalis*", "make it feel like home", "feel like home", "feel more like home",
               "make it homey", "make it cozy", "make it cozier", "make it my own", "spruce up", "update the look",
               "style", "transform", "renter friendly", "hang pictures", "hang art",
               "without nails", "without drilling", "no nails", "peel and stick", "wallpaper", "paint the walls",
               "can i paint"]],
     "not": ["insurance", "buy or rent", "rent or buy", "car", "tuxedo", "dress", "costume", "equipment", "skis",
             "bike", "kayak", "movie", "film", "dvd"],
     "answers": ["Stick to changes you can undo: peel-and-stick wallpaper or backsplash tiles, Command strips and hooks "
                 "for art, rugs over tired floors, and plants. Swap ugly light fixtures, cabinet knobs or curtain rods "
                 "and keep the originals to put back, use lamps instead of harsh overhead lights, and lean big mirrors "
                 "or art against the wall. Ask your landlord about paint, since many say yes."]},
    {"id": "home.moving.pack_fragile",
     "any": ["pack", "packing", "wrap", "wrapping", "box", "boxes", "move", "moving", "protect"],
     "also": [["fragile", "dishes", "glasses", "glassware", "plates", "mirrors", "mirror", "breakables", "china",
               "artwork", "picture frames", "lamps", "tv", "wine glasses", "ornaments", "crystal", "vases"]],
     "not": ["suitcase", "luggage", "carry on", "flight", "plane", "trip", "travel*", "vacation", "holiday",
             "dishwasher", "lunch", "picnic", "camping", "ship", "shipping", "mail", "post", "sell", "ebay"],
     "answers": ["Wrap each item on its own in packing paper or bubble wrap, and stand plates on their edges like "
                 "records instead of stacking them flat. Use small, sturdy boxes with crumpled paper on the bottom, "
                 "sides and top so nothing shifts, and fill gaps with towels or linens. Mark the boxes FRAGILE and "
                 "THIS SIDE UP, and protect mirror and frame corners with cardboard."]},
    {"id": "home.moving.movers",
     "any": ["movers", "moving company", "moving companies", "removal company", "removal companies",
             "removalist*", "removal firm*", "removals company", "hire a mover", "moving truck", "moving van",
             "removal van", "moving service*", "professional movers"],
     "also": [["book*", "how far in advance", "how early", "when should", "reserve", "schedule", "hire", "hiring",
               "choose", "choosing", "pick", "find", "good", "reliable", "trust", "trustworthy", "cost", "how much",
               "quote*", "estimate*", "scam*", "worth it", "should i"]],
     "not": ["tip", "tipping", "tips for tipping"],
     "answers": ["Book movers 4 to 8 weeks ahead, or 2 to 3 months ahead for a summer or end-of-month move, the busiest "
                 "times. Get at least three in-home or video quotes, check that they're licensed and insured (for "
                 "moves between US states, look up their USDOT number), and read recent reviews. Avoid any company "
                 "that wants a big cash deposit upfront."]},
    {"id": "home.moving.tip_movers",
     "any": ["tip the movers", "tip movers", "tip my movers", "tipping movers", "tipping the movers", "tip for movers",
             "tip moving", "tip a moving crew", "tip the moving crew"],
     "answers": ["A common tip is about $20 to $40 per mover for a half-day job and $40 to $60 each for a full day, "
                 "more for stairs, heavy furniture or bad weather. Hand it to each mover at the end, and cold drinks "
                 "and snacks during the job are always appreciated."]},
    {"id": "home.moving.plan",
     "any": ["moving", "move", "relocating", "relocation", "moving house", "moving day", "the move", "my move",
             "our move", "big move"],
     "also": [["stress*", "overwhelm*", "easier", "smoother", "anxious", "anxiety", "less hectic", "organized",
               "checklist", "prepare", "planning", "plan", "tips", "advice", "survive", "get through"], _MOVE_PLACE],
     "not": ["moving on", "move on", "moving forward", "move forward", "breakup", "dance", "exercise", "body",
             "bowel*", "chess", "game", "moving picture*", "movie", "song", "school", "new school", "kids",
             "child", "children", "toddler", "teen*", "dog", "cat", "pet", "pets", "job", "career", "office", "abroad",
             "move in together", "moving in together", "boyfriend", "girlfriend", "partner"],
     "answers": ["Start 6 to 8 weeks out with a checklist: declutter first so there's less to pack, book movers or a "
                 "truck, and collect boxes. Pack one room at a time and label each box with its room and contents, "
                 "and keep an essentials box with chargers, toiletries, medicine, documents, a kettle and sheets for "
                 "the first night. Set up utilities and change your address a couple of weeks before moving day."]},
    {"id": "home.moving.first_days",
     "any": ["first day", "first night", "first week", "first thing*", "first few days", "after moving in",
             "after we move in", "after i move in", "once we move in", "once i move in", "when we move in",
             "when i move in", "just moved in", "after the move", "just moved into", "do first", "first things"],
     "also": [["new house", "new home", "new apartment", "new place", "new flat", "new condo", "moved in", "move in", "moved into",
               "moving in", "after moving", "after we move", "after i move", "after the move"]],
     "not": ["school", "job", "work", "college", "class", "baby", "puppy", "dog", "cat", "kitten", "pet", "neighbor*",
             "neighbour*", "decorat*", "so empty", "furnish*", "together"],
     "answers": ["Change or rekey the locks, find the main water shut-off and the breaker panel, and test the smoke and "
                 "carbon monoxide alarms. Clean before you unpack, starting with the kitchen and bathrooms, then set "
                 "up the beds so everyone sleeps well that first night. Unpack the essentials box, check that the "
                 "utilities and internet work, and photograph any damage you find."]},
    {"id": "home.moving.change_address",
     "any": ["change my address", "change of address", "update my address", "change our address", "address change",
             "who do i need to notify", "who should i notify", "who do i need to tell", "who should i tell",
             "forward my mail", "forwarding my mail", "mail forwarding", "forward mail", "set up utilities",
             "transfer utilities", "transfer my utilities", "set up my utilities", "turn on utilities"],
     "also": [["move", "moving", "moved", "new address", "new house", "new home", "new apartment", "new place",
               "relocat*", "utilities"]],
     "answers": ["Set up mail forwarding with the post office first (online, in a few minutes), then update your bank "
                 "and cards, employer, insurance, doctors, driver's license and car registration, voter registration "
                 "and subscriptions. Book electricity, gas, water and internet to start the day you arrive, and stop "
                 "the old ones the day after you leave."]},
    {"id": "home.moving.empty_place",
     "any": ["so empty", "feels empty", "looks empty", "very empty", "really empty", "pretty empty", "feels bare",
             "looks bare", "so bare", "no furniture", "barely any furniture", "hardly any furniture",
             "furnish my", "furnish our", "furnish a", "furnish the", "furnishing my", "furnishing our",
             "furnishing a", "furnishing the"],
     "also": [["apartment", "house", "home", "place", "flat", "room", "living room", "new place", "condo", "studio",
               "bedroom"]],
     "not": ["types of", "kinds of", "what type of", "what kind of",
             "nest", "kids moved out", "children moved out", "lonely", "loneliness", "miss", "missing", "divorce",
             "passed away", "died", "son moved out", "daughter moved out", "youngest moved out", "kids left",
             "children left", "left for college", "cope", "coping", "sad"],
     "answers": ["Congrats on the new place! Furnish it a piece at a time instead of all at once: start with what you use "
                 "every day, like a good bed, a sofa or comfy chair and a table, then add a rug, lamps and curtains, "
                 "which make a room feel finished fast. Plants, art and secondhand finds fill in the rest with "
                 "character. What's your style?"]},
    {"id": "home.buying.first_home_news",
     "any": ["bought my first house", "bought our first house", "bought a house", "bought a home", "bought our first home",
             "bought my first home", "bought a condo", "bought an apartment", "closed on our house",
             "closed on my house", "closed on a house", "closed on our first", "closed on my first", "got the keys",
             "got our keys", "got my keys", "new homeowner*", "first time homeowner*", "homeowners now",
             "homeowner now", "finally homeowners", "finally a homeowner", "own our own home", "own my own home",
             "own our first home", "own my first home"],
     "not": ["should i", "should we", "how do i", "how do we", "how can i", "thinking about", "thinking of",
             "planning to", "want to buy", "afford", "mortgage", "regret*", "car"],
     "answers": ["Congratulations, that's a huge milestone! A few first jobs make life easier: change or rekey the "
                 "locks, find the main water shut-off and the breaker panel, and test the smoke and carbon monoxide "
                 "alarms. It's also smart to start a maintenance fund of about 1% of the home's price a year. Which "
                 "room are you most excited to make your own?"]},
    {"id": "home.buying.first_home_tips",
     "any": ["buying my first home", "buying our first home", "buying my first house", "buying our first house",
             "buy my first home", "buy our first home", "buy my first house", "buy our first house",
             "first time home buyer*", "first time homebuyer*", "first home buyer*",
             "first time buyer*", "buying a house for the first time", "buying a home for the first time",
             "buy a house for the first time", "home buying process", "house buying process", "buying a house",
             "buying a home", "buy a house", "buy a home"],
     "also": [["tips", "advice", "know", "start", "first", "steps", "process", "prepare", "checklist", "mistakes",
               "should i", "need to", "where do i"]],
     "not": ["rent or buy", "buy or rent", "renting or buying", "buying or renting", "how much house",
             "afford", "bought", "car", "dollhouse", "doll house", "bird house", "birdhouse", "dog house",
             "doghouse", "gift"],
     "answers": ["Get pre-approved for a mortgage first so you know your real budget, and save for closing costs of "
                 "about 2 to 5% on top of the down payment. Always pay for a professional home inspection, visit the "
                 "neighborhood at different times of day, and budget about 1% of the price a year for repairs and "
                 "upkeep. Don't stretch to the top of what the bank will lend."]},
]
