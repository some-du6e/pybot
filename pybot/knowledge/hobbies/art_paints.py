"""Paint quality for hobby painters: student vs artist (professional) grade acrylics, watercolors, oils and
gouache, and whether upgrading is worth it. Which paints and supplies to start with is gear.py's."""

_PAINT = ["paint", "paints", "acrylic", "acrylics", "watercolor", "watercolors", "watercolour", "watercolours", "oils",
          "oil paint*", "gouache", "pigment*"]

ENTRIES = [
    {"id": "hobbies.paints.grade",
     "any": ["student grade", "student quality", "student paint*", "student acrylic*", "student watercolor*",
             "student watercolour*", "student oil*", "student brand*", "artist grade", "artist quality",
             "artists grade", "artist's grade", "professional grade", "professional quality", "professional paint*",
             "pro paint*", "pro grade", "expensive paint*", "cheap paint*", "cheaper paint*", "better paint*",
             "higher quality paint*", "high quality paint*", "quality paint*", "worth upgrading", "upgrade my paint*",
             "upgrading my paint*", "artist paint*", "artists paint*", "artist's paint*", "artist acrylic*",
             "artist watercolor*", "artist oil*", "professional acrylic*", "professional watercolor*",
             "professional oil*", "paying more for", "pay more for", "spend more on", "spending more on",
             "worth the extra"],
     "also": [_PAINT],
     "not": ["wall", "walls", "house", "room", "rooms", "ceiling*", "exterior", "interior", "primer", "car", "cars",
             "motor", "engine", "fence", "deck", "furniture", "cabinet*", "nail*", "face paint*", "spray paint*",
             "olive", "cooking", "frying", "massage", "essential", "hair", "skin", "beard", "bedroom", "bathroom",
             "kitchen", "garage", "door", "doors", "gallon*", "behr", "sherwin*", "benjamin moore", "valspar",
             "dulux", "class", "classes", "lessons", "course*"],
     "answers": ["Yes, once you're painting every week. Artist-grade paints pack in more pigment and less filler, so "
                 "they look more vivid, mix cleaner and cover in fewer coats, and each tube goes further. No need to "
                 "replace the whole set: swap the few colors you reach for most, like titanium white and a favorite "
                 "blue, and use up the student tubes on underpaintings and practice."],
     "ask": ""},
]
