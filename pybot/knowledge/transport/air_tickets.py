"""Airline tickets (task #57): when to book and which days are cheapest, the cabin classes and whether an
upgrade pays, basic economy, refunds and changes, budget airlines, boarding passes and airline miles.

The fallback's travel.flights tip answers "how do I find cheap flights?"; compare answers one class
against another ("economy or business?"); transport_modes' plane row answers the flight itself. Weights:
"cheapest day to fly" otherwise goes to the shopping price-comparison entry (0.71), and "airline miles,
how do they work?" to the plane's how-it-works cell (0.76)."""

FLIGHT = ["flight", "flights", "fly", "flying", "airfare", "airfares", "plane ticket", "plane tickets", "airline",
          "airlines", "airline ticket", "airline tickets", "plane", "planes", "air travel"]
NOT_OTHER = ["train", "trains", "hotel", "hotels", "concert", "concerts", "bus", "cruise", "event", "events", "airbnb",
             "rental car", "car rental", "movie", "game", "taxi", "taxis", "cab", "cabs", "uber", "lyft", "rideshare",
             "shuttle", "car service"]

ENTRIES = [
    # A bare statement ("I'm looking for information about airline tickets.") gets the essentials and a question
    # about what they need; any question goes to the entries below or other modules ("?" is a token).
    {"id": "transport.air_tickets.overview",
     "any": ["airline ticket", "airline tickets", "plane ticket", "plane tickets", "flight tickets", "air tickets",
             "airfare", "airfares", "air fare", "air fares", "booking flights", "booking a flight", "flight booking",
             "buying plane tickets", "buying a plane ticket"],
     "also": [["information", "info", "details", "know about", "learn about", "learning about", "help with",
               "questions about", "looking for", "interested in"]],
     "not": ["?"] + NOT_OTHER,
     "answers": ["Fares are usually lowest when you compare dates on Google Flights or Skyscanner, fly midweek, and book "
                 "about 1 to 3 months ahead for domestic trips or 2 to 6 months for international ones. Check what the "
                 "fare includes, since bags and seat choice often cost extra on basic and budget fares."],
     "ask": "What would you like to know: prices, baggage or changing a ticket?"},
    {"id": "transport.air_tickets.cheapest_day",
     "any": ["cheapest day", "cheapest days", "cheaper on tuesday", "cheaper on tuesdays", "tuesday", "tuesdays",
             "cheapest time to fly", "cheaper to fly on", "cheapest day of the week", "best day to book",
             "best day to buy", "best day to fly", "cheaper on weekdays", "cheaper midweek", "day of the week"],
     "also": [FLIGHT + ["book", "booking", "tickets"]],
     "not": NOT_OTHER,
     "weight": 0.1,
     "answers": ["The day you fly matters more than the day you book: Tuesday, Wednesday and Saturday flights are often "
                 "the cheapest and Fridays and Sundays the dearest, while the old 'book on a Tuesday' trick no longer "
                 "really holds. Google Flights' date grid or price graph shows the cheapest days for your route."],
     "ask": ""},
    {"id": "transport.air_tickets.when_to_book",
     "any": ["when to book", "when should i book", "best time to book", "best time to buy", "how far in advance",
             "how early should i book", "how early to book", "book in advance", "booking in advance", "book early",
             "last minute", "prices go down", "prices drop", "wait to book", "cheaper closer", "book ahead",
             "cheapest time to book", "cheapest time to buy", "cheapest month to fly", "how far ahead",
             "how early do i need to book"],
     "also": [FLIGHT + ["tickets"]],
     "not": NOT_OTHER,
     "answers": ["Book domestic flights about 1 to 3 months ahead and international ones 2 to 6 months ahead, earlier for "
                 "holidays and summer. Last-minute deals are rare, since fares usually climb in the final two weeks, so "
                 "set a price alert on Google Flights or Kayak and book when the fare dips."],
     "ask": "Where are you flying to?"},
    {"id": "transport.air_tickets.cabin_classes",
     "any": ["classes on a plane", "classes on planes", "classes on a flight", "classes of travel", "travel classes",
             "cabin classes", "seat classes", "classes of seats", "classes of tickets", "ticket classes", "different classes",
             "types of seats", "kinds of seats", "seating classes", "class of service"],
     "also": [FLIGHT + ["seats", "cabin", "ticket", "tickets"]],
     "not": NOT_OTHER + ["school", "college", "yoga", "gym", "cooking"],
     "answers": ["Most airlines sell four cabins: economy, with a standard seat; premium economy, with a wider seat and "
                 "more legroom for roughly 1.5 to 2 times the fare; business class, with lie-flat beds on long flights; "
                 "and first class, the most private and pricey, offered on fewer routes. Many airlines also sell basic "
                 "economy, a cheaper fare with no seat choice or changes."],
     "ask": ""},
    {"id": "transport.air_tickets.upgrade_worth",
     "any": ["first class", "business class", "premium economy", "lie flat", "upgrade", "upgrading"],
     "also": [["worth", "worth it", "should i", "splurge", "pay extra", "pay more", "worth the", "good value", "is it"],
              FLIGHT + ["seat", "seats", "cabin", "class"]],
     "not": NOT_OTHER + ["mail", "stamp", "stamps", "phone", "laptop", "computer", "software", "education", "school",
                         "university", "college"],
     "answers": ["It pays off mainly on long overnight flights, where a lie-flat bed in business or first lets you arrive "
                 "rested, or when you can upgrade with miles; on flights under about four hours the extra space rarely "
                 "justifies paying several times the economy fare. Premium economy is the middle ground, with more "
                 "legroom for roughly 1.5 to 2 times the price."],
     "ask": ""},
    {"id": "transport.air_tickets.basic_economy",
     "any": ["basic economy"],
     "answers": ["Basic economy is the cheapest fare: you get a seat and a personal item that fits under it, but no seat "
                 "choice until check-in, the last boarding group, and usually no changes or refunds; on some airlines, "
                 "like United, it doesn't include a full-size carry-on either. It's a good deal for short trips when you "
                 "pack light and your plans are firm."],
     "ask": ""},
    {"id": "transport.air_tickets.refunds_changes",
     "any": ["refund", "refunds", "refundable", "non refundable", "nonrefundable", "cancel my flight", "cancel my ticket",
             "cancel the flight", "change my flight", "change my ticket", "change the date", "change fee", "change fees",
             "flight credit", "travel credit", "24 hour rule", "free cancellation", "if i cancel", "change it later",
             "change my ticket later", "change my booking"],
     "also": [FLIGHT + ["ticket", "tickets", "fare", "fares", "booked"]],
     "not": NOT_OTHER + ["store", "shop", "order", "online order", "package", "amazon", "item", "gym", "subscription"],
     "answers": ["In the US you can cancel almost any ticket for a full refund within 24 hours of booking, if you booked at "
                 "least a week before the flight, and you're owed a refund if the airline cancels or badly changes your "
                 "flight. Otherwise most main-cabin fares on the big US airlines have no change fee, so you can change or "
                 "cancel for a credit, while basic economy usually can't be changed at all."],
     "ask": ""},
    {"id": "transport.air_tickets.budget_airlines",
     "any": ["budget airline", "budget airlines", "low cost airline", "low cost airlines", "budget carrier",
             "budget carriers", "low cost carrier", "low cost carriers", "ultra low cost", "spirit airlines",
             "frontier airlines", "fly spirit", "flying spirit", "fly frontier", "flying frontier", "ryanair", "easyjet",
             "allegiant", "cheap airline", "cheap airlines"],
     "also": [["worth", "good", "safe", "should i", "fly", "flying", "pros", "cons", "catch", "hidden fees", "any good",
               "really"]],
     "answers": ["Budget airlines like Spirit, Frontier, Ryanair and easyJet are just as safe and can be much cheaper if "
                 "you pack light: the base fare covers only a seat and a small personal item, and carry-on and checked "
                 "bags, seat choice and sometimes airport check-in cost extra. Add those fees up before you compare, and "
                 "expect fewer backup flights if yours is canceled."],
     "ask": ""},
    {"id": "transport.air_tickets.boarding_pass",
     "any": ["boarding pass", "boarding passes", "print my ticket", "print the ticket", "print my boarding",
             "print out my ticket", "mobile boarding", "e ticket", "e tickets", "print my plane ticket"],
     "not": ["train", "concert", "movie", "event", "bus"],
     "answers": ["Usually not: once you check in online, most airlines let you use a mobile boarding pass in their app or "
                 "your phone's wallet, scanned at security and the gate. Screenshot it or print a copy in case your phone "
                 "dies, and on budget airlines like Ryanair check in online first, since checking in at the airport costs "
                 "extra."],
     "ask": ""},
    {"id": "transport.air_tickets.miles",
     "any": ["airline miles", "frequent flyer", "frequent flier", "frequent flyers", "air miles", "award ticket",
             "award tickets", "award flight", "award flights", "miles program", "mileage program", "airline points",
             "airline loyalty", "skymiles", "aadvantage", "mileageplus"],
     "also": [["miles", "points", "frequent", "loyalty", "reward", "rewards", "program", "programs", "earn", "redeem",
               "work", "worth", "use", "award"]],
     "weight": 0.2,
     "answers": ["Airline miles are loyalty points: you earn them by flying an airline or its partners, or with a "
                 "co-branded credit card, and spend them on award flights, upgrades or seats. Join the free program of the "
                 "airline or alliance you fly most (Star Alliance, oneworld or SkyTeam), since spreading flights across "
                 "many programs means you rarely earn enough for a free ticket."],
     "ask": ""},
]
