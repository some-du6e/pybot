"""How much paint and how long for painting a room (task #942), asked on its own or after a painting
how-to ("I'm painting my living room this weekend, any tips?" then "How much do I need?" or "How
long will it take?"), which the contextual layer reads with the earlier message in front. The
plain paint-amount ask that names the paint ("how much paint do I need?") stays with
home.improve.paint_quantity."""

PAINT = ["paint", "painting", "repaint", "repainting", "paint job"]
ROOM = ["room", "rooms", "living room", "bedroom", "bedrooms", "kitchen", "bathroom", "hallway", "hall", "walls",
        "wall", "ceiling", "ceilings", "nursery", "office", "lounge", "dining room", "den", "basement", "apartment",
        "house"]
NOT_ART = ["art", "canvas", "painting class", "acrylic paint*", "watercolor*", "watercolour*", "oil paint*", "model*",
           "miniature*", "car", "nail*", "face paint*", "body paint*", "mural", "kids craft*", "portrait",
           "landscape", "exterior", "outside of", "siding", "fence", "deck", "cabinets"]
NOT_MONEY = ["cost", "costs", "charge", "charges", "price", "prices", "pay", "spend", "budget", "expensive", "cheap",
             "quote", "painter charge", "afford"]

ENTRIES = [
    {"id": "home.paint.amount_for_room",
     "any": PAINT,
     "also": [["how much do i need", "how much will i need", "how much should i get", "how much should i buy",
               "how much to buy", "how much to get", "how much do we need", "how many do i need",
               "how many should i buy", "how much of it", "how many cans", "how many tins", "how many gallons",
               "how many liters", "how many litres", "how many quarts"], ROOM],
     "not": NOT_ART + NOT_MONEY,
     "weight": 0.15,
     "ask": "",
     "answers": ["For an average living room or bedroom, about 12 by 15 feet with 8-foot ceilings, plan on 2 to 3 "
                 "gallons for two coats on the walls, plus a quart for the trim; a gallon covers 350 to 400 square "
                 "feet. Add a gallon of primer if you're covering a dark color or bare drywall."]},

    {"id": "home.paint.time_for_room",
     "any": PAINT,
     "also": [["how long", "how many hours", "how many days", "how much time", "how quickly", "how fast", "take long",
               "takes long", "in a day", "in one day", "in a weekend"], ROOM],
     "not": NOT_ART + NOT_MONEY + ["dry", "dries", "drying", "cure", "curing", "smell", "fumes", "sleep", "last",
                                   "lasts", "between coats", "baby", "pregnan*"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Painting an average room takes one person about a day: 2 to 3 hours to move furniture, patch, tape "
                 "and cut in, then 2 to 3 hours per coat with 2 to 4 hours of drying between coats. A big living room, "
                 "high ceilings or a dark color change can push it into a second day."]},
]
