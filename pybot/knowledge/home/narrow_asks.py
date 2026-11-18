"""Narrow asks inside common home topics (task #588), each keyed on what the ask names rather than its
context: a small or shared closet, clothes with no closet or dresser, how high to hang art, roller lap
marks, rain-soaked outdoor cushions, checking an old water heater, a steamy bathroom, Christmas decor in a
tiny place, replacing an old working appliance to save energy, and whether DIY tiling really saves money."""

_CLOSET_NOT = ["pantry", "linen closet", "coat closet", "capsule", "outfit*", "what to wear", "style", "smell*", "musty",
               "damp", "mold", "mould", "moth*", "build a", "basics", "essentials", "door", "doors", "paint*", "install*",
               "come out of the closet", "coming out"]

_ART = ["canvas", "canvases", "print", "prints", "art", "artwork", "painting", "paintings", "picture", "pictures",
        "photo", "photos", "frame", "frames", "framed", "poster", "posters", "wall art", "tapestry", "gallery wall",
        "mirror", "mirrors"]

_FRIDGE = ("Usually, if it's 15 or more years old: fridges and freezers of that age often draw about twice the "
           "power of a current Energy Star model, which can mean $100 or more a year off the bill, so a new one earns "
           "back its price in 5 to 10 years. A plug-in power meter left on it for a week shows what yours really "
           "uses, and many utilities offer rebates and haul the old one away free.")
_WASHER = ("On energy alone, usually not while it still works: a new Energy Star washer or dishwasher saves maybe $20 to "
           "$50 a year, mostly on hot water, so it takes many years to pay back. Replace it when it needs a big repair, "
           "and meanwhile wash in cold water and run full loads, which saves more than the upgrade would.")
_DRYER = ("A heat pump dryer uses about half the energy of a standard one, but at $1,000 or more it takes years to pay "
          "back, so it makes most sense when your old dryer dies or you run a lot of loads. Until then, clean the lint "
          "filter every load and the vent once a year, which keeps any dryer efficient.")
_AC = ("If it's 15 or more years old, often yes: a modern unit uses 30 to 50% less electricity, and older ones that "
       "run on R-22 refrigerant are expensive to recharge. A newer unit that still cools well is better served by a "
       "tune-up, a clean filter and a clear space around the outdoor unit.")


def _replace_for_energy(turn, ctx):
    """The payback of replacing a working appliance to cut the bill depends on which appliance it is."""
    words = set(turn.text.split())
    if words & {"fridge", "refrigerator", "freezer"}:
        return _FRIDGE
    if "dryer" in words:
        return _DRYER
    if words & {"washer", "washing", "dishwasher"}:
        return _WASHER
    if "air conditioner" in turn.text or "ac" in words:
        return _AC
    return _FRIDGE


