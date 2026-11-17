"""Fallback topics: travel subtopics, one part of a trip each.

The area default (travel.general) and the broad trip topics (packing, airport, flights, stays)
live in leisure.py. Each topic here takes asks that a broad one answered with the wrong
specifics: a layover ask got airport arrival times, "what should I bring camping" got suitcase
packing, food through airport security got computer security. Format in pybot/topics/__init__.py."""

TRIP = ["trip", "trips", "travel*", "vacation*", "holiday*", "abroad", "overseas", "foreign", "international",
        "country", "countries", "europe", "asia", "japan", "china", "mexico", "france", "italy", "spain",
        "germany", "uk", "england", "thailand", "australia", "visit", "visiting"]
MONEY_TIP = ("Pay with a credit card that has no foreign transaction fees, and withdraw local cash from a bank ATM on "
             "arrival, which beats airport exchange counters. Carry a little cash for taxis and markets, tell your bank "
             "you're traveling, and always pay in the local currency.")
FLYING = ["plane", "planes", "flight", "flights", "airplane*", "flying", "fly", "airline*", "aircraft"]

TOPICS = [
    {"id": "travel.layover",
     "any": ["layover*", "stopover*", "connecting flight*", "tight connection", "missed my connection",
             "miss my connection", "miss a connection", "missed connection*"],
     # gated so it outranks travel.airport when "airport" is in the ask ("What can I do at the airport?")
     "also": [FLYING + ["airport*", "hour", "hours", "terminal*", "lounge*", "long", "short", "overnight", "connection*"]],
     "tip": "On a layover of five hours or more, check whether you can leave the airport (visa rules and security take time), or try a lounge day pass, spa or sleep pod. For a short connection, find your next gate as soon as you land; airlines rebook you if their delay makes you miss it.",
     "ask": "How long is the layover?"},
    {"id": "travel.airport_security",
     "any": ["airport security", "through security", "security check*", "security line*", "tsa", "liquids in",
             "liquid rule*", "liquid limit*", "bring food", "take food", "bring on a plane", "bring on the plane",
             "take on a plane", "take on the plane", "allowed on a plane", "allowed on the plane",
             "allowed in carry on", "allowed in my carry on"],
     "tip": "At security, liquids, gels and aerosols go in containers of 100 ml (3.4 oz) or less, all in one clear quart-size bag, and laptops may need to come out. Solid food is fine, while knives, flammables and larger liquids belong in checked bags; check the TSA's list for anything unusual.",
     "ask": ""},
    {"id": "travel.currency",
     "any": ["exchange currency", "currency exchange", "exchange money", "exchange my money", "foreign currency",
             "local currency", "foreign transaction fee*", "travel money", "money abroad", "cash abroad",
             "travel credit card*"],
     "tip": MONEY_TIP,
     "ask": "Which country are you going to?"},
    {"id": "travel.money",
     "any": ["currency", "exchange rate*", "money exchange", "exchange cash", "local cash", "how much cash", "atm",
             "atms", "credit card*", "debit card*", "pay abroad", "paying abroad", "spending money", "carry cash",
             "bring cash", "use cash"],
     "also": [TRIP],
     "not": ["credit card debt", "credit score"],
     "tip": MONEY_TIP,
     "ask": "Which country are you going to?"},
    {"id": "travel.budget",
     "any": ["on a budget", "budget trip*", "budget travel*", "cheap trip*", "cheap vacation*", "travel cheap*",
             "affordable trip*", "affordable vacation*", "budget vacation*", "budget friendly", "save money",
             "saving money", "cheapest way", "low budget", "tight budget"],
     "also": [TRIP],
     "tip": "Travel off-season or midweek, set fare alerts on Google Flights or Skyscanner, and stay in hostels, guesthouses or places with a kitchen. Eat where locals eat, use transit and free walking tours, and pick places where money goes further, like Portugal or Vietnam.",
     "ask": "Where are you hoping to go?"},
    {"id": "travel.phone_abroad",
     "any": ["roaming", "esim*", "sim card*", "international plan", "international data", "data abroad",
             "phone abroad", "use my phone", "phone plan", "cell phone plan", "mobile data", "cell service",
             "phone service", "data plan"],
     "also": [TRIP],
     "tip": "Check your carrier's international pass, often about $10 a day, or install a travel eSIM from Airalo or Holafly for a few dollars per gigabyte before you go. Keep data roaming off until it's set up, download offline maps, and call over Wi-Fi with WhatsApp or FaceTime.",
     "ask": "Which country are you visiting?"},
    {"id": "travel.fear_of_flying",
     # flying words gated by fear words, so "anxious about flying ... calm down on the plane" beats stress
     "any": ["fear of flying", "afraid of flying", "scared of flying", "nervous flyer*", "anxious flyer*",
             "flight anxiety", "flying anxiety", "terrified of flying", "afraid to fly", "scared to fly",
             "nervous to fly", "flying", "flight", "flights", "plane", "planes", "airplane*", "turbulence",
             "takeoff", "landing"],
     "also": [["anxious", "anxiety", "nervous", "scared", "afraid", "fear", "fears", "panic*", "terrified", "phobia",
               "frightened"]],
     "tip": "Flying is the safest way to travel per mile, and turbulence is uncomfortable but not dangerous for a modern jet. Pick an aisle seat over the wing, where it's smoothest, breathe slowly (in for 4, out for 6) and keep busy with a show; a fear-of-flying course or the SOAR app helps if it's severe.",
     "ask": ""},
    {"id": "travel.plane_seat",
     "any": ["best seat*", "window seat*", "aisle seat*", "exit row*", "where to sit", "which seat", "seat selection",
             "choose a seat", "pick a seat", "middle seat*", "bulkhead"],
     "also": [FLYING],
     "tip": "It depends what you want: a window to sleep and lean against, an aisle for legroom and getting up freely, and an exit row or bulkhead for the most legroom. Seats over the wings feel the least turbulence, and seats near the front let you get off first.",
     "ask": "Is it a long flight?"},
    {"id": "travel.tipping",
     "any": ["tipping", "to tip", "should i tip", "do i tip", "do you tip", "how much to tip", "much should i tip",
             "not to tip", "gratuity", "gratuities", "tip in", "tip at", "tip waiters", "tip the waiter"],
     "also": [TRIP],
     "tip": "Tipping customs vary: in the US, 15 to 20% at restaurants is expected, while in most of Europe service is included, so rounding up or leaving 5 to 10% for good service is plenty. In Japan and South Korea tipping isn't customary and can even cause confusion.",
     "ask": "Which country are you visiting?"},
    {"id": "travel.camping_gear",
     "any": ["pack", "packing", "bring", "what to bring", "what should i bring", "need to bring", "gear",
             "checklist", "packing list", "what do i need", "essentials"],
     "also": [["camping", "camp", "campsite*", "campground*", "tent", "tents", "backpacking"]],
     "not": ["summer camp", "day camp", "boot camp", "camp counselor*"],
     "tip": "For camping, bring a tent with stakes, a sleeping bag rated for the night's low and a sleeping pad, a headlamp, layers and a rain jacket, a stove with fuel and a lighter, water or a filter, a first-aid kit, sunscreen and bug spray. Pitch the tent once at home first.",
     "ask": "Is it car camping or hiking in?"},
    {"id": "travel.rental_car_types",
     "any": ["types of car*", "kinds of car*", "type of car", "kind of car", "car classes", "what cars", "which car",
             "car size*", "what size car", "size of car"],
     "also": [["rental*", "rent", "renting", "hire", "hiring"]],
     "tip": "Rental companies usually offer economy, compact, midsize and full-size cars, SUVs, minivans and luxury or convertible models. Book online ahead for the best rates, check what insurance your credit card already covers, and photograph the car before you drive off.",
     "ask": "How many people and how much luggage will you have?"},
    {"id": "travel.passport_apply",
     "any": ["get a passport", "getting a passport", "apply for a passport", "applying for a passport",
             "renew my passport", "renewing my passport", "passport renewal", "renew a passport", "new passport",
             "passport application", "first passport"],
     "tip": "In the US, first-time applicants take form DS-11 to a passport acceptance facility, like many post offices, with proof of citizenship such as a birth certificate, photo ID, a passport photo and the fee. Adults can renew by mail or online with form DS-82. Routine processing takes about 4 to 6 weeks.",
     "ask": ""},
    {"id": "travel.cheap_stays",
     "any": ["cheap hotel*", "cheap accommodation*", "affordable hotel*", "budget hotel*", "hotel deal*",
             "save on hotel*", "cheaper hotel*", "best hotel deal*", "hotel price*", "cheap place to stay",
             "cheap places to stay", "budget accommodation*"],
     "tip": "Compare prices on Google Hotels, Booking.com or Expedia, then check the hotel's own site, which often matches it with perks, and book refundable rates early. Staying a bit outside the center near transit, going midweek or off-season, and hostels or guesthouses all cut costs.",
     "ask": "Where are you staying?"},
    # Backpacking as budget travel; backpacking in the wilderness stays with hobbies.hiking.
    {"id": "travel.backpacking",
     "any": ["backpacking", "backpacker*", "backpack trip*", "gap year"],
     "also": [TRIP + ["through", "across", "around the world", "southeast asia", "south america", "hostel*",
                      "interrail", "eurail"]],
     "not": ["trail*", "wilderness", "national park*", "campsite*", "tent*", "hiking", "hike*", "mountain*"],
     "tip": "Pack light in a 40 to 50 liter backpack, book hostels for the first few nights, and save with rail passes, budget airlines and night buses. Keep copies of your passport, carry a card with no foreign fees, and plan a loose route with room to linger.",
     "ask": "Where are you thinking of going?"},
    {"id": "transport.pilot",
     "any": ["become a pilot", "becoming a pilot", "pilot license", "pilot licence", "pilots license",
             "flight school", "learn to fly", "learning to fly", "pilot training", "be a pilot", "airline pilot*"],
     "not": ["drone*", "kite*"],
     "tip": "Start with a discovery flight at a local flight school, then train for a private pilot license: in the US that takes at least 40 flight hours, a medical certificate and written and flight exams, and costs about $10,000 to $20,000. Airline pilots add a commercial license and 1,500 hours.",
     "ask": ""},
]

YESNO = {
    "travel.airport_security": {
        "can:food|snack*|sandwich*|fruit|baby food|lunch|cookies|chocolate": "Yes, solid food like sandwiches, "
            "snacks, fruit and baked goods can go through airport security, but liquid foods like soup, yogurt or "
            "sauces over 100 ml (3.4 oz) must be checked. Fresh fruit, meat and dairy may be banned when you "
            "land in another country.",
    },
}
