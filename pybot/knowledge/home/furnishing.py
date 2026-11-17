"""Decorating and furnishing asks in the pool's shape ("I'm decorating my living room. <ask>?", task #49):
a modern look, throw pillows, arranging furniture, coffee and dining table sizes, reading nooks, bedroom
colors, kids' rooms, mounting a TV, fall, Halloween and Christmas decor, outdoor lighting and brightening a
dark room. "What types of X" lists are pybot/knowledge/lists/home_more.py rows."""

_ROOMS = ["living room", "room", "rooms", "home", "house", "apartment", "bedroom", "decor", "space", "place",
          "condo", "flat", "family room", "den", "dining room"]

ENTRIES = [
    {"id": "home.furnish.modern_look",
     "any": ["more modern", "look modern", "feel modern", "modern look", "modern feel", "modernize", "modernise",
             "modern style", "modern vibe", "contemporary look", "look less dated", "less dated", "looks dated",
             "look dated", "feels dated", "outdated", "old fashioned", "update the look", "look more updated",
             "more updated"],
     "also": [_ROOMS],
     "not": ["kitchen", "bathroom", "art", "history", "dance", "music", "family", "phone", "website", "resume",
             "wardrobe", "outfit*", "clothes", "hair", "makeup", "car", "wedding", "name", "furniture style*",
             "kitchen cabinet*", "slang", "words", "manners", "parents"],
     "answers": ["To make a room feel modern, clear the surfaces and keep only a few decor pieces, then choose "
                 "furniture with clean lines and slim legs. Use a calm neutral base, like white, warm gray or "
                 "greige, with one or two accent colors, swap ornate or brassy fixtures for matte black or simple "
                 "globe lights, and add one large piece of abstract art or a big mirror. A low-profile sofa and a "
                 "large plain rug finish the look."]},
    {"id": "home.furnish.throw_pillows",
     "any": ["throw pillow*", "accent pillow*", "decorative pillow*", "sofa pillow*", "couch pillow*",
             "scatter cushion*", "throw cushion*"],
     "also": [["choose", "choosing", "pick", "picking", "how many", "mix", "mixing", "match", "matching", "arrange",
               "arranging", "style", "styling", "size", "sizes", "color*", "colour*", "pattern*", "go with", "new",
               "tips", "how do i", "how to"]],
     "not": ["clean*", "wash*", "stain*", "types of", "kinds of", "fluff*"],
     "answers": ["Pick two or three sizes, usually two 50 cm (20-inch) squares at the ends of the sofa plus a "
                 "smaller square or a lumbar pillow in front, and stick to two or three colors pulled from the room. "
                 "Mix one solid, one pattern and one texture, like velvet, linen or boucle, and use feather or "
                 "down-alternative inserts one size bigger than the cover so they look full. Three or five pillows "
                 "look relaxed; pairs look formal."]},
    {"id": "home.furnish.arrange_furniture",
     "any": ["arrange the furniture", "arrange my furniture", "arrange furniture", "arranging furniture",
             "arranging the furniture", "arranging my furniture", "furniture layout", "furniture arrangement*",
             "lay out the furniture", "layout of my living room", "layout for my living room",
             "layout of the living room", "place the furniture", "place my furniture", "position my furniture",
             "where to put the sofa", "where should i put my sofa", "where should i put the sofa",
             "where to put my couch", "where should i put my couch", "rearrange my living room",
             "rearrange the living room", "rearrange my furniture", "rearrange the furniture",
             "rearranging my living room", "rearranging the furniture", "set up my living room",
             "setting up my living room"],
     "also": [["living room", "room", "bedroom", "small", "tips", "how", "ideas", "best way", "apartment", "space",
               "layout", "cozy", "help"]],
     "not": ["office", "classroom", "store", "shop", "restaurant", "feng shui", "movers", "heavy"],
     "answers": ["Start with the focal point, like a window, fireplace or TV, and face the sofa toward it, then pull "
                 "pieces a little off the walls to make a cozy conversation area. Leave about 75 to 90 cm (30 to 36 "
                 "inches) for walkways and 40 to 45 cm (16 to 18 inches) between the sofa and coffee table, and "
                 "anchor the seating with a rug big enough for at least the front legs. In a small room, choose "
                 "fewer, smaller pieces on legs, like a loveseat and two chairs instead of a sectional."]},
    {"id": "home.furnish.coffee_table_size",
     "any": ["coffee table*"],
     "also": [["size", "sizes", "how big", "how large", "how long", "how wide", "how tall", "height", "length",
               "right size", "dimensions", "measure*", "fit"]],
     "answers": ["Choose a coffee table about two-thirds the length of your sofa, about the same height as the seat "
                 "cushions or a little lower (40 to 45 cm, 16 to 18 inches). Leave 40 to 45 cm between the table "
                 "and the sofa so you can reach a drink and still walk past, and 75 cm (30 inches) or more for main "
                 "walkways. In tight spaces or with small kids, a round or oval table is easier to move around."]},
    {"id": "home.furnish.dining_table_size",
     "any": ["dining table*", "kitchen table*", "dinner table*", "dining room table*"],
     "also": [["size", "sizes", "how big", "how large", "how long", "how wide", "right size", "dimensions",
               "measure*", "fit", "seat", "seats", "seating", "how many people"]],
     "not": ["set the table", "setting the table", "table setting*", "manners", "etiquette", "centerpiece*",
             "decor*", "clean*", "scratch*", "material*", "seat belt*", "seating chart", "seating plan",
             "wedding", "who sits"],
     "answers": ["Allow about 60 cm (24 inches) of table edge per person and at least 90 cm (36 inches) between the "
                 "table and the walls or other furniture so chairs can slide out. As a guide, a table for four is "
                 "about 90 to 120 cm (36 to 48 inches) round or square, for six about 150 to 180 cm (60 to 72 "
                 "inches) long, and for eight about 200 to 240 cm (78 to 96 inches). An extendable table helps if "
                 "you only host now and then."]},
    {"id": "home.furnish.reading_nook",
     "any": ["reading nook*", "reading corner*", "book nook*", "reading spot", "reading space", "reading area",
             "cozy nook", "cozy corner", "nook"],
     "also": [["house", "home", "apartment", "room", "bedroom", "living room", "corner", "window", "stairs",
               "create", "make", "set up", "ideas", "design", "cozy", "my"]],
     "not": ["classroom", "school", "students", "teacher*", "library", "breakfast nook", "dining nook",
             "kitchen nook", "book club", "what to read", "books to read", "recommend a book", "kindle"],
     "answers": ["Pick a quiet corner with good daylight, like a window, an alcove or the space under the stairs, "
                 "and add one really comfortable chair or a window-seat cushion, a small side table for your tea, "
                 "and a warm reading lamp that shines over your shoulder. A soft throw, a couple of pillows, a small "
                 "rug and a shelf or basket of books make it feel like its own little spot."]},
    {"id": "home.furnish.bedroom_colors",
     "any": ["color", "colors", "colour", "colours", "paint color*", "paint colour*", "wall color*", "wall colour*",
             "shade of paint", "shades of paint"],
     "also": [["bedroom", "bedrooms", "master bedroom", "guest room", "guest bedroom", "primary bedroom"],
              ["good", "best", "relax*", "calm*", "sleep", "restful", "soothing", "cozy", "popular", "paint",
               "repaint*", "painting", "walls", "which", "should i"]],
     "not": ["sheets", "bedding", "comforter*", "duvet*", "curtain*", "rug", "rugs", "furniture", "light color*",
             "led", "night light*", "nightlight*", "color temperature", "kelvin", "bulb*", "hair", "clothes", "outfit*",
             "eye", "eyes", "coloring", "color blind", "favorite color", "kids", "kid's", "child*", "baby", "nursery",
             "teen*", "boy*", "girl*", "feng shui", "picture", "art", "canvas", "drawing", "sketch*", "class",
             "school", "project"],
     "answers": ["Soft blues, sage and other muted greens, warm grays and greige, gentle lavender, and creamy warm "
                 "whites are the most restful bedroom colors. Muted, low-saturation shades feel calmer than bright "
                 "ones, so keep bold reds, oranges and yellows for small accents. Use a matte or eggshell finish to "
                 "cut glare, and try a deep navy or charcoal behind the bed if you want a cozy, cocooning feel."]},
    {"id": "home.furnish.kids_room",
     "any": ["kid's room", "kids room", "kid's bedroom", "kids bedroom", "child's room", "child's bedroom",
             "children's room", "childrens room", "children's bedroom", "boy's room", "boys room", "girl's room",
             "girls room", "toddler room", "toddler's room", "son's room", "daughter's room", "son's bedroom",
             "daughter's bedroom", "big kid room", "playroom", "kids' rooms", "kids rooms", "shared kids room"],
     "also": [["decorat*", "ideas", "design*", "makeover", "theme*", "paint*", "color*", "colour*", "set up",
               "setting up", "furnish*", "update", "redo", "redoing", "style"],
              ["ideas", "tips", "how", "what", "help", "advice", "suggest*", "should i", "want", "need", "needs",
               "where"]],
     "not": ["organiz*", "toys", "clean*", "messy", "declutter*", "sleep", "bedtime", "monitor", "safe*", "childproof*",
             "lock", "privacy", "teen*", "share a room", "sharing a room"],
     "answers": ["Start with a calm, neutral base you won't have to redo as they grow, then bring in their "
                 "personality with easy swaps: bedding, a removable wallpaper or decal wall, their own artwork, and "
                 "a favorite color on one accent wall. Plan lots of low storage they can reach, like bins, cubbies "
                 "and hooks, plus a cozy reading corner and clear floor space for play. Washable eggshell or satin "
                 "paint is worth it."]},
    {"id": "home.furnish.tv_mount",
     "any": ["tv", "tvs", "television", "t v", "flat screen"],
     "also": [["mount", "mounting", "mounted", "hang", "hanging", "on the wall", "wall mount*", "put a tv", "put the tv",
               "putting a tv", "putting the tv", "put my tv"],
              ["how high", "height", "where", "what height", "high should", "eye level", "above", "fireplace",
               "how do i", "how to", "studs", "safely"]],
     "not": ["show*", "watch*", "series", "channel*", "stream*", "netflix", "remote", "apps", "buy", "size",
             "how big", "which tv", "what tv", "antenna"],
     "answers": ["Mount the TV so the middle of the screen sits at eye level when you're seated, usually about "
                 "107 cm (42 inches) from the floor, which puts the bottom edge roughly 60 to 75 cm (24 to 30 "
                 "inches) up. Screw the mount into at least two studs, check it fits the VESA pattern on the back "
                 "of the TV, and hide the cables with an in-wall kit or a paintable cord cover. Above a fireplace is "
                 "usually too high to watch comfortably."]},
    {"id": "home.furnish.fall_decor",
     "any": ["fall decor*", "autumn decor*", "fall decorat*", "autumn decorat*", "decorate for fall",
             "decorating for fall", "decorations for fall", "decorate for autumn", "decorating for autumn",
             "decorations for autumn", "fall theme*", "autumn theme*", "cozy fall", "fall vibe*", "autumn vibe*",
             "thanksgiving decor*", "decorate for thanksgiving", "decorating for thanksgiving",
             "decorations for thanksgiving", "fall look", "autumn look"],
     "also": [["ideas", "tips", "cozy", "home", "house", "porch", "living room", "table", "mantel", "front door",
               "apartment", "how", "what", "decor", "budget", "cheap", "easy", "simple", "where"]],
     "not": ["outfit*", "fashion", "clothes", "wear", "nails", "makeup", "wedding", "cake*", "classroom", "office"],
     "answers": ["Bring in warm colors and natural textures: pumpkins and gourds on the porch and the table, a "
                 "wreath of dried leaves, wheat or eucalyptus on the door, chunky knit throws and plaid or velvet "
                 "pillows, and candles with amber, cinnamon or apple scents. Branches of autumn leaves in a tall "
                 "vase, a bowl of pinecones and warm, low lamp light finish the look without costing much."]},
    {"id": "home.furnish.halloween_decor",
     "any": ["halloween decor*", "decorate for halloween", "decorating for halloween", "decorations for halloween",
             "halloween decorat*", "spooky decor*"],
     "not": ["costume*", "outfit*", "makeup", "party food", "snack*", "treat*", "cake*", "classroom", "office",
             "pumpkin carving ideas", "carve"],
     "answers": ["Start at the front door, which trick-or-treaters see first: carved or painted pumpkins on the "
                 "steps, orange string lights or flickering LED candles, a spooky wreath, and fake cobwebs on the "
                 "bushes. Inside, keep it to a few spots, like a mantel of black candles and tiny pumpkins, a "
                 "cauldron of candy and a garland of paper bats. Use LED candles in jack-o'-lanterns so nothing can "
                 "catch fire."]},
    {"id": "home.furnish.christmas_decor",
     "any": ["christmas decor*", "christmas decorat*", "holiday decor*", "holiday decorat*", "decorate for christmas",
             "decorating for christmas", "decorations for christmas", "decorate for the holidays",
             "decorating for the holidays", "decorations for the holidays", "decorate my christmas tree",
             "decorate the tree", "decorate the christmas tree", "decorating the tree", "deck the halls",
             "decorate my home for christmas", "decorating my home for christmas", "decorate the house for christmas",
             "decorating the house for christmas", "decorate my house for christmas",
             "decorating my house for christmas", "decorate my apartment for christmas",
             "decorating my apartment for christmas", "decorate my house for the holidays",
             "decorate my home for the holidays", "decorate my apartment for the holidays",
             "decorating my house for the holidays", "decorating my home for the holidays", "winter holiday decor*",
             "decorate for the winter holidays", "decorating for the winter holidays",
             "decorate my house for the winter holidays", "decorate my home for the winter holidays"],
     "also": [["home", "house", "apartment", "living room", "tree", "mantel", "front door", "porch", "ideas", "tips",
               "how", "theme*", "cozy", "where", "start", "budget", "cheap"]],
     "not": ["office", "classroom", "cookie*", "cake*", "gingerbread", "cupcake*", "sweater*", "nails", "outfit*",
             "when to take", "take down", "taking down", "store*", "storing", "put away"],
     "answers": ["Pick a theme of two or three colors, like classic red and green, white and silver, or natural "
                 "wood and greenery, so everything ties together. Put the tree in the main living area near an "
                 "outlet, add garland with warm white lights to the mantel or banister, a wreath on the front door, "
                 "and candles or lanterns for a soft glow. Fresh greenery, pinecones and dried orange slices make it "
                 "cozy without costing much."]},
    {"id": "home.furnish.outdoor_lighting",
     "any": ["outdoor light*", "outdoor lighting", "garden light*", "garden lighting", "yard light*",
             "yard lighting", "landscape light*", "landscape lighting", "path light*", "pathway light*",
             "patio light*", "patio lighting", "deck light*", "deck lighting", "string light*", "solar light*",
             "backyard light*", "backyard lighting", "exterior light*", "exterior lighting", "lights outside",
             "lighting outside", "lights in my yard", "lights in the yard", "lights in my backyard",
             "lights in the garden", "lights for my patio", "lights for the patio", "lights for my yard"],
     "also": [["ideas", "add", "adding", "install*", "options", "types", "kinds", "best", "choose", "how", "what",
               "tips", "suggest*", "want", "need", "should i", "which", "good"]],
     "not": ["christmas", "holiday", "solar panel*", "camping", "tent", "bike", "car", "headlight*", "not working",
             "flicker*", "broken", "photo*", "neighbor*", "light pollution", "stars", "astronomy", "wedding",
             "party", "bugs", "moths", "insects"],
     "answers": ["Mix three kinds: path lights along walkways and steps, soft uplights on a tree or the front of the "
                 "house, and string lights or lanterns over a patio or deck for atmosphere. Solar stake lights are "
                 "the easiest start, with no wiring; low-voltage LED kits are brighter and more reliable; and "
                 "motion-sensor floodlights by the doors add security. Warm white, around 2700 to 3000 K, looks the "
                 "most inviting."]},
    {"id": "home.furnish.brighten_room",
     "any": ["really dark", "very dark", "so dark", "too dark", "quite dark", "pretty dark", "dark apartment",
             "dark room", "dark house", "dark living room", "dark bedroom", "dark basement", "dark hallway",
             "brighten up", "brighten it", "brighten the room", "brighten my", "make it brighter", "feel brighter",
             "look brighter", "lighter and brighter", "more natural light", "no natural light", "not much light",
             "little natural light", "lack of light", "gloomy", "too dim", "very dim", "really dim", "so dim"],
     "also": [["apartment", "room", "house", "home", "living room", "bedroom", "basement", "flat", "place", "space",
               "hallway", "office", "studio"]],
     "not": ["photo*", "camera", "picture*", "screen", "phone", "dark mode", "dark circles", "eyes", "skin", "teeth",
             "smile", "afraid of the dark", "scared of the dark", "sleep", "bedtime", "nightlight", "night light",
             "blackout", "mood", "depress*", "sad", "seasonal", "winter blues", "plant*", "dark chocolate",
             "dark color*", "dark colour*", "dark paint", "dark wood", "hair", "clothes", "coffee",
             "brighten my day", "brighten someone", "brighten up my day", "dark room photo*", "darkroom", "film",
             "kitchen"],
     "answers": ["Layer the light: a bright ceiling fixture or a couple of floor lamps that bounce light off the "
                 "ceiling, plus table lamps in the dark corners, all with bright LED bulbs (2700 to 3000 K in living "
                 "areas). Paint the walls a light, warm color in an eggshell finish, swap heavy curtains for sheer "
                 "ones, and hang a large mirror opposite or beside a window to bounce daylight further into the "
                 "room."]},
]
