"""What to bring when adopting a cat or dog (pybot/knowledge/pets/adoption_day.py), and the
asks it must leave alone. All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=1).respond(msg)


class AdoptionDayTest(unittest.TestCase):
    HITS = [
        "We pick up our rescue pup on Sunday. What should we bring along?",
        "Heading to the humane society to adopt a kitten. Anything I should bring?",
        "What paperwork do you need to adopt a dog from the pound?",
        "Do I need proof of residence to adopt a cat from a rescue?",
        "What do we need to adopt a cat from the shelter?",
        "There's an adoption fair at the mall tomorrow. What should I take with me?",
        "Which documents does an animal shelter want when you adopt a pet?",
    ]

    MISSES = [
        "Should I bring my dog to the shelter so he can meet the new puppy?",
        "What should I bring to my first shift volunteering at the cat shelter?",
        "What do I need to bring to an evacuation shelter with my cat?",
        "We adopted a rescue dog last year. What should we bring on a camping trip with him?",
        "What should I bring to my rescue kitten's first vet appointment?",
        "What should I bring home for my newly adopted kitten?",
        "What documents do I need to adopt a child from foster care?",
    ]

    def test_hits(self):
        for msg in self.HITS:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, "pets.adopt.what_to_bring")

    def test_misses(self):
        for msg in self.MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, "pets.adopt.what_to_bring")

    def test_species_gear(self):
        cat = reply("I'm adopting a cat on Friday, what should I bring to the shelter?").text
        self.assertIn("carrier", cat)
        self.assertNotIn("leash", cat)
        dog = reply("I'm adopting a dog on Friday, what should I bring to the shelter?").text
        self.assertIn("leash", dog)
        self.assertNotIn("carrier", dog)
        self.assertIn("photo ID", dog)

    def test_yes_no_ask_opens_with_yes(self):
        self.assertTrue(reply("Do I need a photo ID to adopt a dog?").text.startswith("Yes"))


if __name__ == "__main__":
    unittest.main()
