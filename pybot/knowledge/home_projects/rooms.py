"""Rooms and spaces by goal for pybot/modules/home_projects.py: living rooms, bedrooms, kitchens,
bathrooms, apartments and studios, closets, entryways, basements, balconies and patios. A room has a
cell only where the room changes the advice; for the rest (a cozy living room, a brighter apartment)
the general knowledge entries answer (home.decor.cozy, home.decor.look_bigger, home.furnish.brighten_room,
home.renting.decorate). More rooms in rooms_more.py."""

ROOMS = [
    {"id": "living_room",
     "names": [r"living rooms?", r"lounge", r"family rooms?", r"sitting rooms?", r"front room"],
     "not": [r"(airport|hotel|vip|cocktail|executive|first class|business class|members) lounges?", r"lounge (access|music)"],
     "words": "sofa couch furniture",
     "pets": "Choose a durable, washable sofa in performance fabric, microfiber or leather, with a throw over your "
             "pet's favorite spot, and a low-pile or washable rug. Tuck cords into covers, keep toxic plants like "
             "lilies, pothos and aloe out of reach, and give them their own bed and a scratching post or chew toys so "
             "the furniture isn't the target.",
     "kids": "Anchor the TV, bookcases and dressers to the wall, cover the outlets, and tie up or replace blind cords. "
             "Pick a washable sofa, a rug with a non-slip pad and an ottoman or round-cornered coffee table, and keep "
             "breakables up high. Low baskets or cube shelves give toys a home, so tidying up at the end of the day "
             "takes minutes.",
     "quiet": "Soft surfaces absorb sound: a big rug on a thick felt pad, heavy curtains, an upholstered sofa, cushions "
              "and full bookshelves. To block noise from outside or next door, seal gaps around windows and doors with "
              "weatherstripping and a door sweep, put a bookcase or sofa against the shared wall, and add a few "
              "acoustic panels if it echoes.",
     "storage": "Pick furniture that hides things: a storage ottoman or a coffee table with drawers, a media console "
                "with doors, and a bench or console table with baskets underneath. Floating shelves or a tall "
                "bookcase use the wall, and a basket for blankets and a tray for remotes keep the surfaces clear."},

    {"id": "bedroom",
     "names": [r"bed ?rooms?", r"master suite", r"primary suite"],
     "words": "bed bedding",
     "calm": "",  # home.decor.calm_bedroom and home.furnish.bedroom_colors
     "cozy": "Make the bed the centerpiece: layer a duvet, a knit throw and a few pillows in soft textures like linen, "
             "wool or velvet, and add a padded or wooden headboard. Swap the overhead light for bedside lamps with "
             "warm 2700 K bulbs, put a big soft rug under the bed so your feet land on it, and add heavy curtains and "
             "a plant.",
     "bigger": "Put the bed against the wall opposite the door or in a corner, and use wall sconces instead of bedside "
               "lamps so the nightstands can be tiny. A bed with drawers or risers and a tall, narrow dresser free up "
               "floor space, and light walls, a big mirror and curtains hung high and wide make it feel bigger. Keep "
               "the floor as clear as you can.",
     "storage": "Use the space under and above: a bed with drawers or under-bed bins, a headboard with shelves, tall "
                "dressers instead of wide ones, and shelves or cabinets above the door or bed. Over-the-door "
                "organizers take shoes and accessories, and a storage bench or ottoman at the foot of the bed holds "
                "blankets.",
     "quiet": "Seal the gaps first, since sound leaks through them: weatherstrip the door, add a door sweep and seal "
              "around the windows. Then add soft mass: heavy lined curtains, a thick rug on a felt pad, an upholstered "
              "headboard and a full bookcase against a shared wall. A white-noise machine or fan masks what's left.",
     "budget": "Start with paint or new bedding, which change a bedroom fastest for the least money. Then add warm "
               "lamps, a rug, curtains hung high, a few cushions and a throw, and art you print yourself in "
               "thrift-store frames. Rearranging the furniture and clearing the surfaces costs nothing and often "
               "makes the biggest difference.",
     "update": "Fresh paint in a soft, current color like warm white, sage or greige, new bedding in natural textures "
               "and an upholstered or wood headboard update a bedroom quickly. Swap a dated ceiling light and lamps "
               "for simple modern ones, hang curtains high and wide, change the dresser knobs and clear the "
               "surfaces.",
     "brighter": "Use light, warm wall colors and white bedding, hang sheer or light curtains high and wide, and put a "
                 "mirror across from or beside the window. Layer the lighting with a ceiling fixture, bedside lamps "
                 "and a floor lamp on 2700 to 3000 K bulbs, so the room is bright at night without feeling harsh.",
     "renter": "Keep everything removable: a freestanding or wall-leaning headboard, peel-and-stick wallpaper behind "
               "the bed, plug-in wall sconces, tension-rod or no-drill curtain brackets, and art on picture-hanging "
               "strips. A big rug, new bedding and lamps do most of the work, and they all move with you."},

    {"id": "kitchen",
     "names": [r"kitchens?", r"kitchenette"],
     "not": [r"(soup|community|ghost|test|cloud|hell's|hells) kitchens?", r"kitchen (staff|job|jobs|shift)"],
     "words": "kitchen cabinets counters counter",
     "bigger": "",  # home.room.small_kitchen
     "storage": "Use every vertical inch: shelf risers and stacking organizers inside the cabinets, a rail or magnetic "
                "knife strip on the backsplash, hooks under a shelf for mugs, and open shelves up to the ceiling. "
                "Pull-out baskets or a lazy Susan reach the back of corner cabinets, a slim rolling cart fits beside "
                "the fridge, and cabinet doors can hold lids and wraps.",
     "functional": "Set it up in zones: prep space between the sink and the stove with knives, boards and spices in "
                   "reach, pots and pans next to the stove, and dishes near the dishwasher. Clear the counters of "
                   "anything you don't use daily, add bright under-cabinet lighting over the prep area, and keep the "
                   "path between the sink, stove and fridge free.",
     "renter": "Stick to changes you can undo: peel-and-stick backsplash tiles, contact paper over dated counters or "
               "shelves, new cabinet knobs and pulls (keep the originals), plug-in under-cabinet LED lights and a "
               "washable runner. A rolling island or cart adds counter space, and plants, a fruit bowl and matching "
               "jars make it feel finished.",
     "brighter": "Add task lighting first: LED strips or puck lights under the upper cabinets light the counters where "
                 "you work, and a brighter ceiling fixture or a few recessed lights fix a gloomy room. Light paint on "
                 "the walls or cabinets, a glossy or white backsplash that bounces light, and a clear window sill "
                 "help too.",
     "cozy": "Warm up the lighting with a pendant or under-cabinet LEDs in a warm 2700 to 3000 K, and add wood: "
             "cutting boards on display, a wooden shelf or stools. A washable runner, herbs on the sill, a bowl of "
             "fruit and a few cookbooks out make it feel lived-in.",
     "kids": "Lock the cabinets that hold cleaners and sharp tools, or move those up high, cook on the back burners "
             "with pot handles turned in, and add stove knob covers and an oven lock. A sturdy learning tower or step "
             "stool lets little ones help safely, and a low drawer with their own plates and cups keeps them out of "
             "the rest."},

    {"id": "bathroom",
     "names": [r"bath ?rooms?", r"powder rooms?", r"half baths?", r"en ?suites?", r"wash ?rooms?", r"guest baths?"],
     "words": "bathroom bath shower tub toilet vanity towels",
     "storage": "Use the wall above the toilet for a shelf or cabinet, add a corner or recessed shelf in the shower, "
                "and fit drawer organizers and a pull-out caddy or turntable under the sink. Hooks on the back of the "
                "door take towels and robes, a slim rolling cart fits the gap beside the vanity, and a mirrored "
                "medicine cabinet doubles as storage.",
     "bigger": "Use a large mirror, ideally the full width of the vanity, a clear glass shower screen or a light "
               "curtain hung high, and a wall-mounted or floating vanity that shows more floor. Light walls, large "
               "floor tiles with matching grout, and storage that goes up the wall instead of out into the room all "
               "make it feel bigger.",
     "cozy": "Warm the light first: dimmable fixtures or sconces with warm 2700 K bulbs instead of harsh daylight ones. "
             "Then add soft textures, like thick towels, a plush bath mat and a cotton or linen shower curtain, plus "
             "wood or bamboo accessories, a plant that likes humidity, such as a pothos or fern, and a candle.",
     "calm": "Clear the counters first, then add the spa touches: plush white or neutral towels on hooks or a heated "
             "rail, a rainfall or high-pressure shower head, a teak or bamboo bath mat and stool, a eucalyptus bundle "
             "in the shower and dimmable warm lighting. A tray with a candle and a few nice bottles, plus a plant, "
             "finishes it.",
     "renter": "Change what you can take with you: a new shower curtain and rings, matching towels and a bath mat, a "
               "framed mirror over the old one, and a new shower head, keeping the original to put back. "
               "Peel-and-stick tiles or decals cover dated floors or walls, and adhesive hooks and an over-the-toilet "
               "shelf add storage without drilling.",
     "accessible": "Start with grab bars by the toilet and in the shower, screwed into studs, and a non-slip mat or "
                   "strips in the tub. A shower chair and a handheld shower head make bathing safer, a raised toilet "
                   "seat or comfort-height toilet helps with standing up, and a walk-in shower or a tub cut-out removes "
                   "the biggest step. Add a night-light and lever handles on the taps.",
     "kids": "Set the water heater to 49 C (120 F) to prevent scalds, put a non-slip mat in the tub and a sturdy step "
             "stool at the sink, and lock away medicines, razors and cleaners. A toilet lock and a soft spout cover "
             "help with toddlers, and never leave a young child alone in the bath, even for a moment.",
     "brighter": "Swap a single ceiling light for brighter LED fixtures, add lights on both sides of the mirror so "
                 "your face isn't shadowed, and use 3000 to 4000 K bulbs for clear, flattering light. Light paint in a "
                 "satin finish, a big mirror and glossy white tile bounce it around."},

    {"id": "apartment",
     "names": [r"studio apartments?", r"studio flats?", r"(my|our|a|the|this|new|first|small|tiny|little) studio",
               r"apartments?", r"condos?", r"dorm ?rooms?", r"dorms?", r"(my|our|a|the|new|first|small|tiny|rented) flat"],
     "not": [r"(art|yoga|recording|dance|photo|pilates|tattoo|film|music|pottery) studio", r"flat (tires?|tyres?|stomach"
             r"|belly|iron|irons|screen|feet|foot|bread|rate|fee|white|earth|top|pack|packs|shoes|abs|tummy)",
             r"apartment (hunting|search"
             r"\w*|listings?)", r"(look|looking|search|searching|hunt|hunting) for (a|an) (new )?apartment",
             r"(find|finding|rent|renting) (a|an) (new )?apartment"],
     "words": "apartment studio place",
     "cozy": "Layer warm light first: two or three lamps with warm 2700 K bulbs instead of the overhead light, plus "
             "string lights if you like. Then add softness and texture: a big rug, a throw and cushions on the sofa, "
             "curtains hung high, plants, and art or photos that mean something to you. A tidy entry with a hook "
             "for your keys makes it feel like home the moment you walk in.",
     # Zoning is studio advice; other apartments get home.decor.look_bigger.
     "bigger": [(r"studios?|one room|single room|open plan|bachelor|dorm", "Divide it into zones so it reads as several "
                 "rooms: a rug under the seating area, an open bookcase or curtain to screen the bed, and a pendant or "
                 "lamp marking the dining spot. Choose furniture on legs, a sofa bed or daybed if you need guest space, "
                 "a bed with storage, and a big mirror opposite the window, and keep one color palette throughout so it "
                 "flows."), ("", "")],
     "quiet": "Soften the hard surfaces with rugs on felt pads, heavy curtains, and a bookcase or upholstered "
              "headboard against the shared wall, which all absorb sound. Seal gaps with weatherstripping and a door "
              "sweep on the front door, and use a white-noise machine or fan to mask voices and footsteps. If the "
              "neighbors are the problem, a friendly word usually works better than a complaint.",
     "budget": "Spend on what you use every day: a good mattress, a sofa or comfortable chairs, a table and basic "
               "kitchen things. Get the rest secondhand from Facebook Marketplace, thrift stores and friends, and add "
               "lamps, a rug, curtains, plants and art prints to make it feel like home for very little.",
     "pets": "Check that window screens are secure and block balcony gaps, since falls are a real risk for cats, and "
             "keep cords, toxic plants, cleaners and small objects out of reach. Choose washable or performance-fabric "
             "furniture and a low-pile rug, and give your pet its own bed and toys, plus a scratching post and a "
             "window perch for a cat."},

    {"id": "closet",
     "names": [r"walk in closets?", r"reach in closets?", r"closets?", r"wardrobe closets?"],
     "not": [r"out of the closet", r"come out", r"coming out", r"skeletons?"],
     "words": "closet clothes hangers shoes",
     "bigger": "Double your hanging space with a second rod below the first, swap bulky hangers for slim velvet ones, "
                "and add a shelf above the rod for bins of out-of-season clothes. Shelf dividers keep folded stacks "
                "neat, an over-the-door organizer holds shoes or accessories, and hooks on the side walls take bags "
                "and belts, and the floor stays free for a shoe rack or a small dresser."},

    {"id": "entryway",
     "names": [r"entry ?ways?", r"front entrance", r"entrance hall", r"foyers?", r"hallways?", r"front hall",
               r"mud ?rooms?", r"(narrow|long|dark|small|tiny) halls?"],
     "words": "entryway hallway door shoes coats keys",
     "cozy": "Give it a landing spot and a little personality: a runner that can take shoes, a mirror above a slim "
             "console or bench, a lamp or warm light so it isn't dark when you come in, and hooks or a coat rack. Add "
             "a plant or fresh flowers, a tray for keys and a basket for shoes, so the welcome isn't a pile of "
             "clutter.",
     "bigger": "Use the walls, not the floor: a row of hooks or a wall-mounted coat rack, a floating shelf or a console "
               "no deeper than about 25 cm (10 inches), and a slim tilt-out shoe cabinet. A mirror makes it feel twice "
               "as wide, a runner leads the eye through, and a bright ceiling light or plug-in sconce stops it feeling "
               "like a tunnel."},

    {"id": "basement",
     "names": [r"basements?", r"cellars?"],
     "not": [r"flood\w*", r"leak\w*", r"water in", r"wet", r"damp\w*", r"smell\w*", r"musty", r"mold\w*", r"mould\w*",
             r"humid\w*"],
     "words": "basement concrete",
     "brighter": "Layer the light: recessed or flush ceiling lights for overall brightness, plus floor and table lamps "
                 "with warm bulbs in the corners so it doesn't feel like a cave. Paint the walls and ceiling a light, "
                 "warm color, even the exposed joists, hang mirrors opposite any small windows, and keep window wells "
                 "clear with sheer curtains or none.",
     "cozy": "Fight the cold, hard feel with soft, warm layers: a big rug over a moisture-proof pad, warm 2700 K lamps "
             "instead of one bright overhead light, a deep sofa with throws and cushions, and curtains even on small "
             "windows. Warm paint, wood accents, an electric fireplace and a dehumidifier to keep the air fresh make "
             "it a room people want to use.",
     "storage": "Keep everything off the floor in case of damp: metal or plastic shelving with clear, labeled plastic "
                "bins rather than cardboard, wall racks for bikes and tools, and ceiling racks between the joists for "
                "seasonal things. Group it into zones like holidays, sports and tools, and keep a dehumidifier "
                "running.",
     "budget": "Paint does the most for the least: light colors on the walls, floor paint or epoxy on the concrete, "
               "and the ceiling joists sprayed black or white for a finished look. Then add big rugs, lamps, "
               "secondhand furniture and curtains, and sort out any damp with a dehumidifier before you spend on "
               "anything else."},

    {"id": "outdoor",
     "names": [r"balcon(y|ies)", r"patios?", r"porch(es)?", r"terraces?", r"verandas?", r"lanai", r"rooftop", r"decks?",
               r"outdoor (space|area|living space)"],
     "not": [r"cruise", r"ship", r"theat(er|re)", r"stadium", r"hotel", r"cards?", r"tarot", r"pokemon", r"skateboards?",
             r"presentation", r"powerpoint"],
     "words": "outdoor outside neighbors neighbours neighbor street view",
     "cozy": "Start with a small outdoor rug and comfortable seating, like a bistro set, a loveseat or floor cushions, "
             "with weatherproof pillows and a throw. Add warm string lights or solar lanterns, plants in a few sizes, "
             "including trailing ones on the railing, and a little side table for drinks. A fire pit or outdoor heater "
             "stretches the season.",
     "private": "Use plants and screens: tall planters with bamboo (in pots, so it can't spread), arborvitae or "
                "ornamental grasses, a trellis with climbing jasmine or clematis, or a freestanding privacy screen. "
                "Outdoor curtains on a tension rod, reed or bamboo fencing tied to the railing, and a large umbrella "
                "tilted toward the neighbors work too, and none need permanent changes.",
     "bigger": "Pick furniture that folds or stacks, like a bistro set or a fold-down wall table, and use the railing "
               "and walls for planters, hooks and a vertical garden. A storage bench doubles as seating, an outdoor "
               "rug defines the space, and string lights make it feel like a room. Keep a clear path to the door.",
     "budget": "Most of the change can be cheap: a secondhand bistro set or a coat of spray paint on old chairs, an "
               "outdoor rug, solar string lights, and plants grown from cuttings or seed. Add outdoor cushions, a few "
               "thrifted pots and a planter made from a crate, and you have a cozy spot for very little.",
     "renter": "Use what doesn't need drilling: railing planters and hooks, a freestanding privacy screen, reed or "
               "bamboo fencing tied on with cable ties, solar or battery string lights, an outdoor rug over the old "
               "floor, and folding furniture you can take with you. Check the building rules on grills and on weight "
               "before adding big planters.",
     "shade": "A tilting market or cantilever umbrella is the easiest fix, a shade sail anchored to posts or walls "
              "covers a bigger area, and outdoor curtains or roller shades on a pergola block low afternoon sun. A "
              "retractable awning is the most convenient, and climbing plants on a trellis give natural shade within "
              "a season or two."},

    {"id": "whole_home",
     "names": [r"(my|our|the|a|your) (home|house)", r"(whole|entire) (home|house)"],
     "not": [r"home (office|gym|school|schooling|work|cooking|cooked|made|page|screen|town|team|game|run|loan|equity)",
             r"house (party|music|plants?|rules|guests?)"],
     "words": "home house",
     "kids": "Start with the big risks: anchor dressers, bookcases and TVs to the wall, fit gates at the top and bottom "
             "of stairs, cover outlets and switch to cordless blinds. Then lock away cleaners and medicines, set the "
             "water heater to 49 C (120 F), keep small objects and button batteries out of reach, and choose "
             "washable, sturdy furniture with rounded corners.",
     "pets": "Choose washable, scratch-resistant surfaces: performance-fabric or leather sofas, washable rugs and "
             "vinyl plank or tile floors. Keep cleaners, medicines, cords, trash and toxic plants such as lilies, "
             "sago palms and pothos out of reach, give your pet its own bed and toys in each main room, and add a "
             "mat by the door for muddy paws.",
     "quiet": "Rugs on felt pads, heavy curtains, upholstered furniture and full bookshelves soak up sound inside, and "
              "weatherstripping, door sweeps and sealed window gaps keep outside noise out. For a noisy street, "
              "window inserts or laminated-glass windows make the biggest difference, and a white-noise machine masks "
              "what's left in a bedroom."},

    {"id": "yard",
     "names": [r"back ?yards?", r"front yards?", r"(my|our|the|a|small|tiny) yard", r"(back|front) gardens?",
               r"garden (space|area)"],
     "not": [r"yard (sale|sales|work|waste)", r"(school|church|train|navy|ship|rail|junk|scrap) ?yards?",
             r"(square|cubic) yards?", r"\d+ yards?", r"yards? (of|long|away)"],
     "words": "yard backyard garden outdoor outside neighbors neighbours neighbor street view",
     "private": "Plant a living screen: fast-growing evergreens like arborvitae, privet or laurel along the boundary, or "
                "clumping bamboo in planters. For quicker results, add a run of fence or lattice with climbing plants "
                "such as clematis or jasmine, a pergola with outdoor curtains over the seating area, or tall planters "
                "with grasses. Check fence height rules with your town or HOA first.",
     "shade": "Plant a shade tree on the south or west side for the long term, and for now add a pergola with slats or "
              "climbing vines, a shade sail tied to posts or the house, or a big cantilever umbrella over the seating "
              "area. A retractable awning shades a patio beside the house, and tall shrubs cut the low afternoon sun.",
     "cozy": "Make it an outdoor room: a seating area on gravel, pavers or an outdoor rug, comfortable chairs or a sofa "
             "with cushions, string lights overhead and a fire pit or chiminea as the focal point. Planters or a low "
             "border around it give a sense of enclosure, and a side table, lanterns and throws make evenings out "
             "there inviting."},
]
