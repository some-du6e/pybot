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
]
