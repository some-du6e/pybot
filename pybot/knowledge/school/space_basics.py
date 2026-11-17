"""Grade-school astronomy: planet superlatives, the Moon, the Sun and stars, day, night and the year.

The glossary defines black holes, comets and eclipses, and the fallback primer
(school.solar_system) gives the overview; these entries answer "which planet...", "how far",
"how long" and "why" with the fact itself."""

_PLANETS_NOT = ["mars", "mercury", "venus", "jupiter", "saturn", "uranus", "neptune", "pluto"]

ENTRIES = [
    # ---- planets ----
    {"id": "school.space.closest_to_sun",
     "any": ["closest", "nearest", "first planet", "closest planet", "nearest planet", "planet closest",
             "planet nearest"],
     "also": [["sun"], ["planet", "planets"]],
     "not": ["farthest", "furthest", "second closest", "second planet"],
     "answers": ["Mercury is the planet closest to the Sun, about 58 million km (36 million miles) away on average. "
                 "It's also the smallest planet, and it races around the Sun in just 88 days."]},
    {"id": "school.space.closest_to_earth",
     "any": ["closest", "nearest", "closest planet", "nearest planet", "planet closest", "planet nearest"],
     "also": [["planet", "planets"], ["earth", "us", "our planet"]],
     "not": ["sun", "star", "stars"],
     "answers": ["Venus comes closer to Earth than any other planet, about 38 million km (24 million miles) at its "
                 "nearest. It's almost the same size as Earth, which is why it's called Earth's twin, and after the "
                 "Moon it's the brightest thing in the night sky."]},
    {"id": "school.space.farthest_planet",
     "any": ["farthest", "furthest", "last planet", "most distant", "outermost", "far from the sun",
             "farthest from the sun", "furthest from the sun"],
     "also": [["planet", "planets"]],
     "answers": ["Neptune is the farthest planet from the Sun, about 4.5 billion km (2.8 billion miles) away, and it "
                 "takes 165 Earth years to orbit once. Pluto goes even farther out, but it has been classed as a "
                 "dwarf planet since 2006."]},
    {"id": "school.space.biggest_planet",
     "any": ["biggest planet", "largest planet", "biggest planets", "largest planets", "planet is the biggest",
             "planet is the largest", "planet is biggest", "planet is largest", "planet is bigger", "giant planet",
             "how big is jupiter", "size of jupiter", "jupiter so big", "jupiter the biggest"],
     "answers": ["Jupiter is the biggest planet in our solar system: it's about 11 times wider than Earth, and more "
                 "than 1,300 Earths could fit inside it. It's a gas giant made mostly of hydrogen and helium, famous "
                 "for the Great Red Spot, a storm bigger than Earth that has raged for centuries."]},
    {"id": "school.space.smallest_planet",
     "any": ["smallest planet", "tiniest planet", "planet is the smallest", "planet is smallest", "littlest planet"],
     "answers": ["Mercury is the smallest planet, about 4,880 km (3,030 miles) across, only a little bigger than our "
                 "Moon. It's also the planet closest to the Sun."]},
    {"id": "school.space.hottest_planet",
     "any": ["hottest planet", "planet is the hottest", "planet is hottest", "warmest planet", "hottest of the planets"],
     "answers": ["Venus is the hottest planet, about 465 C (870 F) at the surface, hot enough to melt lead, even "
                 "though Mercury is closer to the Sun. Its thick carbon dioxide atmosphere traps heat in a runaway "
                 "greenhouse effect."]},
    {"id": "school.space.venus_hot",
     "any": ["venus"],
     "also": [["hot", "hotter", "hottest", "heat", "temperature"], ["why", "how", "what makes", "how come"]],
     "answers": ["Venus is the hottest planet, about 465 C (870 F) at the surface, even though Mercury is closer to "
                 "the Sun. Its atmosphere is thick carbon dioxide with clouds of sulfuric acid, which trap the Sun's "
                 "heat in a runaway greenhouse effect, so it stays that hot day and night."]},
    {"id": "school.space.coldest_planet",
     "any": ["coldest planet", "planet is the coldest", "planet is coldest", "coolest planet", "coldest of the planets"],
     "answers": ["Uranus has the coldest temperatures measured on any planet, down to about -224 C (-371 F), even "
                 "colder than Neptune, which is farther from the Sun. Neptune averages about -214 C."]},
    {"id": "school.space.most_moons",
     "any": ["most moons", "many moons", "number of moons", "more moons"],
     "also": [["planet", "planets", "saturn", "jupiter", "uranus", "neptune", "mars", "solar system"]],
     "answers": ["Saturn has the most known moons, 274 as of 2025, far ahead of Jupiter with about 95. Uranus and "
                 "Neptune have a few dozen between them, Mars has two tiny ones, Phobos and Deimos, Earth has one, "
                 "and Mercury and Venus have none."]},
    {"id": "school.space.saturn_rings",
     "any": ["ring", "rings"],
     "also": [["saturn", "planet", "planets", "jupiter", "uranus", "neptune"]],
     "not": ["ring of fire", "wedding", "engagement", "boxing", "ringtone*", "lord of the rings", "onion", "doorbell",
             "phone"],
     "answers": ["Saturn's rings are made of billions of chunks of ice and rock, from grains as small as dust to "
                 "pieces as big as a house, all orbiting the planet. They're probably the remains of moons or comets "
                 "torn apart by Saturn's gravity. Jupiter, Uranus and Neptune have rings too, but they're thin and "
                 "faint."]},
    {"id": "school.space.how_many_planets",
     "any": ["how many planets", "number of planets", "planets are there", "names of the planets", "name the planets",
             "order of the planets", "planets in order", "list of planets", "list the planets", "8 planets",
             "eight planets", "9 planets", "nine planets", "planets in our solar system", "planets in the solar system"],
     "not": ["closest", "nearest", "farthest", "furthest", "biggest", "largest", "smallest", "hottest", "coldest",
             "rings", "moons", "life"],
     "answers": ["There are eight planets in our solar system. In order from the Sun they are Mercury, Venus, Earth, "
                 "Mars, Jupiter, Saturn, Uranus and Neptune, easy to remember with \"My Very Educated Mother Just "
                 "Served Us Noodles.\" Pluto was reclassified as a dwarf planet in 2006."]},
    {"id": "school.space.pluto",
     "any": ["pluto"],
     "not": ["disney", "mickey", "goofy", "cartoon", "dog", "dogs"],
     "answers": ["Pluto isn't counted as a planet anymore: in 2006 astronomers reclassified it as a dwarf planet. It "
                 "orbits the Sun and is round, but it hasn't cleared its path of other objects, since it shares the "
                 "icy Kuiper Belt with many bodies of a similar size. It's smaller than our Moon."]},
    {"id": "school.space.life_on_other_planets",
     "any": ["life on other planets", "life on another planet", "aliens exist", "life on mars", "life in space",
             "alien life", "only planet with life", "planet with life", "life elsewhere", "other planets have life"],
     "answers": ["Earth is the only planet where we know life exists, thanks to its liquid water, breathable "
                 "atmosphere and just-right distance from the Sun. Scientists are searching for signs of tiny "
                 "microbes on Mars and on icy moons with hidden oceans, like Jupiter's Europa and Saturn's "
                 "Enceladus, but nothing has been confirmed yet."]},

    # ---- the Moon ----
    {"id": "school.space.moon_phases",
     "any": ["change shape", "changes shape", "changing shape", "change its shape", "changes its shape", "look different",
             "looks different", "phases", "phase", "shape of the moon", "moon shape*", "moon change*", "moon grow*",
             "moon shrink*", "moon get smaller", "moon gets smaller", "moon get bigger", "moon gets bigger",
             "moon look", "moon looks", "half moon", "crescent", "waxing", "waning"],
     "also": [["moon"], ["why", "how", "what makes", "what causes", "cause", "causes", "how come", "what are",
                         "explain"]],
     "not": ["honeymoon", "festival", "mooncake*", "moon cake*", "sleep", "harvest moon", "blue moon", "blood moon",
             "next full moon", "tonight", "this month",
             # the Moon illusion and supermoons (school.space.moon_illusion), not phases
             "look so big", "looks so big", "look bigger", "looks bigger", "look huge", "looks huge", "look larger",
             "looks larger", "so big", "horizon", "supermoon", "super moon"],
     "answers": ["The Moon doesn't really change shape: it's always a ball, half lit by the Sun. As it orbits Earth "
                 "every 29.5 days we see different amounts of that sunlit half, from a dark new moon to a crescent, a "
                 "half moon and a full moon, and then back again."]},
    {"id": "school.space.moon_landing",
     "any": ["land on the moon", "landed on the moon", "landing on the moon", "moon landing", "moon landings",
             "walk on the moon", "walked on the moon", "walking on the moon", "set foot on the moon", "go to the moon",
             "went to the moon", "gone to the moon", "first man on the moon", "first person on the moon",
             "first people on the moon", "apollo 11", "neil armstrong", "buzz aldrin", "men on the moon",
             "people on the moon", "astronauts on the moon"],
     "not": ["fake", "hoax", "next", "artemis", "again", "return"],
     "answers": ["People first landed on the Moon on July 20, 1969, during NASA's Apollo 11 mission. Neil Armstrong "
                 "was the first to step onto the surface, saying \"That's one small step for man, one giant leap for "
                 "mankind,\" and Buzz Aldrin followed him; twelve astronauts walked on the Moon between 1969 and "
                 "1972."]},
    {"id": "school.space.moon_distance",
     "any": ["far is the moon", "far away is the moon", "distance to the moon", "distance from the moon",
             "far the moon", "moon is from earth", "away is the moon", "far to the moon", "distance between the moon",
             "distance between earth and the moon", "far from the moon", "far from earth is the moon"],
     "answers": ["The Moon is about 384,400 km (238,900 miles) from Earth on average, roughly 30 Earths lined up in a "
                 "row. The Apollo astronauts took about three days to get there, and moonlight reaches us in just "
                 "over a second."]},
    {"id": "school.space.moon_light",
     "any": ["moon shine*", "moon glow*", "moon light up", "moon make light", "moon makes light", "moon give light",
             "moon gives light", "moon bright", "moon so bright", "moon have light", "moon its own light",
             "moon produce light", "moon produces light", "light of the moon", "moonlight"],
     "also": [["why", "how", "does", "where", "what makes"]],
     "answers": ["The Moon doesn't make its own light: it shines because it reflects sunlight, like a giant gray "
                 "mirror. Its rocky surface actually reflects only about 12% of the light that hits it, but against "
                 "the dark night sky that's enough to make it the brightest thing up there."]},

    # ---- the Sun and stars ----
    {"id": "school.space.stars_made_of",
     "any": ["stars made of", "star made of", "stars are made", "star is made", "sun made of", "sun is made",
             "how do stars shine", "why do stars shine", "how does the sun shine", "why does the sun shine",
             "how stars shine", "what makes stars shine", "what makes the sun shine", "what makes the sun hot",
             "why is the sun hot", "why is the sun so hot", "how is the sun hot", "how hot is the sun",
             "stars burn", "sun burning", "sun on fire", "the sun a star", "the sun is a star", "sun a star",
             "how does the sun make", "how do stars make", "stars produce light", "sun produce", "sun produces",
             "where does the sun get", "sun get its energy", "sun's energy come from"],
     "answers": ["Stars, including our Sun, are giant balls of hot gas, mostly hydrogen and helium. Deep in the core, "
                 "gravity squeezes hydrogen so hard that it fuses into helium, releasing enormous energy as light and "
                 "heat; the Sun's surface is about 5,500 C and its core about 15 million C."]},
    {"id": "school.space.stars_twinkle",
     "any": ["twinkle", "twinkles", "twinkling"],
     "also": [["star", "stars", "planet", "planets", "sky"]],
     "not": ["song", "lyrics", "lullaby", "little star", "nursery"],
     "answers": ["Stars twinkle because their light passes through layers of moving air in Earth's atmosphere, which "
                 "bend it slightly in changing directions, so the tiny point of light seems to flicker. Planets "
                 "twinkle less because they're closer and look like tiny disks rather than points."]},
    {"id": "school.space.stars_in_daytime",
     "any": ["during the day", "in the day", "in the daytime", "daytime", "in the morning"],
     "also": [["stars", "star"], ["see", "visible", "go", "where", "disappear*"]],
     "answers": ["The stars are still there during the day, but sunlight scattered by the air makes the daytime sky so "
                 "bright that their faint light is drowned out. From the Moon, which has no air, you can see stars "
                 "even when the Sun is up."]},
    {"id": "school.space.closest_star",
     "any": ["closest star", "nearest star", "star closest", "star nearest"],
     "answers": ["The closest star to Earth is the Sun, about 150 million km (93 million miles) away. The next nearest "
                 "is Proxima Centauri, about 4.2 light-years away, so its light takes more than four years to reach "
                 "us."]},
    {"id": "school.space.sun_distance",
     "any": ["far is the sun", "far away is the sun", "distance to the sun", "distance from the sun", "far the sun",
             "sun is from earth", "away is the sun", "far from the sun", "distance between the sun",
             "distance between earth and the sun", "far to the sun", "far from earth is the sun"],
     "also": [["earth", "us", "we", "how far", "distance"]],
     "not": _PLANETS_NOT + ["planet", "planets", "farthest", "furthest", "closest", "nearest"],
     "answers": ["The Sun is about 150 million km (93 million miles) from Earth, a distance astronomers call one "
                 "astronomical unit. Even light, the fastest thing there is, takes about 8 minutes and 20 seconds "
                 "to cover it."]},
    {"id": "school.space.sun_size",
     "any": ["big is the sun", "size of the sun", "large is the sun", "big the sun", "sun bigger than", "sun so big",
             "sun is bigger", "the sun bigger", "earths fit in the sun", "earths could fit"],
     "answers": ["The Sun is about 1.4 million km (865,000 miles) across, 109 times wider than Earth, and about 1.3 "
                 "million Earths could fit inside it. It holds 99.8% of all the mass in the solar system."]},
    {"id": "school.space.sun_age",
     "any": ["old is the sun", "age of the sun", "sun die", "sun dies", "sun burn out", "sun burns out", "sun run out",
             "sun runs out", "sun explode", "sun last", "sun going to die", "sun stop shining", "life of the sun",
             "sun be around"],
     "answers": ["The Sun is about 4.6 billion years old, roughly halfway through its life. In about 5 billion years "
                 "it will run low on hydrogen, swell into a red giant and then shrink into a small, dim white dwarf; "
                 "it's too small to explode as a supernova."]},
    {"id": "school.space.universe_age",
     "any": ["old is the universe", "age of the universe", "universe begin", "universe began", "universe start",
             "universe started", "universe form", "universe formed", "universe was formed", "universe created",
             "universe was created", "universe come from", "beginning of the universe", "big universe",
             "big is the universe", "universe end", "universe expanding"],
     "answers": ["The universe is about 13.8 billion years old. It began with the Big Bang, when everything expanded "
                 "from an incredibly hot, dense state, and it has been expanding and cooling ever since; the first "
                 "stars lit up a few hundred million years later, and it's still expanding today."]},

    # ---- Earth in space ----
    {"id": "school.space.day_and_night",
     "any": ["day and night", "night and day", "days and nights", "sun rise", "sun rises", "sunrise and sunset",
             "sun set", "sun sets", "sun come up", "sun comes up", "dark at night", "sun go down", "sun goes down",
             "sun move across", "sun moves across", "sun rise in the east", "sun rises in the east",
             "sun set in the west", "sun sets in the west"],
     "also": [["why", "what causes", "cause", "causes", "how", "what makes", "reason", "how come", "explain"]],
     "not": ["what time", "time", "tonight", "today", "tomorrow", "cream", "skin*", "sleep*", "shift*", "routine",
             "difference between", "lamp", "light therapy", "photo*", "where", "best place*"],
     "answers": ["Day and night happen because Earth spins on its axis once every 24 hours. The half facing the Sun "
                 "has daytime while the other half has night, and as Earth turns from west to east, the Sun appears "
                 "to rise in the east and set in the west."]},
    {"id": "school.space.year_orbit",
     "any": ["go around the sun", "goes around the sun", "orbit the sun", "orbits the sun", "around the sun",
             "travel around the sun", "circle the sun", "circles the sun", "orbit around the sun",
             "earth's orbit", "earth orbit", "revolve around the sun", "revolves around the sun"],
     "also": [["how long", "how many days", "how much time", "why", "leap", "days", "take", "takes", "one year",
               "a year", "how fast", "speed"]],
     "not": _PLANETS_NOT + ["moon", "comet*", "asteroid*", "baby", "birthday", "trip", "travel the world",
                            "flight", "cruise", "born on"],
     "answers": ["Earth takes about 365.25 days, one year, to travel once around the Sun, moving at about 107,000 km/h "
                 "(67,000 mph). Those extra quarter days add up, which is why every fourth year is a leap year with "
                 "an extra day, February 29."]},
    {"id": "school.space.earth_spin_speed",
     "any": ["earth spin*", "earth rotate*", "earth turn*", "earth's rotation", "rotation of the earth",
             "spin of the earth", "earth rotation", "earth to rotate", "earth to spin", "earth to turn",
             "earth to make one", "earth to make a full", "earth to complete", "earth's spin", "day on earth"],
     "also": [["how fast", "how long", "speed", "why", "feel", "direction", "which way", "how"]],
     "answers": ["Earth spins once on its axis about every 24 hours, which gives us day and night. At the equator "
                 "the ground moves at about 1,670 km/h (1,040 mph), but we don't feel it because we move along with "
                 "the Earth and its air at a steady speed, the way you don't feel a smooth plane flight."]},
]
