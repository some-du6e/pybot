"""A knowledge answer closes only with a follow-up question from its own area
(modules/follow_up.py same_area): a phone dropped in water is not asked about cooking rice.
All messages are invented."""

import unittest

from pybot import Bot
from pybot.core.bot import warm
from pybot.modules import follow_up


class SameAreaTest(unittest.TestCase):
    def test_same_area(self):
        for answer, topic in [
            ("technology.troubleshoot.slow_phone", "tech.phone"),
            ("cooking.bake.cookies", "food.general"),
            ("technology.apps.fitness", "fitness.apps"),
            ("technology.apps.music_streaming", "music.streaming"),
            ("technology.apps.online_courses", "edu.online"),
            ("hobbies.photo.print_home", "travel.photos"),
            ("school.health.why_floss", "health.dental"),
            ("transport.car_buying.rent_under_25", "travel.car_rental"),
        ]:
            self.assertTrue(follow_up.same_area(answer, topic), (answer, topic))

    def test_other_area(self):
        for answer, topic in [
            ("technology.troubleshoot.water_damage", "cooking.rice"),
            ("pets.cats.scratching_furniture", "transport.general"),
            ("work.vendor.price_increase", "family.parenting"),
            ("cooking.recipe.dumplings", "family.general"),
            ("fashion.care.break_in", "health.cuts_burns"),
        ]:
            self.assertFalse(follow_up.same_area(answer, topic), (answer, topic))


class ReplyTest(unittest.TestCase):
    def test_no_cooking_question_after_water_damage(self):
        warm()
        for msg in ["My phone fell in the bathtub and the screen is black. Should I bury it in rice?",
                    "I spilled water on my laptop keyboard. Does putting it in a bag of rice work?"]:
            reply = Bot(seed=0).respond(msg).text
            self.assertNotIn("cooking", reply, msg)


if __name__ == "__main__":
    unittest.main()
