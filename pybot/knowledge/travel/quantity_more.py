"""How long an airport train into the city takes (task #977), asked on its own or after advice about
taking it ("Is the train from the airport to the city center a good idea?" -> "How long does it take?")."""

ENTRIES = [
    {"id": "travel.airport.train_ride_time",
     "any": ["airport", "airports"],
     "also": [["train", "trains", "rail", "express", "metro", "subway", "light rail", "skytrain"],
              ["how long", "how many minutes", "how much time", "how quick", "how fast"]],
     "not": ["arrive", "security", "layover", "connection", "check in", "boarding", "flight", "flights"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Expect 20 to 45 minutes on most airport rail links into the city center, longer if the line makes "
                 "many stops; express services are quicker (the Heathrow Express takes 15 minutes) but cost more than "
                 "local trains."]},
]
