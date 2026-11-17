"""Weather asks about other aspects of everyday weather topics (task #573): why nights are colder, sea
breezes and rain shadows, storm situations (driving, flying, hail, thunder nearby), power cuts in the cold,
sleeping without AC, exercise in the heat, layering, first winters, fall allergies, snowmaking, snowmen,
rain and plant disease, drying laundry and future sea levels. Messages are invented, never copied from
the eval sets."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=2).respond(msg)


class WeatherTwinsTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, entry, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_whys(self):
        self.lands("weather.why.colder_at_night", ["How come the desert gets so cold at night?"])
        self.lands("weather.why.windier_afternoon", ["Why does the wind always pick up in the afternoon?"])
        self.lands("weather.why.tired_when_raining", ["Is it normal to feel so tired when it's cloudy and rainy?"])
        self.lands("weather.why.ears_hurt_cold", ["Why do my ears ache so much in cold weather?"])
        self.lands("weather.snow.how_cold", ["Can it snow when it's above freezing?", "Is it ever too cold to snow?"])
        self.lands("weather.why.sea_breeze", ["Why is there always a breeze off the ocean in the afternoon?"])
        self.lands("weather.why.rain_shadow", ["Why is the leeward side of the island so dry?",
                                               "Why do mountains get so much more rain than the plains?"])
        self.avoids("weather.why.rain_shadow", ["What should I pack for a mountain hike if it might rain?"])
        self.avoids("weather.why.tired_when_raining", ["Why is my puppy so sleepy on rainy days?"])

    def test_storm_situations(self):
        self.lands("weather.storms.driving_pull_over", ["Is it better to pull over or keep driving in a hailstorm?"])
        self.lands("weather.storms.flying", ["Can a plane get struck by lightning? I fly tomorrow and I'm nervous."])
        self.lands("weather.storms.caught_in_hail", ["What do I do if I get caught out in hail on a walk?"])
        self.lands("weather.storms.signs_coming", ["What are the signs that a storm is coming?"])
        self.lands("weather.storms.thunder_heard_outdoors", ["We're at the lake and hear thunder. Is it too close to swim?"])
        self.avoids("weather.storms.driving_pull_over", ["Should I pull over if I feel sleepy while driving?"])

    def test_heat_and_cold(self):
        self.lands("weather.heat.cool_night_no_ac", ["Our AC broke during a heat wave. How do we sleep tonight?"])
        self.lands("weather.cold.power_outage_warmth", ["We lost power in the ice storm. How do we stay warm?"])
        self.lands("weather.heat.exercise_in_heat", ["How do I stay safe playing tennis in 100 degree heat?"])
        self.lands("weather.wear.layering_warms_up", ["How do I layer for a run that starts chilly but gets warmer?"])
        self.lands("weather.wear.first_winter", ["I'm moving to Canada for my first real winter. What coat do I need?"])
        self.avoids("weather.heat.cool_night_no_ac", ["How do I keep my rabbit cool at night with no AC?"])
        self.avoids("weather.heat.exercise_in_heat", ["Any advice for running a summer reading program?"])

    def test_snow_rain_climate(self):
        self.lands("weather.allergy.fall", ["What causes allergies in October when nothing is blooming?"])
        self.lands("weather.snow.snowmaking", ["How does a snow cannon actually work?"])
        self.lands("weather.snow.snowman_snow", ["The snow is too powdery to pack. How do I make a snowman?"])
        self.lands("weather.rain.plant_disease", ["After all this rain my roses have black spots. Is it the weather?"])
        self.lands("weather.rain.laundry_drying", ["How do I dry laundry indoors when it's rainy and humid?"])
        self.lands("weather.climate.sea_level_future", ["How high could the seas rise by 2100?"])
        self.avoids("weather.snow.snowmaking", ["How do I make fake snow for a Christmas craft?"])
        self.avoids("weather.allergy.fall", ["I keep sneezing when I fall asleep. Why?"])


    def test_gear(self):
        self.lands("weather.gear.windproof_fabric", ["Does a fleece jacket keep the wind out?"])
        self.lands("weather.gear.upf_clothing", ["Do UPF rash guards really work better than a normal tee?"])
        self.lands("weather.gear.sweat_fabric", ["What material should my workout tops be if I sweat a lot?"])
        self.lands("weather.gear.avalanche_kit", ["Do I need an avalanche beacon for backcountry snowshoeing?"])
        self.lands("weather.gear.sailing_wind", ["How many knots of wind is too much for a beginner sailor?"])
        self.avoids("weather.gear.windproof_fabric", ["How do I wash my windbreaker?"])
        self.avoids("weather.gear.sweat_fabric", ["Should I buy cotton or polyester bed sheets?"])

    def test_more_whys(self):
        self.lands("weather.storms.thunder_heard_outdoors", ["We can hear thunder rumbling at the campsite. Are we safe?"])
        self.lands("weather.seasons.dark_days_mood", ["Does the lack of daylight in winter affect your mood?"])
        self.lands("weather.storms.names_retired", ["Why will they never use the name Katrina for a storm again?"])
        self.lands("weather.why.indoor_skydiving", ["How does an indoor skydiving tunnel keep you floating?"])
        self.lands("weather.why.cloudy_photosynthesis", ["Do plants still photosynthesize when it's overcast?"])
        self.avoids("weather.seasons.dark_days_mood", ["Do my hens lay fewer eggs because of the short days?"])
        self.avoids("weather.why.cloudy_photosynthesis", ["What plants grow well in the shade?"])
        self.avoids("weather.gear.windproof_fabric", ["What's the best windproof jacket brand to buy?"])

if __name__ == "__main__":
    unittest.main()
