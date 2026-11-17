"""One number about a planet, the Moon or Pluto: "How long is a day on Mars?", "How long does it take the
Moon to orbit Earth?", "How long would it take to get to Mars?", "How much would I weigh on Jupiter?",
"How many moons does Uranus have?", "How far is Neptune from the Sun?".

Each body has a cell per fact (day, year, travel, gravity, moons, distance); a missing cell returns
nothing, so the space knowledge answers (Earth's year, the Moon's distance, the Sun's size). The body
is the one the fact pattern names ("get from Earth to Mars" is Mars), not the first one mentioned.
"""

import re

from ..core.types import Candidate

SCORE = 0.82

FACTS = {
    "mercury": {
        "day": "A day on Mercury is very long: the planet spins once every 59 Earth days, and because it also "
               "races around the Sun, one sunrise to the next takes about 176 Earth days, two of its 88-day years.",
        "year": "A year on Mercury is just 88 Earth days, the shortest of any planet, because it's closest to the "
                "Sun and moves fastest, about 47 kilometers per second.",
        "travel": "Reaching Mercury takes years, not because it's far but because a spacecraft falling toward the "
                  "Sun speeds up so much that it has to brake with planet flybys: BepiColombo's trip takes about "
                  "seven years.",
        "gravity": "Gravity on Mercury is about 38% of Earth's, the same as on Mars, so a person who weighs 100 "
                   "pounds here would weigh about 38 pounds there.",
        "moons": "Mercury has no moons, and neither does Venus; they're the only planets without any, probably "
                 "because they're so close to the Sun that its gravity would pull a moon away.",
        "distance": "Mercury orbits about 58 million km (36 million miles) from the Sun, about a third of Earth's "
                    "distance.",
    },
    "venus": {
        "day": "Venus spins slower than any other planet, once every 243 Earth days, and backwards, so its day is "
               "longer than its year of 225 days, and on Venus the Sun rises in the west.",
        "year": "A year on Venus lasts about 225 Earth days, shorter than the 243 days it takes to spin once, so "
                "a Venus day is longer than its year.",
        "travel": "Spacecraft usually take about four to six months to reach Venus, our nearest planetary "
                  "neighbor.",
        "gravity": "Gravity on Venus is about 91% of Earth's, so you'd weigh only a little less there: 100 pounds "
                   "on Earth would be about 91 pounds on Venus.",
        "moons": "Venus has no moons, and neither does Mercury; they're the only planets without any, probably "
                 "because they're so close to the Sun that its gravity would pull a moon away.",
        "distance": "Venus orbits about 108 million km (67 million miles) from the Sun, and it comes closer to "
                    "Earth than any other planet, within about 38 million km (24 million miles).",
    },
    "earth": {
        "day": "Earth spins once on its axis about every 24 hours, which gives us day and night; measured "
               "against the stars, one full turn takes 23 hours and 56 minutes.",
        "moons": "Earth has one natural moon, the Moon, which is about a quarter of Earth's width, unusually big "
                 "next to its planet.",
    },
    "mars": {
        "day": "A day on Mars, called a sol, lasts about 24 hours and 40 minutes, just a little longer than "
               "ours. Its year is much longer, though: 687 Earth days.",
        "year": "A year on Mars lasts 687 Earth days, almost twice as long as ours, because Mars is farther from "
                "the Sun and moves more slowly. Its day is close to ours, about 24 hours and 40 minutes.",
        "travel": "A trip to Mars takes about seven months with today's rockets, usually 6 to 9 months, and "
                  "launches happen about every 26 months, when Earth and Mars line up.",
        "gravity": "Gravity on Mars is about 38% of Earth's, so a person who weighs 100 pounds here would weigh "
                   "about 38 pounds there and could jump about two and a half times higher.",
        "moons": "Mars has two small moons, Phobos and Deimos, lumpy potato-shaped rocks only about 22 km and "
                 "12 km across that may be captured asteroids.",
        "distance": "Mars orbits about 228 million km (142 million miles) from the Sun, and its distance from "
                    "Earth swings from about 55 million km (34 million miles) at its closest to about 400 million "
                    "km (250 million miles) when it's on the far side of the Sun.",
    },
    "jupiter": {
        "day": "Jupiter has the shortest day of any planet: it spins once in just under 10 hours (9 hours 56 "
               "minutes), even though it's the biggest planet, which makes it bulge at the equator.",
        "year": "A year on Jupiter lasts about 12 Earth years (11.9), the time it takes to circle the Sun once "
                "from about five times farther away than Earth.",
        "travel": "Spacecraft take about two to six years to reach Jupiter, depending on the route: NASA's Juno "
                  "took about five years, arriving in 2016.",
        "gravity": "Jupiter's gravity is about 2.5 times Earth's, so 100 pounds on Earth would weigh about 250 "
                   "pounds at Jupiter's cloud tops, if you could stand there; it has no solid surface.",
        "moons": "Jupiter has about 95 known moons. The four biggest, Io, Europa, Ganymede and Callisto, were "
                 "discovered by Galileo in 1610, and Ganymede is the largest moon in the solar system.",
        "distance": "Jupiter orbits about 778 million km (484 million miles) from the Sun, about five times "
                    "farther than Earth, and it's roughly 600 to 970 million km from us depending on where both "
                    "planets are.",
    },
    "saturn": {
        "day": "A day on Saturn lasts about ten and a half hours (10 hours 33 minutes), the second shortest after "
               "Jupiter's.",
        "year": "A year on Saturn lasts about 29.5 Earth years, so a 30-year-old would be just one year old in "
                "Saturn years.",
        "travel": "Getting to Saturn takes about three to seven years: the Cassini spacecraft launched in 1997 "
                  "and arrived in 2004.",
        "gravity": "Saturn's gravity at its cloud tops is only a little stronger than Earth's, about 1.07 times, "
                   "because the planet is huge but not very dense; 100 pounds here would be about 107 pounds "
                   "there.",
        "moons": "Saturn has the most moons of any planet, 274 known as of 2025. The biggest, Titan, is larger "
                 "than Mercury and has a thick atmosphere and lakes of liquid methane.",
        "distance": "Saturn orbits about 1.4 billion km (890 million miles) from the Sun, about 9.5 times Earth's "
                    "distance.",
    },
    "uranus": {
        "day": "A day on Uranus lasts about 17 hours, but the planet is tipped on its side, so each pole gets "
               "about 42 years of sunlight followed by 42 years of darkness.",
        "year": "A year on Uranus lasts about 84 Earth years, so it has gone around the Sun not quite three times "
                "since it was discovered in 1781.",
        "travel": "Voyager 2, the only spacecraft to visit Uranus, took about nine years to get there, flying "
                  "past it in 1986.",
        "gravity": "Gravity on Uranus is about 89% of Earth's at the cloud tops, so 100 pounds on Earth would be "
                   "about 89 pounds there.",
        "moons": "Uranus has about 28 known moons, named after characters from Shakespeare and Alexander Pope, "
                 "such as Titania, Oberon and Miranda.",
        "distance": "Uranus orbits about 2.9 billion km (1.8 billion miles) from the Sun, about 19 times Earth's "
                    "distance.",
    },
    "neptune": {
        "day": "A day on Neptune lasts about 16 hours (16 hours 6 minutes).",
        "year": "A year on Neptune lasts about 165 Earth years: it finished its first full orbit since its "
                "discovery in 1846 only in 2011.",
        "travel": "Voyager 2, the only spacecraft to visit Neptune, took about 12 years to get there, flying past "
                  "it in 1989.",
        "gravity": "Gravity on Neptune is about 1.14 times Earth's at the cloud tops, so 100 pounds here would be "
                   "about 114 pounds there.",
        "moons": "Neptune has 16 known moons. The largest, Triton, orbits backwards and is probably a captured "
                 "dwarf planet with geysers of nitrogen.",
        "distance": "Neptune orbits about 4.5 billion km (2.8 billion miles) from the Sun, 30 times Earth's "
                    "distance, so sunlight takes about four hours to reach it.",
    },
    "pluto": {
        "day": "A day on Pluto lasts about 6.4 Earth days (153 hours), and it spins backwards compared with most "
               "planets.",
        "year": "A year on Pluto lasts about 248 Earth years, so it hasn't finished even one orbit since it was "
                "discovered in 1930.",
        "travel": "The New Horizons probe, one of the fastest spacecraft ever launched, took about nine and a "
                  "half years to reach Pluto, flying past it in 2015.",
        "gravity": "Pluto's gravity is only about 6% of Earth's, so 100 pounds here would weigh about 6 pounds "
                   "there.",
        "moons": "Pluto has five known moons: Charon, about half Pluto's width, plus four tiny ones called Nix, "
                 "Hydra, Kerberos and Styx.",
        "distance": "Pluto orbits on average about 5.9 billion km (3.7 billion miles) from the Sun, roughly 40 "
                    "times Earth's distance, and sunlight takes about five and a half hours to get there.",
    },
    "moon": {
        "day": "The Moon spins once every 27.3 days, exactly as long as it takes to orbit Earth, which is why we "
               "always see the same side. A full day and night on the Moon, sunrise to sunrise, lasts about "
               "29.5 Earth days.",
        "year": "The Moon goes around Earth once every 27.3 days, and it takes about 29.5 days to go from one "
                "new moon to the next, because Earth moves around the Sun at the same time. That 29.5-day cycle "
                "is where the idea of a month comes from.",
        "travel": "Getting to the Moon takes about three days: the Apollo astronauts covered the roughly 384,000 "
                  "km (239,000 miles) in about three days, though uncrewed probes on fuel-saving paths can take "
                  "weeks or months.",
        "gravity": "Gravity on the Moon is about one-sixth of Earth's, because the Moon has far less mass, so a "
                   "person who weighs 120 pounds here would weigh just 20 pounds there. That's why astronauts "
                   "could bound around in heavy suits.",
    },
    "sun": {
        "day": "The Sun spins too, but not as a solid ball: about once every 25 days at its equator and about 35 "
               "days near the poles.",
        "travel": "At the speed of a jet plane, about 900 km/h (560 mph), it would take about 19 years to fly to "
                  "the Sun; its light makes the trip in about 8 minutes and 20 seconds.",
        "gravity": "Gravity at the Sun's surface is about 28 times Earth's, so 100 pounds here would weigh about "
                   "2,800 pounds there.",
    },
}

