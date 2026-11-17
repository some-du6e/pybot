"""Practical trip asks (task #563): the aspects people ask about once a trip is booked or under way.

The Opus-written twins of the dev Travel prompts keep the topic (a hotel, a rental, a flight, a solo
trip, souvenirs, kids) but ask a narrower thing: can I cancel, is the cleaning fee normal, is a
50-minute layover enough, how do I eat alone, how close can I get to a sea turtle, how do I tell a
rug is handmade. Each entry answers one such aspect for any place. Entries that must beat a place
cell (the destinations module scores 0.80) carry a weight, since a place's souvenir or tipping cell
answers a different question."""

import re

TRIP = ["trip", "trips", "travel*", "vacation*", "holiday*", "abroad", "overseas", "tourist*", "visit*",
        "going to", "heading to", "flying to", "cruise*", "getaway*", "spending a month", "spending a week"]

KIDS = ["kid", "kids", "child", "children", "son", "daughter", "sons", "daughters", "toddler*", "teen", "teens",
        "teenager*", "grandkids", "grandchildren", "little ones", "year old", "year olds"]

# --- layovers: read the minutes or hours the message gives and say whether that is enough -----------------

_MIN = re.compile(r"\b(\d{1,3}) ?(minutes?|mins?)\b")
_HOURS = re.compile(r"\b(\d{1,2}(?:\.\d)?|an|one|two|three|four|five|six) (?:and a half )?hours?\b")
_WORDNUM = {"an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
_INTL = re.compile(r"\b(international|customs|immigration|passport control|another country|europe|london|paris|"
                   r"frankfurt|amsterdam|dubai|doha|istanbul|tokyo|toronto|abroad|overseas|separate tickets?|"
                   r"two tickets|different airlines?|check(ed)? (a )?bags?)\b")


def _layover_minutes(text):
    m = _MIN.search(text)
    if m:
        return int(m.group(1))
    m = _HOURS.search(text)
    if m:
        n = m.group(1)
        hours = _WORDNUM[n] if n in _WORDNUM else float(n)
        if "and a half" in m.group(0):
            hours += 0.5
        return int(hours * 60)
    return None


def _layover(turn, ctx):
    mins = _layover_minutes(turn.text)
    intl = bool(_INTL.search(turn.text))
    if mins is None:
        return ("Allow at least an hour for a domestic connection and two to three hours for an international one, "
                "where you may clear immigration, recheck bags or change terminals. On one ticket the airline must "
                "rebook you if you miss it; on separate tickets it won't, so leave three hours or more.")
    if mins < 45:
        return ("%d minutes is very tight. Airlines only sell connections that meet the airport's minimum, so on one "
                "ticket it can work if your first flight is on time: sit near the front, check your next gate as you "
                "land and go straight there. If you miss it, the airline has to rebook you at no cost." % mins)
    if mins < 90 and not intl:
        return ("%d minutes is usually enough for a domestic connection on one ticket, even at a big hub like "
                "Chicago O'Hare or Atlanta, as long as your first flight lands on time. Check your next gate in the "
                "airline app as you land and head straight there; if a delay makes you miss it, the airline rebooks "
                "you for free." % mins)
    if mins < 120 and intl:
        return ("%d minutes can be tight with an international leg, since passport control, customs or a terminal "
                "change can take an hour on their own. On one ticket the airline rebooks you if you miss it, but on "
                "separate tickets aim for three hours or more." % mins)
    if mins <= 240:
        return ("%d minutes is comfortable for most connections, domestic or international, with time for food "
                "and a restroom stop. Check whether you change terminals, and keep an eye on the departure board in "
                "case your gate moves." % mins)
    return ("With %d hours you can relax: grab a proper meal, try a lounge day pass, or, if it is six hours or more "
            "and your visa rules allow it, leave the airport for a quick look around. Be back through security at "
            "least 90 minutes before your next flight." % (mins // 60))


# --- wildlife viewing distances --------------------------------------------------------------------------------

_DISTANCES = [
    (("monk seal", "monk seals", "seal", "seals", "sea lion", "sea lions"),
     "Stay at least 50 feet (15 m) from seals and sea lions, on the beach or in the water, and 150 feet from a mother "
     "with a pup. If one changes its behavior because of you, you're too close, so back away slowly."),
    (("turtle", "turtles", "sea turtle", "sea turtles", "honu"),
     "Stay at least 10 feet (3 m) from sea turtles, in the water and on the beach, and never touch, feed or chase "
     "them; in Hawaii they are protected by law. Float calmly, let them swim past you, and never block their way "
     "up to the surface."),
    (("whale", "whales", "humpback", "humpbacks", "orca", "orcas"),
     "Stay at least 100 yards (90 m) from whales, the legal limit in US waters (in Hawaii it's 100 yards for "
     "humpbacks too), and boats must never chase or cut across their path. Tour boats that follow the rules still "
     "get great views, and the whales often come closer on their own."),
    (("dolphin", "dolphins"),
     "Keep at least 50 yards (45 m) from wild dolphins and never swim after, feed or touch them; in Hawaii, "
     "swimming with spinner dolphins within 50 yards is illegal. If they approach you, stay calm and let them "
     "choose how close to come."),
    (("bear", "bears", "grizzly", "grizzlies", "wolf", "wolves"),
     "In US and Canadian national parks, stay at least 100 yards (91 m), about the length of a football field, "
     "from bears and wolves, and use binoculars or a zoom lens for photos. If one comes toward you, back away "
     "slowly and never run."),
    (("bison", "buffalo", "elk", "moose", "deer"),
     "Stay at least 25 yards (23 m) from bison, elk, moose and deer in national parks, more in calving or rutting "
     "season. Bison injure more Yellowstone visitors than any other animal, so if one moves toward you, you're "
     "too close."),
    (("gorilla", "gorillas", "chimp", "chimps", "chimpanzee", "chimpanzees"),
     "On a gorilla or chimp trek you must stay about 7 meters (23 feet) away and wear a mask, since they catch "
     "human colds easily. Your time with a group is limited to one hour, and the rangers will guide where you "
     "stand."),
]
_ANIMAL = {}
for _names, _text in _DISTANCES:
    for _n in _names:
        _ANIMAL[_n] = _text


def _distance(turn, ctx):
    words = turn.text.split()
    for i, w in enumerate(words):
        two = " ".join(words[i:i + 2])
        if two in _ANIMAL:
            return _ANIMAL[two]
        if w in _ANIMAL:
            return _ANIMAL[w]
    return ("A good rule is to stay far enough away that the animal doesn't notice or change what it's doing: "
            "about 25 yards (23 m) for most animals and 100 yards (91 m) for bears, wolves and whales. Never feed, "
            "touch or chase wildlife, and use binoculars or a zoom lens to get closer.")


# --- souvenirs: is it handmade? -------------------------------------------------------------------------------

_RUG = frozenset(("rug", "rugs", "carpet", "carpets", "kilim", "kilims"))


def _handmade(turn, ctx):
    if _RUG & turn.wordset:
        return ("Flip it over: a hand-knotted rug shows the pattern clearly on the back with slightly uneven knots, "
                "and the fringe is the ends of the warp threads, while a machine-made rug looks perfectly uniform, "
                "often has a glued or latex backing, and has a fringe sewn on. Real wool also feels oily and smells "
                "like wool, and synthetic fibers melt instead of singeing.")
    return ("Look for small irregularities, like uneven stitches, brush strokes or glaze, since identical pieces "
            "stacked in rows are usually factory-made. Buy from artisan cooperatives, fair-trade shops or the "
            "workshop itself, ask the seller who made it and where, and be wary of very low prices for things that "
            "take days to make.")


# --- tours or drive yourself ------------------------------------------------------------------------------------

def _tour_or_drive(turn, ctx):
    if "iceland" in turn.wordset or "icelandic" in turn.wordset:
        return ("You only need a 4x4 for Iceland's F-roads into the highlands, which open around late June to early "
                "September; a regular car handles the Ring Road and Golden Circle in summer. For walking on a glacier "
                "or entering an ice cave, book a guided tour, since you need crampons, a helmet and a certified guide.")
    return ("Renting a car is usually cheaper and more flexible for two or more people, and it lets you stop "
            "wherever you like. Book guided tours for things that need gear or expertise, like glacier hikes, "
            "wildlife safaris or cave tours, and a 4x4 only if your route includes unpaved mountain or gravel roads.")


# --- kids at historic sites and museums --------------------------------------------------------------------------

_TEEN = frozenset(("teen", "teens", "teenager", "teenagers", "teenage", "tween", "tweens", "adolescent", "adolescents"))


def _kids_sights(turn, ctx):
    if _TEEN & turn.wordset:
        return ("Let them help plan: give each teen one pick per day and a say in the schedule. Mix museums with "
                "hands-on things like cooking classes, escape rooms, bike tours or a scavenger hunt app, keep museum "
                "visits to a couple of hours, and let them document the trip on their phone.")
    return ("Ask at the visitor center for a junior ranger booklet, a kids' audio guide or a scavenger hunt, and time "
            "your visit for live demonstrations or costumed guides. Give each child a job, like map reader or "
            "photographer, keep it to an hour or two, and plan a snack break and a stop at the gift shop as rewards.")


ENTRIES = [
    {"id": "travel.hotel.cancel_free",
     "any": ["cancel*"],
     "also": [["hotel*", "reservation*", "room", "rooms", "airbnb*", "vrbo", "booking", "bookings", "rental",
               "cabin", "villa", "resort*", "hostel*"]],
     "not": ["flight*", "airline*", "plane", "subscription*", "membership*", "gym", "appointment*", "wedding*",
             "order", "orders", "class", "classes", "concert*", "tickets", "cancelled on me", "canceled on me",
             "cancel on me", "noise cancel*", "restaurant*", "dinner", "table", "doctor*", "dentist*"],
     "answers": [lambda turn, ctx: (
         "It depends on the host's cancellation policy, shown on the listing and in your reservation: Flexible gives a "
         "full refund until 24 hours before check-in, Moderate until 5 days before, and Firm or Strict need 30 days or "
         "more. Start the cancellation in the app to see your exact refund before you confirm, and message the host, "
         "since some refund more."
         if turn.wordset & {"airbnb", "airbnbs", "vrbo", "rental", "cabin", "villa"} else
         "It depends on the rate you booked. Flexible rates usually let you cancel free until 24 to 48 hours before "
         "check-in, while prepaid or nonrefundable rates don't. Your confirmation email shows the exact deadline, and "
         "if you've missed it, call the hotel and ask to move your dates instead, since many will.")],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.rental.cleaning_fee",
     "any": ["cleaning fee*", "cleaning charge*", "cleaning cost*"],
     "also": [["airbnb*", "vrbo", "rental", "rentals", "listing*", "cabin*", "host", "house", "apartment", "condo",
               "villa", "booked", "booking", "stay", "beach house", "cottage"]],
     "not": ["uber", "lyft", "taxi", "car", "dentist", "teeth"],
     "answers": ["Cleaning fees are normal on Airbnb and Vrbo, usually about $50 to $150 for an apartment and $150 to "
                 "$300 or more for a large house or cabin, charged once per stay. Compare listings by their total "
                 "price, and if this one is far above similar places nearby, message the host to ask what it covers "
                 "or for a discount, especially on a longer stay."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.flight.layover_verdict",
     "any": ["minute layover", "minutes layover", "minute connection", "minute stopover", "minute transfer",
             "hour layover", "hours layover", "hour connection", "hour stopover", "minutes to connect",
             "minutes between flights", "minutes to change planes", "make my connection", "make the connection",
             "make my connecting flight", "make the connecting flight", "catch my connecting flight",
             "catch my connection", "layover enough", "layover long enough", "enough time to connect"],
     "answers": [_layover],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.solo.eating_alone",
     "any": ["eating alone", "eat alone", "dining alone", "dine alone", "eat by myself", "eating by myself",
             "dine by myself", "dining by myself", "eat out alone", "eating out alone", "table for one",
             "dinner alone", "dinner by myself", "dining solo", "eating solo", "solo dining", "eat solo",
             "dine solo", "lunch alone"],
     "answers": ["Sit at the bar or counter, where solo diners are normal and staff tend to chat, and try lunch "
                 "first, which feels more relaxed than dinner. Bring a book or journal, and look for food halls, "
                 "markets, tapas bars and ramen or sushi counters, which suit one person. A food tour or cooking class "
                 "gets you company for a meal when you want it."],
     "ask": ""},
    {"id": "travel.solo.meet_people",
     "any": ["meet locals", "meeting locals", "connect with locals", "connecting with locals", "befriend locals",
             "friends with locals", "make local friends", "making local friends", "meet local people",
             "meet other travelers", "meet other travellers", "meet fellow travelers", "meet fellow travellers",
             "meet people while travel*", "make friends while travel*", "making friends while travel*",
             "meet people abroad", "make friends abroad", "making friends abroad", "meet people on my trip",
             "meet people when travel*", "make friends there", "making friends there", "meet people there",
             "meeting people while travel*", "meet people traveling", "meet people travelling"],
     "answers": ["Join a language exchange, like a local intercambio night or the Tandem app, and take a cooking, "
                 "dance or surf class, which draw residents as well as visitors. Meetup, Couchsurfing hangouts and "
                 "expat Facebook groups list weekly events, and staying in a guesthouse and returning to the same cafe "
                 "or market stall gets people chatting with you."],
     "ask": ""},
    {"id": "travel.wildlife.distance",
     "any": ["how close", "close can i get", "close can we get", "close are we allowed", "close am i allowed",
             "too close", "get close", "getting close", "distance", "touch them", "touch one", "touch a", "touch the",
             "keep away", "stay away", "feet away", "yards away", "meters away"],
     "also": [["turtle*", "honu", "seal", "seals", "monk seal*", "sea lion*", "whale*", "humpback*", "orca*",
               "dolphin*", "bear", "bears", "grizzl*", "wolf", "wolves", "bison", "buffalo", "elk", "moose",
               "gorilla*", "chimp*", "wildlife", "wild animals"],
              ["snorkel*", "dive", "diving", "swim*", "beach*", "ocean", "sea", "trip", "safari*", "park", "parks",
               "national park*", "yellowstone", "hawaii", "maui", "tour", "tours", "kayak*", "boat*", "hike",
               "hiking", "trek*", "camping", "wild", "wildlife", "visit*", "vacation", "reef"]],
     "not": ["pet", "pets", "my turtle", "my turtles", "tank", "aquarium", "teddy", "bear with me", "bear in mind",
             "long distance", "social distanc*"],
     "answers": [_distance],
     "ask": ""},
    {"id": "travel.kids.historic_sights",
     "any": ["historic*", "history museum*", "fort", "forts", "castle*", "ruins", "battlefield*", "monument*",
             "museum*", "heritage site*", "educational trip*", "educational vacation*", "educational travel"],
     "also": [KIDS],
     "focus": [["interested", "engaged", "bored", "boring", "fun", "entertained", "keep them", "enjoy", "excited",
                "attention", "involved", "whin*", "complain*"]],
     "answers": [_kids_sights],
     "ask": ""},
    {"id": "travel.kids.gentle_rides",
     "any": ["ride", "rides"],
     "also": [KIDS + ["family"],
              ["scared", "scare", "nervous", "afraid", "frightened", "timid", "scary", "gentle", "mild", "not too intense",
               "too intense", "anxious", "fear*", "sensitive", "first time"],
              ["theme park*", "amusement park*", "disney*", "universal", "legoland", "fair", "carnival", "park", "parks",
               "six flags", "seaworld", "busch gardens"]],
     "answers": ["Start with gentle rides: carousels, kiddie coasters, boat rides, flying elephants or teacups, and "
                 "slow dark rides like Disney's \"it's a small world\" or Peter Pan's Flight. Watch a ride together "
                 "first, check the park app's descriptions for drops or darkness, and let them skip anything without "
                 "fuss; a good first ride builds courage for the next."],
     "ask": ""},
    {"id": "travel.souvenir.handmade",
     "any": ["handmade", "hand made", "handwoven", "hand woven", "hand knotted", "hand painted", "genuine*",
             "authentic*", "machine made", "factory made", "factory copy", "mass produced", "fake*", "knock off*",
             "real thing"],
     "also": [["rug", "rugs", "carpet*", "kilim*", "souvenir*", "craft*", "textile*", "pottery", "ceramic*", "jewel*",
               "artisan*", "weav*", "leather", "basket*", "lantern*", "scarf", "scarves", "blanket*", "sweater*",
               "alpaca", "silver", "carving*", "bought", "buying", "market*", "souk*", "bazaar*"],
              ["tell", "know", "check", "spot", "sure", "make sure", "identify", "recogni*", "how can i", "how do i",
               "is it", "is this", "support", "avoid"]],
     "not": ["recipe*", "pizza", "pasta", "food", "cuisine", "restaurant*", "dish*", "id", "passport*", "money",
             "bill", "bills", "review*", "news", "email*"],
     "answers": [_handmade],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.shopping.duty_free",
     "any": ["duty free", "duty frees", "tax free shopping"],
     "focus": [["cheaper", "cheap", "worth", "deal*", "save", "saving*", "savings", "price*", "trap", "scam*",
                "bargain*", "really", "actually", "good", "better"]],
     "answers": ["Duty-free is usually cheaper for alcohol, tobacco and some perfumes and cosmetics, because those "
                 "carry the highest taxes, but electronics, fashion and chocolate often cost the same or more than in "
                 "regular stores. Check prices online before you go, and remember your home country's allowance, "
                 "like 1 liter of alcohol duty-free into the US."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.foliage.peak_time",
     "any": ["leaves changing", "leaves change", "leaves turn*", "fall colors", "fall colours", "fall foliage",
             "autumn colors", "autumn colours", "autumn foliage", "leaf peep*", "foliage", "fall leaves",
             "autumn leaves", "peak color*", "peak colour*", "changing leaves", "changing colors"],
     "also": [["when", "best time", "what time", "peak", "time of year", "what month", "which month", "how late",
               "how early", "too late", "too early", "timing", "what week"]],
     "answers": ["Peak fall color usually runs from late September to mid-October: northern New England and the "
                 "Rockies turn first, Vermont and New Hampshire peak around the first two weeks of October, and the "
                 "Smoky Mountains and Blue Ridge Parkway from mid to late October. Higher elevations change a week or "
                 "two earlier, and state foliage trackers show the week to go."],
     "ask": ""},
    {"id": "travel.retreat.silent",
     "any": ["silent retreat*", "silent meditation", "meditation retreat*", "vipassana", "silence retreat*"],
     "also": [["beginner*", "first", "never been", "never done", "hard", "difficult", "how long", "how many days",
               "what to expect", "expect", "prepare", "nervous", "new to"]],
     "not": ["military", "glacier*", "glaciers", "ice", "retreated", "retreating", "army"],
     "answers": ["It can be hard at first, mostly the long sitting and the quiet with your own thoughts, but most "
                 "retreats welcome beginners and teach you as you go. Start with a weekend or a 3 to 5 day retreat "
                 "before trying a 10-day Vipassana course, and do 10 to 20 minutes of meditation a day for a few weeks "
                 "beforehand so the sitting feels familiar."],
     "ask": ""},
    {"id": "travel.tour_or_drive",
     "any": ["4x4", "four wheel drive", "4wd", "four by four", "book tours", "book a tour", "take tours",
             "take a tour", "guided tours", "guided tour", "join a tour", "group tour*", "organized tour*",
             "organised tour*", "tour company", "tour operator*"],
     "also": [["rent a car", "renting a car", "rent a 4x4", "renting a 4x4", "rental car", "car rental", "hire a car",
               "car hire", "car", "drive", "driving", "self drive", "road trip", "4x4", "4wd"]],
     "not": ["bus tour", "walking tour"],
     "answers": [_tour_or_drive],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.resort.all_inclusive_tips",
     "any": ["all inclusive", "all inclusives", "all inclusive resort*", "all inclusive hotel*"],
     "also": [["tip", "tips", "tipping", "tipped", "gratuit*", "tip the staff", "cash for"]],
     "answers": ["Tips are often included at all-inclusive resorts, but staff earn little and most guests still tip: "
                 "about $1 to $2 a drink at the bar, $5 a day for housekeeping, and $5 to $10 for a good dinner server "
                 "or a helpful concierge. Bring a stack of small bills, in dollars or the local currency."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.london.oyster_or_contactless",
     "any": ["oyster card*", "oyster"],
     "also": [["contactless", "bank card", "credit card", "debit card", "apple pay", "google pay", "phone", "cheaper",
               "worth", "or", "travelcard", "tube", "underground", "london", "bus"]],
     "not": ["oysters", "shuck*", "seafood", "pearl*"],
     "answers": ["Contactless and Oyster cost the same: the same pay-as-you-go fares and the same daily and weekly "
                 "caps on the Tube, buses and most trains. A contactless bank card or phone is easiest, so just check "
                 "your bank doesn't add foreign transaction fees, and tap in and out with the same card every time so "
                 "the caps work."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.photo.pick_to_post",
     "any": ["which photos", "which pictures", "which pics", "which ones to post", "which ones to share",
             "photos to post", "pictures to post", "pics to post", "photos to share", "pick photos", "pick pictures",
             "choose photos", "choose pictures", "select photos", "too many photos", "too many pictures",
             "hundreds of photos", "hundreds of pictures", "thousands of photos", "so many photos",
             "overwhelming my followers", "photo dump", "post all my photos", "post my photos", "post my pictures"],
     "also": [TRIP + ["back from", "got back", "instagram", "facebook", "social media", "followers"]],
     "not": ["selling", "sell", "business", "brand", "product*", "print", "printing", "photo book", "album"],
     "answers": ["Pick 5 to 10 standouts that tell the story of the trip: one big view, a food moment, a detail shot, "
                 "and a candid of you or your group. Post them as one carousel with the strongest shot first, and save "
                 "the rest for stories, a highlight or a later \"photo dump\" post."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.video.edit_trip",
     "any": ["edit*", "cut it", "cut them", "put together", "make a video", "make a short video", "turn it into",
             "turn them into"],
     "also": [["footage", "clips", "travel video*", "trip video*", "vacation video*", "holiday video*", "video",
               "videos", "reel", "reels", "vlog*"],
              TRIP + ["back from", "got back", "footage"]],
     "not": ["photo", "photos", "picture", "pictures", "pics", "essay*", "resume*", "wedding", "youtube channel",
             "career", "job"],
     "answers": ["Keep it short, one to three minutes, and cut each clip to two to four seconds, using only the best "
                 "moment of each. Open with your most striking shot, cut on the beat of an upbeat song, and run shaky "
                 "clips through the stabilizer in CapCut, iMovie or DaVinci Resolve. Add a few natural-sound moments "
                 "and end on a strong final shot."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.photo.underwater_color",
     "any": ["blue", "green", "washed out", "color*", "colour*", "dull", "murky", "blurry", "hazy", "cloudy"],
     "also": [["underwater", "snorkel*", "dive", "diving", "scuba", "gopro", "reef", "under water"],
              ["photo*", "picture*", "pics", "video*", "shots", "footage", "camera"]],
     "not": ["fish species", "coral bleaching", "why is the ocean", "why is the sea", "why is water"],
     "answers": ["Water filters out red light within a few meters, so get as close as you can, under a meter, and "
                 "shoot in shallow water on sunny days with the sun behind you. A red filter on a GoPro helps from "
                 "about 3 meters down, and fixing the white balance afterward in Lightroom or Snapseed brings back the "
                 "natural colors."],
     "ask": "",
     "weight": 0.2},
]
