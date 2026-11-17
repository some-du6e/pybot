"""Climate asks (task #12): what shapes a place's climate, climate extremes, carbon dioxide, how much
Earth has warmed, climate worry, a place's climate (modules/place_climate.py) and kinds of climate
(glossary/climate_kinds.py).

Messages are invented; none are dev prompts. Near misses share a word (climate, altitude, anxious,
how much has, hot all year) and must not land on these entries or the place module."""

import unittest

from pybot import Bot
from pybot.knowledge.geography import capitals, climates
from pybot.knowledge.school import climate_aspects


def ask(msg):
    return Bot(seed=1).respond(msg)


MINE = {e["id"] for e in climate_aspects.ENTRIES}

LANDS = [
    ("I'm learning about climate in school. What affects the climate of a place?", "school.climate.factors"),
    ("What are the main factors that determine climate?", "school.climate.factors"),
    ("How does altitude affect climate?", "school.climate.altitude"),
    ("Why are places near the ocean milder?", "school.climate.coast_milder"),
    ("Why do some places get more rain than others?", "school.climate.rain_differences"),
    ("Why is one side of a mountain drier than the other side?", "school.climate.rain_differences"),
    ("I'm learning about climate in school. What is the hottest climate?", "school.climate.hottest"),
    ("Which climate zone is the coldest?", "school.climate.coldest"),
    ("What climate zone has the most rain?", "school.climate.wettest"),
    ("Which places have the most rainfall?", "school.climate.wettest"),
    ("What is the driest climate?", "school.climate.driest"),
    ("I'm worried about climate change. Why is carbon dioxide bad?", "school.climate.co2_why_bad"),
    ("How does CO2 trap heat?", "school.climate.co2_why_bad"),
    ("I'm worried about climate change. How much has the earth warmed?", "school.climate.how_much_warmed"),
    ("How many degrees warmer is the planet now?", "school.climate.how_much_warmed"),
    ("I'm worried about climate change and it's making me anxious. What can I do?", "school.climate.anxiety"),
    ("I'm anxious about climate change. How do I cope?", "school.climate.anxiety"),
    ("Climate change makes me feel hopeless. Is that normal?", "school.climate.anxiety"),
    ("I'm worried about climate change. Should I stop eating meat?", "school.climate.diet"),
    ("I'm learning about climate zones in school. What is the climate zone near the poles called?",
     "school.climate.zones_poles"),
    ("Which climate zone has four seasons?", "school.climate.zones_four_seasons"),
    ("Which climate zone do most people live in?", "school.climate.zones_most_people"),
    ("I'm learning about climate zones in school. How many climate zones are there?", "school.climate.zones_how_many"),
    ("What determines a climate zone?", "school.climate.zones_why"),
    ("Why do we have different climate zones?", "school.climate.zones_why"),
    ("What climate zone is near the equator?", "school.climate.zones_equator"),
    ("I'm worried about climate change. Which countries pollute the most?", "school.climate.top_emitters"),
    ("Which country is the biggest emitter of CO2?", "school.climate.top_emitters"),
    ("I'm worried about climate change. How does deforestation affect it?", "school.climate.deforestation"),
    ("What happens if the earth gets 2 degrees warmer?", "school.climate.two_degrees"),
    ("What's the difference between 1.5 and 2 degrees of warming?", "school.climate.two_degrees"),
]

PLACES = [
    ("What is the climate like in Japan?", "Japan"),
    ("What's the climate like in Brazil?", "Brazil"),
    ("What kind of climate does Egypt have?", "Egypt"),
    ("What is the climate of India?", "India"),
    ("What's the weather usually like in Canada?", "Canada"),
    ("I'm learning about climate zones. What climate does the UK have?", "the United Kingdom"),
    ("What climate zone is Florida in?", "Florida"),
    ("I'm moving to Spain next year. What's the climate like?", "Spain"),
    ("Is Singapore hot all year?", "Singapore"),
    ("Is Dubai hot all year round?", "the United Arab Emirates"),
    ("What's the climate like in the Sahara desert?", "the Sahara"),
    ("What is the climate like in Antarctica?", "Antarctica"),
    ("Describe the climate of Australia.", "Australia"),
    ("What type of climate does Iceland have?", "Iceland"),
]

GLOSSARY = [
    ("What is a continental climate?", "glossary.def:continental climate"),
    ("I'm learning about climate zones. What is an oceanic climate?", "glossary.def:oceanic climate"),
    ("What is a maritime climate?", "glossary.def:oceanic climate"),
    ("What is a subarctic climate?", "glossary.def:subarctic climate"),
    ("What's a highland climate?", "glossary.def:highland climate"),
    ("What is a rain shadow?", "glossary.def:rain shadow"),
]

NEAR_MISSES = [
    "I'm worried about climate change. What are some main factors that affect the climate?",
    "How does the ocean affect climate?",
    "What's the weather like in Spain in May?",
    "I'm planning a trip to Japan. What's the climate like?",
    "When is the best time to visit Egypt for good weather?",
    "How is climate change affecting Australia?",
    "What's the political climate in the US right now?",
    "What's the economic climate in China?",
    "What climate do mangoes grow in?",
    "Is the climate in Spain warmer than in France?",
    "What is a Mediterranean climate?",
    "What is the climate like for us here?",
    "What is the weather like in London today?",
    "I'm scared about the future. What should I do?",
    "How much has the world population grown?",
    "How does altitude affect my running?",
    "Does CO2 cause headaches?",
    "How do farmers cope with climate change?",
    "I'm anxious about my exam. How do I cope?",
    "Should I stop eating meat to lose weight?",
    "Is it always this cold in winter?",
    "What is the wettest place on Earth?",
    "Which state has the warmest climate in the US?",
    "Which country has the best climate?",
    "Why is it hot near the equator?",
    "What is the climate like at the poles?",
    "Which hotel has the best four seasons view?",
    "Should I set my oven 2 degrees higher?",
    "Which city has the most pollution?",
]


class ClimateAspectsTest(unittest.TestCase):
    def test_lands(self):
        bad = []
        for msg, want in LANDS + GLOSSARY:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_places(self):
        bad = []
        for msg, place in PLACES:
            c = ask(msg)
            if c.note != "climate:" + place:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, place, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if (c.note or "") in MINE or c.module == "place_climate":
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_every_climate_has_a_name(self):
        named = {r[0] for r in capitals.COUNTRIES} | {r[0] for r in capitals.STATES} | set(climates.REGIONS)
        self.assertFalse(set(climates.CLIMATES) - named)
        for place, text in climates.CLIMATES.items():
            self.assertLess(len(text), 420, place)


if __name__ == "__main__":
    unittest.main()
