"""Organizing particular spaces and things that organizing.py (#141) leaves out: a desk or home
office, cable clutter, a big photo library, the fridge, a small bathroom, shoes, a bedroom and a
laundry room. Digital files are the fallback row home.digital_files, so file words are in the
desk `not` list. Kids' rooms and toys are in organizing.py."""

ORGANIZE = ["organiz*", "organis*", "declutter*", "tidy", "tidier", "messy", "mess", "clutter*", "neat",
            "neater", "clean up", "set up", "sort out", "storage", "store"]

ENTRIES = [
    {"id": "home.space.desk",
     "any": ["desk", "desks", "workspace", "work space", "desk drawers", "home office"],
     "also": [ORGANIZE],
     "not": ["digital", "files", "computer", "folders", "documents", "email", "standing desk*", "buy", "ergonomic*",
             "posture", "back pain", "chair", "monitor height", "school desk*", "kid*", "child*", "classroom",
             "front desk", "help desk", "cable*", "cord*", "wires", "decor*", "plants", "lighting", "paint*",
             "small apartment", "productiv*", "work from home tips"],
     "answers": ["Clear everything off, then put back only what you use every day: the computer, a lamp, one pen cup "
                 "and a notepad. Give papers a single inbox tray and a vertical file sorter, use drawer dividers for "
                 "small supplies, and get cables off the floor with a tray under the desk. A two-minute clear-off at "
                 "the end of each day stops it from piling up again."]},

    {"id": "home.space.cables",
     "any": ["cable", "cables", "cord", "cords", "wires", "cable management", "cord management", "chargers"],
     "also": [["mess", "messy", "tangle*", "tidy", "organiz*", "organis*", "hide", "hiding", "manage", "clutter*",
               "neat", "everywhere", "under my desk", "behind my tv", "behind the tv", "out of sight", "conceal"]],
     "not": ["extension cord*", "safe", "safety", "fire", "hdmi", "usb c", "buy", "cable tv", "cable bill",
             "cable company", "cable provider", "cancel cable", "cut the cord", "cord cutting", "umbilical cord",
             "spinal cord", "vocal cord*", "cord blood", "jump rope", "blind cord*", "window cord*"],
     "answers": ["Mount a cable tray or basket under the desk and screw a power strip to its underside so plugs stay "
                 "off the floor, then bundle each run with Velcro ties and feed visible cords through a cable sleeve "
                 "or a raceway along the wall or desk leg. Adhesive cable clips stop chargers sliding off the edge, "
                 "and tagging each plug with a bread-bag clip saves guessing later."]},

    {"id": "home.space.photo_library",
     "any": ["photos", "pictures", "photo library", "photo collection", "digital photos", "phone photos",
             "camera roll"],
     "also": [["organiz*", "organis*", "sort*", "too many", "thousands", "declutter*", "manage", "store", "storing",
               "back up", "backup", "keep track", "mess"]],
     "not": ["print*", "frame*", "take better", "editing", "edit", "instagram", "selfie*", "wall", "display",
             "gallery wall", "kid*", "school", "profile", "dating", "scan*", "old photos", "photo albums",
             "family photos", "wedding"],
     "answers": ["Pick one home for every photo, like Google Photos, iCloud Photos or Amazon Photos, and turn on "
                 "auto-upload from every phone. Delete duplicates, blurry shots and screenshots in short sessions "
                 "(both Google and Apple suggest them for you), then group the keepers into albums by year and event. "
                 "Back the library up to an external drive as well, so you have three copies on two kinds of storage "
                 "with one kept off-site."]},

    {"id": "home.space.fridge",
     "any": ["fridge", "refrigerator"],
     "also": [["organiz*", "organis*", "arrange", "arranging", "where to put", "where should i put", "what goes where",
               "which shelf", "layout", "store food", "storing food", "messy", "tidy", "clutter*", "set up"]],
     "not": ["noise*", "smell*", "clean*", "temperature", "buy", "types", "magnet*", "repair", "broken", "leak*",
             "ice maker", "freezer burn", "office fridge", "work fridge", "shared fridge"],
     "answers": ["Keep leftovers, drinks and ready-to-eat food on the top shelves, dairy and eggs in the middle, and "
                 "raw meat and fish on the bottom shelf in a tray so nothing drips onto other food. Use the drawers "
                 "for produce, fruit apart from vegetables, and the door for condiments and juice rather than milk, "
                 "since it's the warmest spot. Clear bins and an 'eat first' basket at the front cut down on waste."]},

    {"id": "home.space.small_bathroom",
     "any": ["bathroom", "bathrooms"],
     "also": [["organiz*", "organis*", "storage", "declutter*", "tidy", "clutter*", "no room", "more space",
               "store my", "store things", "store stuff"]],
     "not": ["clean*", "mold*", "mould*", "remodel*", "renovat*", "paint*", "tile*", "toddler*", "baby", "kid*",
             "child*", "decor*", "fan", "smell*", "under the sink", "under sink", "bigger", "look bigger", "makeup",
             "medicine*", "medication*"],
     "answers": ["Go vertical: an over-the-toilet shelf, floating shelves or a tall narrow cabinet, hooks or a towel "
                 "bar on the back of the door, and a hanging caddy in the shower for bottles. Inside the vanity, use "
                 "clear stackable bins or a two-tier sliding organizer, and keep only daily things on the counter, "
                 "corralled in one tray. Clear out expired products and hotel minis twice a year."]},

    {"id": "home.space.shoes",
     "any": ["shoes", "shoe", "sneakers", "boots"],
     "also": [["store", "storing", "storage", "organiz*", "organis*", "too many", "pile*", "everywhere", "clutter*",
               "rack*", "where to keep", "keep them", "space"]],
     "not": ["smell*", "stink*", "clean*", "wash*", "buy", "running", "hiking", "fit", "size", "wear", "dress",
             "outfit*", "wedding", "comfortable", "dog*", "puppy", "chew*", "front door", "entryway", "by the door",
             "polish", "waterproof", "work", "store bought", "shoe store*", "space boots", "astronaut*"],
     "answers": ["Keep only the pairs you wear this season near the door, on a slim rack or a bench with cubbies, and "
                 "move the rest to the closet. Over-the-door pocket organizers hold a dozen pairs flat, stackable "
                 "clear boxes or shelf risers double the closet floor, and tall boots stand up with boot shapers or "
                 "hang from clip hangers. Lidded under-bed bins work for off-season pairs."]},

    {"id": "home.space.bedroom",
     "any": ["bedroom", "bedrooms", "my room", "bed room"],
     "also": [["organiz*", "organis*", "declutter*", "tidy", "messy", "clutter*", "cluttered", "clean up",
               "more storage", "storage"]],
     "not": ["kid*", "child*", "son", "daughter", "teen*", "toddler*", "nursery", "baby", "toys", "closet*", "decor*",
             "paint*", "color*", "colour*", "cozy", "cozier", "relax*", "sleep*", "bigger", "layout", "arrange",
             "feng shui", "guest*", "roommate*", "partner", "husband", "wife"],
     "answers": ["Start with the surfaces you see from bed: clear the nightstand down to a lamp, a book and a charger, "
                 "then deal with the chair everything lands on by hanging or folding it all. Next, sort the dresser "
                 "into keep, donate and toss, and add under-bed bins for off-season clothes and spare bedding. A "
                 "hamper and a small tray for keys and jewelry stop the piles from coming back."]},

    {"id": "home.space.paperless",
     "any": ["paperless", "go digital", "going digital", "digitize my papers", "digitize my documents",
             "digitise my papers", "digitise my documents", "scan my documents", "scan my papers",
             "scanning my documents", "scanning documents", "less paper", "less paperwork"],
     "not": ["school", "class", "classroom", "office", "company", "business", "work", "photos", "pictures",
             "art", "book*", "kindle"],
     "answers": ["Switch bills, bank statements and pay stubs to e-statements first, so less paper arrives. Then scan "
                 "what you need to keep with a phone app like Adobe Scan or Genius Scan into cloud folders by "
                 "category and year, and shred anything with personal details. Keep the originals of birth "
                 "certificates, passports, deeds, car titles and wills in a fireproof box, since those still need "
                 "paper."]},

    {"id": "home.space.laundry_room",
     "any": ["laundry room*", "laundry area", "laundry closet", "utility room*", "laundry space"],
     "also": [["organiz*", "organis*", "storage", "store", "declutter*", "tidy", "clutter*", "space", "shelves",
               "set up", "small"]],
     "not": ["paint*", "remodel*", "smell*", "musty", "flood*", "dryer vent*", "mold", "mould"],
     "answers": ["Put a shelf or cabinet above the washer and dryer for detergent and supplies, keep a three-bin "
                 "hamper for lights, darks and delicates, and slide a rolling cart into the gap beside the machines. "
                 "A fold-down drying rack or a tension rod gives you somewhere to hang clothes, a small bin by the "
                 "dryer catches lint, and a tray on top of the machines holds stain sprays."]},
]
