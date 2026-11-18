"""Quantity follow-ups ("how long does that take?", "how often should I do it?") answered from the
last reply. The module is called directly with a made-up history, so no full bot is loaded."""

import unittest

from pybot.core.types import Context
from pybot.modules.quantity_followup import MODULE, answer
from pybot.understanding.normalize import make_turn

KETTLE = ("Fill the kettle halfway with equal parts white vinegar and water, bring it to a boil and let "
          "it sit for an hour. Pour it out and boil fresh water twice to rinse away the taste.")
GROUT = ("Scrub the grout with a paste of baking soda and water, using an old toothbrush. For dark stains, "
         "spray on hydrogen peroxide, leave it for 10 minutes and rinse. Seal the grout once a year so "
         "it stays clean longer.")
PLANTS = ("Most houseplants like bright, indirect light near a window. Water them every week or two, when "
          "the top inch of soil is dry, and feed them monthly in spring and summer.")
BREAD = ("Mix the dough, knead it for 10 minutes until it's smooth, and let it rise somewhere warm until "
         "doubled, about 1 to 2 hours. Bake at 450 F for 30 to 35 minutes.")
GYM = ("Start with three full-body sessions a week. Do 3 sets of 8 to 12 reps of squats, rows, push-ups "
       "and lunges, and rest a day between sessions.")
PASTA = ("Boil the pasta in plenty of salted water, about 1 tablespoon of salt per 4 quarts, and taste "
         "it a minute before the packet time.")

PANCAKES = ("For fluffy pancakes, stir the batter only until the flour disappears, let it rest 5 to 10 "
            "minutes, and use fresh baking powder. Cook on a buttered pan over medium heat until bubbles form.")
COLD_BREW = ("Stir a cup of coarse coffee into 4 cups of cold water and leave it in the fridge for 12 to 18 "
             "hours. Strain it through a coffee filter.")
SCUM = ("Spray it with equal parts warm vinegar and water, leave it 15 minutes, then scrub and rinse. For "
        "thick buildup, use a paste of baking soda and vinegar.")
NAP = "Yes, a 10 to 20 minute nap on your break can sharpen your focus for the afternoon."


def reply(message, history):
    """The clause answer() takes from the history (the module's own check for a topic answer
    that already states the quantity is tested on its own below)."""
    if not history:
        return ""
    turn = make_turn(message)
    got = answer(turn.focus or turn.text, turn.sentences, history)
    return got[0] if got else ""


