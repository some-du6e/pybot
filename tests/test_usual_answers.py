import unittest

from pybot import Bot
from pybot.usual import broadcast, daylight, meals


class DaylightTest(unittest.TestCase):
    CASES = [
        ("What time does the sun set in the winter?", "season.sunset.winter", "4 and 6 pm"),
        ("When does it get dark in winter around here?", "season.sunset.winter", "half an hour after sunset"),
        ("What time does it get dark in December?", "month.sunset.12", "4:30 pm in New York"),
        ("What time is sunrise in the summer?", "season.sunrise.summer", "5:25 am"),
        ("What time does the sun come up in January?", "month.sunrise.1", "7:15 am"),
        ("How many hours of daylight are there in the winter?", "season.length.winter", "9 hours 15 minutes"),
        ("How long are the days in the summer?", "season.length.summer", "15 hours"),
        ("When is the shortest day of the year?", "fact.shortest", "December 21 or 22"),
        ("When is the longest day of the year?", "fact.longest", "June 20 or 21"),
        ("When do the days start getting longer?", "fact.longer", "winter solstice"),
        ("When is the earliest sunset of the year?", "fact.earliest_sunset", "early December"),
        ("I'm planning an evening wedding in June. What time does the sun go down?", "month.sunset.6", "8:30 pm"),
        ("What time does the sun set in October in London?", "month.sunset.10", "6:10 pm in London"),
        ("What time does the sun set in Iceland in the summer?", "region.iceland", "around midnight"),
        ("When does the sun set in Australia in July?", "region.southern", "4:55 pm"),
        ("What time is sunset in Hawaii in winter?", "region.tropics", "5:55 pm"),
        ("Does it get dark early in Norway in the winter?", "region.nordic", "3:15 pm"),
    ]

    def test_daylight_asks(self):
        for msg, note, phrase in self.CASES:
            c = Bot(0).respond(msg)
            self.assertEqual((c.module, c.note), ("daylight", note), msg)
            self.assertIn(phrase, c.text, msg)
            self.assertLessEqual(len(c.text), 450, msg)

    def test_season_follows_the_asked_season_first(self):
        text = Bot(0).respond("What time does the sun set in Iceland in the summer?").text
        self.assertLess(text.index("June"), text.index("December"))

    def test_left_to_others(self):
        # Today and a bare ask are live; why asks are the seasons entry's; a day trip is travel.
        for msg, module in (("What time is sunset today?", "live"), ("What time does the sun set?", "live"),
                            ("Why are winter days shorter?", "knowledge")):
            self.assertEqual(Bot(0).respond(msg).module, module, msg)
        for msg in ("What's the shortest day trip from Paris?", "I love watching the sunset. Any tips for photos?",
                    "What's the longest day of the week at work for you?"):
            self.assertNotEqual(Bot(0).respond(msg).module, "daylight", msg)

    def test_table_is_complete(self):
        self.assertEqual(sorted(daylight.SUN), list(range(1, 13)))
        for season, row in daylight.SEASONS.items():
            self.assertEqual(sorted(row), ["length", "sunrise", "sunset"], season)
        for r in daylight.REGIONS:
            self.assertTrue(r["winter"] and r["summer"], r["id"])


