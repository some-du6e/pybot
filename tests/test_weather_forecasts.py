"""Forecasts, weather alerts and weather readings (task #198): how forecasts work, what a watch, a warning
and an advisory mean, and what UV, AQI, heat index, wind chill and dew point numbers mean. Such asks are
not live, so they get a real answer, while asks for today's forecast or alerts keep the live pointer.
Messages are invented, never copied from the eval sets."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


# Concept asks: never the live "I can't see..." pointer or the ask-for-details fallback.
CONCEPT = [
    "How accurate are weather forecasts these days?",
    "How do weather forecasters actually predict the weather?",
    "What's the difference between a tornado watch and a tornado warning?",
    "What does a 60% chance of rain actually mean?",
    "What is a flash flood watch?",
    "What does a winter weather advisory mean?",
    "How far in advance can meteorologists predict the weather?",
    "Why is the weather forecast wrong so often?",
    "What does the UV index measure?",
    "How do they measure wind speed?",
    "What does a hurricane watch mean?",
    "What is a heat advisory?",
    "What does a high dew point mean?",
    "What do the colors on the radar mean?",
    "What's the difference between a winter storm watch and a winter storm warning?",
    "What does a red flag warning mean for campfires?",
    "What is a severe thunderstorm watch?",
    "What's a blizzard warning?",
    "Is a UV index of 6 dangerous?",
    "What UV index can you burn at?",
    "At what AQI should kids stay inside?",
    "Is an air quality index of 120 safe for a run?",
    "What dew point feels muggy?",
    "What exactly is the heat index?",
    "How do scientists rate a tornado?",
    "What is an EF3 tornado?",
    "What does it mean when the barometer is falling?",
    "Why do forecasts keep changing?",
    "What does an amber weather warning mean?",
    "We have a storm coming this weekend. What's the difference between a watch and a warning?",
    "How do they figure out the pollen count?",
    "How reliable is the 10-day forecast?",
    "What does wind chill mean?",
    "What is a high wind warning?",
    "What tool do meteorologists use to measure wind?",
    "What does low pressure mean for the weather?",
    "What is a tsunami advisory?",
    "Can you really trust a two-week forecast?",
    "What is a frost advisory?",
    "What's the difference between a heat advisory and a heat warning?",
]

# Asks for the forecast or alerts where the user is: still the live pointer.
LIVE = [
    "What's the forecast for tomorrow?",
    "Is a storm coming tonight?",
    "Is there a tornado warning right now?",
    "Are there any storm warnings for tonight?",
    "Any flood warnings in my area?",
    "Is there a heat advisory today?",
    "What's the UV index today?",
    "What's the pollen count today?",
    "How's the air quality today?",
    "Will it rain this weekend?",
    "What's the weather like today?",
    "I'm going hiking tomorrow. What's the forecast?",
    "Is there a winter storm warning for Saturday?",
    "How does the forecast look for the weekend?",
    "Are there any weather alerts right now?",
    "Is it going to snow tonight?",
]


class ForecastConceptsTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, entry, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_concept_asks_get_an_answer(self):
        for m in CONCEPT:
            c = ask(m)
            self.assertNotIn(c.module, ("live", "fallback", "core.fallback"), "%r -> %s %s: %s"
                             % (m, c.module, c.note, c.text[:80]))

    def test_live_asks_stay_live(self):
        for m in LIVE:
            c = ask(m)
            self.assertEqual(c.module, "live", "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def test_alerts_name_the_hazard_and_level(self):
        self.lands("weather.alerts.meaning", [
            "What's the difference between a tornado watch and a warning?", "What is a flood advisory?",
            "What does a hurricane warning mean?", "What's a wind advisory?", "What does a yellow weather warning mean?"])
        text = ask("What's the difference between a tornado watch and a warning?").text
        self.assertTrue(text.startswith("A tornado watch means"), text)
        self.assertIn("basement", text)
        self.assertIn("flash flood warning", ask("What does a flash flood warning mean?").text)
        self.assertIn("yellow means be aware", ask("What does a yellow weather warning mean?").text)
        self.assertIn("red flag warning", ask("What is a red flag warning?").text)

    def test_alerts_near_misses(self):
        self.avoids("weather.alerts.meaning", [
            "What should I do during a tornado warning?", "What are the warning signs of a stroke?",
            "What does the check engine warning light mean?", "What does a red flag mean in a relationship?",
            "What should I watch tonight?", "What are the warning signs of heat stroke?"])

    def test_readings_grade_a_number(self):
        self.assertTrue(ask("Is a UV index of 9 bad?").text.startswith("Yes, a UV index of 9 is very high"))
        self.assertTrue(ask("Is a UV index of 1 dangerous?").text.startswith("No, a UV index of 1 is low"))
        self.assertIn("unhealthy for sensitive groups", ask("Is an AQI of 130 bad?").text)
        self.assertIn("can't see", ask("What's the heat index today?").text)
        self.assertIn("frostbite", ask("What's the wind chill right now?").text)
        self.lands("weather.index.dew_point", ["What dew point is comfortable?", "What does the dew point mean?"])
        self.lands("weather.index.heat_index", ["How is the heat index calculated?"])
        self.lands("weather.scale.tornado", ["How are tornadoes measured?", "What's an EF5 tornado?"])
        self.lands("weather.wind.measured", ["What instrument is used to measure wind speed?"])
        self.lands("weather.forecast.radar_colors", ["What does purple mean on the weather radar?"])
        self.lands("weather.forecast.why_wrong", ["How come the weather forecast is so often wrong?"])

    def test_readings_near_misses(self):
        self.avoids("weather.index.pressure", ["How do I check my tire pressure?", "What is normal blood pressure?",
                                               "Why does my shower have low pressure?"])
        self.avoids("weather.wind.measured", ["What are some wind instruments in an orchestra?"])
        self.avoids("weather.index.aqi", ["How do I improve the air quality in my car?"])
        self.avoids("weather.forecast.radar_colors", ["How do police radar guns measure speed?"])


class WeatherGapsTest(ForecastConceptsTest):
    """Avalanche safety, which season it is, a weather part today, and sunshine's health effects."""

    def test_avalanche_safety(self):
        self.lands("weather.snow.avalanche_safety", [
            "We're going snowboarding in the backcountry next week. How do we avoid avalanches?",
            "I'm nervous about avalanches on my first ski holiday. Any safety tips?",
            "How do I stay safe from avalanches when hiking in winter?"])
        self.avoids("weather.snow.avalanche_safety", ["Did the Colorado Avalanche win last night?",
                                                      "What causes an avalanche?"])

    def test_which_season_now(self):
        self.lands("weather.seasons.which_now", ["Which season are we in now?", "Is it officially autumn yet?"])
        self.avoids("weather.seasons.which_now", ["When is hurricane season?", "What season is best to visit Peru?",
                                                  "Is it allergy season yet?"])

    def test_weather_part_today_is_live(self):
        for m in ["How is the wind looking today?", "What's the snow like tonight?"]:
            self.assertEqual(ask(m).module, "live", m)
        self.assertNotEqual(ask("What is the wind like in Patagonia?").module, "live")

    def test_sunshine_health(self):
        self.lands("weather.sun.health", ["Is getting some sunshine every day good for you?",
                                          "What are the health benefits of sunlight?"])
        self.avoids("weather.sun.health", ["Is direct sunlight good for succulents?", "Is the sun bad for my skin?",
                                           "Do I get vitamin D from the sun through a window?"])


if __name__ == "__main__":
    unittest.main()
