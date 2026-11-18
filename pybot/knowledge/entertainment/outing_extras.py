"""Practical outing asks the venue cells and outings entries leave out: theme parks in winter, season passes,
rider switch, a ride breaking down, bag rules at concerts and festivals, cash or cards, keeping a phone
charged, teens at festivals, leaving your seat at intermission and watching a concert stream on a TV.
Each entry needs its own ask words plus the outing, so a bag, a pass or a winter word alone never fires."""

_PARKS = ["theme park*", "amusement park*", "disney world", "disneyland", "disney parks", "universal studios",
          "universal orlando", "six flags", "cedar point", "kings island", "busch gardens", "seaworld", "legoland",
          "dollywood", "knott*", "hersheypark", "carowinds", "roller coaster*", "water park*", "magic kingdom"]

ENTRIES = [
    {"id": "ent.outing_extras.winter_parks",
     "any": ["winter", "wintertime", "december", "january", "february", "off season", "offseason", "year round",
             "all year", "all year round", "cold months", "colder months"],
     "also": [_PARKS + ["parks"],
              ["open", "opened", "closed", "close", "closes", "closing", "shut", "shuts", "operat*", "running"]],
     "not": ["national park*", "state park*", "ski*", "snow park*", "zoo*", "pool", "pools", "beach*"],
     "answers": ["It depends on the climate. Disney World, Disneyland, Universal Orlando and Hollywood, SeaWorld "
                 "Orlando and the Legoland parks in Florida and California open all year, and January is one of their "
                 "quietest months. Parks in colder places, like Cedar Point and most northern Six Flags, close for the "
                 "winter, though some reopen for holiday events such as Six Flags' Holiday in the Park, Dollywood's "
                 "Smoky Mountain Christmas and Busch Gardens' Christmas Town."],
     "ask": ""},
    {"id": "ent.outing_extras.season_pass",
     "any": ["season pass*", "annual pass*", "year pass*", "yearly pass*", "passholder*", "pass holder*",
             "magic key*"],
     "also": [_PARKS + ["park", "parks", "disney", "universal"]],
     "not": ["national park*", "state park*", "ski*", "snowboard*", "zoo*", "museum*", "aquarium*", "gym*",
             "skate*", "trampoline*", "golf*", "train*", "bus", "transit"],
     "weight": 0.1,
     "answers": ["A season pass usually pays off if you'll go at least two or three times: at regional parks like Six "
                 "Flags or Cedar Point it often costs about the same as two day tickets, and many include parking or "
                 "food discounts. Disney and Universal annual passes cost far more, so they make sense mainly if you "
                 "live nearby. Check the blackout dates before you buy."],
     "ask": "Which park are you thinking of?"},
    {"id": "ent.outing_extras.rider_switch",
     "any": ["rider switch", "rider swap", "child swap", "baby swap", "parent swap", "switch pass*"],
     "weight": 0.2,
     "answers": ["Rider switch lets parents take turns on a ride their child is too small for, or doesn't want to "
                 "ride, without queuing twice: one adult rides while the other waits with the child, then the second "
                 "adult rides straight away through a shorter line. Ask the attendant at the ride entrance; Disney "
                 "calls it Rider Switch, Universal calls it Child Swap, and most big parks offer it."],
     "ask": ""},
    {"id": "ent.outing_extras.ride_breakdown",
     "any": ["breaks down", "broke down", "break down", "breaking down", "breakdown*", "broken down", "gets stuck",
             "got stuck", "stuck on", "evacuat*", "goes down", "went down"],
     "also": [["ride", "rides", "roller coaster*", "coaster*", "attraction*", "theme park*", "amusement park*",
               "disney*", "universal"]],
     "not": ["car", "cars", "bus", "train", "subway", "bike", "bicycle", "uber", "elevator*", "lift", "my phone",
             "laptop", "computer", "cry*", "mental*", "emotional*"],
     "answers": ["Breakdowns are common and usually short. If you're in line, you can wait, since most rides restart "
                 "within 15 to 30 minutes, or leave and come back later. If you're on the ride, stay seated with your "
                 "restraint on until staff restart it or walk you out, and at big parks like Disney, riders who get "
                 "stuck or evacuated are often given a pass to skip the line later."],
     "ask": ""},
    {"id": "ent.outing_extras.concert_bag_policy",
     "any": ["bag", "bags", "backpack*", "purse*", "handbag*", "clear bag*", "fanny pack*", "belt bag*", "tote bag*",
             "clutch"],
     "also": [["concert*", "gig", "gigs", "arena*", "stadium*", "venue*", "amphitheat*", "show"],
              ["allowed", "allow", "allows", "policy", "policies", "size*", "permitted", "rules", "can i bring",
               "can we bring", "can you bring", "bring a bag", "bring a backpack", "bring my bag", "bring my backpack",
               "bring a purse", "bring my purse", "take a bag", "take a backpack", "how big", "clear", "banned",
               "prohibited", "let me in"]],
     "not": ["festival*", "sleeping bag*", "bean bag*", "tea bag*", "trash bag*", "airport*", "flight*", "plane",
             "carry on", "luggage", "airline*", "school", "gym bag*", "snack*", "food", "water bottle*"],
     "weight": 0.03,
     "answers": ["Usually only a small one. Most arenas and stadiums allow a clear bag up to about 12 x 6 x 12 inches "
                 "or a small clutch about the size of your hand, and ban backpacks, while clubs and theaters are often "
                 "more relaxed. Check the venue's bag policy page before you go, since a bag that's too big may have "
                 "to go back to your car or into a paid locker."],
     "ask": ""},
    {"id": "ent.outing_extras.festival_bag_policy",
     "any": ["bag", "bags", "backpack*", "purse*", "handbag*", "clear bag*", "fanny pack*", "belt bag*", "tote bag*",
             "hydration pack*", "camelbak*"],
     "also": [["festival*", "coachella", "lollapalooza", "glastonbury", "bonnaroo", "rave*"],
              ["allowed", "allow", "allows", "policy", "policies", "size*", "permitted", "rules", "can i bring",
               "can we bring", "can you bring", "bring a bag", "bring a backpack", "bring my bag", "bring my backpack",
               "bring a purse", "take a bag", "take a backpack", "how big", "clear", "banned", "prohibited"]],
     "not": ["sleeping bag*", "bean bag*", "tea bag*", "trash bag*", "airport*", "flight*", "luggage", "snack*",
             "food", "film festival*", "food festival*"],
     "weight": 0.03,
     "answers": ["Most festivals let you bring a small backpack or a clear bag, and many allow hydration packs if "
                 "they're empty at the gate, but size rules vary a lot, so check the festival's bag policy and "
                 "banned-items list before you go. Expect a bag search at entry, and keep your phone and cards in a "
                 "zipped front pocket."],
     "ask": ""},
    {"id": "ent.outing_extras.cash_or_card",
     "any": ["cash", "cash only", "atm", "atms", "credit card*", "debit card*", "take card*", "take cards",
             "accept card*", "pay by card", "pay with card*", "pay with my card", "pay with my phone", "apple pay",
             "google pay", "contactless", "use my card", "use cards"],
     "also": [["festival*", "fair", "fairs", "county fair*", "carnival*", "food truck*", "concert*", "gig", "gigs",
               "coachella", "glastonbury", "lollapalooza"]],
     "not": ["wristband*", "film festival*", "ticket*", "refund*", "scam*", "steal*", "stolen", "fraud*"],
     "weight": 0.05,
     "answers": ["Bring a little, about $40 to $100 in small bills, as a backup. Most big festivals and arenas are "
                 "cashless now, taking cards, phone payments or a wristband linked to your card, but small food "
                 "stalls, county fairs and local festivals can be cash-only, and card readers fail when the signal is "
                 "bad. Split it between a zipped pocket and your bag."],
     "ask": ""},
    {"id": "ent.outing_extras.phone_charging",
     "any": ["charge my phone", "charge your phone", "charge our phones", "charge phones", "charge a phone",
             "phone charged", "phones charged", "phone charging", "charging station*", "charger*", "power bank*",
             "battery", "batteries", "phone dies", "phone dying", "phone to die", "phone alive", "battery life",
             "out of battery", "dead phone"],
     "also": [["festival*", "concert*", "gig", "gigs", "theme park*", "amusement park*", "disney*", "universal",
               "coachella", "glastonbury", "lollapalooza", "bonnaroo"]],
     "not": ["car", "cars", "electric", "ev", "tesla", "smoke detector*", "remote*", "hearing aid*", "laptop*",
             "camera*", "drone*", "fee*", "price*", "cost*"],
     "answers": ["Bring a fully charged power bank, ideally 10,000 mAh or more, which gives about two full phone "
                 "charges, plus a short cable. Save battery with low-power mode, low brightness and airplane mode when "
                 "you don't need signal, since a phone hunting for signal in a crowd drains fast. Many festivals and "
                 "parks also have charging stations, and some rent power banks you can swap when they run low."],
     "ask": ""},
    {"id": "ent.outing_extras.festival_teens",
     "any": ["teen", "teens", "teenager*", "teenage", "13 year old*", "14 year old*", "15 year old*", "16 year old*",
             "17 year old*", "high schooler*", "under 18", "under 16", "minors"],
     "also": [["festival*", "coachella", "lollapalooza", "glastonbury", "reading festival", "bonnaroo", "rave*",
               "edm"],
              ["safe", "safely", "safety", "unsafe", "danger*", "ok", "okay", "alright", "allowed", "let", "letting",
               "go alone", "on their own", "on her own", "on his own", "without us", "without me", "without an adult",
               "worried", "worry", "nervous", "risk*", "too young", "old enough", "age limit*", "minimum age",
               "how old"]],
     "not": ["film festival*", "food festival*", "toddler*", "baby", "babies", "stroller*"],
     "weight": 0.05,
     "answers": ["Usually yes, with some ground rules. Check the age policy first, since many festivals require "
                 "under-16s to come with an adult and some are 18+. Agree on a meeting point and check-in times, make "
                 "sure they stay with friends and carry a power bank, drink plenty of water, and never accept drinks "
                 "or pills from strangers."],
     "ask": "Which festival is it?"},
    {"id": "ent.outing_extras.intermission_seat",
     "any": ["intermission*"],
     "also": [["leave my seat", "leave our seats", "leave your seat", "leave the seat", "get up", "bathroom*",
               "restroom*", "toilet*", "loo", "go out", "step out", "go outside", "drink", "drinks", "snack*", "bar",
               "stretch", "what happens", "what do people do", "what do you do", "come back", "re enter",
               "can i leave", "can we leave", "allowed to leave"]],
     "not": ["not come back", "leave early", "go home", "walk out", "for good", "school", "basketball", "football",
             "soccer", "hockey", "game"],
     "answers": ["Yes, that's what it's for: most intermissions last 15 to 20 minutes, long enough to use the "
                 "restroom, grab a drink or stretch your legs. Head to the restroom first, since lines build fast, and "
                 "keep your ticket in case an usher checks it. Lights flash or a chime sounds a few minutes before the "
                 "next act, so that's your cue to get back to your seat."],
     "ask": ""},
    {"id": "ent.outing_extras.livestream_on_tv",
     "any": ["livestream*", "live stream*", "virtual concert*", "online concert*", "concert stream*",
             "streamed concert*", "pay per view"],
     "also": [["tv", "television", "big screen", "smart tv", "chromecast", "roku", "fire stick", "firestick",
               "apple tv", "cast", "casting", "hdmi", "projector"],
              ["concert*", "gig", "gigs", "show", "shows", "festival*", "band*", "performance*", "virtual concert*",
               "online concert*", "musical*"]],
     "answers": ["The easiest way is the platform's own TV app: YouTube, Veeps, nugs.net and Prime Video all run on "
                 "smart TVs, Roku, Fire TV and Apple TV. Otherwise cast it from your phone or laptop with Chromecast "
                 "or AirPlay, or plug the laptop into the TV with an HDMI cable. Test it 15 minutes before showtime, "
                 "and use a wired connection if your Wi-Fi is shaky."],
     "ask": ""},
]
