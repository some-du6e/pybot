"""The Sun, the Moon, the planets and a few other things in space (format:
pybot/knowledge/figures/__init__.py). Day and year lengths, gravity, moons and travel times are
pybot/modules/planet_facts.py's; these rows answer how far, how big, how hot and how old."""

FIGURES = [
    {"name": "the Sun", "names": ["sun"], "nouns": ["star"], "weak": True,
     "far": "The Sun is about 150 million km (93 million miles) from Earth, and its light takes about 8 minutes "
            "20 seconds to reach us.",
     "big": "The Sun is about 1.39 million km (865,000 miles) wide, 109 times Earth's width, and about 1.3 "
            "million Earths could fit inside it.",
     "hot": "The Sun's surface is about 5,500 C (9,900 F), and its core reaches about 15 million C (27 million "
            "F), where hydrogen fuses into helium.",
     "old": "The Sun is about 4.6 billion years old, roughly halfway through its life; in about 5 billion years "
            "it will swell into a red giant.",
     "heavy": "The Sun holds about 99.8% of all the mass in the solar system, about 333,000 times the mass of "
              "Earth."},
    {"name": "the Moon", "names": ["moon"], "nouns": ["moon"], "weak": True,
     "far": "The Moon is about 384,400 km (238,900 miles) from Earth on average, about 30 Earths side by side; "
            "its light takes about 1.3 seconds to reach us.",
     "big": "The Moon is about 3,475 km (2,159 miles) wide, roughly a quarter of Earth's width, and about 50 "
            "Moons would fit inside Earth.",
     "old": "The Moon is about 4.5 billion years old; it most likely formed from the debris of a Mars-sized body "
            "hitting the young Earth.",
     "hot": "The Moon's surface swings from about 120 C (250 F) in daytime to about -130 C (-208 F) at night, "
            "because it has no air to hold the heat.",
     "cold": "The Moon's surface drops to about -130 C (-208 F) at night and below -240 C in craters near the "
             "poles that never see sunlight; by day it heats to about 120 C (250 F).",
     "heavy": "The Moon has about 1.2% of Earth's mass, so its gravity is about one sixth of ours."},
    {"name": "Mercury", "names": ["mercury", "planet mercury"], "nouns": ["planet"], "weak": True,
     "far": "Mercury orbits about 58 million km (36 million miles) from the Sun, and its distance from Earth "
            "swings between about 77 and 222 million km.",
     "big": "Mercury is the smallest planet, about 4,880 km (3,030 miles) wide, only a bit bigger than our Moon.",
     "hot": "Mercury swings from about 430 C (800 F) in the day to about -180 C (-290 F) at night, because it "
            "has almost no atmosphere to hold heat."},
    {"name": "Venus", "names": ["venus", "planet venus"], "nouns": ["planet"],
     "far": "Venus comes closer to Earth than any other planet, about 38 million km (24 million miles) at its "
            "nearest, and it orbits about 108 million km (67 million miles) from the Sun.",
     "big": "Venus is about 12,100 km (7,500 miles) wide, almost the same size as Earth, which is why it's "
            "called Earth's twin.",
     "hot": "Venus is the hottest planet, about 465 C (870 F) at the surface day and night, because its thick "
            "carbon dioxide air traps the heat."},
    {"name": "Mars", "names": ["mars", "planet mars", "red planet"], "nouns": ["planet"],
     "far": "Mars is on average about 225 million km (140 million miles) from Earth, from about 55 million km at "
            "its closest to 400 million km, and it orbits about 228 million km from the Sun.",
     "big": "Mars is about 6,780 km (4,212 miles) wide, roughly half the width of Earth.",
     "cold": "Mars is cold: it averages about -60 C (-80 F), from about 20 C (70 F) on a summer day at the "
             "equator down to -125 C (-195 F) at the poles.",
     "hot": "Mars averages about -60 C (-80 F); a summer afternoon at the equator can reach about 20 C (70 F), "
            "but it drops far below freezing at night.",
     "old": "Mars formed with the rest of the planets about 4.6 billion years ago."},
    {"name": "Jupiter", "names": ["jupiter", "planet jupiter"], "nouns": ["planet"],
     "far": "Jupiter orbits about 778 million km (484 million miles) from the Sun, and it never comes closer to "
            "Earth than about 590 million km (365 million miles).",
     "big": "Jupiter is about 140,000 km (87,000 miles) wide, 11 times Earth's width, and more than 1,300 Earths "
            "could fit inside it.",
     "cold": "Jupiter's cloud tops are about -110 C (-166 F), though deep inside it heats up to tens of "
             "thousands of degrees.",
     "heavy": "Jupiter is more than twice as massive as all the other planets combined, about 318 times Earth's "
              "mass."},
    {"name": "Saturn", "names": ["saturn", "planet saturn"], "nouns": ["planet"],
     "far": "Saturn orbits about 1.4 billion km (890 million miles) from the Sun, about 9.5 times farther than "
            "Earth.",
     "big": "Saturn is about 116,000 km (72,000 miles) wide, 9 times Earth's width, and its main rings span "
            "about 280,000 km but are mostly only tens of meters thick.",
     "heavy": "Saturn is about 95 times Earth's mass, but it's so light for its size that it would float in a "
              "big enough bathtub."},
    {"name": "Uranus", "names": ["uranus", "planet uranus"], "nouns": ["planet"],
     "far": "Uranus orbits about 2.9 billion km (1.8 billion miles) from the Sun, and sunlight takes about 2 "
            "hours 40 minutes to get there.",
     "big": "Uranus is about 51,000 km (31,500 miles) wide, four times Earth's width.",
     "cold": "Uranus is the coldest planet, down to about -224 C (-371 F)."},
    {"name": "Neptune", "names": ["neptune", "planet neptune"], "nouns": ["planet"],
     "far": "Neptune orbits about 4.5 billion km (2.8 billion miles) from the Sun, 30 times farther than Earth, "
            "and its sunlight is about 4 hours old when it arrives.",
     "big": "Neptune is about 49,500 km (30,800 miles) wide, almost four times Earth's width.",
     "cold": "Neptune's cloud tops are about -200 C (-330 F), and it has the fastest winds in the solar system, "
             "over 2,000 km/h (1,200 mph)."},
    {"name": "Pluto", "names": ["pluto"], "nouns": ["planet", "dwarf planet"],
     "far": "Pluto orbits on average about 5.9 billion km (3.7 billion miles) from the Sun, and the New Horizons "
            "probe took 9.5 years to get there.",
     "big": "Pluto is about 2,377 km (1,477 miles) wide, smaller than our Moon, and it was reclassified as a "
            "dwarf planet in 2006.",
     "cold": "Pluto's surface is about -230 C (-380 F)."},
    {"name": "Proxima Centauri", "names": ["proxima centauri", "proxima"], "nouns": ["star"],
     "far": "Proxima Centauri is about 4.24 light-years away, about 40 trillion km (25 trillion miles); our "
            "fastest probes would take thousands of years to get there.",
     "big": "Proxima Centauri is a small red dwarf, about a seventh of the Sun's width and an eighth of its "
            "mass."},
    {"name": "the Milky Way", "names": ["milky way", "milky way galaxy"], "nouns": ["galaxy"],
     "big": "The Milky Way is about 100,000 light-years across and holds an estimated 100 to 400 billion stars.",
     "old": "The Milky Way is about 13.6 billion years old; some of its oldest stars formed not long after the "
            "Big Bang.",
     "n:star": "The Milky Way holds an estimated 100 to 400 billion stars."},
    {"name": "the International Space Station", "names": ["international space station", "iss",
                                                          "space station"], "nouns": ["station", "space station"],
     "far": "The International Space Station orbits about 400 km (250 miles) above Earth, circling the planet "
            "about every 90 minutes.",
     "fast": "The ISS travels at about 28,000 km/h (17,500 mph), circling Earth about 16 times a day.",
     "big": "The ISS is about 109 m (356 ft) end to end, about the size of a football field, and weighs about "
            "420 tonnes.",
     "old": "The first part of the ISS launched in 1998, and people have lived aboard without a break since "
            "November 2000."},
]
