"""Cat and dog food and toy entries (pybot/knowledge/pets/pet_food.py, pet_toys.py). All messages
are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class PetFoodToysTest(unittest.TestCase):
    # (message, entry that must answer it)
    CASES = [
        ("Is grain-free kibble really better for my cat?", "pets.food.grain_free"),
        ("My vet friend says grain free dog food is risky. Is that true?", "pets.food.grain_free"),
        ("We're thinking of putting our kitten on a raw food diet. Good idea?", "pets.food.raw"),
        ("Is feeding raw safe for a golden retriever?", "pets.food.raw"),
        ("What's the best way to transition my beagle to a new food?", "pets.food.switch"),
        ("The vet wants us to change her food. How do we switch without tummy trouble for our cat?",
         "pets.food.switch"),
        ("Can I cook homemade meals for my dog instead of kibble?", "pets.food.homemade"),
        ("How do you read the label on a bag of cat food?", "pets.food.label"),
        ("Which ingredients in dog food are bad and should be avoided?", "pets.food.avoid_ingredients"),
        ("Is organic cat food worth the extra money?", "pets.food.organic_natural"),
        ("Has anyone tried a fresh dog food subscription like The Farmer's Dog?", "pets.food.fresh_delivery"),
        ("I want a more sustainable food for my dog. What are my options?", "pets.food.eco"),
        ("Should I give my senior cat fish oil or other supplements?", "pets.food.supplements"),
        ("Our pug is the fussiest eater. How do we get him to finish his food?", "pets.food.picky"),
        ("My cat turns her nose up at every food we buy.", "pets.food.picky"),
        ("What's a good food for a dog with digestive issues?", "pets.food.sensitive_stomach"),
        ("My tabby is getting chubby. Should I switch her to a weight control food?", "pets.cats.weight_food"),
        ("What kind of food helps a dog with a chicken allergy?", "pets.dogs.food_allergy"),
        ("Can I raise my cat vegetarian like me?", "pets.food.vegan"),
        ("How long should my kitten stay on kitten food?", "pets.cats.adult_food_switch"),
        ("Our lab rips apart every stuffed toy in minutes. Anything that lasts?", "pets.dogs.tough_toys"),
        ("Are bully sticks safe chews for a puppy?", "pets.dogs.safe_chews"),
        ("Which cat toys are dangerous?", "pets.toys.avoid"),
        ("Any ideas for DIY toys for my kitten?", "pets.toys.diy"),
        ("What are good puzzle feeders for a smart dog?", "pets.toys.interactive"),
        ("Is it ok to give my cat catnip every day?", "pets.cats.catnip"),
        ("Should I play with my cat using a laser pointer?", "pets.toys.laser"),
        ("What size scratching post should I buy for a big Maine Coon?", "pets.cats.scratching_post"),
        ("Is a cat tree worth it for a small apartment?", "pets.cats.cat_tree"),
    ]

    def test_each_case_reaches_its_entry(self):
        for msg, entry in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, entry)

    def test_species_wording(self):
        cat = reply("Is a raw diet safe for cats?").text
        dog = reply("Is a raw diet safe for dogs?").text
        self.assertIn("taurine", cat)
        self.assertNotIn("taurine", dog)
        self.assertIn("The Farmer's Dog", dog)
        both = reply("I have a cat and a dog. Is a raw diet safe for them?").text
        self.assertIn("pets", both)

    # Messages these entries must not answer.
    NEAR_MISSES = [
        "I'm switching to a raw food diet myself. Any tips?",
        "My dog's paw is raw from licking. What should I do?",
        "I'm switching vets for my cat. What should I ask?",
        "I'm looking for organic shampoo for my dog.",
        "What's a natural flea remedy for dogs?",
        "My hamster is a picky eater. What can I do?",
        "Is grain-free food good for my pet rabbit?",
        "What vitamins should I take for energy?",
        "I'm bored with walking my dog the same route every day.",
        "My son is allergic to dogs. Which breeds are hypoallergenic?",
        "My dog keeps chewing the furniture. How do I stop him?",
        "My puppy is teething. What can he chew on?",
        "How do I grow catnip in my garden?",
        "My cat keeps scratching the couch. How do I stop it?",
        "I'm looking for pet toys made from safe materials. What are some safe materials for pet toys?",
        "Is laser therapy good for my dog's arthritis?",
        "What jigsaw puzzles are good for kids?",
    ]

    def test_near_misses(self):
        mine = ("pets.food.", "pets.toys.", "pets.cats.weight_food", "pets.cats.adult_food_switch",
                "pets.dogs.food_allergy", "pets.dogs.tough_toys", "pets.dogs.safe_chews", "pets.cats.catnip",
                "pets.cats.scratching_post", "pets.cats.cat_tree")
        for msg in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                note = reply(msg).note or ""
                self.assertFalse(note.startswith(mine), note)


if __name__ == "__main__":
    unittest.main()
