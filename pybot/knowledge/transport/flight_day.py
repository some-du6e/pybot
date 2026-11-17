"""Flight day: cancellations, missed connections, layover length, PreCheck, seats, bag fees and
liquids (task #147; airports in depth are task #104).

The plane row in transport_modes answers carry-on size, ears, pets, kids and fear of flying, and
the travel fallback topics (pybot/topics/travel.py) answer arrival times and security in
general. These entries answer the narrower asks both got wrong. transport_modes stands down on
bag-fee asks (its `fees` aspect has no cells), so bag_fees answers them. Liquids carry a weight:
"packing for a flight" makes the plane row answer from its general tips cell (0.65)."""

FLYING = ["flight", "flights", "fly", "flying", "plane", "planes", "airplane", "airline", "airlines", "airport",
          "airports", "economy"]

ENTRIES = [
    {"id": "transport.flight_day.cancelled",
     "any": ["cancelled", "canceled", "cancellation", "cancellations", "cancel my flight", "cancels my flight"],
     "also": [["flight", "flights", "airline", "airlines", "plane"]],
     "not": ["hotel", "hotels", "insurance", "cruise", "train", "trains", "bus", "tour", "concert", "show", "event",
             "subscription", "membership", "should i cancel", "want to cancel", "how do i cancel", "how to cancel",
             "can i cancel"],
     "answers": ["Rebook right away: queue at the airline desk while you call or use the airline's app, since whichever "
                 "answers first can put you on the next flight, usually free. If you'd rather not fly, US rules give "
                 "you a full cash refund, and in the EU or UK you may also be owed 250 to 600 euros when the airline "
                 "cancels at short notice. Ask for meal or hotel vouchers if you're stuck overnight."],
     "ask": ""},
    {"id": "transport.flight_day.missed_connection",
     "any": ["missed my connection", "miss my connection", "missed connection", "missed connecting flight",
             "miss my connecting flight", "missing my connecting flight", "miss a connection", "miss the connection",
             "missed my connecting", "miss my connecting", "missed the connecting flight", "missing my connection",
             "miss it", "if i miss", "miss my flight", "miss the flight", "miss the second flight"],
     "also": [["connecting", "connection", "connections", "layover", "transfer", "second flight"]],
     "answers": ["If both flights are on one ticket, the airline has to rebook you on the next available flight at no "
                 "cost, so head straight to a transfer desk or the airline's app, and ask for meal or hotel vouchers if "
                 "you're stuck overnight. If you booked two separate tickets, the second airline owes you nothing, which "
                 "is why separate tickets need a long layover."],
     "ask": ""},
    {"id": "transport.flight_day.layover_length",
     "any": ["how long of a layover", "how long a layover", "how long should a layover be", "how long should my layover be",
             "time between flights", "time do i need between", "layover long enough", "enough time for a layover",
             "enough time to connect", "enough time to make my connection", "minimum connection time", "short layover",
             "tight connection", "tight layover", "long enough layover", "time for a connection", "layover time",
             "how much time for a layover", "connection time", "connecting flight is tight", "connection is tight",
             "tight connecting flight"],
     "answers": ["Allow at least 1 hour for a domestic connection and 2 to 3 hours for an international one, especially "
                 "if you have to clear immigration, collect bags or change terminals. Big hubs like Chicago O'Hare, "
                 "London Heathrow or Paris Charles de Gaulle deserve extra time, and if the two flights are on separate "
                 "tickets, leave at least 3 hours."]},
    {"id": "transport.flight_day.precheck",
     "any": ["tsa precheck", "precheck", "pre check", "global entry", "clear plus"],
     "also": [["worth", "worth it", "should i get", "how much", "cost", "costs", "price", "difference", "vs", "versus",
               "apply", "sign up", "get it", "information", "benefits", "which"]],
     "answers": ["If you fly more than once or twice a year from US airports, usually yes: TSA PreCheck costs about $80 "
                 "for five years and lets you keep your shoes, belt and light jacket on and leave laptops and liquids in "
                 "your bag, in lines that usually take under 10 minutes. If you travel abroad, Global Entry, about $120 "
                 "for five years, includes PreCheck and speeds you through customs coming home."]},
    {"id": "transport.flight_day.seat",
     "any": ["choose a seat", "choose a good seat", "choosing a seat", "pick a seat", "picking a seat", "best seat",
             "best seats", "window or aisle", "aisle or window", "window seat", "aisle seat", "where to sit",
             "where should i sit", "seat selection", "which seat", "good seat", "best place to sit", "place to sit",
             "best spot to sit", "best row", "best rows"],
     "also": [FLYING],
     "not": ["train", "trains", "bus", "car", "kids", "baby", "toddler", "concert", "theater", "theatre", "stadium",
             "movie", "upgrade"],
     "answers": ["Pick a window if you want to sleep or look out and an aisle if you like getting up without climbing over "
                 "anyone. Seats over the wings feel the least turbulence, seats near the front get you off first, and "
                 "exit rows have the most legroom. Check the seat map when you book to avoid rows that don't recline or "
                 "sit next to the toilets."]},
    {"id": "transport.flight_day.bag_fees",
     "any": ["baggage fee*", "bag fee*", "luggage fee*", "checked bag", "checked bags", "checked luggage",
             "checked baggage", "check a bag", "check my bag", "check a suitcase"],
     "also": [["cost", "costs", "charge", "charges", "fee", "fees", "pay", "price", "prices", "how much", "free",
               "expensive", "cheap"]],
     "answers": ["On most US airlines the first checked bag costs about $35 to $40 each way and the second about $45 to "
                 "$50, a little less if you pay online ahead. A standard carry-on is free on most fares except basic "
                 "economy and budget airlines like Spirit and Frontier, and an airline credit card or elite status "
                 "often waives the first checked bag."]},
    {"id": "transport.flight_day.liquids",
     "any": ["liquids", "liquid", "toiletries", "3 1 1", "shampoo", "sunscreen", "lotion", "perfume", "contact solution",
             "water bottle", "bottled water", "bottle of water", "toothpaste", "mouthwash"],
     "also": [["security", "tsa", "carry on", "carry ons", "hand luggage", "plane", "flight", "airport", "fly",
               "flying"]],
     "not": ["checked bag", "checked luggage", "food", "snacks"],
     "weight": 0.1,
     "answers": ["Liquids in your carry-on must be in containers of 3.4 oz (100 ml) or less, all fitting in one clear "
                 "quart-size (1-liter) bag, one bag per person; bigger bottles go in checked luggage, and an empty "
                 "water bottle can come through to fill afterward. Gels, creams and sprays count as liquids too. Medicine, baby formula and breast milk are allowed in "
                 "larger amounts if you tell the officer at screening."]},
    {"id": "transport.flight_day.biggest_us_airports",
     "any": ["airport", "airports"],
     "also": [["biggest", "largest", "busiest", "major", "main"],
              ["in the us", "the us", "u s", "usa", "united states", "america", "american"]],
     "answers": ["The busiest US airports are Atlanta's Hartsfield-Jackson, also the world's busiest with over 100 million "
                 "passengers a year, then Dallas/Fort Worth, Denver, Los Angeles (LAX) and Chicago O'Hare. By land "
                 "area, Denver International is the largest in the US."]},
]