_B = r"(?:the )?(?P<b>mercury|venus|earth|mars|jupiter|saturn|uranus|neptune|pluto|moon|sun)(?:'s|')?(?!\w)"
_HOW_LONG = r"\bhow (?:long|many (?:hours|days|years|earth days|earth years))"
_TAKE = r"(?: (?:does|did|would|will|is|was) it take| does it| it takes)?(?: (?:does|do|did|would|will))?(?: for)? "

_FACTS = (
    ("day", (
        _HOW_LONG + r" (?:is |are )?(?:there )?(?:in )?(?:a |one )?(?:single |full )?day (?:on|for|of|in) " + _B,
        _HOW_LONG + _TAKE + _B + r" (?:take )?(?:to )?(?:rotate|spin|turn)",
        r"\b(?:length of|long is) (?:a |one )?day (?:on|for|of) " + _B,
        r"\brotation (?:period |time )?(?:of|for) " + _B,
        r"\b" + _B + r" (?:rotate|rotates|spin|spins|turn|turns) once\b",
    )),
    ("year", (
        _HOW_LONG + r" (?:is )?(?:a |one )?(?:single |full )?year (?:on|for|of|in) " + _B,
        _HOW_LONG + _TAKE + _B + r" (?:take )?(?:to )?(?:orbit|go around|go round|travel around|circle|revolve|"
        r"get around|complete (?:an |one |a )?(?:full )?orbit|make (?:a |one )(?:full )?(?:orbit|trip|lap))",
        r"\b(?:length of|long is) (?:a |one )?year (?:on|for|of) " + _B,
        r"\b(?:orbital period|orbit time|period of revolution) (?:of|for) " + _B,
    )),
    ("travel", (
        r"\bhow long (?:would|does|will|did|could|might) (?:it )?(?:take|it take)(?: \w+){0,3} to (?:get|go|travel|fly|"
        r"reach|arrive)(?: from (?:the )?earth)? (?:to |at )?" + _B,
        r"\bhow long (?:is|would be|was|does|would|will|did|might) (?:a |the )?(?:trip|flight|journey|ride|voyage) "
        r"(?:from (?:the )?earth )?to " + _B,
        r"\bhow long to (?:get|go|travel|fly) to " + _B,
    )),
    ("gravity", (
        r"\bgravity (?:on|of|at|like on) " + _B,
        r"\bweigh (?:on|in) " + _B,
        r"\b" + _B + r" gravity\b",
        r"\bjump (?:higher )?on " + _B,
    )),
    ("moons", (
        r"\bhow many moons (?:does|do|has|have|are there (?:around|on|orbiting)|orbit|around) " + _B,
        r"\b(?:does|do) " + _B + r" have (?:any |a |more than one )?moons?\b",
        r"\b(?:what|which) (?:are|is) " + _B + r" moons?\b",
        r"\b(?:what|which|name) (?:are |is )?(?:the )?moons? (?:of|around) " + _B,
        r"\b" + _B + r" (?:has|have) (?:no|how many) moons?\b",
    )),
    ("distance", (
        r"\bhow far (?:away )?(?:is|are) " + _B + r"(?! from (?:the )?moon)",
        r"\bhow far (?:away )?from (?:the )?(?:sun|earth) (?:is|are) " + _B,
        r"\b(?:distance (?:of|to)|far away is) " + _B,
        r"\b" + _B + r" distance from\b",
    )),
)
_FACTS = tuple((name, tuple(re.compile(p) for p in pats)) for name, pats in _FACTS)

