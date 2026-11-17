"""Dog and puppy entries (pybot/knowledge/pets/dog_*.py). All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class DogEntriesTest(unittest.TestCase):
    # (message, entry that must answer it)
    CASES = [
        ("Our 10 week old puppy nips at our ankles constantly, how can we get him to quit?", "pets.dogs.puppy_biting"),
        ("Our new pup whines all night long in her crate and nobody is sleeping.", "pets.dogs.crate_crying"),
        ("What's the best way to get a rescue dog used to a crate?", "pets.dogs.crate_training"),
        ("My lab destroyed the couch cushions while I was at the store.", "pets.dogs.chewing"),
        ("Walking my beagle is exhausting because she pulls the whole time.", "pets.dogs.leash_pulling"),
        ("How can I stop my golden retriever jumping up on my grandma?", "pets.dogs.jumping_up"),
        ("My husky runs off at the park and won't come back when I call.", "pets.dogs.recall"),
        ("Any fun tricks I could teach my corgi this weekend?", "pets.dogs.tricks"),
        ("My dog panics and howls whenever I leave the apartment.", "pets.dogs.separation_anxiety"),
        ("Is 9 hours too long to leave a dog alone while I'm at work?", "pets.dogs.alone_hours"),
        ("Our terrier has dug up half the garden this summer.", "pets.dogs.digging"),
        ("Should I brush my dog's teeth, and how often?", "pets.dogs.dental_care"),
        ("My pug's breath smells awful lately.", "pets.dogs.bad_breath"),
        ("How often do I need to give my poodle a bath?", "pets.dogs.bathing"),
        ("Our german shepherd is shedding like crazy this spring.", "pets.dogs.brushing_shedding"),
        ("I'm scared to cut my dog's nails because they're black.", "pets.dogs.nails"),
        ("My dog won't stop chewing at her paws and they look red.", "pets.dogs.paw_licking"),
        ("Which shots does a new puppy need, and when?", "pets.dogs.vaccines"),
        ("What age is best to neuter a male lab?", "pets.dogs.spay_neuter_age"),
        ("What's the average life expectancy of a beagle?", "pets.dogs.lifespan"),
        ("My dog threw up twice this morning and has diarrhea.", "pets.dogs.upset_stomach"),
        ("Our dog suddenly drinks so much water and pees all the time.", "pets.dogs.thirst"),
        ("Can my dog have strawberries?", "pets.dogs.food_fruit"),
        ("My puppy just ate a few raisins off the floor!", "pets.dogs.food_grapes"),
        ("Is cheese bad for dogs?", "pets.dogs.food_dairy"),
        ("How many cups of food should my 60 pound dog eat a day?", "pets.dogs.adult_feeding"),
        ("How many meals a day does an 8 week old puppy need?", "pets.dogs.puppy_feeding"),
        ("When can my puppy go outside for walks?", "pets.dogs.puppy_walks"),
        ("Our dog throws up every time we go for a drive.", "pets.dogs.car_sickness"),
        ("My old dog is so stiff when he gets up in the morning.", "pets.dogs.joints"),
        ("How do I puppy-proof my apartment before she comes home?", "pets.dogs.dog_proofing"),
    ]

    def test_each_case_reaches_its_entry(self):
        for msg, entry in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, entry)

    def test_dog_toothpaste_not_human_advice(self):
        text = reply("How can I keep my puppy's teeth clean?").text
        self.assertIn("dog toothpaste", text)
        self.assertNotIn("fluoride", text)

    def test_carsick_dog_beats_human_motion_sickness(self):
        c = reply("My puppy gets carsick on every road trip.")
        self.assertEqual(c.note, "pets.dogs.car_sickness")
        self.assertNotIn("front seat", c.text)


class DogNearMissTest(unittest.TestCase):
    MISSES = [
        "What's the best way to grill hot dogs for a party?",
        "I'm dog tired after these night shifts. Any tips for energy?",
        "My cat keeps biting my hand when I pet her.",
        "How often should I feed my kitten?",
        "My toddler bites other kids at daycare, what do I do?",
        "I live with my dog in a small flat. How long should our walks be?",
        "My daughter wants to become a dog trainer. What does that job involve?",
        "I have a dog and a vegetable garden. How do I keep the garden looking nice?",
        "Is dark chocolate good for you?",
        "My chocolate lab loves swimming. Any good lakes?",
    ]

    def test_near_misses_skip_dog_entries(self):
        for msg in self.MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((reply(msg).note or "").startswith("pets.dogs."))


class EntryAskTest(unittest.TestCase):
    def test_entry_ask_replaces_area_question(self):
        text = reply("My dog keeps digging holes in the lawn. How do I stop it?").text
        self.assertTrue(text.endswith("left outside alone?"))
        self.assertNotIn("What kind of pet", text)

    def test_empty_ask_means_no_question(self):
        self.assertNotIn("?", reply("Is it safe to give my dog peanut butter?").text)

    def test_fact_ask_gets_no_question(self):
        self.assertNotIn("?", reply("Why do dogs eat grass?").text)


if __name__ == "__main__":
    unittest.main()
