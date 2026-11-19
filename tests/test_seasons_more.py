"""Seasons round 2 (pybot/knowledge/school/seasons_more.py) and calendar order asks after a school
lead-in (pybot/modules/calendar_order.py), task #789. Messages are invented."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class SeasonsMoreTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def test_all_four(self):
        self.lands("school.seasons.each_length", ["Roughly how many weeks does a season last?"])
        self.lands("school.seasons.all_months", ["Which months belong to each of the seasons?"])
        self.lands("school.seasons.each_described", ["Can you describe all four seasons for my class?"])
        self.lands("school.seasons.rainiest", ["What time of year is the wettest?"])

    def test_why(self):
        self.lands("school.seasons.why_summer_hot", ["What makes summer warmer than winter?"])
        self.lands("school.weather.seasons_distance_myth", ["Why is it warm in July if Earth is farthest from the sun then?"])

    def test_living_things(self):
        self.lands("school.seasons.animals_fall", ["How do wild animals change in the autumn?"])
        self.lands("school.seasons.animals_spring", ["Why do birds build nests in the spring?"])
        self.lands("school.seasons.plants_fall", ["What do trees do during the fall?"])
        self.lands("school.seasons.plants_summer", ["How do flowers cope during the summer?"])

    def test_near_misses(self):
        for m in ["How long does the baseball season last?", "Why is my apartment so hot in the summer?",
                  "What vegetables should I plant in the spring?", "How long is hurricane season?"]:
            self.assertFalse((ask(m).note or "").startswith("school.seasons."), m)

    def test_calendar_after_lead_in(self):
        c = ask("We're learning about the seasons in school. Which season comes after autumn?")
        self.assertEqual(c.note, "calendar.neighbor")
        self.assertTrue(c.text.startswith("Winter"), c.text[:60])
        c = ask("My daughter is learning the months in school and I was wondering, what month comes before June?")
        self.assertTrue(c.text.startswith("May"), c.text[:60])


if __name__ == "__main__":
    unittest.main()