# Other senses of the names, and asks the space knowledge already answers.
_NOT = re.compile(
    r"\b(?:tides?|astrolog\w*|horoscopes?|zodiac|star signs?|signs?|bars?|candy|chocolate|freddie|thermometers?|"
    r"fish|tuna|poison\w*|god|goddess|myths?|mytholog\w*|drive|driving|walk|walking|car|light|sunlight|"
    r"moonlight|radio|signal|honeymoon|sunscreen|sunburn|tan|tanning|beach|sunset|sunrise|eclipse\w*)\b")


def answer(text):
    """(note, reply) for one fact about a named planet, the Moon or Pluto, or None."""
    t = " " + text.replace("?", " ") + " "
    if _NOT.search(t):
        return None
    for name, pats in _FACTS:
        for rx in pats:
            m = rx.search(t)
            if m:
                body = m.group("b")
                cell = FACTS.get(body, {}).get(name)
                return (body + "." + name, cell) if cell else None
    return None


class PlanetFacts(object):
    name = "planet_facts"
    priority = 3
    keywords = frozenset(("mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto",
                          "moon", "sun", "earth's", "moon's", "sun's", "mars's", "jupiter's", "saturn's"))

    def propose(self, turn, ctx):
        found = answer(turn.text)
        if found is None:
            return []
        return [Candidate(found[1], SCORE, self.name, found[0])]


MODULE = PlanetFacts()
