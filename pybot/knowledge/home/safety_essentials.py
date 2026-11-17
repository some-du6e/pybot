"""Asks for the single essential item behind a fire-safety worry ("What does every house need first
to stay safe from fires?") lead with working smoke alarms, where home.safety.fire_prevention gives the
whole list (task #80; smoke alarms are a home_things row)."""

MOST = ["most important", "most essential", "number one", "single most", "one thing", "first thing", "top priority",
        "must have", "must haves", "essential", "essentials"]

ENTRIES = [
    {"id": "home.safety.fire_most_important",
     "any": MOST,
     "also": [["fire safety", "fire", "fires", "house fire*", "home fire*", "fire safe", "fire prevention"],
              ["home", "house", "apartment", "flat", "family", "have", "need", "own", "get", "buy", "every"]],
     "not": ["forest", "wildfire*", "camp*", "fire pit*", "firepit*", "bonfire*", "fireworks", "school", "office",
             "work", "insurance", "grease", "pan", "pans", "fired", "firing", "on fire", "fire sign", "fire type",
             "cause", "causes", "caused", "start", "starts", "started", "leading"],
     "answers": ["Working smoke alarms are the single most important thing: have one inside every bedroom, outside "
                 "each sleeping area and on every level, test them monthly and replace them every 10 years. After "
                 "that, keep a fire extinguisher in the kitchen and plan two ways out of each room."],
     "ask": ""},
]
