"""Rules of the road people ask about in passing (task #57): carpool lanes (who counts, driving solo,
EVs and motorcycles, fines), stopping for school buses, back-seat belts, a new state's license, why
some countries drive on the left, phones at the wheel and a teen's first solo drives.

Weights: the car row of transport_modes answers any "rules" or "laws" ask that says "driving" with one
generic cell (0.76), "by myself" reads as a safety ask there, and a place's driving cell (0.80) says which
side it drives on but not why, so the phone, lane and why-left entries carry one. Carpool-lane asks need
a lane word: the carpool row (modes_hired.py) answers carpooling itself, and its `rules` cell gives the
lane basics."""

# The lane itself, as people name it.
LANE = ["carpool lane", "carpool lanes", "car pool lane", "car pool lanes", "hov", "hov lane", "hov lanes",
        "diamond lane", "diamond lanes", "high occupancy", "commuter lane", "commuter lanes", "hov 2", "hov 3"]

# Other vehicles: a bus or plane passenger's belt is not a car's back seat.
NOT_CAR_SEAT = ["bus", "buses", "school bus", "coach", "plane", "planes", "airplane", "flight", "flights", "train",
                "trains", "roller coaster", "car seat", "car seats", "booster", "boosters", "child seat", "baby", "infant",
                "toddler", "year old"]

