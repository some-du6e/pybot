"""Trip kinds with named destinations (pybot/knowledge/lists/travel_trips.py): list asks go to the
examples module, "where" asks to the knowledge twins. Every message here is invented for the test."""

import unittest

from pybot import Bot
from pybot.core import bot as core_bot


def reply(msg):
    return Bot(seed=5).respond(msg)


# (message, expected id): list asks answered by the examples rows.
# Activity spots the sports module also holds, with the same named places (task #242).
SPORTS_OK = {"travel.scuba": "scuba.places", "travel.surfing": "surfing.places",
             "travel.scuba.where": "scuba.places"}

LIST_ASKS = [
    ("We're planning our honeymoon for next spring. What are some good destinations?", "travel.honeymoon"),
    ("My wife and I want a romantic getaway for our anniversary. Any suggestions?", "travel.honeymoon"),
    ("Can you recommend some couples resorts?", "travel.honeymoon"),
    ("I'm dying to go somewhere warm this winter. Any ideas?", "travel.winter_sun"),
    ("What are some warm destinations for a January vacation?", "travel.winter_sun"),
    ("What winter destinations do you recommend?", "travel.winter_trips"),
    ("I'm looking for a summer vacation destination. What are some popular ones?", "travel.summer_trips"),
    ("Can you suggest some good places for scuba diving?", "travel.scuba"),
    ("What are some great snorkeling spots?", "travel.snorkeling"),
    ("What are the best places to see the aurora?", "travel.northern_lights"),
    ("I want to try glamping. Can you recommend some spots?", "travel.glamping"),
    ("Which wine regions are worth a trip?", "travel.wine_regions"),
    ("What are some bucket list destinations everyone should see?", "travel.bucket_list"),
    ("I'm a huge foodie. Can you suggest some destinations?", "travel.food_trips"),
    ("I'm a history buff. What are some good destinations for me?", "travel.history_trips"),
    ("I'm planning a girls' trip. Any suggestions?", "travel.group_trips"),
    ("Can you recommend a city for a bachelor party?", "travel.group_trips"),
    ("Got any spring break destination ideas?", "travel.spring_break"),
    ("I'd like to try ecotourism. Can you recommend some places?", "travel.eco_trips"),
    ("We love to hike. Can you suggest a good hiking vacation?", "travel.hiking_trips"),
    ("I want a short city break. Any recommendations?", "travel.city_breaks"),
    ("We need a weekend getaway. Do you have any suggestions?", "travel.weekend_getaways"),
    ("I'm burned out and need a relaxing vacation. Any recommendations?", "travel.relaxing_trips"),
    ("What are some good places to see fall foliage?", "travel.fall_trips"),
    ("What are the best Christmas markets in Europe?", "travel.christmas_markets"),
    ("What are some famous surf spots?", "travel.surfing"),
    ("It's my first trip abroad. Which countries would you suggest?", "travel.first_trip_abroad"),
    ("I'm looking for an island getaway. Any suggestions?", "travel.beach_destinations"),
    ("What are some good beach destinations?", "travel.beach_destinations"),
]

# (message, expected id): "where" asks answered by the knowledge twins.
WHERE_ASKS = [
    ("Where do couples usually go on their honeymoon?", "travel.honeymoon.where"),
    ("Where should we go for our anniversary?", "travel.honeymoon.where"),
    ("Where is the best place to see the northern lights?", "travel.northern_lights.where"),
    ("Where should I go scuba diving?", "travel.scuba.where"),
    ("I want to escape the cold this winter. Where should I go?", "travel.winter_sun.where"),
    ("Where should we go for Christmas this year?", "travel.winter_trips.where"),
    ("Where can I go to relax for a week?", "travel.relaxing_trips.where"),
    ("Where should my friends and I go for a girls' trip?", "travel.group_trips.where"),
    ("Where are the best places to celebrate New Year's Eve?", "travel.new_years_eve.where"),
]

# Not trips, or another kind of ask: none of these may get a trip-kind reply.
MISSES = [
    "Where do birds go to escape the cold?",
    "Where do bears go in winter?",
    "Where did the tradition of the honeymoon come from?",
    "Where's a quiet place to study?",
    "Where can I buy scuba gear?",
    "What causes the northern lights?",
    "What are some romantic movies to watch tonight?",
    "Can you suggest a romantic restaurant for date night?",
    "What are some good wine and cheese pairings?",
    "What should I pack for a ski trip?",
    "What should I bring on a hiking trip?",
    "What are some fun things to do this weekend?",
    "What are some good recipes for a romantic dinner?",
    "How do I surf the web safely?",
    "What are the best cities to live in?",
    "Any tips for planning a group trip with friends?",
    "What are some summer activities for kids?",
    "What are the best scuba diving masks?",
    "What are some good careers for someone with a bachelor's degree?",
    "Which jobs pay well with a bachelor's in biology?",
    "What are some romantic spots for a picnic?",
    "I need a relaxing place to read. Any suggestions?",
    "What are the best diving boards for a backyard pool?",
    "What are some good weekend trips for a school field trip?",
    "What trees have the best fall foliage?",
]


class TravelTripsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core_bot.warm()

    def test_list_asks(self):
        for msg, want in LIST_ASKS:
            with self.subTest(msg=msg):
                c = reply(msg)
                if (c.module, c.note) == ("sports", SPORTS_OK.get(want)):
                    continue   # the sports module's place cell names the same spots (task #242)
                self.assertEqual((c.module, c.note), ("examples", want))

    def test_where_asks(self):
        for msg, want in WHERE_ASKS:
            with self.subTest(msg=msg):
                c = reply(msg)
                if (c.module, c.note) == ("sports", SPORTS_OK.get(want)):
                    continue   # the sports module's place cell names the same spots (task #242)
                self.assertEqual(c.note, want)
                # Below the destinations module's place-specific cells (0.8).
                self.assertLess(c.score, 0.8)

    def test_misses(self):
        trip_ids = {want for _, want in LIST_ASKS + WHERE_ASKS} - {"travel.beach_destinations"}
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(reply(msg).note, trip_ids)

    def test_named_place_keeps_its_own_answer(self):
        # A place the destinations module knows wins the tie with a context-only row.
        self.assertEqual(reply("We're planning our honeymoon in Italy. Any suggestions?").module,
                         "travel_destinations")

    def test_plain_beach_ask_is_not_winter_sun(self):
        self.assertEqual(reply("What are some good beach destinations?").note, "travel.beach_destinations")


if __name__ == "__main__":
    unittest.main()
