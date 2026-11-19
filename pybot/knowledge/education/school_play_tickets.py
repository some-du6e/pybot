"""Tickets for a school play, musical or concert: "Do we need tickets for the school musical?",
"Is the spring play free to attend?", "Where do I get tickets for my daughter's play?", alone or
right after "I'm looking for details about the school play", where the contextual reading
(pybot/memory/followup.py) had nothing on tickets and gave the earlier topic again. Costumes,
lines, nerves and recording the show are in school_event_aspects.py."""

_SHOW = ["school play*", "the play", "a play", "class play", "spring play", "winter play", "christmas play",
         "holiday play", "school musical*", "the musical", "spring musical", "school show*", "school production*",
         "drama club", "school concert*", "band concert*", "choir concert*", "winter concert*", "spring concert*",
         "school performance*", "nativity", "talent show"]
_SCHOOL = ["school", "schools", "drama club", "class", "classes", "student*", "kid", "kids", "child", "children",
           "son", "daughter", "my boy", "my girl", "parent", "parents", "pta", "grade", "grader", "teacher*"]

ENTRIES = [
    {"id": "education.event.play_tickets",
     "any": ["ticket*", "admission", "free to attend", "free to go", "free to watch", "cost to attend",
             "pay to attend", "pay to get in", "pay to watch", "charge for", "charge to"],
     "also": [_SHOW, _SCHOOL],
     "not": ["broadway", "west end", "theater district", "theatre district", "hamilton", "lion king", "wicked",
             "football", "basketball", "soccer", "baseball", "game", "games", "prom", "dance", "field trip",
             "fundraiser", "raffle", "sell tickets", "selling tickets", "sell more", "design", "print"],
     "answers": ["Most school plays charge a little, usually about $5 to $15 a ticket, sold through the school's "
                 "website or office, by the drama club or at the door, and some performances are free or ask for a "
                 "donation instead. The school newsletter or the drama teacher will have the details, and the most "
                 "popular nights can sell out, so it's worth buying early."],
     "ask": ""},
]
