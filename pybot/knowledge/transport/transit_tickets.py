"""Buying transit tickets and passes ahead: "Can I buy metro tickets online before my trip?", "Do I
need a ticket before I get on the bus?", and the same ask right after "What's the best way to
get around the city?", where the contextual reading (pybot/memory/followup.py) used to answer
the earlier question again. Fares themselves ("How much is a bus ticket?") are the live
module's transit.fare; plane and train trips between cities have their own entries."""

_TRANSIT = ["metro", "metros", "subway", "subways", "underground", "the tube", "bus", "buses", "tram", "trams",
            "streetcar*", "light rail", "public transport*", "public transit", "transit", "get around",
            "getting around", "around the city", "around town", "city transport*", "local transport*"]
_TICKET = ["ticket*", "pass", "passes", "travel card", "travelcard", "transit card", "fare card", "metro card",
           "metrocard", "day pass", "week pass", "weekly pass"]
_BUY = ["buy", "buying", "purchase", "purchasing", "book", "booking", "get", "getting", "online", "in advance",
        "ahead", "beforehand", "before i", "before we", "app", "apps", "on my phone", "phone", "pay", "paying",
        "where", "need a ticket", "need tickets"]

ENTRIES = [
    {"id": "transport.transit.tickets_ahead",
     "any": _TICKET,
     "also": [_TRANSIT, _BUY],
     "not": ["flight*", "plane*", "airline*", "airfare*", "concert*", "show", "shows", "festival*", "museum*",
             "theme park*", "amusement park*", "zoo", "game", "match", "movie*", "cinema", "parking", "speeding",
             "how much", "cost*", "price*", "lost", "refund*", "fined", "boarding pass", "passport",
             "bus tour*", "tour bus", "pass by", "passes by", "passed", "pass out"],
     "answers": ["In most cities, yes: the transit system's official app sells single tickets and day or week "
                 "passes, so you can buy before you go and just scan your phone, and many systems also let you tap "
                 "a contactless bank card or phone at the gate. Station machines sell tickets too, and a day pass "
                 "pays off if you'll ride three or more times a day."],
     "ask": ""},
]
