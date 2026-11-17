"""Adoption asks: what to bring and how long it takes (pybot/knowledge/pets/adoption_day.py),
rescues for a named breed (breed_rescue.py) and a pet for an older owner (older_owner.py), with the asks each
must leave alone. All messages are invented."""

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


class EntryCasesTest(unittest.TestCase):
    # (message, entry that must answer it)
    HITS = [
        ("Do shelters let you bring a cat home on the same day you apply?", "pets.adopt.how_long"),
        ("How long will the adoption take if we apply to a dog rescue this week?", "pets.adopt.how_long"),
        ("What should I expect at my first adoption fair?", "pets.adopt.how_long"),
        ("How long does adoption take at the humane society?", "pets.adopt.how_long"),
        ("Are there rescues that specialize in beagles?", "pets.adopt.named_breed_rescue"),
        ("Where can I find a husky to adopt instead of buying one?", "pets.adopt.named_breed_rescue"),
        ("Where can I adopt a Ragdoll cat?", "pets.adopt.named_breed_rescue"),
        # breed-rescue words: pet_fit.py's entry
        ("How can I find a breed-specific rescue for labradors?", "pets.adopt.breed_rescue"),
        ("My grandmother is 84. Is a kitten a good idea for her?", "pets.adopt.older_owner"),
        ("What kind of dog suits retired people who still like walking?", "pets.adopt.older_owner"),
        ("My father turned 72. What kind of dog would be a good fit for him?", "pets.adopt.older_owner"),
    ]

    MISSES = [
        ("How long does it take a rescue cat to settle in?", "pets.adopt.how_long"),
        ("How long can families stay at a homeless shelter?", "pets.adopt.how_long"),
        ("What happens at the shelter to cats that never get adopted?", "pets.adopt.how_long"),
        ("Where can I adopt a cat near me?", "pets.adopt.named_breed_rescue"),
        ("Should we get a mixed breed or a purebred from the shelter?", "pets.adopt.named_breed_rescue"),
        ("My grandpa's old dog is limping. What could it be?", "pets.adopt.older_owner"),
        ("Is a retired racing greyhound good with cats?", "pets.adopt.older_owner"),
        ("My lab is 70 pounds. Should he lose weight?", "pets.adopt.older_owner"),
    ]

    def test_hits(self):
        for msg, note in self.HITS:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, note)

    def test_misses(self):
        for msg, note in self.MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, note)

    def test_breed_rescue_species(self):
        self.assertIn("AKC", reply("Is there a rescue group just for dachshunds?").text)
        self.assertNotIn("AKC", reply("Is there a rescue group just for Ragdoll cats?").text)


if __name__ == "__main__":
    unittest.main()
