"""Rooms and bigger projects: home office and nursery setups, small and dated kitchens, painting cabinets,
windows, roofs, decks, permits, contractors, selling and buying older houses, and wet basements. Depth
for room-by-room projects is task #109's; these are one answer per ask."""

ENTRIES = [
    {"id": "home.room.home_office",
     "any": ["home office", "office at home", "office in my", "office in the spare", "office in our", "study room",
             "workspace at home", "home workspace", "work space at home", "desk setup", "desk area", "office nook",
             "set up an office", "set up my office", "office corner", "office space at home"],
     "also": [["set up", "setting up", "need", "essentials", "design", "designing", "create", "creating", "make",
               "spare room", "corner", "tips", "ideas", "what should i", "start", "build", "turn", "convert*",
               "small", "furnish*"]],
     "not": ["kinds of desk*", "types of desk*", "kind of desk", "type of desk", "which desk", "what desk",
             "digital files", "files", "tax*", "deduct*", "insurance", "productive", "productivity", "lonely", "boss",
             "meeting*", "zoom", "organiz*", "organis*", "declutter*", "paperwork", "remote job*", "monitor*",
             "laptop", "computer", "printer", "router"],
     "answers": ["Put the desk near a window for daylight, but side-on so the screen doesn't glare. The essentials are a "
                 "desk at about elbow height, an adjustable chair with lower-back support, the top of the monitor at "
                 "eye level about an arm's length away, a good task lamp and solid Wi-Fi or an ethernet cable. Add "
                 "storage within reach, a plant, and a door or screen that separates work from home."]},
    {"id": "home.room.nursery",
     "any": ["nursery", "baby's room", "baby room", "room for the baby", "room for our baby", "baby's bedroom"],
     "also": [["set up", "setting up", "prepare", "preparing", "design", "designing", "decorat*", "ideas", "need",
               "essentials", "furniture", "theme", "paint", "how should", "get ready", "ready", "plan*"]],
     "not": ["daycare", "plant nursery", "garden nursery", "tree nursery", "nursery rhyme*", "nursery school",
             "preschool", "garden center"],
     "answers": ["Start with a safe sleep space: a crib that meets current safety standards, with a firm, flat mattress "
                 "and only a fitted sheet, away from windows, blind cords and heaters. Then add a dresser that doubles "
                 "as a changing table (anchored to the wall), a comfy chair for feeding, blackout curtains, a dim "
                 "night-light and a white-noise machine, with diapers and wipes within arm's reach of the changing "
                 "spot."]},
    {"id": "home.room.small_kitchen",
     "any": ["small kitchen", "tiny kitchen", "galley kitchen", "kitchen is small", "kitchen is tiny", "small kitchens",
             "kitchen is really small", "kitchen is so small", "little kitchen", "compact kitchen"],
     "also": [["functional", "work better", "more space", "more storage", "storage", "organiz*", "organis*", "maximize",
               "maximise", "make the most", "efficient", "counter space", "layout", "ideas", "tips", "bigger", "larger",
               "use", "practical", "improve"]],
     "not": ["appliance*", "gadget*", "recipe*", "cook*", "meal*", "remodel cost", "how much"],
     "answers": ["Clear the counters first: keep out only what you use every day and hang the rest on the walls with a "
                 "magnetic knife strip, a rail with hooks for utensils and mugs, and a couple of open shelves. Add "
                 "risers and pull-out organizers inside the cabinets, a rolling cart or an over-the-sink cutting board "
                 "for prep space, and light walls with under-cabinet lights so it feels bigger."]},
    {"id": "home.room.kitchen_update",
     "any": ["modern", "modernize", "modernise", "update", "updated", "updating", "refresh", "freshen up", "makeover",
             "facelift", "new look", "look newer", "look new", "dated", "outdated", "old fashioned",
             "without a full remodel", "without remodeling", "without renovating", "without a remodel"],
     "also": [["kitchen", "kitchens"]],
     "not": ["appliance*", "recipe*", "cook*", "gadget*", "smart", "app", "clean*", "organiz*", "organis*", "small",
             "tiny", "menu", "cookbook*", "skills", "knife", "knives", "pots", "pans", "cookware"],
     "answers": ["The biggest bang for the buck is painting the cabinets, in white, greige or a soft green or navy, and "
                 "swapping the knobs and pulls for slim matte black or brass ones. Then replace the faucet and the "
                 "light over the table or island, add a simple subway or peel-and-stick tile backsplash and "
                 "under-cabinet LED strips, and clear the counters. None of it touches the layout."]},
    {"id": "home.project.paint_cabinets",
     "any": ["paint cabinets", "paint kitchen cabinets", "paint the cabinets", "paint my cabinets", "paint our cabinets",
             "painting cabinets", "painting kitchen cabinets", "painting the cabinets", "painting my cabinets",
             "repaint cabinets", "repaint kitchen cabinets", "repaint my cabinets", "repaint my kitchen cabinets",
             "repaint the kitchen cabinets", "repainting my kitchen cabinets", "repainting kitchen cabinets",
             "paint my kitchen cabinets", "paint the kitchen cabinets", "painting my kitchen cabinets",
             "paint cupboards", "paint kitchen cupboards", "paint my kitchen cupboards", "painting kitchen cupboards",
             "refinish cabinets", "refinish my cabinets", "refinishing cabinets", "cabinet paint", "cabinet painting"],
     "answers": ["Take off the doors, drawers and hardware and label them, then degrease every surface with a degreaser or "
                 "TSP substitute, since kitchen grime stops paint sticking. Sand lightly, wipe off the dust, apply a "
                 "bonding primer, then two thin coats of a cabinet enamel such as a urethane-alkyd, with a foam roller "
                 "on flat panels and a brush for edges. Let it cure a few days before rehanging."]},
    {"id": "home.project.windows",
     "any": ["replace", "replacing", "replacement", "replacements", "upgrade", "upgrading", "new", "double glazing",
             "double glazed", "double pane", "triple pane", "triple glazing", "single pane", "energy efficient"],
     "also": [["windows", "window", "glazing"],
              ["worth", "cost", "costs", "how much", "should i", "should we", "benefit*", "save", "savings", "energy",
               "old", "drafty", "draughty", "when", "need", "thinking", "pros and cons", "difference", "really",
               "efficient"]],
     "not": ["car", "windows 10", "windows 11", "laptop", "computer", "pc", "software", "screen", "broken window",
             "cracked", "glass pane", "blinds", "curtains", "window treatment*", "wiper*", "windshield"],
     "answers": ["It's worth it if your windows are single-pane, rotting, drafty or fogged between the panes: double-pane "
                 "low-E windows cut heat loss and noise noticeably. They're expensive, though, often $500 to $1,200 per "
                 "window installed, and energy savings pay that back slowly, often over 15 years or more. If the frames "
                 "are sound, new weatherstripping, caulk and storm windows get much of the benefit for far less."]},
    {"id": "home.project.foggy_panes",
     "any": ["foggy between", "fog between", "fogged between", "fogging between", "condensation between",
             "moisture between", "cloudy between", "between the panes", "between the glass", "inside the glass",
             "between panes", "between the two panes", "inside the double glazing", "inside double pane",
             "failed seal", "broken seal", "seal is broken", "seal has failed", "seal failure"],
     "also": [["window", "windows", "glass", "pane", "panes", "glazing", "double pane", "double glazed"]],
     "not": ["car", "phone", "watch", "camera", "glasses", "goggles"],
     "answers": ["Fog between the panes means the seal on that double-glazed unit has failed, so the insulating gas has "
                 "leaked out and damp air has got in. It can't be wiped away; you can replace just the sealed glass "
                 "unit, which costs much less than a whole new window, and check the warranty first, since many "
                 "makers cover seal failure for 10 to 20 years."]},
    {"id": "home.project.roof",
     "any": ["roof", "roofs", "shingles", "roofing", "new roof"],
     "also": [["replace", "replacing", "replacement", "new roof", "how long", "last", "lasts", "old", "years old",
               "when should", "lifespan", "life span", "worn", "signs", "need a new", "redo", "time to"]],
     "not": ["car", "roof rack", "mouth", "dog house", "doghouse", "raise the roof", "cat on the roof", "roof of my mouth",
             "solar", "garden", "tent", "leak*", "leaking", "drip*", "snow", "ice dam*", "moss", "clean*", "gutter*",
             "shingles vaccine", "shingles virus", "rash", "chickenpox", "chicken pox"],
     "answers": ["Asphalt shingle roofs usually last 20 to 30 years, metal 40 to 70 and tile or slate 50 or more, so at 20 "
                 "years it's worth a professional inspection. Signs it's time are curling, cracked or missing shingles, "
                 "granules collecting in the gutters, sagging, daylight through the attic boards and repeated leaks. "
                 "A few bad shingles can be repaired; widespread wear means replacing it."]},
    {"id": "home.project.roof_leak",
     "any": ["leak*", "leaking", "drip*", "water stain*", "stain on the ceiling", "water coming through"],
     "also": [["roof", "roofs", "ceiling", "attic", "skylight", "chimney"]],
     "not": ["car", "sunroof", "tent", "rv", "camper", "boat", "pipe*", "plumbing", "toilet", "shower", "sink",
             "bathroom", "upstairs bathroom", "air conditioner", "ac"],
     "answers": ["Catch the water with a bucket, poke a small hole in any bulging ceiling paint so water drains instead "
                 "of spreading, and move valuables out of the way. Then check the attic with a flashlight to trace the "
                 "leak, since water often runs along rafters before it drips. A tarp over the damaged spot holds until "
                 "a roofer can fix the flashing or shingles; photograph the damage for your insurance."]},
    {"id": "home.project.deck",
     "any": ["deck", "decking", "build a patio", "add a patio", "new patio", "pergola"],
     "also": [["build", "building", "add", "adding", "install", "installing", "new", "cost", "costs", "how much",
               "permit*", "wood or composite", "composite", "should i know", "what to know", "consider", "planning",
               "thinking"]],
     "not": ["card", "cards", "deck of cards", "tarot", "skateboard", "ship", "boat", "cruise", "slide deck",
             "pitch deck", "presentation", "powerpoint", "magic the gathering", "pokemon", "clean*", "stain*",
             "seal*", "furniture", "chairs", "umbrella", "heater", "plants", "garden", "decorat*", "string lights",
             "lights", "on deck", "deck the halls", "tape deck"],
     "answers": ["Check your local permit rules first, since most decks attached to the house or more than about 30 "
                 "inches (76 cm) off the ground need one, and call 811 or your utility before digging. Pressure-treated "
                 "wood is cheapest but needs sealing every couple of years, while composite costs more upfront and needs "
                 "almost no upkeep. Size it around how you'll use it, like a table for six, and expect roughly $30 to "
                 "$60 per square foot installed."]},
    {"id": "home.project.permits",
     "any": ["permit", "permits", "planning permission", "building permit*", "need permission", "need approval"],
     "also": [["shed", "deck", "fence", "garage", "addition", "extension", "renovation", "renovate", "remodel*",
               "patio", "pergola", "build", "building", "install", "installing", "backyard", "yard", "basement",
               "bathroom", "kitchen", "roof", "window*", "electrical", "plumbing", "water heater", "do i need",
               "house", "home", "porch", "driveway", "wall"]],
     "not": ["parking permit*", "work permit*", "fishing", "hunting", "visa", "drone", "learner*", "driving", "event",
             "busking", "residence permit*", "study permit*", "food truck", "street", "protest", "party", "wedding",
             "photography", "filming", "camping", "park", "landlord", "lease", "renting", "rental", "parents", "mom",
             "dad", "partner", "boss"],
     "answers": ["It depends on your town, so check your city or county building department's website or call them "
                 "before you start. As a rule, painting, flooring, small sheds (often under 100 to 200 square feet) "
                 "and like-for-like repairs don't need one, while decks, additions, new electrical circuits, plumbing "
                 "changes, structural work, water heaters and roofs usually do. Building without one can mean fines "
                 "or trouble when you sell."]},
    {"id": "home.project.contractor",
     "any": ["contractor", "contractors", "builder", "builders", "handyman", "roofer", "roofers", "general contractor",
             "renovation company", "remodeling company", "remodeler"],
     "also": [["choose", "choosing", "find", "finding", "hire", "hiring", "pick", "picking", "good", "reliable",
               "trust", "trustworthy", "vet", "vetting", "red flags", "scam*", "what to ask", "questions to ask",
               "how do i know", "quote*", "estimate*", "bid", "bids"]],
     "not": ["become a", "becoming a", "career", "job as", "salary", "apprentice*", "school", "training", "license exam",
             "independent contractor*", "tax*", "1099", "freelance*", "lego", "minecraft", "muscle", "body builder*",
             "bodybuilder*", "website builder*", "resume builder*", "team builder*"],
     "answers": ["Get at least three written quotes, and check each contractor's license and insurance with your state or "
                 "local board, plus recent reviews and two or three references from similar jobs. A good one gives a "
                 "detailed written contract with the scope, materials, timeline and payment schedule, and pulls the "
                 "permits. Be wary of anyone who wants most of the money upfront, pushes you to decide fast or only "
                 "takes cash; 10 to 30% down is normal."]},
    {"id": "home.selling.value",
     "any": ["increase its value", "increase the value", "add value", "adds value", "adds the most value", "boost the value",
             "raise the value", "home value", "house value", "resale value", "value of my house", "value of my home",
             "value of our house", "value of our home", "sell my house", "selling my house", "sell our house",
             "selling our house", "sell my home", "selling my home", "selling our home", "sell our home",
             "put my house on the market", "put our house on the market", "list my house", "listing my house",
             "list our house", "curb appeal", "stage my house", "stage my home", "staging my house", "staging a house",
             "home staging", "get my house ready to sell", "get our house ready to sell", "before selling",
             "before we sell", "before i sell"],
     "not": ["car", "stock*", "shares", "business", "jewelry", "art collection", "comic*", "card*", "crypto", "sell my car"],
     "answers": ["Before you list, fix the small things buyers notice, like dripping taps, sticky doors and chipped paint, "
                 "then declutter, deep clean and repaint in light neutrals. Curb appeal pays off most for the money: a "
                 "tidy lawn, fresh mulch and flowers, a freshly painted front door and new house numbers. New light "
                 "fixtures and cabinet hardware are cheap wins, while big remodels rarely return what they cost."]},
    {"id": "home.buying.older_house",
     "any": ["older house", "older home", "old house", "old home", "historic home", "historic house", "fixer upper",
             "home inspection", "house inspection", "home inspector", "house built in", "century home", "victorian house",
             "older property", "old property"],
     "also": [["buy", "buying", "before buying", "check", "checking", "look for", "inspect", "inspection", "watch out",
               "red flags", "what should i", "know", "consider", "worth it", "pros and cons", "problems", "issues"]],
     "not": ["car", "used car", "school", "restaurant", "health inspection", "dog", "food", "my parents old house",
             "childhood home", "grandma", "grandparents", "memories", "nostalgia", "haunted"],
     "answers": ["Get a full home inspection, and for an older house add a sewer camera scope and, where it applies, tests "
                 "for radon, asbestos and lead paint. Ask the age of the roof, furnace, water heater and electrical "
                 "panel, look out for old wiring (knob-and-tube, aluminum or a fuse box), check the foundation and "
                 "basement for water, and find out what the pipes are made of. Use what you find to negotiate the "
                 "price or ask for repairs."]},
    {"id": "home.basement.prevent_water",
     "any": ["basement floods", "basement keeps flooding", "basement flooding", "basement always floods",
             "water in the basement", "water in my basement", "water in our basement", "basement is wet",
             "basement gets wet", "wet basement", "basement leaks", "basement leaking", "leaky basement",
             "basement takes on water", "sump pump", "sump pumps", "water seeping", "seeping into",
             "seeps into", "waterproof the basement", "waterproof my basement", "waterproofing the basement",
             "waterproofing my basement", "basement waterproofing", "keep water out of", "damp basement",
             "basement is damp"],
     "not": ["is flooded", "just flooded", "flooded last night", "flooded today", "flooded yesterday", "after the flood",
             "after a flood", "boat", "car", "tent", "phone"],
     "answers": ["Start outside, where most of the water comes from: clean the gutters, extend downspouts at least 1 to 2 "
                 "meters (4 to 6 feet) from the house, and regrade the soil so it slopes away from the foundation. "
                 "Inside, seal cracks with hydraulic cement and run a dehumidifier. If it still floods every spring, have "
                 "a sump pump with a battery backup or an interior drain installed."]},
    {"id": "home.basement.flood_cleanup",
     "any": ["basement flooded", "basement is flooded", "basement just flooded", "flooded basement", "house flooded",
             "home flooded", "house is flooded", "water damage", "flood damage", "after a flood", "after the flood",
             "flooded after", "flooded last night", "flooded today", "flooded yesterday", "kitchen flooded",
             "bathroom flooded", "floor flooded"],
     "not": ["every", "keeps", "always", "each spring", "each year", "prevent*", "stop it", "phone", "car", "laptop",
             "insurance claim denied", "brain", "emotion*"],
     "answers": ["Stay out of standing water until the power to that area is off; if you can't reach the breaker safely, "
                 "call your utility. Photograph everything for insurance, then pump or wet-vac the water out and get "
                 "it dry within 24 to 48 hours with fans and dehumidifiers to stop mold. Throw out soaked carpet pad, "
                 "drywall below the water line and anything porous that stayed wet, and call a water-damage company "
                 "for big floods."]},
]