ENTRIES = [
    {"id": "transport.rules.hov_occupancy",
     "any": ["how many people", "how many passengers", "how many riders", "how many occupants", "how many persons",
             "how many of us", "minimum number", "count as a passenger", "count as passengers", "counts as a passenger",
             "count as a person", "kids count", "children count", "baby count", "babies count", "does my baby count",
             "does my child count", "does my kid count", "do kids count", "do children count", "do babies count",
             "who counts", "two people", "2 people", "three people", "3 people", "requirement*", "minimum"],
     "also": [LANE],
     "weight": 0.15,
     "answers": ["Most carpool (HOV) lanes need at least two people in the car, counting the driver, and a few busy "
                 "highways need three; the sign at the entrance shows the minimum and the hours it applies, often "
                 "weekday rush hours only. In most states children and babies count as passengers, so a parent driving "
                 "with a child qualifies."],
     "ask": ""},
    {"id": "transport.rules.hov_vehicles",
     "any": ["electric car", "electric cars", "electric vehicle", "electric vehicles", "electric", "plug in", "ev",
             "evs", "hybrid", "hybrids",
             "tesla", "clean air", "decal", "decals", "sticker", "stickers", "special plate*", "motorcycle",
             "motorcycles", "motorbike", "motorbikes"],
     "also": [LANE],
     "weight": 0.15,
     "not": ["fine", "fines", "ticket", "tickets", "penalty"],
     "answers": ["Motorcycles can use almost every carpool lane, even with just the rider. Electric and other clean-air "
                 "cars get in alone only where the state runs a decal or special-plate program, and some of those have "
                 "ended, so check your state DOT's HOV page; otherwise an EV needs the same minimum riders as any car."],
     "ask": ""},
    {"id": "transport.rules.hov_solo",
     "any": ["drive alone", "driving alone", "drove alone", "by myself", "on my own", "solo", "single occupant",
             "just me", "only me", "one person"],
     "also": [LANE],
     "weight": 0.15,
     "not": ["fine", "fines", "fined", "ticket", "tickets", "penalty", "penalties", "motorcycle", "motorcycles",
             "electric", "ev", "hybrid"],
     "answers": ["Not in a regular carpool lane while it's in force: you need the posted minimum, usually two people "
                 "including you, and solo drivers can be fined a few hundred dollars. Outside the posted hours many HOV "
                 "lanes open to everyone, and express (HOT) lanes let solo drivers in for a toll paid by transponder."],
     "ask": ""},
    {"id": "transport.rules.hov_fine",
     "any": ["fine", "fines", "fined", "ticket", "tickets", "ticketed", "penalty", "penalties", "caught", "violation",
             "violations"],
     "also": [LANE],
     "weight": 0.15,
     "answers": ["It depends on the state, but a carpool-lane ticket usually runs about $100 to $500 for a first offense, "
                 "and California's is about $490 with fees; repeat offenses cost more, and some states add points to "
                 "your license. The signs at each entrance give the minimum riders and the hours, so check them before "
                 "you merge in."],
     "ask": ""},
    {"id": "transport.rules.school_bus",
     "any": ["school bus", "school buses", "school busses"],
     "also": [["stop for", "stopped for", "stopping for", "stop behind", "pass a", "passing a", "pass the", "passing the",
               "overtake", "overtaking", "flashing", "red lights", "stop arm", "stop sign", "go around", "drive past",
               "driving past", "have to stop", "need to stop", "should i stop", "must stop", "supposed to stop"]],
     "not": ["bus driver", "my son", "my daughter", "my kid", "my kids", "my child", "my children"],
     "answers": ["In the US and Canada, stop when a school bus has its red lights flashing and its stop arm out, whether "
                 "you're behind it or coming the other way, and wait until the lights stop and the arm folds back. The "
                 "main exception is oncoming traffic on a divided highway with a median. Flashing yellow lights mean "
                 "it's about to stop, so slow down."],
     "ask": ""},
    {"id": "transport.rules.back_seat_belts",
     "any": ["seat belt", "seat belts", "seatbelt", "seatbelts", "belt up", "buckle up", "buckled up", "wear a belt"],
     "also": [["back seat", "backseat", "back seats", "rear seat", "rear seats", "in the back", "back passenger",
               "back passengers", "rear passenger", "rear passengers", "passenger", "passengers"]],
     "not": NOT_CAR_SEAT,
     "answers": ["In most places, yes: the UK, Canada, Australia and the EU require everyone in the car to buckle up, and "
                 "most US states require it in the back seat too, while every state requires kids to be belted or in a "
                 "car seat. Wear one either way, since an unbelted back-seat rider can be thrown into the people in "
                 "front in a crash."],
     "ask": ""},
    {"id": "transport.rules.new_state_license",
     "any": ["new state", "another state", "different state", "out of state", "transfer my license", "transfer my driver*",
             "switch my license", "change my license over", "moving states", "moved states"],
     "also": [["license", "licence", "licenses", "driver license", "drivers license", "driving license", "dmv"]],
     "not": ["country", "abroad", "overseas", "international", "visiting", "vacation", "holiday", "road trip", "rental",
             "rent a car", "business license", "teaching license", "nursing license", "real estate", "marriage license",
             "fishing license", "hunting license"],
     "answers": ["Yes, once you become a resident: most US states give new residents about 10 to 90 days, often 30, to "
                 "switch to their license. You can usually swap your old one at the DMV with proof of identity, your "
                 "Social Security number and your new address, plus a vision test, without retaking the road test, and "
                 "you'll need to register and insure the car there too."],
     "ask": ""},
    {"id": "transport.rules.why_left",
     "any": ["drive on the left", "driving on the left", "drives on the left", "left side of the road", "drive on the right",
             "driving on the right", "drives on the right", "right side of the road", "left hand traffic",
             "right hand traffic", "drive on different sides", "different sides of the road"],
     "also": [["why", "how come", "reason", "reasons", "history", "origin", "origins", "started", "began", "came about"]],
     "weight": 0.2,
     "answers": ["It goes back to horseback days: most people are right-handed, so riders kept left with their sword "
                 "arm toward oncoming strangers, and Britain kept the rule and spread it across its empire. France and "
                 "the US switched to the right around 1800, partly because big freight wagons were driven from the left "
                 "rear horse. Today about a third of the world drives on the left, including the UK, India, Japan and "
                 "Australia."],
     "ask": ""},
    {"id": "transport.rules.phone_driving",
     "any": ["phone while driving", "phone when driving", "phone and drive", "phone while i drive", "phone while i am driving",
             "phone when i drive", "texting while driving", "text while driving", "texting and driving", "text and drive",
             "phone behind the wheel", "phone at a red light", "phone at red lights", "hands free while driving",
             "handheld phone", "handheld phones", "hands free phone", "hands free calling", "phone as a gps",
             "phone for directions"],
     "also": [["illegal", "legal", "law", "laws", "allowed", "rules", "fine", "fined", "ticket", "against the law",
               "permitted", "ok to", "okay to", "can i", "is it"]],
     "weight": 0.2,
     "answers": ["Texting while driving is illegal in nearly every US state, and over half also ban holding the phone at "
                 "all, so calls and navigation must be hands-free; in the UK any handheld use, even at red lights, brings "
                 "a £200 fine and six points. Mount the phone, set the route before you go, and turn on Do Not Disturb "
                 "While Driving."],
     "ask": ""},
    {"id": "transport.rules.teen_first_solo",
     "any": ["drive alone", "driving alone", "drive by himself", "drive by herself", "drive by themselves",
             "drive on his own", "drive on her own", "driving on his own", "driving on her own", "first solo drive",
             "drive solo", "driving solo", "just got his license", "just got her license", "just got their license",
             "got his license", "got her license", "got their license", "new driver", "new drivers"],
     "also": [["teen", "teens", "teenager", "teenagers", "son", "daughter", "kid", "kids", "child", "16 year old",
               "17 year old", "sixteen", "seventeen", "grandson", "granddaughter"]],
     "not": ["insurance", "premium", "premiums", "buy", "buying", "first car", "car for", "used car", "lessons",
             "permit", "practice hours"] + LANE,
     "answers": ["Set a few firm rules: phone off and out of reach, everyone buckled, no friends in the car at first, and "
                 "home before dark until night driving is practiced, since crash risk is highest in a new driver's first "
                 "year. Most US states' graduated licenses also limit teen passengers and late-night driving for the "
                 "first months, so go over those together and ask for a text when they arrive."],
     "ask": ""},
]
