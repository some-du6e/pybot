"""Mountain hazards on a trip: staying safe from avalanches when skiing, boarding or hiking in snow.
Ski injuries and lessons are the sports module's (skiing.safety); this answers the avalanche itself."""

ENTRIES = [
    {"id": "weather.snow.avalanche_safety",
     "any": ["avalanche*", "snow slide*"],
     "also": [["safe", "safety", "stay safe", "keep safe", "be safe", "worried", "worry", "worries", "scared",
               "afraid", "nervous", "concerned", "what should i do", "what do i do", "what to do",
               "what should we do", "tips", "advice", "prepare*", "risk*", "danger*", "protect*", "avoid*",
               "survive", "precaution*", "careful"]],
     "not": ["debt*", "loan*", "credit card*", "snowball", "method", "hockey", "nhl", "colorado avalanche",
             "avalanche game*", "avalanche fan*", "ticket*", "of emails", "of messages", "of work"],
     "answers": ["Check the avalanche forecast for the area before you go (avalanche.org in the US lists the "
                 "regional centers) and stick to open, patrolled runs inside the resort boundary, where "
                 "avalanches are controlled; never duck a rope into closed terrain. If you head off-piste or "
                 "into the backcountry, take an avalanche course first, go with a buddy, and carry a beacon, "
                 "probe and shovel you know how to use."],
     "ask": ""},
]
