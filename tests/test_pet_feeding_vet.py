"""Feeding practices, generic pet food asks and vet asks (pybot/knowledge/pets/pet_feeding.py,
pet_vet.py). All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class PetFeedingVetTest(unittest.TestCase):
    # (message, entry or pet_species cell that must answer it)
    CASES = [
        ("Our beagle sneaks into the cat's bowl every night. How do we stop it?", "pets.feeding.cat_food_for_dog"),
        ("Is it bad if my kitten eats the dog food?", "pets.feeding.dog_food_for_cat"),
        ("Can I add a topper to my dog's kibble?", "pets.feeding.mix_wet_dry"),
        ("Is it fine to leave food out all day for my cat?", "pets.feeding.free_or_meals"),
        ("Should I feed my puppy before or after a walk?", "pets.feeding.meal_times"),
        ("My lab acts like he's starving all the time. Is that normal?", "pets.feeding.always_hungry"),
        ("How long does an open bag of kibble stay fresh?", "pets.food.storage"),
        ("Do cats get bored eating the same food every day?", "pets.feeding.same_food"),
        ("What should I feed a cat with urinary crystals?", "pets.food.condition"),
        ("What kind of food is best for a great dane puppy, a large breed?", "pets.food.breed_size"),
        ("Will a different food give my husky a shinier coat?", "pets.food.coat"),
        ("Is there a cat food that helps with tartar on her teeth?", "pets.food.dental"),
        ("My border collie is very active. Does he need a high protein diet?", "pets.food.high_protein"),
        ("What should a nursing mother dog eat?", "pets.food.pregnant"),
        ("Dog food is so expensive. Any cheaper brands that are still healthy?", "pets.food.budget"),
        ("What food is best for an older pet?", "pets.food.older_pet"),
        ("How many times a day should I feed my pet?", "pets.feeding.how_much"),
        ("Any pet food brands you would recommend?", "pets.food.recommend"),
        ("What's the best food for a young beagle?", "pets.food.recommend"),
        ("What are some nutritious foods I can share with my dog?", "pets.dog_food"),
        ("I'm looking for food for my budgie. What's healthy?", "budgie.food"),
        ("Do cats really need their teeth cleaned under anesthesia?", "pets.vet.dental_cleaning"),
        ("Vet bills are getting expensive. How do people afford them?", "pets.vet.costs"),
        ("How do I know when my dog needs the emergency vet?", "pets.vet.emergency"),
        ("What should I ask the vet at my kitten's checkup?", "pets.vet.questions"),
    ]

    def test_each_case_reaches_its_answer(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, note)

    def test_condition_answer_names_the_diet(self):
        self.assertIn("k/d", reply("My dog has kidney disease. What food is best?").text)
        self.assertIn("low-fat", reply("What should my dog eat after pancreatitis?").text)

    # (message, answer it must not get)
    NEAR_MISSES = [
        ("I'm looking for pet food recommendations for my cat. What's a good brand?", "pets.food.recommend"),
        ("I'm looking for some information about pet food. What are some healthy options for my dog?",
         "pets.food.recommend"),
        ("I'm a veterinarian and I'm worried about my student loans. How can I save money?", "pets.vet.costs"),
        ("We had a family emergency and need someone to watch our dog.", "pets.vet.emergency"),
        ("My kidney doctor says I should eat less salt. What foods are good for me?", "pets.food.condition"),
        ("I'm going to the pet store. Should I get anything for my dog?", "pets.food.storage"),
        ("How do I brush my dog's teeth?", "pets.food.dental"),
        ("I'm pregnant. Is it safe to clean the litter box?", "pets.food.pregnant"),
        ("How much does it cost to own a cat?", "pets.vet.costs"),
    ]

    def test_near_misses(self):
        for msg, note in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, note)


if __name__ == "__main__":
    unittest.main()
