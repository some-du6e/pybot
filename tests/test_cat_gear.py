"""Cat gear entries (pybot/knowledge/pets/cat_gear.py). All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class CatGearTest(unittest.TestCase):
    # (message, entry that must answer it)
    CASES = [
        ("Which kitty litter would you recommend for a dusty apartment?", "pets.cats.litter_brand"),
        ("Is there a natural cat litter that clumps well?", "pets.cats.litter_brand"),
        ("Our litter box stinks up the whole hallway. Help!", "pets.cats.litter_odor"),
        ("Should I get a covered litter box or an open one for my kitten?", "pets.cats.litter_box_type"),
        ("Is a Litter-Robot worth the money for two cats?", "pets.cats.self_cleaning_box"),
        ("Which pet carrier is best for flying with a cat?", "pets.cats.carrier"),
        ("My kitty freaks out when she sees the carrier. Any tricks?", "pets.cats.carrier_training"),
        ("Do cats actually like drinking fountains?", "pets.water_fountain"),
        ("How can I keep my senior cat hydrated?", "pets.drinking_more"),
        ("Is it possible to train a Bengal cat to walk on a harness?", "pets.cats.harness_leash"),
        ("What kind of bed do older cats like best?", "pets.cats.bed"),
        ("Are plastic bowls bad for cats?", "pets.bowls"),
        ("Any good automatic feeder for a cat while I'm away for the weekend?", "pets.cats.auto_feeder"),
        ("Which camera is best for keeping an eye on my cats while I'm at work?", "pets.cats.camera"),
        ("Does an AirTag work as a tracker for an outdoor cat?", "pets.cats.gps_tracker"),
        ("Should we install a microchip cat flap?", "pets.cats.cat_flap"),
    ]

    def test_each_case_reaches_its_entry(self):
        for msg, entry in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, entry)

    def test_litter_brand_is_not_cat_food(self):
        text = reply("I'm looking for a good brand of cat litter. What do you recommend?").text
        self.assertIn("clumping", text)
        self.assertNotIn("AAFCO", text)

    # Messages these entries must not answer.
    NEAR_MISSES = [
        "My cat stopped using her litter box. What should I do?",
        "Our cat had a litter of kittens. How do I care for them?",
        "I'm picking up litter at the park with my kids.",
        "I'm looking for a pet camera for my dog.",
        "My dog is drinking a lot more water than usual. Should I worry?",
        "I'm trying to drink more water every day. Any tips?",
        "Which camera is best for wildlife photography?",
        "My cat sleeps on my bed every night. Is that okay?",
        "I'm looking for a bird feeder for my garden.",
        "Which fountain pen should I buy?",
    ]

    def test_near_misses(self):
        for msg in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                note = reply(msg).note or ""
                self.assertFalse(note.startswith(("pets.cats.", "pets.water_fountain", "pets.drinking_more",
                                                  "pets.bowls")) and note != "pets.cats.litter_box", note)


if __name__ == "__main__":
    unittest.main()
