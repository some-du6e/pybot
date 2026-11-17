"""What astronauts do and need: how they sleep, eat, use the toilet and exercise in space, why
they wear space suits, how long they stay up, and how long it takes to reach Mars.

The glossary defines astronauts, the ISS, satellites and NASA; space_basics.py has rockets,
astronaut training, floating and the Moon landing; the first person in space is a record
(task #92)."""

_NOT_MUSIC = ["bruno mars", "mars bar*", "chocolate", "concert", "ticket*", "song", "album", "band", "movie", "film",
              "game", "video game", "costume", "halloween", "party", "toy", "lego"]

ENTRIES = [
    {"id": "school.space.astronauts_sleep",
     "any": ["sleep in space", "sleeping in space", "astronauts sleep", "astronaut sleep", "sleep on the space station",
             "sleep on the iss", "astronauts go to sleep", "sleep in zero gravity", "sleep without gravity",
             "sleep in microgravity"],
     "not": _NOT_MUSIC,
     "answers": ["Astronauts on the International Space Station sleep in sleeping bags strapped to the wall of a tiny "
                 "private cabin, about the size of a phone booth, so they don't drift around and bump into things. "
                 "With no up or down, they can sleep in any direction. They aim for about 8 hours, often with eye "
                 "masks and earplugs, because the station is noisy and the Sun rises 16 times a day."]},
    {"id": "school.space.astronaut_food",
     "any": ["eat in space", "eating in space", "astronauts eat", "astronaut eat", "astronaut food", "space food",
             "food in space", "eat on the space station", "eat on the iss", "astronauts drink", "drink in space",
             "food on the space station", "meals in space", "cook in space", "cooking in space"],
     "not": _NOT_MUSIC + ["buy", "museum", "gift", "recipe"],
     "answers": ["Astronauts eat mostly ready-made meals: freeze-dried food they add water to, heat-treated pouches "
                 "like stews and macaroni, nuts and snacks, plus fresh fruit when a supply ship arrives. They use "
                 "tortillas instead of bread, because crumbs could float into equipment or someone's eyes, and they "
                 "drink through straws from sealed pouches."]},
    {"id": "school.space.astronaut_toilet",
     "any": ["bathroom in space", "toilet in space", "toilets in space", "pee in space", "poop in space",
             "go to the bathroom in space", "go to the toilet in space", "space toilet", "space toilets",
             "astronauts go to the bathroom", "astronauts use the bathroom", "astronauts use the toilet",
             "astronauts pee", "astronauts poop", "toilet on the space station", "bathroom on the space station",
             "astronauts go to the toilet"],
     "answers": ["Astronauts use a special toilet that works with suction instead of gravity: a fan pulls urine into a "
                 "hose with a funnel and solid waste into a small seat with a bag. On the International Space Station "
                 "the urine is even filtered and recycled into clean drinking water."]},
    {"id": "school.space.astronaut_exercise",
     "any": ["exercise in space", "exercising in space", "astronauts exercise", "astronaut exercise",
             "work out in space", "working out in space", "exercise on the space station", "exercise on the iss",
             "muscles in space", "bones in space", "muscle in space", "bone loss in space"],
     "not": _NOT_MUSIC,
     "answers": ["Astronauts exercise about two hours a day on the space station, running on a treadmill while "
                 "bungee cords hold them down, cycling on a bike with no seat and lifting on a machine that uses "
                 "vacuum cylinders instead of weights. Without gravity to work against, their muscles and bones "
                 "would otherwise weaken quickly."]},
    {"id": "school.space.space_suits",
     "any": ["space suit", "space suits", "spacesuit", "spacesuits", "astronaut suit", "astronaut suits",
             "astronauts wear"],
     "also": [["why", "what do", "what does", "how do", "how does", "what is", "purpose", "need", "protect",
               "made of", "work", "weigh", "how much"]],
     "not": _NOT_MUSIC + ["kid", "buy", "dress up"],
     "answers": ["Astronauts wear space suits because space would kill them in seconds: there's no air to breathe and "
                 "no air pressure to keep their bodies working. A suit is like a tiny spaceship, giving them oxygen "
                 "and pressure, removing the carbon dioxide they breathe out, and shielding them from temperatures "
                 "that swing from about 120°C in sunlight to -150°C in shadow, plus radiation and tiny meteoroids."]},
    {"id": "school.space.mars_travel_time",
     "any": ["get to mars", "go to mars", "travel to mars", "trip to mars", "reach mars", "fly to mars",
             "journey to mars", "mission to mars", "flight to mars", "getting to mars", "fly from earth to mars",
             "earth to mars"],
     "also": [["how long", "how many months", "how many days", "how many years", "how much time", "time to", "take",
               "takes"]],
     "not": _NOT_MUSIC,
     "answers": ["Getting to Mars takes about seven months with today's rockets, usually six to nine depending on the "
                 "path. Launches happen in windows about every 26 months, when Earth and Mars line up best, and a "
                 "crewed round trip would take two to three years, since the crew would have to wait for the planets "
                 "to line up again before flying home."]},
    {"id": "school.space.time_in_space",
     "any": ["stay in space", "stay on the space station", "stay on the iss", "live in space", "living in space",
             "live on the space station", "live on the iss", "stay up in space", "spend in space", "spent in space",
             "stay at the space station", "spend on the space station"],
     "also": [["how long", "how many months", "how many days", "how much time", "longest"]],
     "not": _NOT_MUSIC,
     "answers": ["Astronauts usually stay on the International Space Station for about six months at a time. The "
                 "longest single trip was 437 days, by Russian cosmonaut Valeri Polyakov on the Mir station in 1994 "
                 "and 1995, and NASA's Frank Rubio holds the American record of 371 days."]},
]
