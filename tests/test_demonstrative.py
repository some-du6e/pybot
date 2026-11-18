"""Demonstrative follow-ups (task #814): pybot/understanding/demonstrative.py rewrites "What about
basil? Should I add that too?" with what "that" points at. Only the resolver is tested here, so
this file never loads the whole bot."""

import unittest

from pybot.understanding import demonstrative


def hist(*msgs):
    return [(m, "Here is an answer.") for m in msgs]


H = hist("What should I put in a tomato pasta sauce?")


class ResolveTest(unittest.TestCase):
    def check(self, msg, words, history=H):
        out = demonstrative.resolve(msg, history)
        self.assertTrue(out, msg)
        for w in words.split():
            self.assertIn(w, out.split(), (msg, out))
        for w in ("that", "this", "those", "these"):
            self.assertNotIn(w, out.split()[:1], (msg, out))

    def same(self, msg, history=H):
        self.assertEqual(demonstrative.resolve(msg, history), "", msg)

    def test_what_about_names_the_referent(self):
        self.check("Thanks! What about basil? Should I add that too?", "basil add")
        self.check("What about oregano - is there a substitute for that?", "oregano substitute")
        self.check("Okay. What about composting? Is that hard to start?", "composting hard")
        self.check("What about fixing a leaky faucet? Can I do that myself?", "fixing leaky faucet")

    def test_statement_with_a_cue(self):
        self.check("I've been reading a lot about jazz lately. Is that hard to learn on piano?",
                   "jazz piano")
        self.check("I'm interested in rock climbing. Are there any good gyms for that?",
                   "rock climbing gyms")
        self.check("I'm thinking of a rustic farmhouse style. What colors work for that?",
                   "rustic farmhouse colors")
        self.check("I want to drink less coffee. Are there any easy ways to do that?",
                   "drink less coffee")
        self.assertNotIn("do", demonstrative.resolve(
            "I want to drink less coffee. Are there any easy ways to do that?", H).split())

    def test_the_last_clause_names_it(self):
        self.check("I like hiking, but I also want to try something artistic. Any ideas for that?",
                   "artistic")

    def test_a_reported_claim(self):
        out = demonstrative.resolve("I've heard that tomatoes are actually fruits. Is that true?", H)
        self.assertEqual(out, "is it true that tomatoes are actually fruits ?")
        self.check("Someone told me carrots help you see in the dark. Is that right?", "carrots dark")

    def test_plain_statement_asks_nothing_new(self):
        self.same("My kids argue every night but they make up by morning. Is that normal?")
        self.same("So plants make food from sunlight. Is that right?")
        self.same("I work weekends and my shifts keep changing. Could that be why I'm tired?")

    def test_previous_turn(self):
        self.check("Why do people do this?", "online piracy",
                   hist("I'm curious about online piracy. What is it?"))
        self.check("How does that work?", "heat pump", hist("What exactly is a heat pump?"))

    def test_those_after_a_statement(self):
        self.check("I've also been hearing about yoga and tai chi. How can those help with balance?",
                   "yoga tai chi")

    def test_not_a_pronoun(self):
        self.same("Are there any websites that compare prices?")
        self.same("Is that store open on Sundays?")
        self.same("Do you know a song that is easy to play?")
        self.same("Is it true that cats sleep all day?")
        self.same("So does that mean I should water less?")
        self.same("Are there any other options like that?")
        self.same("That sounds great, are the classes free?")

    def test_determiner_takes_the_earlier_phrase(self):
        self.check("Do these resorts allow pets?", "inclusive resorts",
                   hist("Are there any all-inclusive resorts in Mexico?"))
        self.check("How much do those hotels cost per night?", "hotels near central park",
                   hist("What are some good hotels near Central Park?"))
        self.check("Is that store open late?", "grocery store",
                   hist("Where is a good grocery store near me?"))
        self.check("What are the downsides of this method?", "pomodoro method",
                   hist("I'm curious about the pomodoro method for studying."))
        self.same("Where can I buy these brushes?", hist("What kind of brush suits my cat?"))
        self.same("I love sunflowers. Do those grow well in pots?",
                  hist("What are some easy flowers to grow?"))

    def test_first_turn(self):
        self.assertEqual(demonstrative.resolve("Is that true?", []), "")
        self.assertEqual(demonstrative.resolve("What about salt? Should I add that too?", []), "")


if __name__ == "__main__":
    unittest.main()
