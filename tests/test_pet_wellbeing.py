"""Cat, small-pet, bird and "my pet" care asks that human-advice rows used to answer
(pybot/knowledge/pets/pet_wellbeing.py), and the human asks that must keep their human answers.
All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class PetWellbeingTest(unittest.TestCase):
    # (message, entry that must answer it)
    CASES = [
        ("My cat seems stressed since we moved. How can I help her relax?", "pets.care.stress"),
        ("Our pets have been really stressed since the renovation started. How can I help them?", "pets.care.stress"),
        ("How can I keep my parrot calm and less stressed?", "pets.care.stress"),
        ("My bunny seems so nervous all the time. How can I help him feel safe?", "pets.care.stress"),
        ("How do I keep my pet's teeth healthy?", "pets.care.dental"),
        ("What's the best way to look after my pets' teeth and gums?", "pets.care.dental"),
        ("My cat has bad breath. What could cause it?", "pets.care.bad_breath"),
        ("Why does my dog's breath smell so bad?", "pets.care.bad_breath"),
        ("How much sleep does my pet need?", "pets.care.sleep_hours"),
        ("My pet gets carsick. What can I do?", "pets.care.car_sickness"),
        ("My cat drools and throws up in the car. What can I do?", "pets.care.car_sickness"),
        ("My kitten has been sneezing all week. Does she have a cold?", "pets.care.sneezing"),
        ("My kitty keeps licking herself bald on her belly. Why?", "pets.care.cat_itching"),
        ("My cat has been scratching herself a lot. Could it be allergies?", "pets.care.cat_itching"),
        ("What do I need in a first aid kit for my cat?", "pets.care.first_aid_kit"),
        ("We live in a wildfire area. How do we plan for our pets if we need to evacuate?", "pets.care.disaster_plan"),
        ("My cat meows when I leave for work. Is it separation anxiety?", "pets.care.separation_anxiety"),
        ("Our cat hides and shakes whenever there's a thunderstorm. How can we help her?", "pets.care.noise_fear"),
        ("The neighbors set off fireworks every weekend and my rabbits are terrified. What can I do?",
         "pets.care.noise_fear"),
        ("My dog is scared of tornado sirens. What can I do?", "pets.dogs.noise_fear"),
        ("How do I get rid of fleas in my house?", "pets.care.fleas_home"),
        ("There are fleas all over our carpet and couch. What should we do?", "pets.care.fleas_home"),
        ("I'm worried that my cat is lonely. Should I get another cat?", "pets.cats.second_cat"),
        ("We're thinking about getting our cat a friend. Is that a good idea?", "pets.cats.second_cat"),
        ("How do I introduce my new kitten to my older cat?", "pets.cats.introduce_cats"),
        ("My son is terrified of dogs. How can I help him?", "pets.people.scared_of_dogs"),
        ("I'd like to volunteer at an animal shelter. What should I expect?", "pets.people.shelter_volunteer"),
        ("What animals make good therapy pets?", "pets.people.therapy_animals"),
        ("How do I get an emotional support animal?", "pets.people.emotional_support"),
        ("My dog eats too fast. How can I slow him down?", "pets.dogs.eating_fast"),
        ("What ingredients should a healthy dog food have?", "pets.food.good_ingredients"),
        ("Are breakaway collars safe for my kitten?", "pets.cats.collar"),
        ("I have a cat and I'm worried about fleas. How can I prevent them?", "pets.cats.flea_prevention"),
        ("We're adopting a cat next week. How should we prepare?", "pets.adopt.prepare_home"),
        ("Should I adopt from a rescue or a shelter? What's the difference?", "pets.adopt.rescue_vs_shelter"),
        ("I'm worried about my dog being alone all day while I work.", "pets.dogs.alone_hours"),
        ("We're taking our dog camping. What should we pack for him?", "pets.dogs.hike_packing"),
    ]

    # Owning a fish or a bird makes it a kept animal (pet_species cells), but a fish allergy does not.
    OWNED = [
        ("I have a fish and I'm worried about its health. What are signs of illness?", "fish."),
        ("We have a bird and I'm worried about her diet. What should she eat?", "bird."),
    ]

    def test_owned(self):
        for msg, prefix in self.OWNED:
            with self.subTest(msg=msg):
                self.assertTrue(reply(msg).note.startswith(prefix), reply(msg).note)
        self.assertFalse(reply("I have a fish allergy. What can I order at a restaurant?").note.startswith("fish."))

    # Human asks and dog asks that keep their own answers.
    NOT_PET_CARE = [
        "I'm so stressed at work, how can I relax?",
        "Is bird watching good for stress?",
        "How do I keep my teeth healthy?",
        "How much sleep do I need?",
        "I get carsick on long drives, any tips?",
        "I keep sneezing every morning, is it a cold?",
        "What should I put in a first aid kit for hiking?",
        "How do I prepare for a hurricane?",
        "I'm nervous about my cat's surgery tomorrow. Any advice?",
        "My dog gets carsick on long drives. What can I do?",
        "How often should I brush my dog's teeth?",
        "Is there a cat food that helps with tartar on her teeth?",
    ]

    # Other senses of a pet word, and asks that only mention a pet in passing: no pets row or entry.
    NOT_PETS = [
        "My doctor wants me to get a CAT scan. What should I expect?",
        "Do I need a Cat 6 cable for gaming?",
        "How do I cook rabbit?",
        "How can I volunteer at a homeless shelter?",
    ]

    def test_cases(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, note)

    def test_near_misses(self):
        for msg in self.NOT_PET_CARE:
            with self.subTest(msg=msg):
                self.assertFalse(reply(msg).note.startswith("pets.care."), reply(msg).note)

    def test_other_senses(self):
        for msg in self.NOT_PETS:
            with self.subTest(msg=msg):
                note = reply(msg).note
                self.assertFalse(note.startswith("pets.") or note.startswith("pet."), note)

    def test_lonely_cat_toys_is_a_toys_ask(self):
        self.assertNotEqual(reply("My cat seems lonely. What toys can I get her?").note, "pets.cats.second_cat")

    def test_dog_friendly_park_is_not_getting_a_dog(self):
        msg = "I'm looking for a dog-friendly park. Any tips for finding one?"
        self.assertNotEqual(reply(msg).note, "pets.dogs.before_getting")

    def test_human_rows_skip_pets(self):
        for msg in ["How much sleep does my pet need?", "How do I keep my pet's teeth healthy?",
                    "My cat seems stressed since we moved. How can I help her relax?"]:
            with self.subTest(msg=msg):
                self.assertNotIn(reply(msg).note, ("sleep.hours_needed", "health.dental", "health.stress"))

    def test_small_pet_wording(self):
        text = reply("How do I take care of my gerbil's teeth?").text
        self.assertNotIn("toothpaste", text)

    def test_human_sleep_still_answered(self):
        self.assertEqual(reply("How much sleep do I need?").note, "sleep.hours_needed")

    def test_furniture_scratching_kept(self):
        self.assertEqual(reply("How do I stop my cat from scratching the sofa?").note, "pets.cats.scratching_furniture")


if __name__ == "__main__":
    unittest.main()
