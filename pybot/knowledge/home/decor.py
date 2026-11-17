"""Paint and decor: choosing and hanging curtains, rug sizes, cozy and calm rooms, small rooms that look
bigger, mixing patterns, primer and coats of paint, accent walls, colors that go with a sofa, hanging
pictures and decorating on a budget. Lists of styles, colors and finishes are pybot/knowledge/lists/home.py."""

_ROOM = ["room", "rooms", "living room", "bedroom", "bedrooms", "home", "house", "apartment", "flat", "space",
         "den", "place", "kitchen", "bathroom", "office", "dining room", "nursery", "studio", "lounge", "condo"]
_SOFA_ASK = ["color*", "colour*", "go with", "goes with", "match", "matches", "pair", "pairs", "pillows",
             "cushions", "rug", "rugs", "walls", "wall", "decorate", "decorating", "style", "styling", "accent*",
             "throw*", "curtains"]

ENTRIES = [
    {"id": "home.decor.curtains",
     "any": ["curtain", "curtains", "drapes", "drapery", "draperies", "window treatment*", "blinds or curtains",
             "curtains or blinds"],
     "also": [["choose", "choosing", "pick", "picking", "which", "what kind", "what type", "what color",
               "what colour", "what length", "how long", "fabric", "style", "size", "measure", "buy", "buying",
               "select", "right curtains", "best curtains", "ideas"]],
     "not": ["shower curtain*", "hang", "hanging", "hung", "how high", "rod", "rods", "close*", "keep cool",
             "blackout", "sleep", "clean*", "wash*", "theater", "theatre", "stage", "final curtain"],
     "answers": ["Measure first: together the panels should be 1.5 to 2 times the window's width so they look full, "
                 "and in a living room they look best just kissing the floor. Linen or cotton blends filter light "
                 "softly, while lined or heavier fabrics add privacy and keep heat in. For a calm look pick a shade "
                 "lighter or darker than the walls, or pull an accent color from a rug or cushions."]},
    {"id": "home.decor.curtain_height",
     "any": ["hang curtain*", "hang my curtain*", "hang the curtain*", "hanging curtain*", "hang drapes",
             "curtain rod*", "curtain pole*", "curtain height", "curtain length", "how high to hang",
             "how high should i hang", "how high do i hang", "how high should curtains", "how high should my curtains",
             "how high should the curtain*", "where to hang curtains", "curtains be hung", "mount curtain*",
             "curtain rail*", "curtains hang", "how long should curtains", "how long should my curtains"],
     "not": ["shower"],
     "answers": ["Hang the rod about 10 to 15 cm (4 to 6 inches) above the window frame, or halfway between the frame "
                 "and the ceiling, and extend it 10 to 25 cm (4 to 10 inches) past each side so the open panels "
                 "don't cover the glass; that makes windows look taller and wider. The curtains themselves should "
                 "just touch the floor or stop about 1 cm above it."]},
    {"id": "home.decor.cozy",
     "any": ["cozy", "cozier", "cosy", "cosier", "more inviting", "inviting", "warm and welcoming", "hygge",
             "homey", "homier", "homely", "less sterile", "feels sterile", "feels cold and", "feels boring",
             "looks boring", "boring", "bland", "dull", "lifeless", "plain"],
     "also": [_ROOM],
     "not": ["sleep", "bed early", "sweater", "outfit", "cafe", "restaurant", "date", "night in", "movie", "books",
             "reading", "game*", "activities", "weekend", "evening", "winter clothes", "socks", "drink*", "recipe*",
             "soup", "work", "job", "office party", "meeting", "class", "lecture", "life", "routine", "relationship",
             "marriage", "small talk", "conversation", "feel welcome", "guest*", "visitor*", "in laws",
             "porch", "patio", "backyard", "garden", "balcony", "yard", "bathroom", "knife", "knives", "blade*",
             "scissors", "pencil*", "stay home", "staying home", "stuck at home", "at home all day", "bored"],
     "answers": ["Start with light: swap the bright overhead light for two or three lamps with warm white (2700K) bulbs. "
                 "Then add texture, like a big soft rug, a chunky throw and a few cushions in wool, linen or velvet, "
                 "plus plants, books and a couple of personal pieces. Pulling the furniture off the walls into a "
                 "conversation group makes a room feel more inviting too."]},
    {"id": "home.decor.calm_bedroom",
     "any": ["relaxing", "calming", "calm", "calmer", "peaceful", "serene", "tranquil", "sanctuary", "zen",
             "restful", "soothing", "spa like", "retreat", "oasis"],
     "also": [["bedroom", "bedrooms", "bed room", "master bedroom", "room", "space", "home", "house", "apartment",
               "living room", "bathroom", "flat"]],
     "not": ["music", "song*", "playlist", "tea", "vacation", "trip", "holiday", "weekend", "activities", "exercise",
             "yoga", "breath*", "meditat*", "anxiety", "anxious", "stress", "stressed", "baby", "toddler", "kids",
             "child", "dog", "cat", "puppy", "pet", "sleep*", "insomnia", "bedtime", "evening routine", "night routine",
             "scent*", "smell*", "candle*", "oil*", "bath", "bubble bath", "massage", "hobby", "hobbies", "game*",
             "book*", "read", "reading", "podcast*", "app", "apps", "day", "after work", "mind", "nerves"],
     "answers": ["Keep it simple and soft: clear clutter off the surfaces, choose calm colors like soft blue, sage "
                 "green or warm white, and light it with lamps and warm bulbs instead of a bright overhead light. Add "
                 "blackout curtains, breathable cotton or linen bedding, a plant or two and a soft rug underfoot, and "
                 "keep work and screens out of the room so it stays for rest."]},
    {"id": "home.decor.look_bigger",
     "any": ["look bigger", "look larger", "feel bigger", "feel larger", "more spacious", "feel more spacious",
             "look more spacious", "appear bigger", "appear larger", "seem bigger", "seem larger", "look roomier",
             "feel roomier", "open up", "feel less cramped", "look less cramped", "feel more open", "look more open"],
     "also": [_ROOM + ["hallway", "small room", "small space"]],
     "not": ["eyes", "face", "lips", "butt", "arms", "legs", "muscles", "body", "outfit", "dress", "photo*",
             "picture*", "pictures", "garden", "yard", "backyard", "patio", "balcony", "car", "talk", "feelings",
             "emotions", "friend*", "partner", "therapist"],
     "answers": ["Paint the walls a light color, like soft white, pale gray, light blue or sage, with the ceiling white "
                 "or a shade lighter so it feels higher, and paint the trim the same color as the walls to blur the "
                 "edges. A large mirror opposite a window, sheer curtains hung high and wide, furniture on legs and "
                 "fewer, larger pieces all make a small room feel bigger."]},
    {"id": "home.decor.rug_size",
     "any": ["rug size", "size rug", "size of rug", "size area rug", "size of an area rug", "size of the rug",
             "rug should i get", "rug should i buy", "how big should my rug", "how big should the rug",
             "how big of a rug", "how big a rug", "how large should", "rug placement", "place a rug", "where to put the rug",
             "rug under", "big enough rug", "rug too small", "rug is too small"],
     "also": [["rug", "rugs", "area rug"]],
     "not": ["clean*", "wash*", "stain*", "smell*", "car", "bath rug", "bath mat"],
     "answers": ["In a living room, choose a rug big enough that at least the front legs of the sofa and chairs sit on "
                 "it: usually 8 by 10 feet (240 by 300 cm), or 5 by 8 feet (160 by 230 cm) in a small room, with "
                 "about 30 to 45 cm (12 to 18 inches) of bare floor around the edges. Under a dining table, it should "
                 "reach about 60 cm (24 inches) past the table on every side so chairs stay on it when pulled out."]},
    {"id": "home.decor.mix_patterns",
     "any": ["mix patterns", "mixing patterns", "pattern mixing", "mix and match patterns", "combine patterns",
             "combining patterns", "patterns together", "clashing patterns", "patterns clash", "different patterns",
             "too many patterns", "mix prints", "mixing prints"],
     "also": [["room", "rooms", "decor", "decorating", "pillows", "throw pillows", "cushions", "rug", "rugs",
               "curtains", "home", "living room", "bedroom", "fabrics", "upholstery", "wallpaper", "sofa", "couch",
               "bedding", "duvet", "quilt"]],
     "not": ["outfit", "clothes", "wear", "wearing", "shirt", "dress", "tie", "suit", "skirt", "socks"],
     "answers": ["Stick to one palette of two or three colors, then vary the scale: one large pattern, like a big floral "
                 "or wide stripe, one medium, like a geometric, and one small, like a tiny check or dot. Mix kinds of "
                 "pattern, not just sizes, give the eye a rest with solid pieces in between, and repeat each pattern "
                 "or color at least twice in the room so it looks deliberate."]},
    {"id": "home.paint.primer",
     "any": ["prime", "primer", "priming", "paint and primer"],
     "also": [["paint", "painting", "repaint*", "wall", "walls", "dark color*", "dark colour*", "dark wall*",
               "drywall", "ceiling", "cabinets", "wood", "trim", "room", "bedroom", "living room", "color", "colour"]],
     "not": ["prime minister", "amazon prime", "prime time", "prime number*", "prime video", "prime day", "makeup",
             "foundation", "face", "skin", "eyeshadow", "eye shadow", "lipstick", "nail*", "car", "rib", "beef",
             "pump", "in my prime", "prime of", "canvas", "miniature*"],
     "answers": ["Prime when you go from a dark color to a light one: a coat of high-hide primer, tinted toward your new "
                 "color, blocks the old one, so two coats of paint will do instead of three or four. Also prime new "
                 "drywall, patched spots, glossy surfaces and stains. For one light color over another, a good "
                 "paint-and-primer-in-one is usually enough."]},
    {"id": "home.paint.coats",
     "any": ["coats of paint", "coat of paint", "how many coats", "one coat", "two coats", "second coat",
             "another coat", "number of coats", "between coats", "third coat", "three coats"],
     "also": [["paint", "painting", "painted", "repaint*", "primer", "wall", "walls", "ceiling", "room", "rooms",
               "bedroom", "living room", "kitchen", "bathroom", "cabinets", "trim", "door", "doors", "fence", "latex",
               "emulsion", "drywall"]],
     "not": ["winter coat*", "nail*", "polish", "gel", "dog", "cat", "car", "rain coat*", "raincoat*", "jacket*",
             "varnish", "polyurethane", "stain", "deck"],
     "answers": ["Two coats is the standard for walls: the first evens out the color and the second gives full, even "
                 "coverage. One coat can be enough when you repaint the same color with good paint, and you'll want "
                 "three, or primer plus two, for a big change like dark to light. Wait 2 to 4 hours between coats of "
                 "latex paint, or as long as the can says."]},
    {"id": "home.paint.accent_wall",
     "any": ["accent wall*", "feature wall*", "statement wall*", "paint one wall"],
     "not": ["car", "nails"],
     "answers": ["An accent wall works best on the wall you see first when you walk in, or the one behind the bed, sofa "
                 "or fireplace, not one broken up by doors and windows. Pick a color two or three shades deeper than "
                 "the other walls, or a bold shade pulled from your decor, in the same finish as the rest of the room. "
                 "Wallpaper, wood paneling or a painted arch are fun alternatives."]},
    {"id": "home.paint.choose_color",
     "any": ["choose a paint color", "choose a paint colour", "pick a paint color", "pick a paint colour",
             "choosing paint color*", "choosing a paint color", "choosing paint colour*", "pick paint color*",
             "picking paint color*", "picking a paint color", "choose a color for my", "choose a colour for my",
             "pick a color for my", "pick a colour for my", "paint color for my", "paint colour for my",
             "what color should i paint", "what colour should i paint", "color should i paint",
             "colour should i paint", "color to paint", "colour to paint", "color should we paint",
             "colour should we paint", "what color to paint", "what colour to paint", "paint my walls",
             "paint the walls", "paint colors for", "paint colours for", "right paint color", "right paint colour"],
     "not": ["small", "bigger", "larger", "spacious", "nails", "car", "nursery", "kids", "baby", "prime*", "primer",
             "coats", "finish", "how do i paint", "how to paint", "prep*", "accent wall*", "rental", "landlord",
             "renting", "deposit"],
     "answers": ["Start from what's staying, like the floor, sofa or a rug, and pull a color from it, then think about "
                 "the light: north-facing rooms look best in warm tones, while south-facing ones handle cool colors. "
                 "Buy sample pots or peel-and-stick swatches, put them on two walls and look at them morning and "
                 "evening for a couple of days before you commit."]},
    {"id": "home.decor.gray_sofa",
     "any": ["gray sofa", "grey sofa", "gray couch", "grey couch", "gray sectional", "grey sectional", "gray furniture",
             "grey furniture", "charcoal sofa", "charcoal couch", "light gray sofa", "dark gray sofa"],
     "also": [_SOFA_ASK],
     "answers": ["Gray is easy to pair. For a warm look, add cream, camel, rust or mustard cushions and a jute or "
                 "warm-toned rug; for a calm look, go with navy, sage or dusty blue; and blush pink or deep emerald "
                 "make it more striking. Warm white or soft greige walls keep it from feeling cold, and wood and brass "
                 "accents add warmth."]},
    {"id": "home.decor.brown_sofa",
     "any": ["brown sofa", "brown couch", "leather sofa", "leather couch", "brown leather", "tan sofa", "tan couch",
             "cognac sofa", "chocolate sofa", "brown sectional", "leather sectional"],
     "also": [_SOFA_ASK],
     "answers": ["Brown and leather sofas look great with warm whites, creams and greens, from sage to olive. For "
                 "contrast, add cushions in deep blue, teal or burnt orange, a light wool or patterned rug to keep it "
                 "from feeling heavy, and brass, black metal or light wood accents. Soft white or warm greige walls "
                 "let the sofa stand out."]},
    {"id": "home.decor.beige_sofa",
     "any": ["beige sofa", "beige couch", "cream sofa", "cream couch", "white sofa", "white couch", "ivory sofa",
             "neutral sofa", "neutral couch", "oatmeal sofa", "beige sectional", "cream sectional", "white sectional"],
     "also": [_SOFA_ASK],
     "answers": ["A beige or cream sofa goes with almost anything, so the accents set the mood. Terracotta, rust and "
                 "olive feel warm and earthy, navy and soft blue feel fresh, and black accents with natural wood look "
                 "modern. Add texture with a chunky knit throw and linen or boucle cushions, and a darker or patterned "
                 "rug grounds it and hides wear."]},
    {"id": "home.decor.hang_art",
     "any": ["hang a picture", "hang pictures", "hang a frame", "hang frames", "hang art", "hang artwork",
             "hang a painting", "hang paintings", "hang a mirror", "hang photos", "hang a canvas", "hanging pictures",
             "hanging a picture", "hanging art", "hanging a mirror", "hanging frames", "hanging photos",
             "picture hanging", "hang wall art", "hanging wall art", "gallery wall*", "hang my pictures",
             "hang my art", "hang a heavy", "hang things on the wall", "how high should art", "how high to hang art",
             "how high should i hang art", "how high should pictures", "how high to hang pictures",
             "how high should i hang pictures"],
     "not": ["rental", "renting", "landlord", "deposit", "without nails", "without drilling", "no nails", "curtain*"],
     "answers": ["Hang art with its center about 145 to 150 cm (57 to 60 inches) from the floor, or 20 to 25 cm (8 to "
                 "10 inches) above a sofa or headboard. Mark the spot with painter's tape, check it with a level (most "
                 "phones have one), and for anything heavy use two hooks a few inches apart, which also keeps it "
                 "straight, screwed into a stud or a proper wall anchor."]},
    {"id": "home.decor.budget",
     "any": ["on a budget", "cheaply", "cheap", "inexpensive", "inexpensively", "affordable", "affordably",
             "low cost", "without spending", "for less", "budget friendly", "little money", "not much money",
             "tight budget", "small budget", "for cheap", "without breaking the bank"],
     "also": [["decorat*", "decor", "redecorat*", "furnish*", "makeover", "spruce up", "refresh", "update the look",
               "make over", "transform", "style", "look nicer", "look better", "look expensive", "look more expensive"],
              _ROOM],
     "not": ["wedding", "party", "birthday", "christmas", "halloween", "holiday*", "cake", "event", "office party",
             "classroom", "car", "restaurant", "store", "shop", "cafe", "website"],
     "answers": ["Paint is the cheapest big change; after that, swap small things like cushion covers, a rug, curtains "
                 "hung high and wide, and lamps with warm bulbs. Shop secondhand on Facebook Marketplace, at thrift "
                 "stores and yard sales, frame prints or postcards yourself, and bring in plants. Rearranging the "
                 "furniture you already have costs nothing and can make a room feel new."]},

    {"id": "home.decor.feng_shui",
     "any": ["feng shui"],
     "also": [["tips", "basics", "bedroom", "living room", "home", "house", "apartment", "office", "desk", "room",
               "how do i", "how can i", "apply", "use", "start", "front door", "entry", "bed"]],
     "not": ["what is feng shui", "what does feng shui mean", "history", "origin", "chinese new year"],
     "answers": ["Feng shui is about letting energy, or chi, flow freely, so start by clearing clutter and keeping paths "
                 "and the entry open. Put your bed and desk in the command position, where you can see the door "
                 "without being directly in line with it, with a solid wall behind you. Bring in daylight, plants and "
                 "a balance of materials and soft colors, and fix anything broken or squeaky."]},
    {"id": "home.decor.minimalist",
     "any": ["minimalist", "minimalism", "minimal look", "minimal style", "minimal decor", "less is more", "pared back",
             "scandinavian", "japandi", "clean lines", "clutter free look", "uncluttered look"],
     "also": [["bedroom", "room", "living room", "home", "house", "apartment", "decor", "decorat*", "design", "space",
               "flat", "kitchen", "interior"]],
     "not": ["wardrobe", "clothes", "capsule", "fashion", "makeup", "skincare", "budget", "finance*", "app", "phone",
             "wallet", "lifestyle", "minimalist living", "food", "recipe*", "logo", "website", "tattoo*", "jewelry"],
     "answers": ["Start by clearing out: keep only what you use or love, and give everything a closed home so surfaces "
                 "stay mostly bare. Choose a calm palette of two or three neutrals, like white, warm gray and natural "
                 "wood, and a few good pieces with clean lines and hidden storage, such as a bed with drawers. Then add "
                 "texture so it doesn't feel cold: linen bedding, a wool rug and a plant or two."]},
    {"id": "home.decor.front_door",
     "any": ["front door", "front doors", "entry door", "door color", "door colour"],
     "also": [["color*", "colour*", "paint*", "repaint*"]],
     "not": ["car", "lock*", "camera*", "doorbell", "security"],
     "answers": ["Black, navy and deep green are classic front-door colors that suit almost any house, red is traditional "
                 "and welcoming, and teal, mustard or soft sage add personality. Pick a shade that contrasts with the "
                 "siding and trim and works with the roof and brick, and use exterior paint in a satin or semi-gloss "
                 "finish, which wipes clean and stands up to weather."]},
    {"id": "home.decor.couch_buying",
     "any": ["couch", "couches", "sofa", "sofas", "sectional", "sectionals", "loveseat", "love seat"],
     "also": [["what should i look for", "what to look for", "look for", "buying a", "buy a", "buying a new",
               "shopping for", "choose", "choosing", "pick", "picking", "consider", "tips for buying", "how do i choose",
               "good quality", "quality", "last long", "lasts", "durable", "worth spending", "invest"]],
     "not": ["clean*", "stain*", "smell*", "cat", "dog", "color*", "colour*", "gray", "grey", "brown", "beige",
             "leather or", "or leather", "fabric or", "sleep*", "potato", "pillows", "cushions", "throw*", "rug",
             "where to buy", "store*", "brand*", "types", "kinds", "styles"],
     "answers": ["Measure the room, doorways and stairs first, then check the frame: kiln-dried hardwood with screwed or "
                 "doweled joints lasts far longer than particleboard and staples. Sit on it for a few minutes; a seat "
                 "depth of about 53 to 61 cm (21 to 24 inches) suits most people, and high-resilience foam cushions "
                 "keep their shape. Choose a tightly woven or performance fabric if you have kids or pets."]},
]
