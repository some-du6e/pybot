"""Quantity aspects of everyday how-tos (task #942): "How long does that take?" and "How often should
I do it?" after a how-to are rewritten with the job (understanding/action_ref.py), and entries
answer how long, how often and how much for common jobs, asked on their own or as follow-ups."""

import unittest

from pybot.core.bot import Bot
from pybot.understanding.action_ref import resolve


def last(*messages):
    bot = Bot(seed=0)
    reply = None
    for m in messages:
        reply = bot.respond(m)
    return reply


class ActionRefTest(unittest.TestCase):
    def test_rewrites_the_job(self):
        self.assertEqual(resolve("How long does that take?", [("How do I tape a sprained wrist?", "...")]),
                         "how long does it take to tape a sprained wrist ?")
        self.assertEqual(resolve("ok, how often should I do it?",
                                 [("What's the best way to descale a coffee maker?", "...")]),
                         "how often should i descale a coffee maker ?")
        self.assertEqual(resolve("How long will it take me?",
                                 [("I want to sew a tote bag for my mom. What fabric works?", "...")]),
                         "how long does it take to sew a tote bag for my mom ?")
        self.assertEqual(resolve("How long does that usually take?",
                                 [("How can I hard boil eggs so the shells peel easily?", "...")]),
                         "how long does it take to hard boil eggs ?")

    def test_leaves_other_asks_alone(self):
        self.assertEqual(resolve("How long does that take?", []), "")
        self.assertEqual(resolve("How long does it take to dry?", [("How do I wash a wool coat?", "...")]), "")
        self.assertEqual(resolve("How long does that take?", [("My sink is clogged, how do I fix it?", "...")]), "")
        self.assertEqual(resolve("How long does that take?", [("Can you recommend a good podcast?", "...")]), "")
        self.assertEqual(resolve("Is that safe?", [("How do I clean my oven with ammonia?", "...")]), "")


class QuantityAspectsTest(unittest.TestCase):
    def test_asked_on_their_own(self):
        for message, entry in (
                ("How long does it take to break in cowboy boots?", "fashion.care.break_in_time"),
                ("How often should I put new strings on my ukulele?", "music.guitar.string_change_frequency"),
                ("How far in advance should I take my tux to the tailor?", "fashion.suits.tailoring_time"),
                ("How long should I leave kinesiology tape on my shoulder?", "sports.taping.how_long_to_keep_on"),
                ("How many balls of yarn do I need to knit a scarf?", "hobbies.knitting.scarf_yarn_amount"),
                ("What's the ratio of milk to oats for overnight oats?", "cooking.oats.overnight_ratio"),
                ("How long does a merino sweater take to dry flat?", "fashion.care.sweater_dry_time"),
                ("How many days until a sourdough starter is ready to bake with?", "cooking.bake.starter_ready_time"),
                ("How far in advance should we send family reunion invitations?",
                 "family.reunion.planning_lead_time"),
                ("How long should a bedtime routine be for my 3 year old?", "family.bedtime.routine_length")):
            with self.subTest(message=message):
                self.assertEqual(last(message).note, entry)

    def test_follow_ups_to_the_how_to(self):
        for first, ask, entry in (
                ("How do I put new strings on my bass guitar?", "How long does that take?", "music.guitar.restring_time"),
                ("How do I back up my Samsung phone?", "How long will that take?",
                 "technology.backup.phone_backup_time"),
                ("I'm repainting our dining room next week. Any tips?", "How much do I need?",
                 "home.paint.amount_for_room"),
                ("How do I tape my ankle before soccer?", "How long does that take?", "sports.taping.time_to_tape"),
                ("I'm making a sourdough starter for the first time. How do I begin?", "How often should I feed it?",
                 "cooking.bake.starter_feeding_schedule"),
                ("My toddler fights bedtime every night. Any tips?", "How long should the routine last?",
                 "family.bedtime.routine_length")):
            with self.subTest(ask=ask, first=first):
                reply = last(first, ask)
                self.assertTrue((reply.note or "").endswith(entry), (reply.note, reply.text))

    def test_near_misses(self):
        for message, entry in (
                ("How long do leather boots last?", "fashion.care.break_in_time"),
                ("How do I break in my new boots?", "fashion.care.break_in_time"),
                ("How long does it take to learn guitar?", "music.guitar.restring_time"),
                ("How much does it cost to paint a living room?", "home.paint.amount_for_room"),
                ("How long should my suit jacket sleeves be?", "fashion.suits.tailoring_time")):
            with self.subTest(message=message):
                self.assertNotEqual(last(message).note, entry)


if __name__ == "__main__":
    unittest.main()
