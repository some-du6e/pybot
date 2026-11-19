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


class ListPurposeTest(unittest.TestCase):
    """The reply's own words say what its items are for, and asks without "which" (#1005)."""

    KAYAKS = ("What kinds of kayaks are there?",
              "The main kinds are sit-on-top kayaks, sit-in kayaks, inflatable kayaks and touring kayaks. "
              "Sit-on-tops are best for warm water and beginners, inflatables if you have no storage space, "
              "and touring kayaks for long trips on open water.")
    PENS = ("What kinds of pens are there?",
            "Common pens are ballpoint pens, gel pens (smooth, bold lines), fountain pens (elegant, refillable) "
            "and felt-tip markers.")

    def test_purpose_clause_of_the_reply(self):
        self.assertEqual(answer([self.KAYAKS], "Which ones work if I have no storage space at home?"),
                         "If you have no storage space, I'd go with inflatables.")
        self.assertIn("touring kayaks", answer([self.KAYAKS], "Which type is good for long trips?"))

    def test_description_in_parentheses(self):
        self.assertEqual(answer([self.PENS], "Which one is refillable?"),
                         "I'd go with fountain pens (elegant, refillable).")

    def test_verbs_and_plain_traits(self):
        shapes = ("What noodle shapes are there?",
                  "Common shapes are ramen, udon, soba, rice vermicelli and glass noodles. Thin noodles suit light "
                  "broths, while thick udon and ramen hold heavy broths better.")
        self.assertEqual(answer([shapes], "Which ones work for heavy broths?"),
                         "For heavy broths, I'd go with thick udon and ramen.")
        rugs = ("What rug materials are there?",
                "Rug materials include wool (soft, very durable), cotton, jute, sisal and polypropylene "
                "(cheap and easy to clean).")
        self.assertEqual(answer([rugs], "Which one is the cheapest?"),
                         "I'd go with polypropylene (cheap and easy to clean).")

    def test_category_words_do_not_pick(self):
        shapes = ("What noodle shapes are there?",
                  "Common shapes are ramen, udon, soba, rice vermicelli and glass noodles. Thin noodles suit light "
                  "broths.")
        self.assertEqual(answer([shapes], "Which ones work for light broths?"), "")
        arts = ("What martial arts are there?",
                "Martial arts include boxing, judo, karate and Krav Maga. Boxing and judo are great for fitness.")
        self.assertEqual(pick_one.from_purpose(set(), {"fitness"}, {"martial", "art"}, [arts[1]]),
                         "For fitness, I'd go with boxing and judo.")

    def test_list_lead_names_the_trait(self):
        genres = ("What kinds of music are popular?",
                  "The most popular genres are pop, hip-hop, rock and country, and jazz is great for focus.")
        self.assertEqual(pick_one.from_lead({"popular"}, [genres[1]]), "Pop is the most popular of those.")
        self.assertIsNone(pick_one.from_lead({"fastest"}, [genres[1]]))
        self.assertIsNone(pick_one.from_lead({"popular"}, ["Pop, rock and jazz are the most popular."]))

    def test_lists_only(self):
        self.assertTrue(pick_one.is_list(self.PENS[1]))
        self.assertFalse(pick_one.is_list("Preheat the oven to 200C and roast for 40 minutes, turning once."))
        self.assertFalse(pick_one.is_reco("what would you recommend ?", "Roast it for 40 minutes."))
        self.assertTrue(pick_one.is_reco("what would you recommend for a beginner ?", self.KAYAKS[1]))
        self.assertTrue(pick_one.is_reco("do you have a favorite ?", self.PENS[1]))
        self.assertTrue(pick_one.is_reco("that is helpful what is the easiest ?", self.PENS[1]))
        self.assertFalse(pick_one.is_reco("what would you recommend , tea or coffee ?", self.PENS[1]))

    def test_new_subject_without_which_stays_out(self):
        self.assertEqual(answer([self.KAYAKS], "What would you recommend for dinner tonight?"), "")
        self.assertEqual(answer([], "What would you recommend for a beginner?"), "")

    def test_yes_no_check_on_an_item(self):
        self.assertTrue(answer([STROKES], "Is the front crawl the fastest stroke?").startswith("Yes. Freestyle"))
        self.assertEqual(answer([STROKES], "Is the butterfly the fastest stroke?"), "")
        self.assertEqual(answer([], "Is the front crawl the fastest stroke?"), "")


if __name__ == "__main__":
    unittest.main()