class QuantityFollowUpTest(unittest.TestCase):
    def test_hugging_face_demo_turn(self):
        history = [("hi, i'm Sam", "Nice to meet you, Sam. What can I help with?"),
                   ("my kettle is full of limescale, how do i get rid of it?", KETTLE)]
        text = reply("how long does that take", history)
        self.assertTrue(text.startswith("It takes about an hour."), text)
        self.assertIn("rinse", text)

    def test_duration_variants(self):
        history = [("how do I get stains out of grout?", GROUT)]
        for ask in ("How long do I leave it on?", "how long should it sit?", "how long?",
                    "and how long does that take?"):
            self.assertIn("10 minutes", reply(ask, history), ask)
        bread = [("how do I make bread at home?", BREAD)]
        self.assertIn("1 to 2 hours", reply("How long does it take to rise?", bread))
        self.assertIn("30 to 35 minutes", reply("how long do I bake it for?", bread))

    def test_shelf_life_and_lists(self):
        rice = [("how do I store leftover rice?", "Cool it within an hour, then keep it in a sealed tub in "
                 "the fridge. It stays good for 3 to 4 days, and frozen it keeps for a month.")]
        for ask in ("how long does it keep?", "How long will it last in the fridge?", "how long does it stay good?"):
            self.assertIn("3 to 4 days", reply(ask, rice), ask)
        self.assertIn("a month", reply("How long can I freeze it for?", rice))
        rome = [("is Rome worth a trip?", "Yes! Plan at least three days in Rome to see the Colosseum, the "
                 "Vatican and Trastevere.")]
        self.assertIn("the Vatican and Trastevere", reply("how long should I stay?", rome))

    def test_frequency_variants(self):
        plants = [("my houseplants look sad, any tips?", PLANTS)]
        for ask in ("How often should I water them?", "how often do I water it", "How frequently?"):
            self.assertIn("every week or two", reply(ask, plants), ask)
        self.assertIn("monthly", reply("ok and how often do I feed them?", plants))
        grout = [("how do I get stains out of grout?", GROUT)]
        self.assertIn("once a year", reply("How often should I seal it?", grout))

    def test_counts_amounts_and_temperatures(self):
        gym = [("I want to start lifting, where do I begin?", GYM)]
        self.assertIn("3 sets of 8 to 12 reps", reply("How many sets should I do?", gym))
        self.assertIn("three full-body sessions a week", reply("how many days a week should I go?", gym))
        pasta = [("how do I cook pasta properly?", PASTA)]
        self.assertIn("1 tablespoon", reply("How much salt do I add?", pasta))
        bread = [("how do I make bread at home?", BREAD)]
        self.assertIn("450 F", reply("What temperature should the oven be?", bread))

    def test_steps_aside(self):
        plants = [("my houseplants look sad, any tips?", PLANTS)]
        # First turns, and asks with no matching quantity in the last reply.
        self.assertEqual(reply("How often should I water my plants?", []), "")
        self.assertEqual(reply("How much do they cost?", plants), "")
        self.assertEqual(reply("How long do they live?", [("how do I cook pasta properly?", PASTA)]), "")
        # Something the conversation never mentioned.
        self.assertEqual(reply("What about cacti? How often should I water those?", plants), "")
        self.assertEqual(reply("How long does it take to become a botanist?", plants), "")
        self.assertEqual(reply("thanks, that helps", plants), "")
        stress = [("how can I relax after work?", "Even ten minutes of slow breathing each day helps.")]
        self.assertEqual(reply("What about sleep? How many hours should I get each night?", stress), "")

    def test_quantity_must_belong_to_the_ask(self):
        pancakes = [("how do I make pancakes from scratch?", PANCAKES)]
        # The only time given is the batter's rest, not how long pancakes take or cook.
        for ask in ("How long do pancakes take?", "How long does it take to cook them?",
                    "how long does that take?", "and how long do they take to make?"):
            self.assertEqual(reply(ask, pancakes), "", ask)
        self.assertIn("5 to 10 minutes", reply("How long should the batter rest?", pancakes))
        # Nor does an older reply's time answer it.
        older = [("how do I clean my oven?", "Spread a baking soda paste and leave it overnight.")] + pancakes
        self.assertEqual(reply("How long do pancakes take?", older), "")
        # "Cook" is answered by the cooking verb the reply used; "steep" and "soak" by "leave it".
        bread = [("how do I make bread at home?", BREAD)]
        self.assertIn("30 to 35 minutes", reply("how long do I cook it?", bread))
        cold_brew = [("how do I make cold brew?", COLD_BREW)]
        for ask in ("How long does it need to steep?", "how long should it sit?"):
            self.assertIn("12 to 18 hours", reply(ask, cold_brew), ask)
        # A paste of baking soda is not a cooking step still to come.
        scum = [("how do I clean my shower glass?", SCUM)]
        self.assertTrue(reply("and how long does that take?", scum).startswith("It takes about 15 minutes."))
        nap = [("is napping at work a good idea?", NAP)]
        self.assertTrue(reply("How long should I nap?", nap).startswith("A 10 to 20 minute nap"))

    def test_lengths_trips_and_second_questions(self):
        nile = [("is the Nile River still important to Egypt?", "Yes: farmers have relied on the Nile River for "
                 "over 5,000 years. It runs about 6,650 km north to the Mediterranean.")]
        self.assertIn("6,650 km", reply("How long is the Nile River?", nile))
        self.assertEqual(reply("How long is the Nile?", [(nile[0][0], "Farmers have relied on the Nile for over "
                                                         "5,000 years.")]), "")
        rome = [("is Rome worth a trip?", "Yes! Plan at least three days in Rome to see the Colosseum.")]
        for ask in ("How long does it take to get there?", "how long is the flight?"):
            self.assertEqual(reply(ask, rome), "", ask)
        london = [("can I visit Rome from London?", "Easily: Rome is about a 2-hour direct flight from London.")]
        self.assertIn("flight", reply("How long does it take to get there?", london))
        filters = [("how do I look after my HVAC?", "Change or clean the air filter every one to three months.")]
        self.assertEqual(reply("How often should I change the filters, and what kind should I use?", filters), "")
        self.assertEqual(reply("How long does it take? And is it safe?", [("q", KETTLE)]), "")
        # The clause must name the thing asked about.
        sleep = [("how do I build a bedtime routine?", "Pick a bedtime: count back 7 to 9 hours from when you need "
                  "to get up. Then dim the lights and put screens away.")]
        self.assertEqual(reply("How long should my bedtime routine be?", sleep), "")

    def test_topic_answer_with_the_quantity_wins(self):
        # The nap entry already says how long a nap should be, so the module steps aside; no
        # topic answer knows how long to soak a telescope eyepiece, so the last reply's clause is
        # the answer.
        nap = [("I get sleepy at work after lunch. Would a nap help?", NAP)]
        self.assertEqual(MODULE.propose(make_turn("How long should I nap for?"), Context(0, {}, nap)), [])
        lens = [("how do I clean the gunk off my old telescope eyepiece?", "Unscrew the eyepiece lens, soak it in "
                 "warm distilled water with a drop of dish soap for 20 minutes, then rinse it and let it air dry.")]
        got = MODULE.propose(make_turn("how long should I soak it?"), Context(0, {}, lens))
        self.assertTrue(got and "20 minutes" in got[0].text, got)

    def test_answer_scores(self):
        plants = [("my houseplants look sad, any tips?", PLANTS)]
        turn = make_turn("How often should I water them?")
        self.assertGreater(answer(turn.focus, turn.sentences, plants)[1], 0.8)
        turn = make_turn("How often should I water my houseplants?")
        self.assertLess(answer(turn.focus, turn.sentences, plants)[1], 0.5)


if __name__ == "__main__":
    unittest.main()
