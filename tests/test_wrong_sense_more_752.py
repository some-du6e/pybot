"""More wrong-sense words (#752): airport security is not computer security, "show my mom I care"
is not a TV show, a soccer team is not a team at work, plant breeders are not dog breeders, and
"how often should I change my strings" is not about passwords. Messages are invented."""

import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.bot import warm
from pybot.understanding.normalize import make_turn


def _fallback():
    warm()
    return [m for m in registry.modules() if m.name == "fallback"][0]


def topic_id(msg):
    t = _fallback().topic(make_turn(msg))
    return t.id if t else None


def note(msg):
    return Bot(seed=0).respond(msg).note or ""


def reply_to(*msgs):
    bot = Bot(seed=0)
    for m in msgs:
        c = bot.respond(m)
    return c.note or ""


class OtherSenseTest(unittest.TestCase):
    # (message, the usual-sense fallback topic it must not get)
    TOPICS = [
        ("How long does security take at the airport on a Friday night?", "tech.security"),
        ("Do they make you take your shoes off at security in Canada?", "tech.security"),
        ("Is job security better in nursing or teaching?", "tech.security"),
        ("My daughter's volleyball team keeps losing in the playoffs. How do I keep them motivated?",
         "work.communication"),
        ("How do farmers and plant breeders create new crop varieties?", "pets.choosing"),
        ("Which hotels near the beach are the most kid-friendly?", "cooking.family_dinner"),
    ]
    # (message, the entry it must not get)
    ENTRIES = [
        ("How often should I change my guitar strings?", "technology.security_aspects.change_passwords"),
        ("How often should I swap out the sponge in my kitchen?", "technology.security_aspects.change_passwords"),
        ("What can I do to protect my phone from hackers?", "phones.screen_protector"),
        ("Can pollution hurt animals and plants in rivers?", "school.pollution.houseplants"),
        ("What are some ways I can show my mom I appreciate her?", "ent.qualified.tv"),
        ("How can I show my kids that I'm really listening to them?", "ent.qualified.tv"),
        ("Do dark wash jeans look dressier than light wash ones?", "fashion.care.jeans"),
    ]

    def test_other_senses_skip_the_usual_topic(self):
        for msg, bad in self.TOPICS:
            with self.subTest(msg=msg):
                self.assertNotEqual(topic_id(msg), bad)

    def test_other_senses_skip_the_usual_entry(self):
        for msg, bad in self.ENTRIES:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), bad)


class RealSenseTest(unittest.TestCase):
    def test_airport_security_wait(self):
        for msg in ("How long does security usually take at a big airport?",
                    "Are TSA lines long on Monday mornings?"):
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "travel.airport_security.wait_time")

    def test_security_wait_follow_up(self):
        self.assertEqual(reply_to("I'm flying out of Chicago early tomorrow.",
                                  "How long does security usually take there?"),
                         "travel.airport_security.wait_time")

    def test_art_style_list(self):
        for msg in ("What are some different drawing styles I could try?",
                    "My illustrations all look the same. What popular art styles should I explore?"):
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "hobbies.art_style_list.drawing")
        self.assertNotEqual(note("I'm going to an art gallery opening. What style of outfit should I wear?"),
                            "hobbies.art_style_list.drawing")

    def test_keep_possession_after_soccer_talk(self):
        self.assertEqual(reply_to("I coach a youth soccer team.",
                                  "Any advice on how to get my team to keep possession of the ball?"),
                         "sports.coaching.keep_possession")


class FeverHeightTest(unittest.TestCase):
    """'How high?' and 'What temperature?' are about a fever only beside a body or a sick person."""
    NOT_FEVER = [
        "What temperature should I roast a whole chicken at?",
        "How high should I mount a floating shelf above my desk?",
        "How high is the tallest mountain in Africa?",
        "What temperature should the water be for a toddler's bath?",
        "What counts as one serving of vegetables?",
    ]
    FEVER = [
        "My toddler feels warm. What temperature counts as a fever?",
        "How high a temperature is dangerous for a baby?",
        "What's a normal body temperature for an adult?",
    ]

    def test_other_heights_and_temperatures(self):
        for msg in self.NOT_FEVER:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("health.fever"))

    def test_fever_asks_keep_the_fever_answer(self):
        for msg in self.FEVER:
            with self.subTest(msg=msg):
                self.assertTrue(note(msg).startswith("health.fever"), note(msg))

    def test_bike_seat_height(self):
        for msg in ("My knees hurt when I cycle. How high should my bike seat be?",
                    "How do I set the saddle height on my road bike?"):
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "fitness.bike_fit.seat_height")
        self.assertNotEqual(note("What's the best car seat for a toddler?"), "fitness.bike_fit.seat_height")

    def test_other_loose_triggers(self):
        # #889: a match on the sports bar TV is not publishing a game; hockey hats are not graduation caps.
        self.assertNotEqual(note("Is it rude to ask the sports bar to put my game on a TV?"),
                            "hobbies.gamedev.publish")
        self.assertNotEqual(note("Why do hockey fans throw hats on the ice?"), "education.graduation.throw_caps")
        self.assertEqual(note("Why do graduates throw their caps in the air?"), "education.graduation.throw_caps")
        self.assertEqual(note("How do I put my game on Steam?"), "hobbies.gamedev.publish")

    def test_bare_follow_up_after_baking(self):
        self.assertFalse(reply_to("I'm baking sourdough this weekend.", "What temperature?").startswith("health.fever"))


class NearMissTest(unittest.TestCase):
    def test_kid_friendly_recipes_keep_family_dinners(self):
        self.assertEqual(topic_id("Any kid friendly recipes I can make on a weeknight?"), "cooking.family_dinner")

    CASES = [
        ("How often should I change my password?", "technology.security_aspects.change_passwords"),
        ("What's the best way to protect my phone from drops?", "phones.screen_protector"),
        ("Do houseplants really clean the air?", "school.pollution.houseplants"),
        ("How do I find a good dog breeder?", "pets.dogs.breeder"),
        ("What are some good shows to watch with my family?", "ent.qualified.tv"),
        ("Should I wash dark jeans inside out?", "fashion.care.jeans"),
    ]

    def test_near_misses_keep_their_entry(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_tech_security_keeps_computer_asks(self):
        self.assertEqual(topic_id("How do I improve my laptop's security?"), "tech.security")


if __name__ == "__main__":
    unittest.main()
