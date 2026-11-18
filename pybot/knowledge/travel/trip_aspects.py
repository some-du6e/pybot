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


def _span(mins):
    """90 -> "An hour and a half", 120 -> "Two hours", 50 -> "50 minutes"."""
    hours, rest = divmod(mins, 60)
    names = {1: "an hour", 2: "two hours", 3: "three hours", 4: "four hours"}
    if mins >= 60 and rest == 0 and hours in names:
        text = names[hours]
    elif mins >= 60 and rest == 30 and hours in (1, 2, 3):
        text = {1: "an hour and a half", 2: "two and a half hours", 3: "three and a half hours"}[hours]
    else:
        text = "%d minutes" % mins
    return text[0].upper() + text[1:]


def _layover(turn, ctx):
    mins = _layover_minutes(turn.text)
    intl = bool(_INTL.search(turn.text))
    if mins is None:
        return ("As a rule of thumb, give a domestic connection at least an hour and an international one two to "
                "three, more if you must clear immigration, collect bags or switch terminals. Separate tickets need "
                "three hours or more, since the second airline won't rebook you if you miss it.")
    if mins < 45:
        return ("%s is tight but often doable on one ticket, since airlines only sell connections that meet "
                "the airport's minimum time. Grab a seat near the front, look up your departure gate before you land "
                "and walk fast; if you still miss it, the airline must put you on the next flight for free." % _span(mins))
    if mins < 90 and not intl:
        return ("%s should work for a domestic connection booked on one ticket, as long as your first "
                "flight is on time, even at a hub as big as O'Hare or Atlanta. Find your departure gate in the airline "
                "app before you land and go there first; if a delay costs you the connection, the airline rebooks "
                "you at no charge." % _span(mins))
    if mins < 120 and intl:
        return ("%s is cutting it close with an international leg, because immigration, customs and a "
                "terminal change can each eat a big chunk of it. It's fine to try on one ticket, since the airline must "
                "rebook you, but on separate tickets leave at least three hours." % _span(mins))
    if mins <= 240:
        return ("%s leaves plenty of slack for most connections, domestic or international, with time to "
                "eat. Check whether you need to change terminals or clear security again, and watch the departure "
                "board in case the gate changes." % _span(mins))
    return ("With %d hours between flights you have time to spare: get a real meal, buy a lounge day pass, or, if "
            "it's six hours or more and your visa allows, head into town for a look around. Plan to be back through "
            "security about 90 minutes before boarding." % (mins // 60))


# --- wildlife viewing distances --------------------------------------------------------------------------------

_DISTANCES = [
    (("monk seal", "monk seals", "seal", "seals", "sea lion", "sea lions"),
     "Give seals and sea lions at least 50 feet (15 m) of space, whether they're resting on the sand or in the "
     "water, and double that for a mother with a pup. If one lifts its head, moves off or barks at you, you're too "
     "close, so back away slowly."),
    (("turtle", "turtles", "sea turtle", "sea turtles", "honu"),
     "Keep about 10 feet (3 m) between you and a sea turtle, in the water or on the sand, and don't touch, feed or "
     "follow one; in Hawaii, harassing a honu is illegal and the fines are steep. Stay still at the surface, leave "
     "it a clear path up for air, and it will often cruise right past you."),
    (("whale", "whales", "humpback", "humpbacks"),
     "Boats and swimmers should keep 100 yards (90 m) from whales in US waters, humpbacks in Hawaii included, and "
     "never chase them or cut across their path. Good tour operators stick to this and still get great views, and "
     "when a whale swims closer on its own, the boat should idle and wait."),
    (("dolphin", "dolphins"),
     "Keep at least 50 yards (45 m) from wild dolphins, and don't chase, feed or reach out to touch them; in Hawaii "
     "it's illegal to swim within 50 yards of spinner dolphins. If a pod comes over to you, stay calm and let them "
     "decide how close to come."),
    (("bear", "bears", "grizzly", "grizzlies", "wolf", "wolves"),
     "Park rules in the US and Canada say about 100 yards (91 m), the length of a football field, for bears and "
     "wolves. Watch through binoculars or a long lens, and if a bear walks toward you, back away slowly and never "
     "run."),
    (("bison", "buffalo", "elk", "moose", "deer"),
     "National parks ask for at least 25 yards (23 m) from bison, elk, moose and deer, and more in calving or "
     "rutting season. Bison look slow but can run at 35 mph and hurt more Yellowstone visitors than any other "
     "animal, so if one heads your way, move off."),
    (("gorilla", "gorillas", "chimp", "chimps", "chimpanzee", "chimpanzees"),
     "Gorilla and chimp treks keep visitors about 7 meters (23 feet) back, and you'll wear a face mask, since they "
     "catch human colds and flu easily. Each group gets one hour with the family, and the rangers decide where you "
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
    return ("Keep far enough back that the animal ignores you: about 25 yards (23 m) for most wildlife and 100 yards "
            "(91 m) for bears, wolves and whales. Don't feed, touch or follow animals, and bring binoculars or a zoom "
            "lens for the close-up view.")


# --- souvenirs: is it handmade? -------------------------------------------------------------------------------

_RUG = frozenset(("rug", "rugs", "carpet", "carpets", "kilim", "kilims"))


def _handmade(turn, ctx):
    if _RUG & turn.wordset:
        return ("Turn it over: on a hand-knotted rug the design shows through on the back almost as crisply as on "
                "the front, the knots vary a little, and the fringe is the ends of the warp threads. Machine-made "
                "rugs look too perfect, often have a stiff glued or latex backing, and get their fringe stitched on "
                "afterwards. Real wool smells like wool, and fibers that melt instead of singeing are synthetic.")
    return ("Handwork is never perfectly identical, so small differences in stitching, glaze or paint from piece to "
            "piece are a good sign, while rows of matching items usually mean a factory. Artisan cooperatives, "
            "fair-trade stores and workshops where you can watch people work are the safest places to buy, and a "
            "price far below the hours involved is a red flag.")


# --- tours or drive yourself ------------------------------------------------------------------------------------

def _tour_or_drive(turn, ctx):
    if "iceland" in turn.wordset or "icelandic" in turn.wordset:
        return ("A regular car is fine for the Ring Road and the Golden Circle in summer; a 4x4 only matters for the "
                "highland F-roads, which usually open from late June to early September and are off limits to "
                "ordinary rentals. Glaciers are different: walking on one or entering an ice cave needs crampons and "
                "a certified guide, so book those as tours and drive yourself to the meeting point.")
    return ("Driving yourself is usually cheaper for two or more people and lets you stop whenever you like, so it "
            "suits scenic regions with good roads. Save guided tours for what you can't do safely or easily alone, "
            "like glacier walks, wildlife safaris, caves or sights with no parking, and pay for a 4x4 only if your "
            "route has gravel or mountain tracks.")


# --- kids at historic sites and museums --------------------------------------------------------------------------

_TEEN = frozenset(("teen", "teens", "teenager", "teenagers", "teenage", "tween", "tweens", "adolescent", "adolescents"))


def _kids_sights(turn, ctx):
    if _TEEN & turn.wordset:
        return ("Hand teens part of the planning: each one picks an activity a day and gets a say in the pace. "
                "Balance museums with active things like food tours, bike rides, workshops, escape rooms or a city "
                "scavenger-hunt app, cap museum time at a couple of hours, and give them a job, like trip "
                "photographer or navigator.")
    return ("Turn it into a mission: many forts, castles and historic parks hand out free junior ranger or activity "
            "booklets at the front desk, and kids love earning the badge. Check the schedule for demonstrations, like "
            "musket firing or blacksmithing, and plan around them. Give each child a role, such as navigator or "
            "photographer, and promise a picnic or treat at the end.")


_CANCEL_STAY = ("Usually yes, if you booked a refundable rate: most hotels let you cancel for free until a day or two "
                "before arrival, and the exact cutoff is in your confirmation. Nonrefundable or pay-now deals are the "
                "exception, so if that's what you have, ask the hotel to change your dates instead; many agree, "
                "especially if you call rather than email.")
_CANCEL_RENTAL = ("That's set by the host's policy, shown in your trip details: under Flexible you get everything back "
                  "up to a day before check-in, under Moderate up to five days before, and Firm or Strict policies need "
                  "about a month's notice for a full refund. The app shows your refund before you confirm, and a polite "
                  "message to the host sometimes gets you more.")
_RENTAL_WORDS = frozenset(("airbnb", "airbnbs", "vrbo", "rental", "cabin", "villa"))


def _cancel(turn, ctx):
    return _CANCEL_RENTAL if turn.wordset & _RENTAL_WORDS else _CANCEL_STAY


ENTRIES = [
    {"id": "travel.hotel.cancel_free",
     "any": ["cancel*"],
     "also": [["hotel*", "reservation*", "room", "rooms", "airbnb*", "vrbo", "booking", "bookings", "rental",
               "cabin", "villa", "resort*", "hostel*"]],
     "not": ["flight*", "airline*", "plane", "subscription*", "membership*", "gym", "appointment*", "wedding*",
             "order", "orders", "class", "classes", "concert*", "tickets", "cancelled on me", "canceled on me",
             "cancel on me", "noise cancel*", "restaurant*", "dinner", "table", "doctor*", "dentist*"],
     "answers": [_cancel],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.rental.cleaning_fee",
     "any": ["cleaning fee*", "cleaning charge*", "cleaning cost*"],
     "also": [["airbnb*", "vrbo", "rental", "rentals", "listing*", "cabin*", "host", "house", "apartment", "condo",
               "villa", "booked", "booking", "stay", "beach house", "cottage"]],
     "not": ["uber", "lyft", "taxi", "car", "dentist", "teeth"],
     "answers": ["A cleaning fee is standard on most vacation rentals, typically from about $50 for a studio to $300 or "
                 "more for a big house, paid once however long you stay. What matters is the total, so compare it with "
                 "other places' all-in prices for the same dates. If it still looks high, ask the host what it "
                 "includes; many lower it for longer stays."],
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
     "answers": ["Plenty of people travel solo, so a table for one barely registers anywhere. Counter seats make it "
                 "easiest: tapas bars, sushi and ramen counters, food halls and markets are full of people eating on "
                 "their own, and bartenders are happy to chat. Start with a long, lazy lunch, keep a book handy, and "
                 "join a food tour one evening if you'd like company."],
     "ask": ""},
    {"id": "travel.solo.meet_people",
     "any": ["meet locals", "meeting locals", "connect with locals", "connecting with locals", "befriend locals",
             "friends with locals", "make local friends", "making local friends", "meet local people",
             "meet other travelers", "meet other travellers", "meet fellow travelers", "meet fellow travellers",
             "meet people while travel*", "make friends while travel*", "making friends while travel*",
             "meet people abroad", "make friends abroad", "making friends abroad", "meet people on my trip",
             "meet people when travel*", "make friends there", "making friends there", "meet people there",
             "meeting people while travel*", "meet people traveling", "meet people travelling"],
     "answers": ["Go where residents show up every week: language exchange nights (search \"intercambio\" or try the "
                 "Tandem app), weekly salsa, cooking or climbing classes, and running or volunteer groups on Meetup. "
                 "Stay in a family-run guesthouse or homestay rather than a big hotel, and become a regular at one cafe, "
                 "since being recognized is how conversations start."],
     "ask": ""},
    {"id": "travel.wildlife.distance",
     "any": ["how close", "close can i get", "close can we get", "close are we allowed", "close am i allowed",
             "too close", "get close", "getting close", "distance", "touch them", "touch one", "touch a", "touch the",
             "keep away", "stay away", "feet away", "yards away", "meters away"],
     "also": [["turtle*", "honu", "seal", "seals", "monk seal*", "sea lion*", "whale*", "humpback*",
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
     "focus": [["interested", "interesting", "engaged", "bored", "boring", "fun", "entertained", "keep them", "enjoy",
                "excited",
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
     "answers": ["Look for the slow, low rides first: carousels, small family coasters with no big drops, boat rides "
                 "and gentle ride-through attractions, which at Disney means things like Dumbo, \"it's a small world\" "
                 "and Winnie the Pooh. Watch each one go round together before you queue, read the app's warnings about "
                 "darkness or drops, and never push; one happy ride makes the next one easier."],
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
     "answers": ["Only for some things. Alcohol, cigarettes and some perfume and makeup are often a real saving, since "
                 "they carry the heaviest taxes, while electronics, designer goods and sweets are frequently priced the "
                 "same as in town or higher. Look the item up online before you fly so you know a deal when you see "
                 "it, and mind your customs allowance (the US lets in 1 liter of alcohol duty-free)."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.foliage.peak_time",
     "any": ["leaves changing", "leaves change", "leaves turn*", "fall colors", "fall colours", "fall foliage",
             "autumn colors", "autumn colours", "autumn foliage", "leaf peep*", "foliage", "fall leaves",
             "autumn leaves", "peak color*", "peak colour*", "changing leaves", "changing colors"],
     "also": [["when", "best time", "what time", "peak", "time of year", "what month", "which month", "how late",
               "how early", "too late", "too early", "timing", "what week"]],
     "answers": ["Most of the northern US and Canada is at its best between the last week of September and the third "
                 "week of October. Northern Vermont, New Hampshire and Maine turn first, southern New England follows in "
                 "mid-October, and the Great Smoky Mountains and Blue Ridge Parkway shine from mid to late October. "
                 "Mountains change a week or two ahead of the valleys, and state foliage maps track it week by week."],
     "ask": ""},
    {"id": "travel.retreat.silent",
     "any": ["silent retreat*", "silent meditation", "meditation retreat*", "vipassana", "silence retreat*"],
     "also": [["beginner*", "first", "never been", "never done", "hard", "difficult", "how long", "how many days",
               "what to expect", "expect", "prepare", "nervous", "new to"]],
     "not": ["military", "glacier*", "glaciers", "ice", "retreated", "retreating", "army"],
     "answers": ["Most first-timers find it tough but doable: the hard parts are sitting still for long stretches and "
                 "being alone with your thoughts, and teachers expect newcomers. A weekend or a 3 to 5 day retreat is a "
                 "gentle first step, with a 10-day Vipassana course saved for later, and practicing 10 to 20 minutes a "
                 "day for a few weeks beforehand makes the long sits much easier."],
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
     "answers": ["Your package usually covers gratuities, but wages are low and a little extra goes a long way: a "
                 "dollar or two per round at the bar, around $5 a day left for housekeeping, and $5 to $10 for a server "
                 "or concierge who goes out of their way. Pack plenty of small bills, in US dollars or the local "
                 "currency."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.london.oyster_or_contactless",
     "any": ["oyster card*", "oyster"],
     "also": [["contactless", "bank card", "credit card", "debit card", "apple pay", "google pay", "phone", "cheaper",
               "worth", "or", "travelcard", "tube", "underground", "london", "bus"]],
     "not": ["oysters", "shuck*", "seafood", "pearl*"],
     "answers": ["There's no price difference: an Oyster card and a contactless bank card or phone pay the same fares "
                 "and hit the same daily and weekly caps on the Tube, buses and Overground. Contactless saves you buying "
                 "and topping up a card, but ask your bank about fees on purchases abroad, and always tap with the same "
                 "card or phone so the caps add up."],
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
     "answers": ["Narrow it to a small set, around half a dozen, that reads like the trip in miniature: a wide "
                 "landscape, a close-up detail, something you ate and one shot with you in it. Lead with the strongest "
                 "image, keep the editing consistent across them, and save the rest for stories, a highlight or a "
                 "photo dump a week later."],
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
     "answers": ["Short wins: about a minute for Instagram or TikTok, a few minutes at most for YouTube, keeping only "
                 "the best moment of every shot. Open with your most dramatic scene, time your cuts to the music, and "
                 "smooth shaky footage with the stabilizer built into CapCut, iMovie or DaVinci Resolve. A few seconds "
                 "of real sound, like waves or a busy market, makes it feel alive."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.photo.underwater_color",
     "any": ["blue", "green", "washed out", "color*", "colour*", "dull", "murky", "blurry", "hazy", "cloudy"],
     "also": [["underwater", "snorkel*", "dive", "diving", "scuba", "gopro", "reef", "under water"],
              ["photo*", "picture*", "pics", "video*", "shots", "footage", "camera"]],
     "not": ["fish species", "coral bleaching", "why is the ocean", "why is the sea", "why is water"],
     "answers": ["Water soaks up red light within a few meters, which is why everything turns blue or green. Move in "
                 "close, within about an arm's length, stay in the shallows on bright days with the sun at your back, "
                 "and add a red filter to a GoPro once you're a few meters down. Afterward, correct the white balance "
                 "in Lightroom or Snapseed to bring the warm tones back."],
     "ask": "",
     "weight": 0.2},
]
