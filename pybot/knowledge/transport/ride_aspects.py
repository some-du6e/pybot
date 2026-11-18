"""Taxi, ride-hail and wheelchair-ride asks the mode rows leave out (task #564): paying by card,
a driver refusing a short trip, getting back something left in a cab, riding with a wheelchair,
carpooling with strangers from an app, and which app shows live traffic.

modes_hired.py answers what a taxi or an Uber costs, booking ahead and tipping; these answer the
situations people ask about once they are riding."""

_CAB = ["taxi", "taxis", "cab", "cabs", "cabbie", "taxi driver", "cab driver", "yellow cab", "black cab"]
_HAIL = ["uber", "lyft", "rideshare", "ride share", "ride hail", "ride hailing", "bolt", "grab"]


def _lost(turn, ctx):
    if turn.has_any(_HAIL):
        return ("Open the app's ride history, pick that trip and choose 'Find lost item' (Uber) or 'Lost and found' "
                "(Lyft) to call or message the driver; if they don't answer, report it there and support will "
                "connect you. For a phone, use Find My or Google's Find My Device to see where it is and make it "
                "ring, and offer to pay for the return trip.")
    if turn.has_any(("bus", "buses", "train", "trains", "subway", "metro", "tube")):
        return ("Contact the transit agency's lost and found as soon as you can, with the route, direction, time and "
                "a description: drivers hand in what they find at the end of the shift, and most agencies hold items "
                "for a few weeks. For a phone, use Find My or Google's Find My Device to see where it ended up.")
    return ("Call the taxi company's lost and found with your pickup time, route and what you left, and check your "
            "receipt or card statement for the cab's number. In big cities report it to the taxi authority too, "
            "like 311 in New York or TfL lost property in London. For a phone, use Find My or Google's Find My "
            "Device to see where it is and make it ring.")


def _wheelchair(turn, ctx):
    if turn.has_any(("power wheelchair", "power chair", "electric wheelchair", "motorized wheelchair",
                     "mobility scooter", "ramp", "ramp van", "wheelchair van")):
        return ("Book ahead: ramp-equipped accessible taxis are a small part of most fleets and hard to hail, so call a "
                "local company a day or two before, say it's a power chair and give its size, and confirm the "
                "pickup time the day before. Uber WAV and Lyft's access mode, where offered, and your city's "
                "paratransit service are good backups.")
    if turn.has_any(("uber", "lyft", "rideshare", "ride share", "ride hailing", "apps", "app")):
        return ("Both do in many big cities: Uber WAV and Lyft's access mode send a ramp- or lift-equipped van for "
                "riders who stay in their wheelchair, at the normal fare, though there are fewer of them, so waits "
                "run longer. Check the app for the option before you travel, and keep a local accessible taxi "
                "company or the city's paratransit service as a backup. A folding chair fits in any regular ride.")
    return ("A folding wheelchair or walker goes in the trunk of any taxi or Uber, and drivers aren't allowed to "
            "refuse you or charge extra for it, so a regular ride works if you can move from the chair to the seat. "
            "If you can't transfer, or the chair doesn't fold, book a ramp-equipped accessible taxi or Uber WAV ahead.")


def _strangers(turn, ctx):
    if turn.has_any(("is it safe", "is it dangerous", "is it risky", "safe to", "should i worry", "is it okay",
                     "is it ok", "is it smart", "is it a good idea", "are they safe", "is that safe")):
        return ("Generally yes, if you go through a service with verified profiles and reviews, like your employer's "
                "program, your region's ride-match service or BlaBlaCar. Read the driver's ratings, meet somewhere "
                "public for the first ride, share the trip, name and plate with a friend, and don't get in if "
                "anything feels off.")
    return ("Check that the car, plate and driver match the profile, read their ratings and reviews, and meet "
            "somewhere public for the first ride. Share the trip, the driver's name and the plate with a friend, sit "
            "where you can get out easily, and skip the ride if anything feels off; services with verified profiles, "
            "like an employer program or BlaBlaCar, are the safest place to find riders.")


