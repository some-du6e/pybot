"""Labels a friend puts on a film or show ("calling Fargo a dark comedy"), "what makes X a Y" asks, and the
entries that used to win them on a context word: popcorn snacks, the classic-film craft entry, Friends gifts,
the film producer for a stage ask. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class LabelAskTest(unittest.TestCase):
    def test_label_named_by_a_calling_verb(self):
        for msg, want in [
            ("My cousin keeps calling Fargo a dark comedy. What does that even mean?",
             "glossary:glossary.it:dark comedy"),
            ("Everyone calls Clue a whodunit. What does that mean?", "glossary:glossary.it:whodunit"),
            ("My roommate called the new Godzilla a popcorn flick. What does she mean by that?",
             "glossary:glossary.it:popcorn movie"),
            ("My uncle keeps describing old Simpsons episodes as prestige TV. What does that term actually mean?",
             "glossary:glossary.it:prestige tv"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_what_makes_x_a_label(self):
        for msg, want in [
            ("What makes a show a dramedy?", "glossary:glossary.def:dramedy"),
            ("What makes a film a biopic?", "glossary:glossary.def:biopic"),
            ("What makes an anime an isekai?", "glossary:glossary.def:isekai"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_label_asks_skip_the_context_entries(self):
        self.assertIn("glossary", note("What is a popcorn movie, exactly?"))
        self.assertNotIn("classic_movie", note("Why do so many flops end up as cult films?"))
        self.assertEqual(note("Why did The Big Lebowski become a cult hit?"), "knowledge:ent.film_tv.cult_classic")

    def test_near_misses(self):
        self.assertIn("popcorn", note("What's the healthiest way to make popcorn at home?"))
        self.assertNotIn("glossary", note("My dad calls me every night. What does that mean?"))
        self.assertNotIn("glossary", note("What makes the moon look orange tonight?"))


class StagingTest(unittest.TestCase):
    def test_why_old_sitcoms_last(self):
        for msg in ["My son binges Friends every night. Why does it still hold up after all these years?",
                    "Why do so many people rewatch Seinfeld?"]:
            self.assertEqual(note(msg), "knowledge:ent.film_tv.sitcom_staying_power", msg)

    def test_friends_fan_gift_still_answers_gift_asks(self):
        self.assertEqual(note("My mom loves Friends. Any merch ideas for her birthday?"),
                         "knowledge:ent.film_tv.friends_gift")

    def test_stage_producer_is_not_the_film_producer(self):
        self.assertEqual(note("What does the producer of a Broadway show actually do?"),
                         "knowledge:ent.scene_facts.theater_producer")
        self.assertEqual(note("What does a movie producer do all day?"), "knowledge:ent.screen.producer")


if __name__ == "__main__":
    unittest.main()
