"""Photography sub-asks past the first steps: nerves about street photography, photographing the night
sky, cluttered or boring compositions, and buying a used camera or lens. General photo tips, subjects
and gear picks are hobby_talk's (skills.py, gear.py) and the devices module's."""

_PHOTOS = ["photo", "photos", "photograph*", "picture", "pictures", "pics", "shots", "shot", "images", "snaps",
           "camera", "cameras", "shoot", "shooting"]

ENTRIES = [
    {"id": "hobbies.photo.street_nerves",
     "any": ["street photo*", "street shoot*", "street pictures", "photograph* strangers", "photo* of strangers",
             "pictures of strangers", "shoot* strangers", "photo* of people in public", "pictures of people in public",
             "strangers", "candid photo*", "candid shots", "candids", "people on the street"],
     "also": [["awkward", "shy", "nervous", "scared", "afraid", "uncomfortable", "anxious", "anxiety", "rude",
               "intimidat*", "confiden*", "creepy", "weird", "fear*", "permission", "consent", "allowed", "legal",
               "embarrass*", "self conscious", "get over", "overcome", "notice*", "angry", "mad", "react*",
               "ask them", "asking"]],
     "not": ["selfie*", "dating", "date", "talk to strangers", "talking to strangers", "make friends", "kid", "kids",
             "child", "children", "my son", "my daughter", "stranger danger"],
     "answers": ["Start somewhere busy, like a market, festival or downtown street, where cameras are normal and "
                 "nobody looks twice. Pick a good backdrop and wait for people to walk into the frame, shoot wide "
                 "scenes or people from behind at first, and keep a small camera or your phone at chest height. If "
                 "someone notices, smile, nod or show them the shot; most people don't mind, and deleting it when "
                 "asked keeps things friendly."],
     "ask": "",
     "weight": 0.15},
    {"id": "hobbies.photo.night_sky",
     "any": ["night sky", "stars", "starry sky", "milky way", "astrophotograph*", "astro photo*", "star photo*",
             "northern lights", "aurora", "auroras", "meteor shower*", "star trails", "constellations"],
     "also": [_PHOTOS + ["capture", "photograph", "astrophotograph*"]],
     "not": ["shooting star*", "movie stars", "rock stars", "film stars", "star sign*", "zodiac", "horoscope*", "review*", "rating*",
             "five stars", "5 stars", "hotel*", "restaurant*", "telescope*", "moon", "sun", "eclipse*",
             "tattoo*", "paint*", "draw*"],
     "answers": ["Put the camera on a sturdy tripod with a wide lens at its widest aperture (around 14 to 24 mm at "
                 "f/2.8 is ideal), ISO 1600 to 3200 and a 15 to 25 second exposure, short enough that the stars "
                 "stay sharp points. Focus manually on a bright star in zoomed live view and use a 2-second timer "
                 "so pressing the button doesn't shake it. Go somewhere dark, far from city lights, near a new "
                 "moon; on a phone, use night mode with the phone propped still."],
     "ask": "",
     "weight": 0.15},
    {"id": "hobbies.photo.composition",
     "any": ["composition", "compositions", "compose", "composing", "cluttered", "clutter", "too busy",
             "busy background*", "messy background*", "distracting background*", "background clutter",
             "framing", "frame my shots", "frame my photos", "frame a shot", "look boring", "looks boring",
             "look flat", "looks flat", "more interesting", "look professional", "look more professional",
             "look amateur*", "snapshots", "rule of thirds", "leading lines"],
     "also": [["photo", "photos", "photograph*", "picture", "pictures", "pics", "shots", "images", "snapshots",
               "camera", "instagram"]],
     "not": ["music", "song*", "essay*", "writing", "write", "poem*", "room", "rooms", "house", "desk", "closet",
             "garage", "kitchen", "decluttering", "declutter*", "storage", "organiz*", "backup*", "back up",
             "phone storage", "outfit*", "fashion", "clothes", "selfie*", "frame* for", "picture frame*",
             "photo frame*", "frames", "hang*", "wall"],
     "answers": ["Simplify: pick one clear subject and step closer until it fills most of the frame, then check the "
                 "edges and background and move a step or two to hide clutter. Put the subject off-center using "
                 "the rule of thirds, look for lines like roads, fences or rivers that lead to it, and try a lower "
                 "or higher angle than eye level. A wide aperture or portrait mode blurs a busy background."],
     "ask": "What do you like to photograph?",
     "weight": 0.1},
    {"id": "hobbies.photo.used_gear",
     "any": ["used camera*", "used lens*", "used dslr*", "used mirrorless", "used body", "used bodies",
             "second hand camera*", "second hand lens*", "secondhand camera*", "secondhand lens*",
             "pre owned camera*", "preowned camera*", "refurbished camera*", "refurbished lens*", "camera body",
             "camera bodies", "shutter count"],
     "also": [["used", "second hand", "secondhand", "pre owned", "preowned", "refurbished", "shutter count",
               "ebay", "marketplace", "craigslist"]],
     "not": ["sell", "selling", "sold", "trade in", "trade it in", "trading in", "phone*", "laptop*", "car", "cars",
             "toy camera*", "film camera*", "disposable"],
     "answers": ["Used cameras are a great way to save, since bodies and lenses last for years. Buy from a dealer "
                 "with a warranty and returns, like MPB, KEH or a local camera shop, check the shutter count "
                 "(under about 50,000 is low for most bodies), and look for scratches on the sensor and glass, "
                 "haze or fungus inside lenses and worn grips or battery doors. Test autofocus and every button "
                 "before you pay."],
     "ask": "",
     "weight": 0.1},
]