class BroadcastersTest(unittest.TestCase):
    CASES = [
        ("What channel is the Super Bowl usually on?", "super_bowl", "CBS, FOX and NBC"),
        ("What channel is the Super Bowl on?", "super_bowl", "ESPN and ABC"),
        ("What network broadcasts the World Series?", "world_series", "FOX"),
        ("Which channel shows the Olympics in the UK?", "olympics", "BBC"),
        ("What channel is Wimbledon on?", "wimbledon", "ESPN"),
        ("Where can I watch the Champions League final?", "champions_league", "Paramount+"),
        ("Is the World Cup on Fox?", "world_cup", "Telemundo"),
        ("What channel are the Oscars on?", "oscars", "ABC"),
        ("How can I stream the Kentucky Derby?", "kentucky_derby", "Peacock"),
        ("I'm a big hockey fan. What channel is the Stanley Cup Final on?", "stanley_cup", "TNT"),
        ("Where can I watch the Premier League in the US?", "premier_league", "Peacock"),
        ("What channel is the Macy's parade on?", "macys_parade", "NBC"),
        ("Who has the TV rights to March Madness?", "march_madness", "TBS"),
        ("Is the Tour de France on TV in the UK?", "tour_de_france", "ITV4"),
        ("Where can I watch the ball drop on New Year's Eve?", "ball_drop", "ABC"),
        ("What channel shows Eurovision?", "eurovision", "BBC"),
    ]

    def test_where_to_watch_an_event(self):
        for msg, event, phrase in self.CASES:
            c = Bot(0).respond(msg)
            self.assertEqual((c.module, c.note), ("broadcasters", event), msg)
            self.assertIn(phrase, c.text, msg)
            self.assertLessEqual(len(c.text), 450, msg)

    def test_uk_ask_leads_with_the_uk(self):
        text = Bot(0).respond("Where can I watch Wimbledon in the UK?").text
        self.assertTrue(text.startswith("In the UK"), text)

    def test_left_to_others(self):
        self.assertEqual(Bot(0).respond("What channel is the game on tonight?").module, "live")
        for msg in ("Who won the Super Bowl last year?", "What time does the Super Bowl start?",
                    "I watched the Super Bowl with friends. What snacks are good for next year?",
                    "How long is the Super Bowl halftime show?", "Where can I watch the new Dune movie?"):
            self.assertNotEqual(Bot(0).respond(msg).module, "broadcasters", msg)

    def test_where_to_watch_sports_games_is_not_a_movie_pointer(self):
        c = Bot(0).respond("Where can I watch NFL games?")
        self.assertEqual(c.note, "events.tv_game")

    def test_rows_are_one_sentence_per_side(self):
        ids = [e["id"] for e in broadcast.EVENTS]
        self.assertEqual(len(ids), len(set(ids)))
        for e in broadcast.EVENTS:
            self.assertTrue(e.get("us") or e.get("uk"), e["id"])
            for side in ("us", "uk"):
                if side in e:
                    self.assertLessEqual(len(e[side]), 260, (e["id"], side))
                    for word in ("2024", "2025", "2026", "this year"):
                        self.assertNotIn(word, e[side], e["id"])


class MealTimesTest(unittest.TestCase):
    CASES = [
        ("What time do people eat dinner in Germany?", "germany", "Abendbrot"),
        ("What time do Italians usually eat dinner?", "italy", "8 pm"),
        ("When do Spanish people eat lunch?", "spain", "2 to 3:30 pm"),
        ("What time is dinner in the UK?", "uk", "tea"),
        ("What time do Americans usually eat dinner?", "us", "6 to 7 pm"),
        ("What time do the French eat lunch?", "france", "noon to 2 pm"),
        ("What time do Greeks eat dinner?", "greece", "9 pm"),
        ("When do people in Argentina eat dinner?", "argentina", "midnight"),
        ("We're visiting Amsterdam. What time do the Dutch have dinner?", "netherlands", "6 pm"),
        ("Do the Japanese eat lunch early?", "japan", "11:30 am"),
    ]

    def test_meal_times_by_country(self):
        for msg, country, phrase in self.CASES:
            c = Bot(0).respond(msg)
            self.assertEqual((c.module, c.note), ("meal_times", country), msg)
            self.assertIn(phrase, c.text, msg)

    def test_travel_keeps_its_place_asks(self):
        self.assertEqual(Bot(0).respond("I'm going to Spain. What time do people eat dinner there?").module,
                         "travel_destinations")

    def test_no_country_no_answer(self):
        for msg in ("What time should I eat dinner to lose weight?", "What are some popular Italian dinner dishes?",
                    "What time should we eat breakfast before a long hike?", "Can you tell us what to eat for dinner?"):
            self.assertNotEqual(Bot(0).respond(msg).module, "meal_times", msg)

    def test_every_country_has_text(self):
        from pybot.modules import meal_times
        self.assertEqual(len(meal_times._COUNTRIES), len(meals.COUNTRIES))


if __name__ == "__main__":
    unittest.main()
