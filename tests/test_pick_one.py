"""pick_one: "which one is the X?" follow-ups answered from the last reply's list."""

import unittest

from pybot.core.types import Context
from pybot.modules import pick_one
from pybot.understanding.normalize import make_turn

STROKES = ("What are the main swimming strokes?",
           "The four main swimming strokes are freestyle (front crawl, the fastest), backstroke, "
           "breaststroke and butterfly.")
POSITIONS = ("What positions are there in basketball?",
             "Basketball has five positions: point guard (runs the offense), shooting guard, small forward, "
             "power forward and center (usually the tallest, protects the rim).")
FESTIVALS = ("Are there any big film festivals coming up?",
             "Sundance is in January, Berlin in February, Cannes in May, Venice from late August and Toronto in "
             "September.")
FRUITS = ("What fruits are good for me?",
          "Some of the healthiest fruits are berries, apples, bananas, oranges and kiwis.")
MATTRESSES = ("What kinds of mattresses are there?",
              "The main types are memory foam, innerspring, latex and hybrid mattresses.")


def answer(history, message):
    ctx = Context(7, {}, list(history))
    out = pick_one.MODULE.propose(make_turn(message), ctx)
    return out[0].text if out else ""


class PickOneTest(unittest.TestCase):
    def test_picks_the_item_a_fact_names(self):
        self.assertIn("Freestyle", answer([STROKES], "Which stroke is the quickest?"))
        self.assertIn("Butterfly", answer([STROKES], "ok and which of them is the toughest to learn?"))
        self.assertIn("Cannes", answer([FESTIVALS], "Which one is the most famous?"))
        self.assertIn("Venice", answer([FESTIVALS], "Which of those has been running the longest, the oldest one?"))

    def test_purpose_words_pick_too(self):
        self.assertIn("Sundance", answer([FESTIVALS], "Which one would you recommend for indie films?"))
        self.assertIn("hybrid", answer([MATTRESSES], "Which one should I get?").lower())
        self.assertIn("Memory foam", answer([MATTRESSES], "Which one is good for side sleepers like me?"))

    def test_reads_the_leader_off_the_last_reply(self):
        self.assertEqual(answer([POSITIONS], "Which one is usually the tallest?"), "Center is usually the tallest.")

    def test_needs_the_list_and_the_sense(self):
        insects = ("What insects help a garden?", "Ladybugs, bees, hoverflies and butterflies all help.")
        self.assertEqual(answer([insects], "Which one is the hardest to attract?"), "")
        self.assertEqual(answer([], "Which one is the fastest?"), "")
        self.assertEqual(answer([FRUITS], "Which one is the fastest?"), "")

    def test_stays_out_of_new_subjects_and_own_options(self):
        self.assertEqual(answer([FRUITS], "What about nuts? Which ones are the healthiest?"), "")
        self.assertEqual(answer([FESTIVALS], "Which is the best time to book a hotel?"), "")
        self.assertEqual(answer([STROKES], "Which is faster, freestyle or butterfly?"), "")
        self.assertEqual(answer([STROKES], "Which goggles are best for beginners?"), "")


class UnseenListsTest(unittest.TestCase):
    """Lists nobody wrote a pick row for: the LISTS pick line, the relay, the reply's own words."""

    def test_category_is_what_the_ask_and_the_reply_share(self):
        self.assertEqual(pick_one._category("Are there any big film festivals coming up?",
                                            "Yes, the big film festivals come around every year."), "film festivals")
        self.assertEqual(pick_one._category("What kinds of kayaks are there?",
                                            "The main kinds of kayak are sit-on-top, sit-in and inflatable."), "kayaks")
        self.assertEqual(pick_one._category("Hi there!", "Hello! What's on your mind?"), "")

    def test_relay_text_fills_the_slot(self):
        self.assertEqual(pick_one._relay_text("which one is the fastest ?", "swimming strokes"),
                         "which swimming strokes is the fastest ?")
        self.assertEqual(pick_one._relay_text("which of those would you recommend ?", "tents"),
                         "which tents would you recommend ?")
        self.assertEqual(pick_one._relay_text("which type is best for camping ?", "tents"),
                         "which tents is best for camping ?")
        self.assertIsNone(pick_one._relay_text("how long does it take ?", "tents"))

    def test_lists_pick_line_answers_a_bare_ask(self):
        from pybot.modules import examples
        row = next(r for r in examples.MODULE.rows()
                   if r.pick and isinstance(r.answers[0], str) and len(r.answers[0]) >= 48)
        got = answer([("What kinds are there?", row.answers[0])], "Which one should I get?")
        self.assertEqual(got, row.pick)

    def test_whole_sentence_names_both_items(self):
        games = ("Any good board games for a family night?",
                 "Catan, Azul and Dixit are crowd pleasers. Azul and Dixit are the easiest to teach new players.")
        self.assertEqual(answer([games], "Which one is the easiest for beginners?"),
                         "Azul and Dixit are the easiest to teach new players.")

    def test_relay_stays_out_of_new_subjects(self):
        rivers = ("What are the longest rivers?", "The Nile, the Amazon and the Yangtze are the longest rivers.")
        self.assertEqual(answer([rivers], "What about lakes? Which one is the deepest?"), "")

    def test_fact_asks_are_not_picks(self):
        nile = ("Tell me about the Nile.", "The Nile flows north through eleven countries, including Uganda, "
                "Sudan and Egypt, to the Mediterranean.")
        self.assertEqual(answer([nile], "Which countries does the Nile flow through?"), "")


class PlainAnswerTest(unittest.TestCase):
    """The sources after the rows about a named item answer only when the reply the turn gets
    anyway is weak (#982): a specific answer stays, a list or a guess from the talk gives way."""

    def test_specific_plain_answer_stays(self):
        nile = ("Tell me about the Nile.", "The Nile flows north through eleven countries, including Uganda, "
                "Sudan and Egypt, to the Mediterranean.")
        turn = make_turn("Which countries does the Nile flow through?")
        self.assertFalse(pick_one.plain_is_weak(turn, Context(7, {}, [nile])))

    def test_a_list_gives_way(self):
        games = ("Any good board games for a family night?",
                 "Catan, Azul and Dixit are crowd pleasers. Azul and Dixit are the easiest to teach new players.")
        turn = make_turn("Which one is the easiest for beginners?")
        self.assertTrue(pick_one.plain_is_weak(turn, Context(7, {}, [games])))

    def test_unseen_lists_in_a_conversation(self):
        from pybot.core.bot import Bot
        for first, ask, item in (("What are the different styles of yoga?", "Which one is best for beginners?",
                                  "Hatha"),
                                 ("What are the planets in our solar system?", "Which one is the biggest?",
                                  "Jupiter"),
                                 ("Which Hawaiian islands are worth visiting?", "Which one is best for a honeymoon?",
                                  "Maui"),
                                 ("What are some fun card games to play with kids?", "Which one is the easiest?",
                                  "Uno"),
                                 ("Tell me about some famous dinosaurs.", "Which one was the biggest?",
                                  "Argentinosaurus")):
            bot = Bot(3)
            bot.reply(first)
            self.assertIn(item, bot.reply(ask))


if __name__ == "__main__":
    unittest.main()
