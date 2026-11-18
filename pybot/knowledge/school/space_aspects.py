"""Space asks the basics files leave open: the nearest black hole, whether one could swallow
Earth, falling into one, neutron stars and pulsars, the James Webb and Hubble telescopes,
people on Mars, the North Star, and how fast the space station goes and how long it takes to
get there."""

_BH = ["black hole", "black holes"]
_STATION = ["space station", "international space station", "the iss", "iss"]

ENTRIES = [
    {"id": "school.space.black_hole_nearest",
     "any": _BH,
     "also": [["closest", "nearest", "near us", "near earth", "close to earth", "close to us", "how far",
               "near the earth", "nearby"]],
     "answers": ["The nearest known black hole is Gaia BH1, about 1,560 light-years away in the constellation "
                 "Ophiuchus. Astronomers found it in 2022 from the way it tugs on a Sun-like star circling it, "
                 "and it's far too distant to affect us. The giant one at the center of our galaxy, "
                 "Sagittarius A*, is about 26,000 light-years away."]},
    {"id": "school.space.black_hole_danger",
     "any": _BH,
     "also": [["swallow", "swallowed", "eat", "suck up", "suck in", "destroy*", "danger*", "threat", "hit earth",
               "end of the world", "worry", "worried", "scared", "afraid", "safe", "earth into"]],
     "answers": ["No, Earth is safe. Black holes don't roam around vacuuming things up: from a distance their "
                 "gravity is just like any star's of the same mass, and the nearest known one is about 1,560 "
                 "light-years away. Even if the Sun were swapped for a black hole of the same mass, Earth "
                 "would keep circling in the same orbit; it would just get very cold and dark."]},
    {"id": "school.space.black_hole_fall_in",
     "any": _BH,
     "also": [["fall into", "fell into", "falls into", "falling into", "fall in", "fell in", "go into",
               "went into", "goes into", "jump into", "jumped into", "fly into", "flew into", "travel into",
               "inside a black hole", "inside one", "get sucked", "got sucked", "sucked into", "spaghetti*",
               "what would happen to"]],
     "answers": ["You'd be stretched like a noodle, which scientists really call spaghettification: near a "
                 "small black hole, gravity pulls far harder on your feet than on your head and pulls you "
                 "apart before you reach the edge. Near a supermassive one you could cross the edge, the "
                 "event horizon, in one piece, but nothing, not even light, could ever get back out. To a "
                 "friend watching from far away, you'd seem to slow down, turn red and fade at the edge."]},
    {"id": "school.space.neutron_star",
     "any": ["neutron star", "neutron stars", "pulsar", "pulsars", "magnetar", "magnetars"],
     "not": _BH,
     "answers": ["A neutron star is the crushed core left when a giant star explodes as a supernova. It packs "
                 "more mass than the Sun into a ball only about 20 km (12 miles) across, so a teaspoon of it "
                 "would weigh around a billion tons. Many spin hundreds of times a second and sweep radio "
                 "beams across space like a lighthouse, and those are called pulsars."]},
    {"id": "school.space.neutron_star_vs_black_hole",
     "any": ["neutron star", "neutron stars"],
     "also": [_BH],
     "answers": ["Both are what's left when a giant star collapses after a supernova; the difference is how "
                 "much mass gets squeezed together. A leftover core up to about two or three times the Sun's "
                 "mass becomes a neutron star, a city-sized ball of packed neutrons with a real surface. Any "
                 "heavier and gravity wins completely: it collapses into a black hole, whose pull is so strong "
                 "that not even light can escape."]},
    {"id": "school.space.webb_vs_hubble",
     "any": ["james webb", "jwst", "webb telescope", "webb space telescope", "hubble"],
     "also": [["difference", "differ", "differs", "compare*", "vs", "versus", "better", "replace*", "different",
               "and hubble", "and the hubble", "and webb", "and the webb"]],
     "answers": ["Hubble, launched in 1990, orbits about 540 km above Earth and sees mostly visible and "
                 "ultraviolet light with a 2.4 m mirror. Webb, launched in December 2021, sits 1.5 million km "
                 "away and sees infrared light with a 6.5 m mirror made of 18 gold-coated hexagons, so it can "
                 "look through dust clouds and catch the faint light of the very first galaxies. They work as "
                 "a team rather than one replacing the other."]},
    {"id": "school.space.webb",
     "any": ["james webb", "jwst", "webb telescope", "webb space telescope"],
     "answers": ["The James Webb Space Telescope, launched on Christmas Day 2021, studies the universe in "
                 "infrared light from 1.5 million km (1 million miles) away. It's hunting for the first "
                 "galaxies that formed after the Big Bang, more than 13 billion years ago, watching stars and "
                 "planets being born inside clouds of dust, and reading the air of planets around other stars "
                 "for signs like water vapor. Its 6.5 m gold-plated mirror makes it the most powerful space "
                 "telescope ever built."]},
    {"id": "school.space.people_on_mars",
     "any": ["mars"],
     "also": [["humans", "people", "astronaut", "astronauts", "anyone", "anybody", "a person", "crew", "colony",
               "colonize", "colonise", "live on", "living on", "walk on", "walked on", "set foot", "man on"],
              ["ever", "when", "will", "been", "go", "going", "get to", "reach", "travel", "possible", "yet",
               "land", "landed", "visit", "visited", "send"]],
     "not": ["rover*", "perseverance", "curiosity", "bruno", "candy", "chocolate", "bar"],
     "answers": ["Not yet: no person has been to Mars, only robots like the Perseverance and Curiosity rovers. "
                 "NASA hopes to send astronauts in the late 2030s or 2040s, and SpaceX is building its "
                 "Starship rocket with Mars in mind. The trip takes six to nine months each way, so radiation, "
                 "food and air for the journey, and getting back off the planet are the big challenges."]},
    {"id": "school.space.north_star",
     "any": ["north star", "polaris", "pole star"],
     "not": ["metaphor", "my north star", "our north star", "company", "goal", "goals"],
     "answers": ["The North Star, Polaris, sits almost exactly above Earth's North Pole, so it stays put while "
                 "the other stars circle around it, which is why travelers used it to find north. It isn't "
                 "the brightest star (that's Sirius); it's only about the 48th brightest. To find it, spot the "
                 "Big Dipper, take the two stars on the outer edge of its cup, and follow their line about "
                 "five times their distance apart: it's the star at the end of the Little Dipper's handle."]},
    {"id": "school.space.station_speed",
     "any": _STATION,
     "also": [["how fast", "speed", "mph", "kph", "per hour", "per second", "orbit", "orbits", "how often",
               "go around", "goes around", "circle", "circles", "sunrises", "sunrise"]],
     "not": ["get to", "get there", "reach", "travel to", "fly to", "dock*"],
     "answers": ["The International Space Station travels about 28,000 km/h (17,500 mph), roughly 8 km every "
                 "second, about 400 km (250 miles) above Earth. That's fast enough to circle the planet every "
                 "90 minutes, so the crew sees about 16 sunrises and sunsets a day. From the ground it looks "
                 "like a bright, steady dot crossing the sky in a few minutes."]},
    {"id": "school.space.station_trip",
     "any": _STATION,
     "also": [["get to", "get there", "reach", "travel to", "fly to", "go to", "trip to", "journey to", "dock",
               "docks", "docking", "arrive", "after launch", "how long does it take", "how long did it take"]],
     "not": ["orbit earth", "go around", "around the earth", "around earth"],
     "answers": ["Usually about a day. SpaceX's Crew Dragon typically docks 24 to 36 hours after launch, while "
                 "Russia's Soyuz can arrive in as little as three hours on a fast route that catches up in a "
                 "couple of orbits. The station is only about 400 km (250 miles) up; most of the time goes "
                 "into matching its orbit and speed and docking safely."]},
]
