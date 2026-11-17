"""Shoes and clothes for getting around: driving shoes (and whether heels, flip-flops or bare feet are okay),
socks for a long flight, and shoes and shorts for cycling. The style lists in pybot/knowledge/lists/fashion.py step aside
for these asks, since "What shoes are best for driving?" is about pedals and grip, not what is in style."""

from ._shared import has

_DRIVING = ("The best driving shoes have thin, flexible soles with good grip, like sneakers, flats or driving "
            "moccasins, so you can feel the pedals. High heels, platforms, flip-flops and heavy boots can slip or catch "
            "under a pedal, so keep a pair of flats in the car to change into.")
_HEELS = ("It's legal, but not a great idea: high heels can catch on the floor mat or slip off the pedal and make "
          "smooth braking harder. Keep a pair of flats or sneakers in the car and change before you drive.")
_FLIP_FLOPS = ("It's not the safest choice: flip-flops and loose sandals can slip off or wedge under a pedal, though "
               "it's legal in most places, including the US and the UK. Shoes with a back and a thin, grippy sole, "
               "like sneakers or flats, are safer.")
_BAREFOOT = ("Driving barefoot is legal in every US state and in the UK, but it isn't recommended: you have less grip "
             "and protection, and in the UK it can count as careless driving if it affects your control. Thin-soled "
             "sneakers or flats are the safer choice.")


def _driving(turn, ctx):
    if has(turn, ["barefoot", "bare", "socks"]):
        return _BAREFOOT
    if has(turn, ["heels", "heel", "stilettos", "platforms", "wedges"]):
        return _HEELS
    if has(turn, ["flip", "flipflops", "sandals", "slides", "crocs", "slippers"]):
        return _FLIP_FLOPS
    return _DRIVING


_SOCKS = ("a snug knee-high pair of about 15 to 20 mmHg keeps blood moving, cuts ankle swelling and lowers the risk "
          "of clots on flights over four hours. Put them on before you board, and walk the aisle and flex your ankles "
          "every hour or so.")


def _flight_socks(turn, ctx):
    if turn.qtype == "yesno":
        return "Yes, compression socks are worth it, especially on long flights: " + _SOCKS
    return "Compression socks are the best choice for a long flight: " + _SOCKS


ENTRIES = [
    {"id": "fashion.gear.driving_shoes",
     "ask": "",
     "any": ["drive", "driving", "drives"],
     "also": [["shoe", "shoes", "heels", "high heels", "stilettos", "flip flops", "flipflops", "sandals", "slides",
               "barefoot", "bare feet", "boots", "slippers", "footwear", "crocs", "platforms", "wedges"]],
     "not": ["test drive", "hard drive", "flash drive", "usb", "golf", "drive me", "drives me", "driveway",
             "store", "shop", "buy", "rack", "closet", "donat*", "charit*", "fundrais*", "collect*", "organiz*",
             "shoe drive", "coat drive", "clothing drive", "clothes drive", "sock drive", "drive thru",
             "drive through", "uber", "lyft", "delivery"],
     "weight": 0.2,
     "answers": [_driving]},

    {"id": "fashion.gear.flight_socks",
     "ask": "",
     "any": ["sock", "socks", "compression socks", "compression stockings", "flight socks", "support socks"],
     "also": [["flight", "flights", "flying", "fly", "plane", "airplane", "aeroplane", "long haul", "layover"]],
     "not": ["sock puppet*", "fly fishing", "kite*", "drone*", "pack", "packing"],
     "weight": 0.2,
     "answers": [_flight_socks]},

    {"id": "fashion.gear.bike_shoes",
     "ask": "",
     "any": ["shoe", "shoes", "sneakers", "footwear", "cycling shoes", "bike shoes", "clipless", "cleats"],
     "also": [["cycling", "cyclist", "cyclists", "bike", "biking", "bicycle", "bicycling", "spin class",
               "spin classes", "peloton"]],
     "not": ["motorcycle*", "motorbike*", "dirt bike*", "soccer", "football", "golf", "baseball", "running",
             "hiking", "brand*"],
     "weight": 0.2,
     "answers": ["Flat sneakers with a stiff, grippy rubber sole work well for casual rides and commuting; for longer "
                 "or faster rides, cycling shoes with cleats that clip into the pedals transfer more power. Skip loose "
                 "sandals, flip-flops and heels, which can slip off the pedals."]},

    {"id": "fashion.gear.cycling_shorts",
     "ask": "",
     "any": ["shorts", "bib shorts", "chamois", "padded shorts", "bike shorts", "cycling shorts"],
     "also": [["cycling", "cyclist", "cyclists", "bike", "biking", "bicycle", "bicycling", "ride", "rides",
               "riding", "spin class", "spin classes", "peloton"]],
     "not": ["motorcycle*", "motorbike*", "dirt bike*", "horse*", "youtube", "video*",
             # "What bike shorts are trendy?" is athleisure (pybot/trends/fashion_occasions.py)
             "trend*", "in style", "in fashion", "fashionable", "stylish", "outfit*"],
     "weight": 0.2,
     "answers": ["Padded cycling shorts with a chamois are best for any ride over half an hour: Lycra bib shorts for "
                 "road riding, or baggy mountain-bike shorts with a padded liner for trails and commuting. Wear them "
                 "without underwear to avoid chafing, and add chamois cream for long rides."]},
]
