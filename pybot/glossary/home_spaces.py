"""Rooms and spaces in a house: what each one is, what it holds, and the one tip that makes it
work. Names that mean something else outside a house (den, loft, nursery, pantry, shed, the UK
Home Office) are left out on purpose. Organizing a space is the knowledge rows in
knowledge/home/organizing.py and spaces.py."""

TERMS = [
    {"term": "laundry room", "aka": ["laundry area", "laundry rooms"], "no_plural": True,
     "def": "A laundry room is the space where you wash, dry and fold clothes, usually with a washer and dryer, often a "
            "utility sink, and shelves or cabinets for detergent and supplies. A shelf above the machines, a sorting "
            "hamper and a fold-down drying rack make even a small one work well."},
    {"term": "mudroom", "aka": ["mud room", "mudrooms", "mud rooms"], "no_plural": True,
     "def": "A mudroom is a small room or entry area, usually by the back or garage door, where you take off muddy "
            "shoes, coats and bags before coming into the house. Hooks, a bench with cubbies, a boot tray and a "
            "washable floor are the basics.",
     "use": "A mudroom is used to catch the mess at the door: shoes, boots, coats, bags, umbrellas and dog leashes "
            "stay there, on hooks, a bench and a boot tray, instead of spreading through the house."},
    {"term": "utility room", "aka": ["utility rooms"], "no_plural": True,
     "def": "A utility room is a working space for household equipment like the water heater, furnace, washer and "
            "dryer, often with a sink and storage for cleaning supplies and tools. Keep the area around the "
            "appliances clear for safety and servicing.",
     "use": "A utility room is used to house the water heater, furnace or boiler and laundry machines, plus "
            "cleaning supplies, tools and bulky household stores, keeping noise and mess out of the living space."},
    {"term": "foyer", "aka": ["entrance hall", "entry hall", "foyers"], "no_plural": True,
     "def": "A foyer is the entrance hall just inside the front door, where people come in and drop keys, coats and "
            "shoes. A small table or wall shelf, hooks or a closet, a mirror and a washable rug keep it welcoming "
            "and uncluttered."},
    {"term": "family room", "aka": ["family rooms"], "no_plural": True,
     "def": "A family room is a casual living space for everyday relaxing, TV, games and time together, often open to "
            "the kitchen, as opposed to a more formal living room kept for guests. Durable fabrics, plenty of seating "
            "and storage for games and remotes suit it."},
    {"term": "great room", "aka": ["great rooms"], "no_plural": True,
     "def": "A great room is one large open space that combines the living room, the dining area and often the "
            "kitchen, usually with a high ceiling, in place of separate formal rooms. Rugs and furniture groupings "
            "divide it into zones."},
    {"term": "bonus room", "aka": ["bonus rooms", "flex room"], "no_plural": True,
     "def": "A bonus room is an extra room that doesn't fit a standard label, often over a garage or in a finished "
            "attic or basement, used as a playroom, office, gym or guest space. Listings usually don't count it as a "
            "bedroom, since it may lack a closet or an escape window.",
     "use": "A bonus room is used for whatever a household needs most: a playroom, a home office, a home gym, a "
            "media room, a craft room or a spare room for guests."},
    {"term": "crawl space", "aka": ["crawlspace", "crawl spaces", "crawlspaces"], "no_plural": True,
     "def": "A crawl space is the shallow gap, usually 45 cm to 1 meter (1.5 to 3 feet) high, between the ground and "
            "the first floor of a house without a full basement, giving access to plumbing, wiring and ducts. A "
            "vapor barrier and good drainage keep it dry and free of mold."},
    {"term": "attic", "aka": ["attics", "loft space", "roof space"], "no_plural": True,
     "def": "An attic is the space just under the roof of a house, often used for storage. Good insulation there "
            "(about R-38 to R-60 in cold climates) and steady ventilation keep the house comfortable and cut energy "
            "bills, and anything stored in it has to cope with heat and cold."},
    {"term": "basement", "aka": ["basements", "cellar", "cellars"], "no_plural": True,
     "def": "A basement is a floor of a house partly or fully below ground, used for storage, laundry, utilities or, "
            "once finished, extra living space. Working gutters, a sump pump where needed and a dehumidifier set "
            "around 50% keep it dry and free of musty smells."},
    {"term": "sunroom", "aka": ["sun room", "sunrooms", "sun porch", "sunporch", "florida room", "solarium"],
     "no_plural": True,
     "def": "A sunroom is a room walled with large windows, sometimes with a glass roof, built to let in lots of "
            "daylight while you stay sheltered, and used for plants, reading or relaxing. Low-E glass and blinds "
            "keep it from overheating in summer."},
    {"term": "breakfast nook", "aka": ["breakfast nooks", "kitchen nook", "breakfast corner"], "no_plural": True,
     "def": "A breakfast nook is a small, cozy eating spot in or beside the kitchen, often a built-in bench or booth "
            "by a window with a small table, used for quick everyday meals instead of the dining room."},
    {"term": "walk in closet", "aka": ["walk in closets", "walk in wardrobe", "walk in wardrobes"], "no_plural": True,
     "def": "A walk-in closet is a closet big enough to step into, with hanging rods, shelves and sometimes drawers "
            "along the walls, usually off the main bedroom. Double hanging rods and shelf dividers make the most of "
            "its space."},
    {"term": "linen closet", "aka": ["linen closets", "linen cupboard", "airing cupboard"], "no_plural": True,
     "def": "A linen closet is a narrow closet with shelves, usually near the bedrooms or bathroom, for sheets, towels "
            "and spare bedding. Folding each sheet set inside one of its pillowcases keeps it tidy."},
    {"term": "powder room", "aka": ["powder rooms", "guest toilet", "downstairs toilet"], "no_plural": True,
     "def": "A powder room is a small bathroom with just a toilet and a sink, usually on the main floor near the "
            "living areas so guests don't have to use the private bathrooms. A mirror, a hand towel and good "
            "lighting are all it needs."},
    {"term": "en suite", "aka": ["ensuite", "en suite bathroom", "ensuite bathroom", "en suite bath"], "no_plural": True,
     "def": "An en suite is a bathroom attached directly to a bedroom and entered from it rather than from a hallway, "
            "usually off the main bedroom. In a listing, an en suite bedroom has its own private bathroom."},
    {"term": "half bath", "aka": ["half bathroom", "half baths", "half bathrooms"], "no_plural": True,
     "def": "A half bath has a toilet and a sink but no shower or tub; a three-quarter bath adds a shower, and a full "
            "bath has a toilet, sink and tub or shower. So 2.5 baths in a listing means two full bathrooms and one "
            "half bath."},
    {"term": "storage unit", "aka": ["storage units", "self storage unit", "self storage", "storage locker"],
     "no_plural": True,
     "def": "A storage unit is a rented, lockable space at a self-storage facility for belongings that don't fit at "
            "home, from small lockers to garage-size rooms, usually rented month to month. Climate-controlled units "
            "protect furniture, electronics and photos from heat and damp."},
]
