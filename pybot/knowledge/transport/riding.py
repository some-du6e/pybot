"""Riding along: why motion sickness happens, ginger for it, escalator etiquette and taking a car on
a ferry (task #147).

Tips against motion sickness on a named mode are transport_modes cells ("car sick on road trips")
and the fallback topic travel.motion_sickness; these entries answer the why and the ginger asks.
Which cruise cabin to book is the cruise row's cabin cell (modes_air_water.py)."""

SICK = ["motion sick*", "motion sickness", "car sick*", "carsick*", "seasick*", "sea sick*", "travel sick*",
        "airsick*", "air sick*"]

ENTRIES = [
    {"id": "transport.riding.motion_sickness_why",
     "any": SICK,
     "also": [["why", "cause", "causes", "caused", "what makes", "how come", "reason", "reasons"]],
     "not": ["dog", "dogs", "puppy", "cat", "cats", "pet", "pets", "medicine", "medication", "pills", "patch", "ginger"],
     # the car and boat rows answer with prevention tips (0.76), which do not say why it happens
     "weight": 0.2,
     "answers": ["Motion sickness happens when your inner ear senses movement that your eyes don't see, like reading in a "
                 "moving car or sitting below deck on a boat, and the brain's mixed signals trigger nausea. Children "
                 "aged 2 to 12, pregnant women and people who get migraines are the most prone, and some people's "
                 "balance systems are simply more sensitive."]},
    {"id": "transport.riding.ginger",
     "any": ["ginger"],
     "also": [SICK],
     "not": ["pregnan*", "morning sickness", "chemo", "chemotherapy", "hair", "cat", "cats"],
     "answers": ["Ginger does help some people: studies find it modestly eases nausea, so ginger chews or capsules of "
                 "about 1 gram half an hour before the trip are worth a try. For stronger relief, over-the-counter "
                 "meclizine (Bonine) or dimenhydrinate (Dramamine), taken an hour ahead, work better, and keeping your "
                 "eyes on the horizon helps either way."]},
    {"id": "transport.riding.escalator",
     "any": ["escalator", "escalators"],
     "also": [["stand", "standing", "walk", "walking", "left", "right", "side", "etiquette", "rude", "rules", "polite"]],
     "answers": ["In the US, Canada, the UK and most of Europe, stand on the right and walk on the left, including on the "
                 "London Underground. It flips in Tokyo and most of Australia, where you stand on the left, though "
                 "Osaka stands on the right. When in doubt, copy the people ahead of you."]},
    {"id": "transport.riding.car_on_ferry",
     "any": ["car on the ferry", "car on a ferry", "car onto the ferry", "car onto a ferry", "drive onto the ferry",
             "drive on the ferry", "vehicle on the ferry", "car ferry", "car ferries", "bring my car", "take my car",
             "bringing my car", "taking my car", "bring the car", "take the car", "bring a car", "take a car"],
     "also": [["ferry", "ferries"]],
     "answers": ["Most island and coastal ferries carry cars: book a vehicle space ahead, especially in summer and on "
                 "weekends, since car decks sell out long before foot-passenger seats, and arrive 30 to 60 minutes early "
                 "for check-in. You usually can't stay on the car deck during the crossing, so take what you need "
                 "upstairs with you."],
     "ask": ""},
    {"id": "transport.riding.cruise_destinations",
     "any": ["destination", "destinations", "where to go", "where should i go", "best places", "places to go",
             "itinerary", "itineraries", "routes", "where do cruises go"],
     "also": [["cruise", "cruises", "cruising"]],
     "not": ["river cruise*", "line", "lines", "kids", "family", "families", "cheap", "cheapest", "budget"],
     "answers": ["The most popular cruise destinations are the Caribbean and the Bahamas, sailed year-round, then the "
                 "Mediterranean, Alaska's Inside Passage from May to September, Mexico's Pacific coast, Northern Europe "
                 "and the Norwegian fjords, and Hawaii. The Caribbean makes the easiest first cruise, while Alaska and the "
                 "fjords are the most scenic."],
     "ask": "Have you cruised before?"},
    {"id": "transport.riding.sailing_upwind",
     "any": ["against the wind", "into the wind", "upwind", "sail upwind", "tacking", "tack"],
     "also": [["sail", "sails", "sailing", "sailboat", "sailboats", "boat", "boats", "yacht", "yachts"]],
     "answers": ["A sailboat can't sail straight into the wind, but it can sail at about 45 degrees to it: the curved sail "
                 "works like an airplane wing, so air flowing around it creates a force that pulls the boat forward and "
                 "sideways, and the keel underneath resists the sideways push. To reach a point upwind, sailors zigzag "
                 "back and forth, which is called tacking."]},
]