ENTRIES = [
    {"id": "home.organize.small_closet",
     "any": ["closet", "closets", "closet space"],
     "also": [["tiny", "small", "cramped", "crammed", "share", "sharing", "shared", "fit", "fitting", "no room",
               "not enough room", "not enough space", "more space", "more room", "maximize", "maximise", "squeeze",
               "double the space", "overstuffed", "stuffed", "make room", "room for"]],
     "not": _CLOSET_NOT,
     "weight": 0.05,
     "ask": "Is it a reach-in closet or a walk-in?",
     "answers": ["Make the hanging space work twice: hang a second rod under the existing one (hook-on rods need no "
                 "tools) for shirts and folded trousers, and swap bulky hangers for thin flocked ones, which free up "
                 "about half the width. Give each person a side, stack fabric cubbies or shelf dividers for folded "
                 "things, hang shoes on the back of the door, and keep out-of-season clothes in boxes under the bed."]},
    {"id": "home.organize.clothes_no_closet",
     "any": ["no closet", "zero closet", "without a closet", "closet space", "no dresser", "without a dresser",
             "without buying a dresser", "without a big dresser", "without buying a big dresser", "no wardrobe",
             "without a wardrobe", "nowhere to put", "piling up", "piled up", "on a chair", "on the chair"],
     "also": [["clothes", "clothing", "outfits", "shirts", "jeans", "sweaters", "garments", "laundry"]],
     "not": ["car", "office", "dirty laundry", "wash*", "fold laundry", "folding laundry", "outfit idea*"],
     "weight": 0.2,
     "ask": "",
     "answers": ["A freestanding clothes rail on wheels works as a closet anywhere, and a cover keeps the dust off. "
                 "Shallow boxes that slide under the bed take folded and out-of-season clothes, hooks or a rack hung "
                 "over a door handle jackets and bags, and file-folding T-shirts and jeans so they stand on edge in a "
                 "drawer or cube lets you see everything at once."]},
    {"id": "home.decor.art_height",
     "any": ["how high", "what height", "how far above", "how much space above", "how much room above", "how low",
             "eye level", "inches above", "cm above"],
     "also": [_ART, ["hang", "hanging", "hung", "mount", "mounting", "put it up", "put them up", "above my couch",
                     "above the couch", "above my sofa", "above the sofa", "above my bed", "above the bed"]],
     "not": ["curtain*", "drape*", "blind*", "rod", "rods", "tv", "television", "shelf", "shelves", "light", "lights",
             "lamp*", "pendant*", "chandelier*", "sconce*", "fan", "hammock", "swing", "plant*", "hook for",
             "towel*", "basketball", "hoop", "dartboard", "projector", "screen"],
     "answers": ["Hang it so the middle of the piece sits 145 to 150 cm (57 to 60 inches) up, roughly eye level, which "
                 "is what galleries use. Over a sofa or bed, leave a gap of 20 to 25 cm (8 to 10 inches) between the "
                 "frame and the furniture, and pick a piece around two-thirds as wide as the sofa so it looks "
                 "anchored. Mark the spot with painter's tape before you drill."]},
    {"id": "home.paint.lap_marks",
     "any": ["lap mark*", "roller mark*", "roller line*", "roller stroke*", "streak*", "stripes", "striped",
             "visible lines", "lines", "patchy", "blotchy", "uneven", "flashing", "overlap*", "brush marks",
             "brush strokes", "see the marks"],
     "also": [["paint", "painted", "painting", "repaint*", "roller", "rolling", "primer", "coat", "coats",
               "second coat"]],
     "not": ["window*", "glass", "mirror*", "car", "hair", "nail*", "makeup", "foundation", "canvas", "watercolor*",
             "acrylic*", "tan", "tanning", "stain", "staining", "stained", "deck", "fence", "floor", "floors", "cabinet*",
             "furniture", "dresser", "screen", "printer", "clean*", "wash*", "wipe*", "nails", "sky",
             "parking", "lines on the", "road"],
     "answers": ["Those stripes are lap marks: the roller went over paint that had already started to dry. Always roll "
                 "into paint that is still wet, finishing one floor-to-ceiling strip of wall before moving on, reload "
                 "often so the roller never runs dry, and never stop halfway across a wall. Once it's dry, one more "
                 "full coat done that way hides the lines you have now."]},
    {"id": "home.furniture.outdoor_cushions",
     "any": ["cushion", "cushions", "seat pads", "seat cushions"],
     "also": [["outdoor", "outside", "outdoors", "patio", "deck", "porch", "balcony", "garden", "yard", "backyard",
               "poolside", "lounger", "loungers", "rain", "rains", "raining"],
              ["rain", "rains", "raining", "rained", "wet", "soaked", "soggy", "waterproof*", "damp", "mold*",
               "mildew*", "store", "storing", "storage", "protect*", "dry", "drying", "faded", "fading", "fade",
               "winter*", "last longer", "ruined", "cover*"]],
     "not": ["car", "couch", "sofa", "pillow fight", "chair cushion for my back", "office"],
     "weight": 0.1,  # above home_projects' room goals (0.74): "deck cushions ... store them" is not a bigger deck
     "answers": ["A lidded, waterproof storage bench is the easiest home for them, or carry them into the garage or "
                 "shed whenever rain is due and for the winter, and stand wet ones on their edge in the sun so they "
                 "drain and dry before mildew sets in. A spray-on fabric protector such as Scotchgard Outdoor, "
                 "reapplied each spring, makes rain bead off, and replacement covers in solution-dyed acrylic such as "
                 "Sunbrella hold up best."]},
    {"id": "home.plumbing.water_heater_check",
     "any": ["water heater", "water heaters", "hot water heater", "hot water tank", "water tank"],
     "also": [["safe", "safety", "unsafe", "dangerous", "danger", "check", "checking", "inspect", "inspection",
               "attention", "worried", "worry", "warning sign*", "tell if", "explode*", "condition", "good shape",
               "look for"]],
     "not": ["temperature", "how hot", "degrees", "scald*", "baby", "bath", "leak*", "leaking", "noise*", "noisy",
             "popping", "rumbling", "banging", "tankless or", "or tankless", "buy", "size", "gallon*", "price",
             "how long", "lifespan", "last"],
     "answers": ["Check the tank and the floor under it: rust streaks, a wet base or rusty-looking hot water mean it's "
                 "wearing out. Lift the lever on the temperature-pressure relief valve for a second; water should rush "
                 "into the pipe and stop when you let go. The label shows its age, and tanks last about 8 to 12 years. "
                 "Keep paint and gasoline away from a gas unit, make sure its vent pipe is intact, and set it to about "
                 "49 C (120 F)."]},
    {"id": "home.mold.bathroom_moisture",
     "any": ["moisture", "humid", "humidity", "steam", "steamy", "steams up", "fogs up", "fog up", "fogged up",
             "fogging up", "condensation", "damp", "dampness"],
     "also": [["bathroom", "bathrooms", "shower", "showers", "showering", "ensuite"]],
     "not": ["why does", "why do", "why is", "skin", "hair", "towel*", "steam clean*", "steam mop", "steam room",
             "sauna", "basement", "car", "steamer"],
     "weight": 0.2,
     "answers": ["Switch the fan on before you start the shower and leave it running 20 to 30 minutes afterward, or "
                 "open the window, and leave the door open so the steam clears. If the fan can't hold a sheet of "
                 "toilet paper, it's too weak or the duct is blocked. Kill the mildew with a vinegar spray or 1 part "
                 "bleach to 10 parts water (never both), and once it's dry, paint the ceiling with a mildew-resistant "
                 "bathroom paint."]},
    {"id": "home.furnish.christmas_small_space",
     "any": ["christmas", "xmas", "for christmas", "for the holidays", "holiday season", "festive"],
     "also": [["decorat*", "decor", "cozy", "cosy", "festive", "tree", "deck the halls"],
              ["tiny", "small apartment", "small space", "small home", "small house", "small room",
               "small living room", "small place", "small flat", "studio", "dorm", "limited space", "not much space",
               "not much room", "no space", "no room", "clutter*", "crowded", "cramped", "without taking up"]],
     "not": ["cookie*", "cake*", "dinner", "menu", "gift*", "present*", "sweater*", "outfit*", "nails", "office",
             "classroom", "take down", "taking down", "store", "storing", "put away", "party", "song*", "movie*"],
     "answers": ["Go vertical and keep the floor clear: a small tree on a side table or a slim pencil tree in a "
                 "corner, a strand of warm white lights draped over a window frame or bookshelf, and a wreath hung on "
                 "the front door. Stick to two colors so it feels calm rather than busy, swap your everyday cushions "
                 "and throw for festive ones instead of adding more things, and let a pine or cinnamon candle do the "
                 "rest."]},
    {"id": "home.appliance.replace_for_efficiency",
     "any": ["worth replacing", "worth it to replace", "worth upgrading", "replace it", "replacing it", "upgrade",
             "upgrading", "a new one", "newer one", "newer model", "new model", "energy star"],
     "also": [["fridge", "refrigerator", "freezer", "washer", "washing machine", "dryer", "dishwasher",
               "air conditioner", "ac unit", "appliance", "appliances"],
              ["electric bill", "electricity bill", "energy bill", "power bill", "utility bill*", "bill", "bills",
               "energy", "electricity", "efficien*", "save money", "pay for itself", "pays for itself", "savings",
               "running cost*"]],
     "not": ["repair", "repairs", "fix", "fixing", "broken", "broke", "stopped working", "not working", "phone", "car",
             "laptop", "computer"],
     "ask": "",
     "answers": [_replace_for_energy]},
    {"id": "home.improve.tile_diy_cost",
     "any": ["cheaper", "save money", "saves money", "save", "worth it", "cost", "costs", "money", "budget"],
     "also": [["diy", "myself", "do it myself", "do it yourself", "ourselves", "on my own", "by myself"],
              ["tile", "tiles", "tiling", "retile", "retiling", "backsplash"]],
     "not": ["car", "roof", "electrical", "wiring"],
     "ask": "",
     "answers": ["Usually, yes: labor is often half or more of a tiler's price, so even after renting a wet saw (about "
                 "$50 to $60 a day), buying thinset, spacers and a notched trowel, and ordering 10 to 15% more tile "
                 "than the floor needs to cover broken and badly cut pieces, you'll save a few hundred dollars on a "
                 "small bathroom. The savings vanish if the subfloor turns out rotten or uneven, so get one quote "
                 "first to know what you're saving."]},
]