ENTRIES = [
    {"id": "transport.taxi.card_payment",
     "any": ["credit card", "credit cards", "debit card", "debit cards", "card", "cards", "apple pay", "google pay",
             "contactless", "cash only", "pay by card", "pay with card", "pay with a card", "pay with my card",
             "take card", "take cards"],
     "also": [_CAB],
     "not": ["uber", "lyft", "rental", "rent a car", "insurance", "gift card", "sim card", "business card", "points",
             "lost", "left my", "forgot"],
     "answers": ["Most licensed taxis in big cities take cards now: New York's yellow cabs, London's black cabs and "
                 "Paris taxis have to accept them, and many have a tap-to-pay screen in the back. Smaller towns and "
                 "some independent drivers still prefer cash, so ask before you set off and keep a little cash for "
                 "the tip."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.taxi.refused_fare",
     "any": ["refuse", "refused", "refuses", "refusing", "turned me down", "would not take me", "will not take me",
             "did not want to take me", "kicked me out", "too short", "short trip", "short ride", "short fare",
             "too close", "not worth it", "only takes long"],
     "also": [_CAB],
     "not": ["uber", "lyft", "tip", "tips", "dog", "service dog", "card", "cards", "credit card"],
     "answers": ["In most big cities a licensed taxi isn't allowed to turn down a fare because the trip is short or "
                 "because of where you're going; New York, London and Paris all ban it. Write down the cab's license "
                 "or medallion number, the time and the place, and report it to the local taxi authority, such as "
                 "311 in New York."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.ride.lost_item",
     "any": ["left my", "lost my", "forgot my", "left something", "left a", "left behind", "lost and found",
             "lost property", "get it back", "get my"],
     "also": [_CAB + _HAIL + ["bus", "buses", "train", "trains", "subway", "metro", "tube", "driver"],
              ["left my", "lost my", "forgot my", "left something", "left a", "left behind", "lost and found",
               "lost property", "left it", "dropped my"]],
     "not": ["locked my keys", "left my lights", "left my car", "left my headlights", "missed my", "luggage limit",
             "toddler", "my kid", "my dog"],
     "answers": [_lost],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.taxi.wheelchair",
     "any": ["wheelchair", "wheelchairs", "power chair", "mobility scooter", "walker", "accessible taxi",
             "accessible cab", "accessible taxis", "accessible cabs", "wheelchair accessible"],
     "also": [_CAB + _HAIL],
     "not": ["airport wheelchair", "airline", "flight", "plane", "bus", "train", "options", "know of any",
             "know any", "recommend", "find a", "looking for", "any services", "which companies"],
     "answers": [_wheelchair],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.carpool.strangers",
     "any": ["stranger", "strangers", "do not know", "never met", "app", "apps", "online", "blablacar", "safe",
             "safety", "carpool*", "ride share", "rideshare", "ride sharing", "share a ride", "sharing a ride"],
     "also": [["carpool*", "car pool*", "ride share", "rideshare", "ride sharing", "share a ride", "sharing a ride",
               "blablacar", "ride board", "ride match*"],
              ["stranger", "strangers", "do not know", "never met", "app", "apps", "online", "blablacar",
               "facebook", "craigslist", "ride board"],
              ["safe", "safely", "safety", "dangerous", "danger", "risky", "risk", "risks", "trust", "creepy",
               "worried", "nervous", "scared", "careful", "precautions", "sketchy", "check before",
               "before getting in", "before i get in", "look out for", "verify", "red flags"]],
     "not": ["uber eats", "doordash", "insurance", "taxable", "tax", "gas money", "split"],
     "answers": [_strangers],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.traffic_apps",
     "any": ["traffic app", "traffic apps", "live traffic", "real time traffic", "traffic updates", "traffic update",
             "traffic info", "traffic conditions", "traffic reports", "navigation app", "navigation apps", "gps app",
             "gps apps", "map app", "maps app", "waze", "google maps", "apple maps"],
     "also": [["best", "which", "recommend", "good", "what app", "what apps", "better", "vs", "versus", "or"]],
     "not": ["offline", "hiking", "trail", "trails", "bike", "cycling", "subway", "transit", "bus", "train",
             "location sharing", "share my location", "battery", "walking", "walk", "transit directions"],
     "answers": ["Google Maps and Waze are the best for live traffic: both use real-time data from millions of "
                 "drivers to show jams and reroute you around them, and Waze adds crowd-reported crashes, hazards "
                 "and speed traps. Apple Maps works well on iPhone and CarPlay, and your state's 511 site shows road "
                 "work and closures."],
     "ask": ""},
]
