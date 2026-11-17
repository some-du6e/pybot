"""Everyday asks the sets file under astronomy and space: watching meteor showers, spotting the
space station, a first telescope, the big Moon on the horizon, the bright "star" by the Moon,
star apps, looking at the Sun safely, weightlessness, space tourism and the Moon missions
(task #267). Answer first, two to four sentences."""

ENTRIES = [
    # ---- astronomy ----
    {"id": "school.space.meteor_showers",
     "any": ["meteor shower", "meteor showers", "shooting star", "shooting stars", "perseids", "perseid",
             "geminids", "geminid", "see meteors", "watch meteors"],
     "also": [["when", "best time", "where", "how", "see", "watch", "tips", "best way", "look", "spot"]],
     "not": ["what is a", "what are", "what causes", "why do", "why does", "wish", "song", "movie"],
     "answers": ["The best ones are the Perseids, peaking around August 12, and the Geminids, around December 13 "
                 "to 14, when a dark spot shows 50 to 100 meteors an hour. Watch after midnight, get away from city "
                 "lights, lie back and take in the whole sky with just your eyes, and give them 20 minutes to adjust. "
                 "A bright Moon washes out the fainter meteors, so check its phase first."],
     "ask": ""},
    {"id": "school.space.full_moon_often",
     "any": ["full moon", "full moons", "new moon", "new moons"],
     "also": [["how often", "how many", "every month", "once a month", "when is", "when does", "next"]],
     "not": ["mean", "meaning", "spiritual", "astrolog*", "werewolf", "song", "movie", "sleep", "dog", "dogs",
             "party"],
     "answers": ["A full moon comes about every 29.5 days, the time the Moon takes to go through all its phases, so "
                 "there's one almost every month, with a new moon about two weeks after each. Since most months are a "
                 "little longer than that, a second full moon sometimes lands in the same month, called a blue moon, "
                 "about every two to three years. A moon phase app or calendar gives the exact dates."],
     "ask": ""},
    {"id": "school.space.sun_viewing_safety",
     "any": ["look at the sun", "looking at the sun", "stare at the sun", "staring at the sun",
             "look directly at the sun", "sun through binoculars", "sun through a telescope", "binoculars at the sun",
             "telescope at the sun", "view the sun", "observe the sun", "sun with binoculars",
             "sun with a telescope"],
     "not": ["eclipse", "eclipses"],
     "answers": ["No, never: binoculars and telescopes concentrate sunlight and can burn your retina in a split "
                 "second, leaving permanent blind spots, and even staring at the Sun with bare eyes damages them. To "
                 "view it safely, use a certified solar filter over the front of the telescope or binoculars, eclipse "
                 "glasses marked ISO 12312-2, or project its image onto paper through a pinhole."],
     "ask": ""},
    {"id": "school.space.spot_iss",
     "any": ["see the international space station", "see the space station", "spot the space station",
             "spot the international space station", "see the iss", "spot the iss", "iss overhead",
             "space station overhead", "space station in the sky", "iss in the sky", "watch the iss",
             "space station fly over", "space station from earth", "iss pass over", "space station pass over",
             "iss fly over", "find the iss", "find the space station"],
     "answers": ["You can see it with just your eyes: the ISS looks like a very bright, steady star gliding across "
                 "the sky for a few minutes, with no blinking lights. NASA's Spot the Station website or an app like "
                 "ISS Detector tells you when it passes over your town, usually just after sunset or before sunrise, "
                 "when sunlight hits it against a dark sky."],
     "ask": ""},
    {"id": "school.space.first_telescope",
     "any": ["first telescope", "buy a telescope", "buying a telescope", "beginner telescope",
             "telescope for a beginner", "telescope for beginners", "good telescope", "best telescope",
             "which telescope", "telescope should i buy", "telescope should i get", "telescope for my kid",
             "telescope for a child", "telescope for my son", "telescope for my daughter", "telescope to buy",
             "get a telescope", "choose a telescope", "pick a telescope"],
     "answers": ["Look at aperture first, the width of the main lens or mirror, since a bigger one shows more: a 4 to "
                 "6 inch (100 to 150 mm) reflector or a 6 inch Dobsonian is the classic beginner choice at about $200 "
                 "to $500, easy to set up and great for the Moon, planets and star clusters. Skip cheap models that "
                 "brag about magnification, and make sure the mount is sturdy. A pair of 10x50 binoculars is a good, "
                 "cheaper start."],
     "ask": ""},
    {"id": "school.space.moon_illusion",
     "any": ["moon look so big", "moon looks so big", "moon look bigger", "moon looks bigger", "moon look huge",
             "moon looks huge", "moon look larger", "moon looks larger", "moon so big", "moon so large",
             "big moon", "huge moon", "moon bigger", "moon near the horizon", "moon on the horizon",
             "supermoon", "super moon", "moon look so close", "moon looks so close"],
     "not": ["get bigger and smaller", "gets bigger and smaller", "phases"],
     "answers": ["That's the Moon illusion: the Moon is the same size near the horizon as high overhead (cover it "
                 "with your fingertip at arm's length to check), but next to trees and buildings your brain judges "
                 "it as farther away, so it looks bigger. A supermoon is a real but small effect: when the Moon is at "
                 "its closest it looks about 7% bigger and 15% brighter than usual."],
     "ask": ""},
    {"id": "school.space.bright_star_planet",
     "any": ["bright star near the moon", "bright star next to the moon", "star next to the moon",
             "star near the moon", "star by the moon", "bright star in the evening", "bright star in the west",
             "bright star at night", "really bright star", "very bright star", "bright light in the sky",
             "bright dot in the sky", "evening star", "morning star", "star that does not twinkle",
             "bright star tonight", "bright star after sunset", "bright star before sunrise"],
     "not": ["brightest star", "movie", "song", "film", "christmas"],
     "answers": ["It's most likely a planet: Venus, the brightest thing in the night sky after the Moon, shines low "
                 "in the west after sunset or in the east before dawn, and Jupiter is next brightest. Planets shine "
                 "with a steady light while stars twinkle, and the Moon often passes close to them. A free app like "
                 "SkyView or Stellarium names it when you point your phone at it."],
     "ask": ""},
    {"id": "school.space.star_apps",
     "any": ["apps for identifying stars", "app for identifying stars", "app to identify stars",
             "apps to identify stars", "star app", "star apps", "stargazing app", "stargazing apps", "astronomy app",
             "astronomy apps", "app for the night sky", "apps for the night sky", "constellation app",
             "constellation apps", "identify constellations", "identify stars", "identifying stars",
             "identify the stars", "what star is that", "which star is that", "app for stars", "apps for stars",
             "app for stargazing", "apps for stargazing", "app for astronomy", "apps for astronomy"],
     "answers": ["Good free ones are SkyView Lite, Stellarium Mobile and Star Walk 2: point your phone at the sky and "
                 "they label stars, planets, constellations and even the International Space Station. Sky Guide on "
                 "iPhone is a polished paid option, and most have a red night mode that protects your night vision."],
     "ask": ""},

    {"id": "school.space.stars_die",
     "any": ["stars die", "star die", "star dies", "stars burn out", "star burn out", "star burns out", "end of a star",
             "stars end", "stars explode", "star explode", "star explodes", "supernova", "supernovas",
             "when a star dies", "stars run out", "star runs out", "death of a star"],
     "also": [["why", "how", "what happens", "what causes", "when"]],
     "not": ["movie", "film", "song", "actor", "actress", "celebrity"],
     "answers": ["Stars shine by fusing hydrogen into helium in their cores, and when that fuel runs low, after "
                 "millions to billions of years, gravity wins. A star like the Sun swells into a red giant, puffs off "
                 "its outer layers and leaves a small, hot white dwarf, while stars many times bigger explode as "
                 "supernovas and leave a neutron star or a black hole. Our Sun has about 5 billion years left."],
     "ask": ""},
    {"id": "school.space.moon_one_side",
     "any": ["one side", "same side", "dark side", "far side", "other side", "back of the moon", "always faces",
             "always face", "face the same", "faces the same", "tidal locking", "tidally locked"],
     "also": [["moon", "moon's"]],
     "not": ["album", "pink floyd", "song", "bed", "pillow", "sleep", "honeymoon"],
     "answers": ["The Moon spins once on its axis in exactly the time it takes to orbit Earth, about 27 days, so the "
                 "same side always faces us. This is called tidal locking: long ago Earth's gravity slowed the Moon's "
                 "spin until the two matched. The far side isn't dark, though; it gets as much sunlight as the near "
                 "side, and people first saw it in photos from a Soviet probe in 1959."],
     "ask": ""},
    {"id": "school.space.sun_future",
     "any": ["sun burn out", "sun ever burn out", "sun die", "sun dies", "sun explode", "sun run out",
             "sun going to die", "sun's life", "life of the sun", "end of the sun", "sun stop shining", "sun burns out",
             "sun runs out", "sun last", "sun going to explode", "sun stops shining"],
     "not": ["sunscreen", "tan", "sunburn"],
     "answers": ["Yes, but not for about 5 billion years: the Sun is roughly halfway through its life. When it runs low "
                 "on hydrogen it will swell into a red giant, probably swallowing Mercury and Venus, then shed its "
                 "outer layers and shrink into a white dwarf about the size of Earth that slowly cools. It's too small "
                 "to explode as a supernova."],
     "ask": ""},
    {"id": "school.space.light_year_length",
     "any": ["light year", "light-year", "light years", "light-years"],
     "also": [["how long", "how far", "how big", "how many miles", "how many kilometers", "how many km", "distance",
               "time or distance", "is a light year a"]],
     "answers": ["A light-year is a distance, not a time: how far light travels in one year, about 9.46 trillion km "
                 "(5.88 trillion miles). Light covers about 300,000 km every second, and even so the nearest star "
                 "beyond the Sun, Proxima Centauri, is about 4.2 light-years away."],
     "ask": ""},
    # ---- space ----
    {"id": "school.space.humans_mars",
     "any": ["been to mars", "gone to mars", "landed on mars", "walked on mars", "people on mars", "humans on mars",
             "astronauts on mars", "person on mars", "humans go to mars", "people go to mars", "astronauts go to mars",
             "humans to mars", "people to mars", "astronauts to mars", "first person on mars", "first human on mars"],
     "not": ["how long", "live on mars", "living on mars", "colon*", "movie", "film", "book"],
     "answers": ["No one has been to Mars yet; only robots have. Rovers like Curiosity and Perseverance are exploring "
                 "it now, and NASA and SpaceX hope to send the first astronauts sometime in the 2030s, a trip of "
                 "about seven months each way."],
     "ask": ""},
    {"id": "school.space.weightless_feel",
     "any": ["feel like to be weightless", "feels like to be weightless", "like to be weightless", "feel weightless",
             "weightlessness feel", "weightlessness like", "feel like to float in space", "feel like in space",
             "feels like in space", "like to be in space", "feel like in zero gravity", "like in zero gravity",
             "zero gravity feel", "feel in zero gravity", "being weightless"],
     "answers": ["Astronauts say it feels like floating, or falling nonstop. For the first day or two many feel "
                 "queasy and stuffed up as fluid shifts toward the head; after that it becomes fun, pushing off walls "
                 "with a fingertip and sleeping without a bed. You can get a taste on Earth on a \"zero-g\" airplane "
                 "flight, or for a moment at the top of a roller coaster drop."],
     "ask": ""},
    {"id": "school.space.space_tourism",
     "any": ["regular people go to space", "normal people go to space", "ordinary people go to space",
             "go to space as a tourist", "space tourism", "space tourist", "space tourists", "buy a ticket to space",
             "can i go to space", "can anyone go to space", "pay to go to space", "ticket to space",
             "civilians go to space", "people go to space now", "go to space someday", "vacation in space",
             "trip to space cost", "cost to go to space"],
     "answers": ["Since 2021, paying passengers have flown with Blue Origin and Virgin Galactic on short trips just "
                 "past the edge of space, about 100 km up, for hundreds of thousands of dollars a seat, and private "
                 "crews have reached orbit on SpaceX capsules for tens of millions. So regular people can go if they "
                 "can pay, with a few days of training and a medical check rather than an astronaut career."],
     "ask": ""},
    {"id": "school.space.moon_missions",
     "any": ["missions to the moon", "mission to the moon", "moon missions", "moon mission", "artemis",
             "going back to the moon", "go back to the moon", "return to the moon", "back to the moon",
             "next moon landing", "people on the moon again", "landing on the moon again"],
     "not": ["fake", "hoax", "1969", "apollo", "first"],
     "answers": ["NASA's Artemis program is sending astronauts back to the Moon for the first time since 1972: "
                 "Artemis I flew an uncrewed capsule around it in 2022, Artemis II carries four astronauts around the "
                 "Moon, and a later mission plans to land a crew near the south pole, where there's ice. China aims "
                 "to land its own astronauts by 2030, and private landers have started delivering experiments."],
     "ask": ""},
]
