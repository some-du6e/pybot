"""More rooms by goal for pybot/modules/home_projects.py: home offices, guest rooms, nurseries, kids'
rooms and playrooms, laundry rooms and dining rooms. home.room.home_office and home.room.nursery keep
the general setup asks; these cells answer the goals."""

ROOMS = [
    {"id": "home_office",
     "names": [r"home offices?", r"office (at|in) (my |our |the )?(home|house|apartment|flat)", r"work ?spaces?",
               r"(wfh|work from home|working from home|remote work) (space|setup|set up|corner|area|desk|office)",
               r"study room", r"(my|our) study(?! (for|habits?|tips|schedule|plan|abroad|group|session|guide|buddy"
               r"|partner|skills|time|routine|space at school))",
               r"desk (area|nook|corner)", r"cloffice"],
     "not": [r"coworkers?", r"boss", r"colleagues?", r"office politics", r"meetings?", r"commute"],
     "words": "office desk workspace work video calls call meetings zoom focus",
     "comfort": "",  # an ergonomic setup: home.room.home_office
     "quiet": "Soft surfaces do the most: a thick rug with a felt pad, heavy curtains, a fabric pinboard or a few "
              "acoustic panels on the wall behind your screen, and a full bookcase against a shared wall. Seal the "
              "door with a sweep and weatherstripping, run a white-noise machine for outside sound, and use a headset "
              "with a noise-canceling mic so calls stay clear.",
     "cozy": "Warm, layered light makes the biggest difference: a desk lamp with a warm 2700 to 3000 K bulb plus a "
             "floor lamp instead of one harsh overhead light. Then add a rug under the desk, a comfortable chair with "
             "a cushion or throw, a couple of plants, and art or photos at eye level, and keep the desk itself clear "
             "so it feels calm rather than cluttered.",
     "bigger": "Use the walls: a wall-mounted or fold-down desk, floating shelves above it and a pegboard for supplies "
               "free up the floor. A closet can become a cloffice with a desk at the back and shelves above, and a "
               "slim rolling cart holds paper and chargers. Pick a chair that tucks under the desk, and put the desk "
               "by the window for light.",
     "storage": "Keep only daily things on the desk and move the rest up and into containers: floating shelves or a "
                "pegboard above it, a rolling drawer unit or file cabinet underneath, and labeled boxes for paper. A "
                "cable tray under the desktop hides the cords, and a single inbox tray for papers to deal with stops "
                "the piles.",
     "brighter": "Put the desk at a right angle to the window so you get daylight without glare on the screen, then "
                 "layer the light: a bright ceiling or floor lamp that bounces off the ceiling, plus an adjustable "
                 "desk lamp with a neutral 4000 K bulb for work. Light walls, a mirror and sheer curtains help a dim "
                 "room, and a monitor light bar cuts eye strain.",
     "budget": "Start with what you have: a sturdy table as a desk, books or a riser to bring the screen to eye level, "
               "and a cushion behind your lower back. Spend first on the chair, since a good secondhand office chair "
               "often costs less than a cheap new one, then add a desk lamp, a cable box and a plant. Office "
               "liquidation sales and Facebook Marketplace are good for desks and chairs.",
     "decorate": "Keep it calm and personal: one wall color you like, such as soft green, warm white or navy, art or "
                 "photos where they'll show on video calls, a rug, a couple of plants and a lamp with a warm bulb. A "
                 "few good desk pieces, like a tray, a pen cup and a notebook, beat lots of decor and keep it feeling "
                 "like a workspace."},

    {"id": "guest_room",
     "names": [r"guest (bed)?rooms?", r"spare (bed)?rooms?", r"guest suites?", r"room for (guests|visitors)"],
     "words": "guest guests visitors bed",
     "cozy": "Make the bed the star: fresh sheets, two pillows each (one firm, one soft), a spare blanket and a "
             "mattress topper if the mattress is old. Then add the hotel touches: blackout curtains or an eye mask, a "
             "bedside lamp and a charger, a few empty hangers and drawers, a luggage rack or bench, fresh towels, and "
             "a card with the Wi-Fi password.",
     "bigger": "Make it work double: a sleeper sofa, daybed or futon gives you a sitting room or office most of the "
               "time, and a Murphy bed or folding guest bed frees the floor completely. Add a wall-mounted shelf as a "
               "nightstand, hooks on the back of the door, and a storage ottoman that doubles as a luggage rack.",
     "functional": "Make it work double: a sleeper sofa, daybed or futon gives you a sitting room or office most of "
                   "the time, and a Murphy bed or folding guest bed frees the floor completely. Add a wall-mounted "
                   "shelf as a nightstand, hooks on the back of the door, and a storage ottoman that doubles as a "
                   "luggage rack.",
     "decorate": "Keep it calm and neutral, like a good hotel: soft white, sage or greige walls, crisp white bedding "
                 "with a textured throw, simple art and a plant. Add a lamp on each side of the bed, a mirror, and a "
                 "small tray with water glasses, so it feels finished without personal clutter.",
     "budget": "Spend on the mattress and bedding first, since a good night's sleep is what guests remember; a "
               "mattress topper can rescue an old bed. Everything else can be cheap or secondhand: a thrifted "
               "nightstand and lamp, a few hooks and hangers, a fresh coat of paint, and spare towels and toiletries "
               "in a basket."},

    {"id": "nursery",
     "names": [r"nurser(y|ies)", r"baby'?s (bed)?room", r"baby (bed)?room", r"room for (the|our|my) baby"],
     "not": [r"(plant|garden|tree) nurser(y|ies)", r"nursery (school|rhymes?|teachers?|class)"],
     "words": "nursery baby crib",
     "decorate": "Pick a soft, simple palette first, like sage, warm white, pale blue, blush or mustard, and one easy "
                 "theme that can grow with your child, such as animals, stars or botanicals. Then add a rug, blackout "
                 "curtains, a mobile or wall decals rather than heavy frames above the crib, and a comfortable chair "
                 "with a lamp for night feeds.",
     "storage": "A dresser with a changing topper does double duty, and baskets on low shelves hold diapers, wipes and "
                "toys. In the closet, add a second hanging rod and drawer dividers sized for tiny clothes, plus an "
                "over-the-door organizer for blankets and creams, and keep one caddy with everything for changes "
                "within arm's reach.",
     "budget": "A baby really needs a safe crib with a new, firm mattress, somewhere to change and store clothes, and "
               "a seat for you. Buy the crib and mattress new for current safety standards, but get the dresser, "
               "chair, shelves and decor secondhand or repainted. Skip matching furniture sets, and spend a little on "
               "blackout curtains and a white-noise machine.",
     "kids": "Put the crib away from windows, blind cords and heaters, with only a firm mattress and a fitted sheet "
             "inside. Anchor the dresser and bookshelves to the wall, cover outlets, use cordless blinds, keep "
             "changing supplies in reach so you never step away, and keep monitor and nightlight cords at least 1 m "
             "(3 feet) from the crib.",
     "bigger": "In a small nursery, or a corner of your own room, a mini crib or bassinet, a dresser with a changing "
               "topper and wall shelves cover the essentials. Use the closet with extra rods and bins, an "
               "over-the-door organizer for diapers and creams, and choose a compact glider or skip the rocker if "
               "space is tight.",
     "calm": "Keep it soothing: soft colors like sage, warm white or pale blue, blackout curtains for naps, a dimmable "
             "lamp or warm nightlight for night feeds, and a white-noise machine. Leave the wall above the crib bare "
             "or use decals, and keep toys and clutter in closed baskets so the room feels restful."},

    {"id": "kids_room",
     "names": [r"(kids|kid's|kiddo's|children's|child's|son's|daughter's|boys|boy's|girls|girl's|toddler's|teen's"
               r"|teenager's|tween's|grandkids) (bed)?rooms?", r"play ?rooms?", r"room for (my|our) (kids|children|son"
               r"|daughter|boys|girls)"],
     "words": "kids kid children toys bed beds teen teenager",
     "decorate": "",  # home.furnish.kids_room
     "update": "For a more grown-up room, keep the walls neutral or let them choose one bold accent wall, swap themed "
               "bedding for solid colors or a simple pattern, and trade toy bins for a desk, a bookcase and a bigger "
               "bed if space allows. Let them pick the art, a rug and a lamp or string lights, so it feels like "
               "theirs.",
     "storage": "Use low, open storage they can reach: cube shelves with bins labeled with pictures for little ones, a "
                "toy box with a slow-close lid, and hooks for bags and dress-up clothes. Under-bed drawers hold "
                "out-of-season clothes and big toys, and rotating toys every few weeks keeps only a few out at a "
                "time, so tidying up takes minutes.",
     "bigger": "Go vertical: a loft or bunk bed opens up floor space underneath for a desk, play area or reading nook, "
               "and wall shelves and over-door organizers take storage off the floor. A bed with drawers, a slim desk "
               "and cube shelves keep it tidy, and light walls with a mirror make it feel bigger.",
     "budget": "Paint is the cheapest big change, so let your child help pick a wall color or an accent wall. Then use "
               "removable decals, new bedding, a rug and a few prints, and find dressers and shelves secondhand to "
               "repaint. Spend on a good mattress, and skip themed furniture, which kids outgrow in a couple of "
               "years.",
     "kids": "Anchor dressers, bookcases and TVs to the wall, use cordless blinds, cover outlets, and keep window "
             "guards or stops on upstairs windows. Choose a low bed or guard rails for toddlers, toy boxes with "
             "slow-close or no lids, and keep small parts and button batteries away from under-threes."},

    {"id": "laundry_room",
     "names": [r"laundry (room|rooms|area|closet|nook|space)", r"utility rooms?"],
     "words": "laundry washer dryer detergent",
     "storage": "Use the space above the machines: a shelf or wall cabinets for detergent, a tension rod for hanging "
                "clothes, and a fold-down drying rack on the wall. A slim rolling cart fits between the washer and "
                "dryer, labeled bins hold supplies, and a three-section hamper sorts loads before washing. A "
                "countertop over front-loaders gives you a folding surface.",
     "functional": "Set it up in the order you work: a sorting hamper by the washer, detergent on a shelf right above "
                   "it, a rod or fold-down rack for drying next to the dryer, and a counter or table for folding. A "
                   "slim rolling cart in the gap beside the machines and a small bin for lint save steps, and a "
                   "countertop over front-loaders doubles as the folding station.",
     "update": "Light, cheerful paint, a peel-and-stick backsplash or wallpaper behind the machines, open shelves "
               "with matching baskets and a new light fixture change it quickly. Add a countertop over front-loaders "
               "for folding, a washable rug, and hooks or a rod for drying."},

    {"id": "dining_room",
     "names": [r"dining (room|rooms|area|space|nook)"],
     "words": "dining table chairs",
     "cozy": "Hang a pendant or chandelier on a dimmer about 75 to 90 cm (30 to 36 inches) above the table, add a rug "
             "that extends at least 60 cm (24 inches) beyond the table so chairs stay on it, and use upholstered or "
             "cushioned chairs. Curtains, candles, a plant or centerpiece and art at seated eye level finish it.",
     "bigger": "A round table on a pedestal base seats more people in less space and is easier to walk around, and "
               "benches or backless stools tuck fully underneath. Choose a drop-leaf or extendable table, a "
               "wall-mounted shelf instead of a sideboard, and a big mirror on one wall to make the room feel larger.",
     "decorate": "Center it on the table and the light: a statement pendant or chandelier, a rug big enough for pulled-"
                 "out chairs, and a simple centerpiece such as a low bowl, greenery or candles. Add art or a large "
                 "mirror on the main wall and a sideboard or open shelf for dishes, and keep the colors in step with "
                 "the rooms next to it."},

    {"id": "shared_room",
     "names": [r"shar(e|es|ed|ing) (a |one |the |their |this |his |her |my |our )?(bed ?)?room"],
     "not": [r"fight\w*", r"argu\w*", r"bicker\w*", r"jealous\w*", r"privacy from", r"roommates?", r"hotel", r"hostel",
             r"cruise", r"airbnb"],
     "words": "kids children siblings brothers sisters bed beds",
     "shared": "Give each child their own zone: bunk or loft beds free floor space, or two twin beds on opposite walls "
               "with a nightstand between. Split the storage so everyone has their own drawer, shelf, hooks and bin, "
               "color-coded or labeled, plus a reading lamp each. A curtain or bookcase between the beds gives older "
               "kids some privacy, and a rug in the middle makes a shared play area.",
     "storage": "Split it so nobody's things spill onto the other's side: a dresser or set of drawers each, a shelf and "
                "a few labeled bins per child, and hooks at their own height. Bunk beds with drawers or under-bed "
                "boxes, a tall bookcase between the beds and over-the-door organizers add space without crowding the "
                "floor."},

    {"id": "mantel",
     "names": [r"mantels?", r"mantelpieces?", r"mantles?", r"fireplace (shelf|surround)"],
     "not": [r"earth'?s mantle", r"mantle (rock|plume|convection|layer)", r"take up the mantle"],
     "words": "mantel mantle fireplace",
     "decorate": "Start with one anchor piece centered or set a little off-center, like a large mirror, framed art or a "
                 "round wreath, then add smaller things in groups of three at different heights: candlesticks, a vase "
                 "with branches, a stack of books and a small plant. Leave some empty space, swap a few pieces with the "
                 "seasons, and keep the colors tied to the room."},
]
