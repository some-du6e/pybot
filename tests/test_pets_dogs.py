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
        ("We both work long hours. Could we still get a puppy?", "pets.dogs.working_full_time"),
        ("Is it better to board my beagle or hire a dog sitter while we're on holiday?",
         "pets.dogs.boarding_or_sitter"),
        ("How many times a year does a healthy dog need a vet exam?", "pets.dogs.vet_frequency"),
        ("Is grain free kibble actually better for dogs?", "pets.food.grain_free"),
        ("How often should a shih tzu go to the groomer?", "pets.dogs.professional_grooming"),
        ("Our dog keeps dragging her butt across the rug.", "pets.dogs.scooting"),
        ("My female dog is in heat for the first time, what do I do?", "pets.dogs.heat_cycle"),
        ("Can I leave my dog in the car while I run into the store?", "pets.dogs.hot_car"),
        ("How much exercise does a border collie need each day?", "pets.dogs.exercise_needs"),
        ("Our vet says our lab is obese. How do we get the weight off?", "pets.dogs.weight_loss"),
        ("Should we get a boy or girl puppy?", "pets.dogs.male_or_female"),
        ("How do we keep our dog from getting fleas and ticks this summer?", "pets.dogs.flea_prevention"),
        ("We found fleas all over our dog's bed. How do we get rid of them?", "pets.dogs.flea_treatment"),
        # "I live with my dog" is context, not a lifespan ask
        ("I live with my dog in a small flat. How long should our walks be?", "pets.dogs.exercise_needs"),
        ("Which crate would you recommend for a lab puppy?", "pets.dogs.gear_crate"),
        ("Can you suggest a sturdy collar for a big dog?", "pets.dogs.gear_leash_collar"),
        ("Any good options for a camera to keep an eye on my pup while I'm away?", "pets.dogs.gear_camera"),
        ("Does my dog need a sweater this winter? She's a whippet.", "pets.dogs.gear_clothes"),
        ("We're taking our dog kayaking. Does she need a life vest?", "pets.dogs.gear_life_jacket"),
        ("What can I do to keep my dog cool during this heat wave?", "pets.dogs.summer_heat"),
        ("Any ideas for a getaway with our dog this fall?", "pets.dogs.trip_ideas"),
        ("Which sports are good for an energetic australian shepherd?", "pets.dogs.dog_sports"),
        ("Can you recommend a book on puppy training?", "pets.dogs.training_books"),
        ("Our pup's first birthday is Saturday. How should we celebrate?", "pets.dogs.birthday"),
        ("Do I really need to give my dog heartworm pills in winter?", "pets.dogs.heartworm"),
        ("My husband is allergic to dogs. Is there any breed we could live with?", "pets.dogs.owner_allergies"),
        ("Is it safe to let my lab swim in the river?", "pets.dogs.swimming"),
        ("Is it worth paying for insurance for a new puppy?", "pets.dogs.insurance"),
        ("We have a baby on the way. How do we get our beagle ready?", "pets.dogs.new_baby"),
        ("We're relocating across the country with our two dogs. Any tips?", "pets.dogs.moving"),
        ("Should we adopt a second dog so ours isn't lonely?", "pets.dogs.second_dog"),
        ("Our dog got into the trash and has been vomiting all morning.", "pets.dogs.ate_something"),
        ("Is giving a puppy as a Christmas present a good idea?", "pets.dogs.puppy_gift"),
        ("Our terrier yaps at every noise outside the window.", "pets.dogs.barking"),
        ("My dog barks nonstop whenever I leave for work.", "pets.dogs.separation_anxiety"),
        ("What does the vet check at a dog's yearly wellness exam?", "pets.dogs.checkup"),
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
        "My daughter wants to become a dog trainer. What does that job involve?",
        "I have a dog and a vegetable garden. How do I keep the garden looking nice?",
        "Is dark chocolate good for you?",
        "My chocolate lab loves swimming. Any good lakes?",
        "I'm trying to lose weight. Would walking my dog every day help?",
        "My son's daycare is closed next week. Any ideas to keep him busy?",
        "I'm planning my daughter's birthday party at the dog park.",
        "I'm looking for a good children's book about a dog.",
        "What's the best camera for taking photos of my dog?",
        "My son wants to try a new sport this fall. Any ideas?",
        "Is pet insurance worth it for my cat?",
        "I'm moving to a new city for work. Any tips for making friends?",
        "I'm thinking of getting my wife a necklace for Christmas.",
        "I'm worried about computer worms. How do I protect my laptop?",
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
