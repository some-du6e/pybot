"""Weather knowledge (pybot/knowledge/weather/): everyday weather asks that used to get the
ask-for-details reply or an off-facet primer, in the different ways people ask them, and near
misses that must stay off them. Messages are invented, never copied from the eval sets (task #313)."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class WeatherKnowledgeTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, entry, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    # ---- storms ----
    def test_storm_names(self):
        self.lands("weather.storms.names", [
            "Who decides what hurricanes are named?", "Why do storms have names anyway?",
            "There's a big storm coming this weekend. How do storms get their names?",
            "Do they ever retire hurricane names?"])
        self.avoids("weather.storms.names", ["A storm named Bella is coming. How should we prepare?"])

    def test_lightning_safety(self):
        self.lands("weather.storms.plumbing_in_lightning", [
            "Can I take a bath during a thunderstorm?", "Is it dangerous to wash the dishes when there's lightning?",
            "Should I unplug my TV during a thunderstorm?"])
        self.lands("weather.storms.lightning_distance", [
            "How can I tell how far away the lightning is?", "How do I count the seconds between lightning and thunder?"])
        self.lands("weather.storms.lightning_outdoors", [
            "What should I do if I'm hiking and a thunderstorm rolls in?",
            "Is it safe to sit in a car during a lightning storm?", "We're camping and there's thunder. What do we do?"])
        self.lands("weather.storms.lightning_twice", ["Is it true that lightning never strikes the same place twice?"])

    def test_storm_fear_is_not_storm_prep(self):
        self.lands("weather.storms.fear", [
            "My daughter is terrified of thunder. How can I help her?", "Thunderstorms give me so much anxiety."])
        self.avoids("weather.storms.fear", [
            "I'm nervous about the storm tonight. What should I do to stay safe?",
            "My dog is scared of thunderstorms. What can I do?", "What does the calm before the storm mean?"])

    def test_tornado_blizzard_flood_hurricane(self):
        self.lands("weather.storms.tornado_action", [
            "The tornado sirens are going off. Where should we go?",
            "Where is the safest place to hide from a tornado?"])
        self.avoids("weather.storms.tornado_action", ["How do tornadoes form?"])
        self.lands("weather.storms.blizzard_prep", [
            "A big snowstorm is on the way. What supplies should I get?", "How do I get ready for an ice storm?"])
        self.lands("weather.storms.flood_prep", ["We live near a river. How do I protect my house from flooding?"])
        self.avoids("weather.storms.flood_prep", ["My basement flooded last night. How do I clean it up?"])
        self.lands("weather.storms.hurricane_season", [
            "When does hurricane season start?", "What months do typhoons usually happen?"])
        self.avoids("weather.storms.hurricane_season", ["When did Hurricane Katrina hit?"])
        self.lands("weather.storms.hurricane_evacuate", ["Should we ride out the hurricane or evacuate?"])
        self.lands("weather.storms.hurricane_home", ["Should I board up my windows before the hurricane?"])
        self.lands("weather.storms.hurricane_categories", ["What does a category 4 hurricane mean?"])
        self.lands("weather.storms.climate_change", ["Is global warming making hurricanes stronger?"])

    def test_hail(self):
        self.lands("weather.storms.hail_car", ["How can I keep hail from denting my car?"])
        self.lands("weather.storms.hail_size", ["What's the biggest hailstone ever found?"])

    # ---- rain ----
    def test_rain(self):
        self.lands("weather.rain.driving", [
            "Any tips for driving in a downpour?", "How do I stop my car from hydroplaning when driving in the rain?"])
        self.lands("weather.rain.smell", ["What causes that smell after it rains?", "Why does rain have a smell?"])
        self.lands("weather.rain.chance_meaning", ["What does 30% chance of rain actually mean?"])
        self.lands("weather.rain.aching_joints", ["My grandma says her arthritis can predict rain. Is that real?"])
        self.lands("weather.rain.farming", ["How does too much rain affect farmers' crops?"])
        self.lands("weather.rain.rainiest_place", ["Which place gets the most rain in the world?"])
        self.avoids("weather.rain.farming", ["We're going to the farmers market but it might rain. What should we bring?"])
        self.avoids("weather.rain.driving", ["Is it safe to be in a car during a thunderstorm?"])

    # ---- cold and snow ----
    def test_cold_and_snow(self):
        self.lands("weather.snow.shoveling", ["What's the safest way to shovel a driveway after a snowstorm?"])
        self.avoids("weather.snow.shoveling", ["What kind of shovel do I need for my vegetable garden?"])
        self.lands("weather.snow.driving", ["Any advice for driving on icy roads?", "How do I drive safely in snow?"])
        self.lands("weather.snow.car_kit", ["What should I keep in my car in winter in case I get stuck in snow?"])
        self.lands("weather.cold.frost_plants", ["There's a frost warning tonight. Will my tomato plants be okay?"])
        self.avoids("weather.cold.frost_plants", ["How do I make frosting for a cake?"])
        self.lands("weather.snow.roof_load", ["How much snow can a roof hold before it collapses?"])
        self.lands("weather.cold.coldest_place", ["What's the coldest temperature ever recorded?"])

    # ---- heat and sun ----
    def test_heat_and_sun(self):
        self.lands("weather.heat.heat_illness", ["How can I tell if someone has heat exhaustion?"])
        self.avoids("weather.heat.heat_illness", ["My laptop keeps overheating. What should I do?"])
        self.lands("weather.heat.hottest_place", ["Where is the hottest place on Earth?"])
        self.avoids("weather.heat.hottest_place", ["What's the hottest pepper in the world?"])
        self.lands("weather.sun.cloudy_sunburn", ["Do I really need sunscreen when it's overcast?"])
        self.lands("weather.sun.vitamin_d", ["How much sunlight do I need to get enough vitamin D?"])
        self.lands("weather.sun.mood", ["Why does sunny weather put me in a better mood?"])
        self.lands("weather.sun.plants", ["Why do trees need sunlight?"])
        self.lands("weather.sun.solar_dull_weather", ["Do solar panels still work in winter?"])

    # ---- wind, humidity, fog ----
    def test_wind_humidity_fog(self):
        self.lands("weather.humidity.feels_hotter", ["Why does muggy weather feel so much hotter?"])
        self.lands("weather.humidity.home", ["My apartment feels damp. How do I lower the humidity?"])
        self.lands("weather.wind.kites", ["Is it windy enough to fly a kite at 10 mph?"])
        self.lands("weather.wind.sailing_limits", ["How windy is too windy for kayaking?"])
        self.lands("weather.fog.driving", ["Any tips for driving in thick fog?"])
        self.avoids("weather.fog.driving", ["My car windows fog up every morning. How do I stop it?"])

    # ---- forecasts, seasons, climate ----
    def test_forecasts_seasons_climate(self):
        self.lands("weather.forecast.how_made", ["How do meteorologists figure out what the weather will do?"])
        self.avoids("weather.forecast.how_made", ["What's the weather forecast for tomorrow?"])
        self.lands("weather.forecast.accuracy", ["How far ahead can the weather be predicted?"])
        self.lands("weather.forecast.apps", ["Can you recommend a good weather app?"])
        self.lands("weather.seasons.winter_mood", ["Why do I get so depressed in the winter?"])
        self.lands("weather.seasons.favorite", ["Which season do you like best?"])
        self.avoids("weather.seasons.favorite", ["What's the best season to visit Japan?"])
        self.lands("weather.climate.sea_level", ["How much have sea levels risen?"])
        self.avoids("weather.climate.sea_level", ["How high above sea level is Denver?"])


    # ---- climate change, temperature and the batch-2 singles ----
    def test_climate_change(self):
        self.lands("weather.climate.real", ["Is global warming actually happening?"])
        # A doubt answered "Yes." reads backwards ("Is it a hoax?" "Yes."): these get "It's real".
        doubts = ["Is climate change a hoax?", "Is global warming just a myth?", "Isn't climate change exaggerated?",
                  "My uncle says global warming is fake.", "How do scientists know climate change is real?"]
        self.lands("weather.climate.evidence", doubts)
        for m in doubts:
            self.assertFalse(ask(m).text.startswith(("Yes", "No")), m)
        self.lands("weather.climate.effects", ["What will climate change mean for the future?",
                                               "I'm concerned about global warming. How does it affect us?"])
        self.lands("weather.climate.what_can_i_do", ["How can I help fight climate change?"])
        self.lands("weather.climate.too_late", ["Can we still stop global warming, or is it too late?"])

    def test_temperature_knowledge(self):
        self.lands("weather.temp.convert", ["What's the formula to change Fahrenheit into Celsius?"])
        self.lands("weather.temp.why_fahrenheit", ["Which countries still use Fahrenheit?"])
        self.lands("weather.temp.feels_like", ["Why does the weather app say it feels like 5 degrees when it's 10?"])
        self.lands("weather.heat.heat_wave_safety", ["Any tips to stay safe during a heatwave?"])
        self.avoids("weather.heat.heat_wave_safety", ["How do I keep my dog safe in a heat wave?"])
        self.lands("weather.heat.city_hotter", ["Why are cities warmer than the countryside at night?"])
        self.lands("home.climate.heating_on", ["What temperature should it be outside before I turn on the heat?"])

    def test_rain_snow_wind_sun_singles(self):
        self.lands("weather.rain.measured", ["What does an inch of rain mean, and how do they measure it?"])
        self.lands("weather.rain.outdoor_plans", ["We have a barbecue on Saturday and it might rain. Any ideas?"])
        self.lands("weather.rain.event_gear", ["It might rain at the fair tomorrow. What should we bring?"])
        self.lands("weather.snow.white", ["What color is snow, really?"])
        self.lands("weather.wind.windiest", ["What's the strongest wind ever recorded?"])
        self.lands("weather.sun.energy_amount", ["How much energy do we get from the sun?"])


    # ---- dressing for the weather ----
    def test_clothing(self):
        self.lands("weather.wear.wind", ["What do I wear on a really windy, cold day?"])
        self.lands("weather.wear.humid", ["It's so muggy this week. What clothes should I wear?"])
        self.avoids("weather.wear.humid", ["What's the best fabric for humid weather?"])
        self.lands("weather.wear.kids_snow", ["How should I dress my kids for sledding?"])
        self.lands("weather.wear.snow_hike", ["What should I wear for a walk in the snow?"])
        self.lands("weather.wear.cotton_cold", ["Should I wear cotton when it's freezing out?"])
        self.lands("weather.wear.sun_colors", ["Do white clothes keep you cooler in the sun than black ones?"])
        self.avoids("weather.wear.sun_colors", ["What colors are popular to wear this summer?"])


if __name__ == "__main__":
    unittest.main()
