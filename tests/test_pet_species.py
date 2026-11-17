"""Pet species x aspect table (pybot/modules/pet_species.py, pybot/knowledge/pets/species_*.py).
All messages are invented."""

import unittest

from pybot import Bot
from pybot.modules import pet_species


def reply(msg):
    return Bot(seed=3).respond(msg)


class PetSpeciesTest(unittest.TestCase):
    # (message, cell that must answer it)
    CASES = [
        ("Are cats a good choice if I live in a small apartment?", "cat.apartment"),
        ("Roughly how many years do indoor cats usually live?", "cat.lifespan"),
        ("Can I give my cat a little bit of milk as a treat?", "cat.milk"),
        ("My cat coughs up a hairball every week, is that normal?", "cat.vomiting"),
        ("How often does an indoor cat really need to see the vet?", "cat.vet"),
        ("Which houseplants are poisonous to cats?", "cat.toxic"),
        ("What's the right way to clip my cat's claws?", "cat.nails"),
        ("Our cat hasn't touched her food since yesterday morning.", "cat.not_eating"),
        ("My kitten attacks my feet and bites my hands constantly. How do I make her stop?", "kitten.training"),
        ("When does a kitten get its first round of shots?", "kitten.vet"),
        ("Is it safe for a bunny to eat iceberg lettuce?", "rabbit.toxic"),
        ("Can my cat have a bit of plain cooked chicken?", "cat.treats"),
        ("Can my rabbit have a little rhubarb from the garden?", "rabbit.toxic"),
        ("Can guinea pigs eat strawberries?", "guinea_pig.treats"),
        ("Are grapes safe for my cat?", "cat.toxic"),
        ("How much hay and pellets should my rabbit get each day?", "rabbit.feeding"),
        ("Can I give my bunny a bath? She smells a bit.", "rabbit.bathing"),
        ("Can a guinea pig be happy living by itself?", "guinea_pig.companionship"),
        ("How big should a cage be for two guinea pigs?", "guinea_pig.housing"),
        ("Do Syrian hamsters get lonely on their own?", "hamster.companionship"),
        ("My hamster runs on his wheel all night and keeps me awake.", "hamster.exercise"),
        ("How often should I clean out my hamster's cage?", "hamster.cleaning"),
        ("We're thinking of a gerbil for our 9 year old. Good idea?", "gerbil.kids"),
        ("Do pet rats need a friend or can they live alone?", "rat.companionship"),
        ("Why does my ferret smell so musky?", "ferret.cleaning"),
        ("How often should my chinchilla have a dust bath?", "chinchilla.grooming"),
        ("Can I give my chinchilla a bath in water?", "chinchilla.bathing"),
        ("What temperature does a hedgehog need?", "hedgehog.temperature"),
        ("My budgie keeps fluffing up and sitting on the cage floor.", "budgie.illness"),
        ("What should a cockatiel eat every day?", "cockatiel.food"),
        ("How many years can an African grey parrot live?", "parrot.lifespan"),
        ("Is avocado dangerous for pet birds?", "bird.toxic"),
        ("How many gallons does one goldfish need?", "goldfish.housing"),
        ("What water temperature should my betta fish have?", "betta.temperature"),
        ("How many neon tetras should I keep together?", "tropical_fish.companionship"),
        ("How often should I change the water in my fish tank?", "fish.cleaning"),
        ("What do baby bearded dragons eat?", "bearded_dragon.food"),
        ("My leopard gecko hasn't eaten in a week. Should I be worried?", "leopard_gecko.not_eating"),
        ("My ball python refuses to eat its mouse.", "ball_python.not_eating"),
        ("How hot should the basking spot be for my red eared slider?", "turtle.temperature"),
        ("How long do tortoises live as pets?", "tortoise.lifespan"),
        ("How much hay does a horse eat in a day?", "horse.feeding"),
        ("How many eggs will my backyard hens lay each week?", "chicken.eggs"),
        ("Can my chickens eat watermelon rinds?", "chicken.treats"),
        ("We're getting baby chicks this spring. What temperature should the brooder be?", "chick.temperature"),
        ("I just brought home two guinea pigs!", "guinea_pig.overview"),
        ("I'm worried about my cat's vet visit next week. What will happen?", "cat.vet_visit"),
        ("I'm taking my new kitten to the vet for the first time. What will happen there?", "kitten.vet_visit"),
        ("I need cat food recommendations. Which brand is best?", "cat.brand"),
        ("How often should I take my cat to the vet?", "cat.vet"),
        ("We're off to Spain for ten days and the dog can't come. What are our options?", "dog.vacation"),
        ("Which dog food brands do vets recommend?", "dog.brand"),
        ("I'm looking for a good dog food brand. Any suggestions?", "dog.brand"),
        ("I'm thinking about getting a rabbit for my daughter. Any advice?", "rabbit.kids"),
        ("Are cats good pets for seniors?", "cat.seniors"),
        ("Is it better to adopt two kittens instead of one?", "kitten.companionship"),
        # "What kind of X" names a product, not a breed.
        ("What kind of toys does a budgie like?", "budgie.toys"),
        ("What kind of bedding should I use for my guinea pigs?", "guinea_pig.housing"),
        ("Which fish are best for a beginner's tank?", "fish.breeds"),
        ("Are guinea pigs cheap to keep?", "guinea_pig.budget"),
        ("I work long hours. Can a cat handle being alone all day?", "cat.left_alone"),
    ]

    # The generic pet row: "pet" with no species named, and asks any pet shares.
    PET_CASES = [
        ("Roughly what does it cost per year to keep a pet?", "pet.cost"),
        ("We're away for two weeks in August. What do people usually do with their pets?", "pet.vacation"),
        ("How do I pick a trustworthy pet sitter?", "pet.sitter"),
        ("Do pets really need a check-up every year?", "pet.vet"),
        ("We just moved to town and need to find a good vet for our pets. Any advice?", "pet.vet_choose"),
        ("Is microchipping my pet a good idea?", "pet.microchip"),
        ("Is pet insurance worth paying for?", "pet.insurance"),
        ("I'm curious about fostering pets. How does that work?", "pet.foster"),
        ("How do I pet-proof my house before the new pet arrives?", "pet.proofing"),
        ("My allergies are bad but my kids want a pet. What could we get?", "pet.allergies"),
        ("I'm looking for a pet sitter for my rabbit while we travel.", "rabbit.sitter"),
        ("My cat is getting old and slowing down. How can I help her?", "cat.aging"),
        # Which pet, refined by who it is for (in the ask first, then anywhere in the message).
        ("What kind of pet is best for an older person?", "pet.seniors"),
        ("What's the best pet for a retired couple?", "pet.seniors"),
        ("We're thinking of getting our daughter a pet. Which animal would suit a seven year old?", "pet.kids"),
        ("I work long hours. What kind of pet should I get?", "pet.busy"),
        ("I travel for work most weeks. Which pet would be easiest?", "pet.busy"),
        ("Money is tight right now. What's an inexpensive pet to start with?", "pet.budget"),
        ("I've never owned an animal before. Which pet is easiest for a beginner?", "pet.first_time"),
        ("My partner is allergic to fur. What pet could we have?", "pet.allergies"),
        ("I'm thinking about getting my son his first pet. What's a good pet for a child?", "pet.kids"),
        # Adoption, one cell per ask; dogs borrow these too.
        ("We'd like to adopt a pet from a shelter. How does it work?", "pet.adopt_process"),
        ("How does the pet adoption process usually work?", "pet.adopt_process"),
        ("How much does it usually cost to adopt a pet from a shelter?", "pet.adopt_fee"),
        ("Where's the best place to find a rescue cat?", "cat.adopt_where"),
        ("We want to adopt a dog. What should we ask the rescue before we sign anything?", "dog.adopt_questions"),
        ("How can I tell if I'm ready for a pet?", "pet.ready"),
        ("I'm thinking about adopting a pet. What should I consider first?", "pet.consider"),
        ("What should I think about before getting a pet?", "pet.consider"),
    ]

    def test_pet_cases(self):
        for msg, cell in self.PET_CASES:
            c = reply(msg)
            self.assertEqual((c.module, c.note), ("pet_species", cell), msg)

    def test_cases(self):
        for msg, cell in self.CASES:
            c = reply(msg)
            self.assertEqual((c.module, c.note), ("pet_species", cell), msg)

    def test_reply_length(self):
        for msg, _ in self.CASES:
            self.assertLessEqual(len(reply(msg).text), 420, msg)

    # Not a pet, or not a care ask: the module must stay out.
    NEAR_MISSES = [
        "I'm making hot dogs for the party. Any topping ideas?",
        "I fell down a rabbit hole reading about history last night.",
        "What's a good chicken recipe for dinner?",
        "I'm planning to cook chicken for dinner. How do I handle it safely?",
        "I'm working on a pet project in Python. Any tips?",
        "Do I need a cat5 or cat 6 cable for my router?",
        "My computer mouse keeps freezing. What should I do?",
        "We have mice in the kitchen. How do I get rid of them?",
        "I saw a snake on the hiking trail. Was it dangerous?",
        "I bought a snake plant. How often should I water it?",
        "What's the best way to grill fish?",
        "How do I keep rabbits out of my vegetable garden?",
        "I want to go bird watching this weekend. Any tips?",
        "A flock of birds keeps landing on my roof.",
        "I'm going to the Canary Islands next month. What should I pack?",
        "I feel like a hamster on a wheel at work.",
        "Are kitten heels still in style?",
        "Why are sea turtles endangered?",
        "How fast can a horse run?",
        "What should I wear for my first horse riding lesson?",
        "I'm hosting a hen party next weekend. Any ideas?",
        "I'm the guinea pig for my friend's new recipe tonight.",
        "My hamster died last night and I can't stop crying.",
        "I just got a hamster and I need a name for him.",
    ]

    def test_near_misses(self):
        for msg in self.NEAR_MISSES:
            self.assertNotEqual(reply(msg).module, "pet_species", msg)

    # Dogs and the cat asks covered elsewhere (lists, the litter box and scratching entries,
    # the vet-visit and introduction fallback rows) are left to them.
    LEFT_ALONE = [
        "My dog keeps barking at the mailman. How do I stop it?",
        "How often should I bathe my golden retriever?",
        "My puppy cries in his crate at night.",
        "What are some common signs of illness in cats?",
        "My cat stopped using her litter box. What should I do?",
        "My cat keeps scratching the couch.",
        "How do I introduce my new kitten to my older cat?",
        "My dog and my cat don't get along. What can I do?",
        "I'm looking for a pet sitter for my dog this weekend.",
        "What are the benefits of having a pet for kids?",
        "I'm looking for some new toys for my pet. What do you recommend?",
        "What are some popular pet names?",
        "I'm looking for eco-friendly pet grooming products.",
        "What's a good litter brand for my kitten?",
        "What brand of crate is best for my puppy?",
        "Should I board my dog or get a sitter while I travel?",
        "I'm thinking about getting a pet, but I'm not sure what kind to get.",
    ]

    # Adoption cells need an adoption, and a shelter question is not a vet or breeder question.
    NOT_ADOPTION = [
        "What questions should I ask my vet at my cat's check-up?",
        "I'm buying a kitten from a breeder. What questions should I ask?",
        "Where can I find pet-friendly hotels for our road trip?",
        "How much does it cost to keep a pet rabbit each year?",
        "My 12 year old cat has started hiding. Should I be worried?",
    ]

    def test_not_adoption(self):
        for msg in self.NOT_ADOPTION:
            c = reply(msg)
            self.assertFalse(c.module == "pet_species" and ".adopt" in c.note, (msg, c.note))

    def test_left_alone(self):
        for msg in self.LEFT_ALONE:
            self.assertNotEqual(reply(msg).module, "pet_species", msg)

    def test_parents_and_fallbacks(self):
        # kitten -> cat, budgie -> bird; feeding -> food; a "" cell stops the search.
        self.assertTrue(pet_species.cell("kitten", "lifespan")[0].startswith("Indoor cats"))
        self.assertEqual(pet_species.cell("budgie", "toxic")[1], 1)
        self.assertFalse(pet_species.cell("gerbil", "feeding")[2])
        self.assertIsNone(pet_species.cell("kitten", "illness")[0])
        self.assertIsNone(pet_species.cell("dog", "food")[0])

    def test_cells_are_short(self):
        for row in pet_species._load()["by_id"].values():
            for key, value in row.items():
                if isinstance(value, str) and key not in ("id", "parent"):
                    self.assertLessEqual(len(value), 400, "%s.%s" % (row["id"], key))


if __name__ == "__main__":
    unittest.main()
