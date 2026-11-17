"""Adoption benefits, cat vet prep, bored dogs, dog daycare, pet-friendly places, eco-friendly toys,
cat breeds at shelters, and the pet_species 'ready' and 'weight' asks. All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class PetLifeTest(unittest.TestCase):
    # (message, entry or pet_species cell that must answer it)
    CASES = [
        ("Why should we adopt from a rescue instead of a pet store?", "pets.adopt.benefits"),
        ("What are the advantages of getting a dog from the shelter?", "pets.adopt.benefits"),
        ("Our cat hates the vet. How can we make her checkup less stressful?", "pets.cats.vet_prep"),
        ("How should I prep my kitten for her first vet appointment?", "pets.cats.vet_prep"),
        ("My beagle seems so bored lately. What can I do with him at home?", "pets.dogs.bored"),
        ("Any indoor games for a high energy puppy on rainy days?", "pets.dogs.bored"),
        ("Is doggy daycare a good idea for a young lab?", "pets.dogs.daycare"),
        ("How do I find cafes that are dog friendly?", "pets.friendly_restaurants"),
        ("Which hotel chains accept dogs?", "pets.friendly_hotels"),
        ("Are there any toys for dogs made from recycled materials?", "pets.toys.eco"),
        ("I'm planning a pet friendly getaway. Where should we go?", "pets.dogs.trip_ideas"),
        ("We want to adopt a kitten. What are some common breeds at shelters?", "pets.adoption_breeds"),
        ("I'm not sure whether I'm ready for a cat.", "cat.ready"),
        ("I'm concerned about my cat's weight. She keeps gaining pounds.", "cat.weight"),
    ]

    def test_each_case_reaches_its_answer(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, note)

    def test_shelter_cat_breeds_are_about_cats(self):
        text = reply("I'm adopting a cat. What breeds are common at shelters?").text
        self.assertIn("domestic shorthair", text)
        self.assertNotIn("Labrador", text)

    # (message, answer it must not get)
    NEAR_MISSES = [
        ("I'm thinking about adopting a pet. What are some benefits of adopting a senior pet?", "pets.adopt.benefits"),
        ("We're adopting a pet for our kids. What are the benefits for children?", "pets.adopt.benefits"),
        ("I'm worried about my cat's upcoming vet visit. What can I expect?", "pets.cats.vet_prep"),
        ("I'm looking for toys to keep my dog busy while I'm at work.", "pets.dogs.bored"),
        ("I'm bored. Should I get a dog?", "pets.dogs.bored"),
        ("I'm looking for a daycare for my toddler. Any tips?", "pets.dogs.daycare"),
        ("I'm looking for eco-friendly pet grooming products. What are some popular options?", "pets.toys.eco"),
        ("Is it safe to feed my dog green beans?", "pets.toys.eco"),
        ("My cat has gained a lot of fur this winter.", "cat.weight"),
        ("Which hotel should I book in Paris?", "pets.friendly_hotels"),
    ]

    def test_near_misses(self):
        for msg, note in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, note)


if __name__ == "__main__":
    unittest.main()
