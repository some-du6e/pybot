"""Organizing what organizing.py (#141) leaves out: cable clutter, a big photo library, going
paperless and a bedroom. Desks, fridges, bathrooms, shoes, laundry rooms, closets, garages, toys and
paperwork are rows in organizing.py, and digital files are the fallback row home.digital_files."""

ORGANIZE = ["organiz*", "organis*", "declutter*", "tidy", "tidier", "messy", "mess", "clutter*", "neat",
            "neater", "clean up", "set up", "sort out", "storage", "store"]

ENTRIES = [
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
]
