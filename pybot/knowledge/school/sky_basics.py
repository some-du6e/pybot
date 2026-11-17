"""Grade-school astronomy a definition can't answer: how stars are born, what causes solar
and lunar eclipses, and how telescopes work.

Planets, the Moon, the Sun and star facts are in space_basics.py; the glossary defines
eclipses, nebulae, galaxies, light-years and black holes."""

_SKY_NOT = ["next", "when is", "tonight", "tomorrow", "this year", "where can", "where to", "photograph*",
            "camera", "phone", "song", "movie", "film", "travel", "trip", "dog", "cat", "pet", "pets"]

ENTRIES = [
    {"id": "school.space.stars_born",
     "any": ["stars born", "star born", "stars form", "star form", "stars formed", "star formed", "stars made",
             "star made", "stars created", "star created", "new stars", "birth of a star", "birth of stars",
             "stars come from", "star come from", "stars begin", "star begin", "star is born", "stars get made",
             "where are stars born", "how is a star made"],
     "not": ["movie", "film", "gaga", "bradley cooper", "hollywood", "celebrit*", "hotel*", "rating*", "review*",
             "michelin", "sticker*", "chart", "reward", "made of", "starfish", "sea star*", "rock star*", "pop star*",
             "football", "soccer", "player*", "die", "dies", "death", "end"],
     "answers": ["Stars are born inside nebulae, giant clouds of gas and dust in space. Gravity slowly pulls clumps "
                 "of the cloud together, and as each clump shrinks its center gets hotter and denser until, at about "
                 "10 million degrees Celsius, hydrogen starts fusing into helium. That nuclear fusion makes the new "
                 "star shine, often for billions of years."]},
    {"id": "school.space.solar_eclipse_cause",
     "any": ["solar eclipse", "solar eclipses", "eclipse of the sun", "sun eclipse", "total eclipse",
             "eclipse happen", "eclipses happen", "eclipse happens", "eclipses happens"],
     "also": [["cause", "causes", "caused", "happen", "happens", "why", "how", "what makes", "occur", "occurs",
               "work", "works", "explain"]],
     "not": _SKY_NOT + ["lunar", "moon eclipse", "eclipse of the moon", "blood moon", "glasses", "watch it",
                        "watch the", "safe", "safely", "date", "today", "eye*", "how often", "how long",
                        "how many"],
     "answers": ["A solar eclipse happens when the Moon passes directly between the Sun and Earth, blocking the "
                 "Sun's light and casting its shadow on part of Earth. It can only happen at new moon, and because "
                 "the Moon's orbit is slightly tilted, the three line up exactly only a few times a year somewhere "
                 "on Earth. During a total eclipse the sky goes dark for a few minutes."]},
    {"id": "school.space.lunar_eclipse_cause",
     "any": ["lunar eclipse", "lunar eclipses", "eclipse of the moon", "moon eclipse", "blood moon"],
     "also": [["cause", "causes", "caused", "happen", "happens", "why", "how", "what makes", "occur", "occurs",
               "work", "works", "explain", "red", "turn red", "turns red"]],
     "not": _SKY_NOT + ["solar eclipse*", "how often", "how long", "how many", "werewolf", "prophecy",
                        "bible"],
     "answers": ["A lunar eclipse happens when Earth passes directly between the Sun and the Moon, so Earth's "
                 "shadow falls across the Moon. It can only happen at full moon. The Moon often turns a coppery "
                 "red, a \"blood moon\", because a little sunlight bends through Earth's atmosphere and still "
                 "reaches it, and unlike a solar eclipse it's safe to watch with your bare eyes."]},
    {"id": "school.space.telescopes",
     "any": ["telescope", "telescopes"],
     "also": [["how", "work", "works", "what does", "what do", "help us", "magnify", "see far", "see faraway",
               "see things"]],
     "not": ["buy", "buying", "best", "recommend*", "good telescope", "beginner*", "budget", "brand", "hubble",
             "webb", "jwst", "price", "cost", "cheap", "gift", "choose", "which telescope", "should i get", "set up",
             "setup", "clean", "for kids", "for my", "invent*", "who", "how much", "how far", "how big"],
     "answers": ["A telescope collects far more light than your eye can and focuses it, so faint, faraway things "
                 "look brighter and bigger. A refracting telescope uses a big lens at the front to bend the light "
                 "to a point, and a reflecting telescope uses a curved mirror instead; a small eyepiece lens then "
                 "magnifies that image. The wider the lens or mirror, the fainter the stars you can see."]},

    {"id": "school.space.northern_lights",
     "any": ["northern lights", "southern lights", "aurora", "auroras", "aurora borealis", "aurora australis"],
     "also": [["cause", "causes", "caused", "what makes", "why", "how", "what are", "what is", "happen", "form",
               "explain", "made", "colors", "colours"]],
     "not": ["where", "best place", "best time", "trip", "travel*", "tour*", "iceland", "norway", "finland",
             "alaska", "tonight", "forecast", "photograph*", "camera", "phone", "hotel", "cruise", "chance", "see"],
     "answers": ["The northern lights, or aurora borealis, happen when charged particles from the Sun, carried on the "
                 "solar wind, crash into gases high in Earth's atmosphere. Earth's magnetic field steers them toward "
                 "the poles, and the collisions make oxygen glow green or red and nitrogen glow blue and purple."]},
    {"id": "school.space.how_many_stars",
     "any": ["how many stars"],
     "also": [["sky", "universe", "galaxy", "milky way", "space", "there", "see", "night"]],
     "not": ["hotel", "rating", "review", "michelin", "flag", "restaurant", "movie", "reward", "chart", "sticker",
             "app", "amazon", "uber", "general", "football", "player"],
     "answers": ["On a clear, dark night you can see about 2,500 to 5,000 stars with your eyes alone, and far fewer near "
                 "city lights. Our galaxy, the Milky Way, holds about 100 to 400 billion stars, and the whole observable "
                 "universe may have around 200 billion trillion, more than all the grains of sand on Earth's beaches."]},
    {"id": "school.space.mars_red",
     "any": ["mars red", "mars so red", "mars is red", "red planet", "mars look red", "mars appear red",
             "color of mars", "colour of mars", "mars orange", "mars reddish"],
     "not": ["bruno mars", "mars bar*", "chocolate", "song"],
     "answers": ["Mars is red because its surface is covered in dust and rocks rich in iron oxide, which is basically "
                 "rust. Fine rusty dust blown around by the wind also hangs in its thin air and tints the sky, which "
                 "is why it's nicknamed the Red Planet."]},
    {"id": "school.space.moon_in_daytime",
     "any": ["moon during the day", "moon in the day", "moon in the daytime", "moon in daytime", "moon out during the day",
             "moon out in the day", "moon in the morning", "moon during daytime", "moon visible during the day",
             "moon and sun at the same time", "moon in the afternoon", "moon out in the daytime", "moon out today"],
     "also": [["why", "how", "can", "see", "visible", "out"]],
     "answers": ["You can often see the Moon in the daytime because it's bright enough to show up against the blue sky, "
                 "and it spends about half of each day above the horizon, whether that's day or night. Look for it "
                 "in the afternoon in the week before a full moon and in the morning in the week after; only around "
                 "the full moon is it up almost entirely at night."]},
    {"id": "school.space.sun_is_star",
     "any": ["is the sun a star", "sun a star", "sun is a star", "sun considered a star", "sun really a star",
             "kind of star is the sun", "type of star is the sun", "what star is the sun", "sun count as a star"],
     "answers": ["Yes, the Sun is a star, the closest one to us. It's a fairly ordinary, medium-sized yellow dwarf, a "
                 "giant ball of hot hydrogen and helium about 109 times wider than Earth, and it only looks so much "
                 "bigger and brighter than other stars because it's about 150 million km away instead of trillions."]},
    {"id": "school.space.sun_temperature",
     "any": ["how hot is the sun", "temperature of the sun", "sun's temperature", "hot is the sun", "sun temperature",
             "how hot the sun is", "temperature on the sun", "why is the sun so hot", "why is the sun hot",
             "sun so hot", "the sun get so hot", "core of the sun", "sun's core", "surface of the sun"],
     "not": ["sunburn", "car", "skin", "outside", "today", "tomorrow", "weather", "beach", "pool", "dog", "cat",
             "pavement", "sidewalk", "summer", "feel"],
     "answers": ["The Sun's surface is about 5,500°C (10,000°F), and its core is around 15 million °C (27 million °F). "
                 "That heat comes from nuclear fusion in the core, where hydrogen is squeezed into helium and releases "
                 "huge amounts of energy, which works its way out to the surface over many thousands of years."]},
]
