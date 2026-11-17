"""Bike-commute and walking asks the mode rows leave out (task #564): carrying a laptop, a car in
the bike lane, arriving sweaty with no shower, storing a bike in a small flat or outside over
winter, what a protected lane is, poles for Nordic walking, what to bring on a group or family
walk, and headphones on a night walk.

knowledge/vehicles/bikes.py answers repairs and choosing a bike; modes_micro.py answers bike
safety and rules."""

_BIKE = ["bike", "bikes", "bicycle", "bicycles", "biking", "cycling", "cycle", "cyclist", "ebike", "e bike",
         "bike to work", "ride to work", "ride in", "riding in", "cycle to work", "bike commute", "bike commuting"]
_SWEAT = ["sweat", "sweaty", "sweating", "no shower", "no showers", "without a shower", "freshen up", "smell", "smelly",
          "a mess", "drenched"]
_BIKE_NOUN = ["bike", "bikes", "bicycle", "bicycles", "ebike", "e bike", "e bikes", "ebikes"]

ENTRIES = [
    {"id": "transport.bike.carry_laptop",
     "any": ["laptop", "laptops", "work clothes", "change of clothes", "pannier", "panniers", "backpack", "carry",
             "carrying", "bag", "bags", "groceries"],
     "also": [_BIKE, ["laptop", "laptops", "work clothes", "change of clothes", "pannier", "panniers", "backpack",
                      "carry", "carrying", "bag", "bags", "groceries"]],
     "not": ["airplane", "plane", "flight", "carry on", "lock", "stolen", "theft", "bus", "train", "kid", "kids",
             "child", "baby", "dog", "carry my bike", "carry the bike", "carry a bike", "carrying my bike",
             "carry bikes", "bike rack for", "car rack", "on my car", "stairs"],
     "answers": ["A rear rack with a waterproof pannier is the comfiest way: it takes the weight off your back, so "
                 "you sweat less, and laptop panniers have a padded sleeve; any pannier works with a padded laptop "
                 "case inside. A backpack is fine for short rides if it has a ventilated back panel and a rain "
                 "cover, and roll your clothes so they don't crease."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.blocked_lane",
     "any": ["parked in the bike lane", "parked in bike lane", "parks in the bike lane", "blocking the bike lane",
             "blocks the bike lane", "blocked bike lane", "bike lane is blocked", "bike lanes are blocked",
             "in the bike lane", "in my bike lane", "double parked", "double parks", "delivery truck",
             "delivery trucks", "bike lane"],
     "also": [["parked", "parks", "parking", "block", "blocks", "blocking", "blocked", "double parked",
               "double parks", "delivery truck", "delivery trucks", "stopped", "car in", "cars in", "truck in"]],
     "not": ["ticket for", "fined", "electric scooter", "can i park", "allowed to park", "legal to park",
             "ok to park", "okay to park"],
     "answers": ["Slow down early, check over your shoulder, signal, and move into the traffic lane only when "
                 "there's a gap, passing wide enough to miss an opening door; if traffic's heavy, wait or walk past "
                 "on the sidewalk. It's illegal in most cities, so report repeat offenders to parking enforcement "
                 "through 311 or your city's app, with a photo."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.sweat_at_work",
     "any": _SWEAT + _BIKE,
     "also": [_SWEAT, _BIKE],
     "not": ["walk", "walking", "run", "running", "gym", "night sweats", "hot flash*", "toddler", "baby",
             "electric bike", "electric bikes", "e bike", "e bikes", "ebike", "ebikes", "good choice", "should i get",
             "should i buy", "worth buying"],
     "answers": ["Take the last ten minutes easy so you cool down before you arrive, wear a moisture-wicking top "
                 "and change at work, and carry your work clothes in a pannier so your back doesn't soak through. "
                 "Keep a kit at your desk with wipes or a damp washcloth, deodorant, a small towel and a spare "
                 "shirt; an e-bike cuts the sweat on hilly or hot commutes."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.small_space_storage",
     "any": ["studio", "small apartment", "tiny apartment", "small flat", "tiny flat", "small space", "tiny space",
             "no space", "no room", "no garage", "no balcony", "no storage", "apartment", "flat", "hallway",
             "store", "storing", "storage", "keep my bike", "keep a bike", "hang", "hanging"],
     "also": [_BIKE_NOUN,
              ["studio", "small apartment", "tiny apartment", "small flat", "tiny flat", "small space",
               "tiny space", "no space", "no room", "no garage", "no balcony", "no storage", "apartment",
               "hallway", "take up", "taking up", "floor space", "whole floor"],
              ["store", "storing", "storage", "keep", "hang", "hanging", "put", "fit"]],
     "not": ["winter", "outside", "outdoors", "rain", "rust", "theft", "stolen", "lock", "elevator", "lift"],
     "answers": ["Get it off the floor: a vertical wall hook or tilting wall mount holds the bike upright in about "
                 "30 cm of floor space, a ceiling pulley hoist lifts it overhead, and a floor-to-ceiling tension "
                 "pole holds one or two bikes with no drilling, good for renters. Turning the handlebars sideways "
                 "or fitting folding pedals lets it sit flat against a wall."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.outdoor_winter",
     "any": ["outside", "outdoors", "balcony", "patio", "porch", "backyard", "in the rain", "all winter",
             "over winter", "over the winter", "through the winter", "in the snow"],
     "also": [_BIKE_NOUN,
              ["leave", "leaving", "keep", "keeping", "store", "storing", "park", "parking", "sit", "left"],
              ["winter", "rain", "snow", "weather", "rust", "rusting", "cold", "all year", "outside",
               "outdoors"]],
     "not": ["ride in", "riding in", "commute", "lock", "stolen", "theft", "clothes", "wear"],
     "answers": ["It'll survive, but rain, snow and road salt rust the chain, cables and bolts quickly. If it has to "
                 "stay outside, use a waterproof bike cover, keep it off the ground and out of standing water, and "
                 "wipe and oil the chain every couple of weeks; indoors or a shed is much better for a whole winter, "
                 "and an e-bike battery should always come inside."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.protected_lane",
     "any": ["protected bike lane", "protected bike lanes", "protected lane", "protected lanes", "separated bike lane",
             "separated bike lanes", "buffered bike lane", "buffered bike lanes", "cycle track", "cycle tracks",
             "bike boulevard", "bike boulevards", "sharrow", "sharrows"],
     "answers": ["A protected bike lane is separated from traffic by something physical, such as a curb, posts, "
                 "planters or a row of parked cars, rather than just a painted line. A buffered lane adds a painted "
                 "gap, and sharrows, the bike-and-arrows symbols, only mark where to ride in a shared lane; "
                 "protected lanes are the safest and get far more beginners riding."],
     "ask": ""},
    {"id": "transport.walking.pole_length",
     "any": ["how long", "length", "height", "size", "sizing", "right length", "right height", "what size",
             "how tall", "adjust", "adjusted", "too long", "too short"],
     "also": [["pole", "poles"], ["nordic walking", "nordic", "walking pole", "walking poles", "trekking pole",
                                  "trekking poles", "hiking pole", "hiking poles"]],
     "answers": ["Multiply your height in centimeters by 0.68 and round to the nearest 5 cm, so a 170 cm (5'7\") "
                 "walker needs about 115 cm poles. With the tip on the ground by your foot, your elbow should bend "
                 "at about 90 degrees; if you're between sizes, beginners usually go shorter. Adjustable poles let "
                 "you fine-tune it."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.group_what_to_bring",
     "any": ["bring", "pack", "wear", "take with", "prepared", "unprepared", "need to bring", "should i bring",
             "what to bring"],
     "also": [["walking group", "walking groups", "walking club", "walking clubs", "group walk", "group walks",
               "walking meetup", "hiking group", "hiking club", "ramblers", "first walk with", "walk with a group",
               "guided walk", "walking tour"]],
     "not": ["dog", "dogs", "baby", "stroller"],
     "answers": ["Wear comfortable shoes you've already broken in and layers you can peel off, and bring a water "
                 "bottle, your phone and a light rain jacket if the forecast is iffy. For anything over an hour, add "
                 "a snack, sunscreen and a couple of blister plasters, and check the listing for the distance and "
                 "pace."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.headphones_night",
     "any": ["headphones", "earbuds", "airpods", "ear buds", "music", "podcast", "podcasts"],
     "also": [["walk", "walking", "walks", "walk home", "jog", "jogging", "run", "running"],
              ["night", "dark", "evening", "alone", "safe", "safety", "traffic"]],
     "not": ["sleep", "treadmill", "gym", "workout playlist"],
     "answers": ["You can, if you keep one ear free or use open-ear buds or transparency mode, and keep the volume "
                 "low enough to hear cars, bikes and people around you. Take them out at busy crossings and on dark, "
                 "quiet streets, stick to well-lit routes, and wear something reflective or a small light."],
     "ask": ""},
]
