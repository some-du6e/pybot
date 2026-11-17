"""Pet quirks asked as 'why does my cat/dog...?' (pybot/knowledge/pets/pet_quirks.py) and the near
misses that keep their own entries. All messages are invented."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=4).respond(msg).note


class PetQuirksTest(unittest.TestCase):
    CASES = [
        ("Why does my cat eat grass?", "pets.quirks.cat_eats_grass"),
        ("Is it OK that my kitten nibbles grass in the garden?", "pets.quirks.cat_eats_grass"),
        ("Why does my cat hiss at me?", "pets.quirks.cat_hissing"),
        ("Why does my cat attack my ankles when I walk by?", "pets.quirks.cat_ankle_attacks"),
        ("My cat only drinks running water from the tap. Why?", "pets.quirks.cat_faucet"),
        ("Why does my cat always sit on my lap?", "pets.quirks.cat_sits_on_you"),
        ("Why does my kitty sleep on my chest every night?", "pets.quirks.cat_sits_on_you"),
        ("My cat is licking herself bald. What's going on?", "pets.quirks.cat_grooming_a_lot"),
        ("Why does my dog pant so much?", "pets.quirks.dog_panting"),
        ("My chihuahua trembles all the time. Why?", "pets.quirks.dog_shivering"),
    ]
    NEAR_MISSES = [
        "How do I introduce my cat to a new kitten? She keeps hissing.",
        "How do I teach my dog to shake hands?",
        "My dog shakes off water all over me after a bath.",
        "Should I buy my dog a winter coat? He shivers in the snow.",
        "My dog keeps shaking his head and scratching his ears.",
        "Why does my dog eat grass?",
    ]

    def test_cases(self):
        for msg, want in self.CASES:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        for msg in self.NEAR_MISSES:
            self.assertFalse(note(msg).startswith("pets.quirks."), msg)


if __name__ == "__main__":
    unittest.main()
