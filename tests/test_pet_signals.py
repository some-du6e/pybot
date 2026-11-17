"""Pet body language and quirks (pybot/knowledge/pets/pet_signals.py), the Earth-only tilt topic
(school.earth_tilt), the pet vet row kept off people's vaccine asks (health.vaccines.adults_need), and
the near misses that must keep their own answers. All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=5).respond(msg)


class PetSignalsTest(unittest.TestCase):
    # (message, entry that must answer it)
    CASES = [
        ("Why does my dog tilt his head?", "pets.signals.head_tilt"),
        ("Why do dogs tilt their heads when you talk to them?", "pets.signals.head_tilt"),
        ("My puppy tilts his head when I talk. Is that normal?", "pets.signals.head_tilt"),
        ("How come my beagle cocks his head whenever I say 'walk'?", "pets.signals.head_tilt"),
        ("Why does my kitten tilt her head at me when I talk?", "pets.signals.head_tilt"),
        ("My dog keeps tilting his head and scratching his ear.", "pets.signals.head_tilt_vet"),
        ("My cat's head is tilted to one side and she keeps falling over.", "pets.signals.head_tilt_vet"),
        ("Our old lab suddenly has a head tilt and is stumbling around.", "pets.signals.head_tilt_vet"),
        ("My bunny's head is tilted and he can't stand up straight.", "pets.signals.rabbit_head_tilt"),
        ("What does it mean when my dog wags his tail really fast?", "pets.signals.dog_tail_wag"),
        ("Why does my dog tuck his tail between his legs?", "pets.signals.dog_tail_tucked"),
        ("My dog's ears go flat back when I come home. What does that mean?", "pets.signals.dog_ears"),
        ("Why does my dog roll over and show me his belly?", "pets.signals.dog_belly"),
        ("Why does my golden retriever sleep on his back with his legs in the air?",
         "pets.signals.dog_sleep_position"),
        ("Why does my dog keep licking my face?", "pets.signals.dog_licks_you"),
        ("My dog chases his tail every evening. Why?", "pets.signals.tail_chasing"),
        ("Why does my dog turn around three times before lying down?", "pets.signals.dog_circling_bed"),
        ("Why do dogs scratch their bed before they go to sleep?", "pets.signals.dog_circling_bed"),
        ("Why does my dog circle so much before he poops?", "pets.signals.dog_circling_poop"),
        ("Why does my dog kick his back legs after he pees?", "pets.signals.dog_kicking"),
        ("Why do dogs love rolling in poop?", "pets.signals.dog_rolling"),
        ("My puppy gets the zoomies after every bath. Is that normal?", "pets.signals.zoomies"),
        ("My cat tears around the house at 3am. Why?", "pets.signals.zoomies"),
        ("Why does my cat follow me into the bathroom?", "pets.signals.follows_you"),
        ("My dog is so clingy lately. Why?", "pets.signals.follows_you"),
        ("Why does my great dane lean against me all the time?", "pets.signals.dog_leaning"),
        ("Why does my dog sigh so loudly when he lies down?", "pets.signals.dog_sigh"),
        ("Why does my neutered dog still hump his bed?", "pets.signals.dog_humping"),
        ("Why does my dog bring me a shoe when I get home?", "pets.signals.dog_brings_toys"),
        ("Why does my dog stare at me all the time?", "pets.signals.staring"),
        ("Why does my dog keep putting his paw on me?", "pets.signals.dog_pawing"),
        ("Why do dogs always sniff each other's rear ends?", "pets.signals.dog_sniffing"),
        ("My dog yawns every time I hug him. Why?", "pets.signals.dog_yawn"),
        ("Why does my dog howl when the ambulance goes by?", "pets.signals.dog_howling"),
        ("Why does my dog shake himself off when he isn't even wet?", "pets.signals.dog_shake_off"),
        ("What are the signs that my dog is anxious?", "pets.signals.dog_stress"),
        ("Is my dog playing or fighting with the neighbor's dog?", "pets.signals.dog_play_or_fight"),
        ("Why does my dog eat so fast?", "pets.dogs.eating_fast"),
        ("What does it mean when my cat's tail puffs up?", "pets.signals.cat_tail"),
        ("Why does my cat flatten her ears?", "pets.signals.cat_ears"),
        ("Why does my cat knead my blanket at night?", "pets.signals.cat_kneading"),
        ("What does it mean when a cat purrs really loud?", "pets.signals.cat_purr"),
        ("My kitty keeps rubbing her face on my legs. What does it mean?", "pets.signals.cat_bunting"),
        ("Why does my cat blink slowly at me?", "pets.signals.cat_slow_blink"),
        ("Why does my cat leave dead birds on the doorstep?", "pets.signals.cat_gifts"),
        ("Why does my cat keep knocking my glasses off the table?", "pets.signals.cat_knocking"),
        ("Why does my cat squeeze into tiny boxes?", "pets.signals.cat_boxes"),
        ("My cat makes a weird chattering sound at the birds outside. Why?", "pets.signals.cat_chatter"),
        ("Why does my cat attack me when I rub her belly?", "pets.signals.cat_belly"),
        ("Why does my cat have a saggy belly flap?", "pets.signals.cat_belly_pouch"),
        ("Why does my cat lick my hair?", "pets.signals.cat_licks_you"),
        ("Why does my cat suddenly bite me when I'm petting her?", "pets.signals.cat_petting_bites"),
        ("Our new cat hides under the bed all day. Is that normal?", "pets.signals.cat_hiding"),
        ("Why are cats so scared of water?", "pets.signals.cat_water"),
        ("Why does my cat always lie on my keyboard?", "pets.signals.cat_laptop"),
        ("How can I tell if my new cat likes me?", "pets.signals.cat_happy"),
        ("What are signs my cat is stressed?", "pets.signals.cat_upset"),
        ("Can you explain cat body language to me?", "pets.signals.cat_body_language"),
    ]

    # (message, entry that must not answer it)
    NEAR_MISSES = [
        ("How long should I knead bread dough?", "pets.signals.cat_kneading"),
        ("What's a good gift for a cat lover?", "pets.signals.cat_gifts"),
        ("What should I put in my cat's litter box?", "pets.signals.cat_boxes"),
        ("My dog's ears smell bad. What should I do?", "pets.signals.dog_ears"),
        ("How do I teach my dog to roll over?", "pets.signals.dog_belly"),
        ("What are signs of separation anxiety in dogs?", "pets.signals.dog_stress"),
        ("My dog keeps licking his paws.", "pets.signals.dog_licks_you"),
        ("How do I bathe a cat that hates water?", "pets.signals.cat_water"),
        ("My dog keeps digging holes in the yard.", "pets.signals.dog_circling_bed"),
        ("My cat has a swollen belly. Should I worry?", "pets.signals.cat_belly"),
        ("Is it normal for my dog to tilt his head all the time?", "pets.signals.head_tilt"),
        ("How do I tilt my TV wall mount?", "pets.signals.head_tilt"),
    ]

    def test_answers(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, want)

    def test_near_misses(self):
        for msg, avoid in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, avoid)

    def test_normal_asks_get_a_direct_answer(self):
        self.assertTrue(reply("My puppy follows me everywhere. Is that okay?").text.startswith("Yes"))
        self.assertTrue(reply("Is it normal for my dog to tilt his head all the time?").text.startswith("Not usually"))

    def test_species_wording(self):
        self.assertIn("Cats", reply("Why does my cat tilt her head?").text)
        self.assertIn("Dogs", reply("Why does my dog tilt his head?").text)


class EarthTiltTest(unittest.TestCase):
    def test_earth_tilt_keeps_the_seasons_primer(self):
        for msg in ("Why is the Earth tilted?", "What is Earth's axis?", "Why is Earth tilted on its axis?"):
            with self.subTest(msg=msg):
                self.assertIn("23.5 degrees", reply(msg).text)

    def test_other_tilts_are_not_seasons(self):
        for msg in ("Why does the Leaning Tower of Pisa tilt?", "What is an axis of symmetry?",
                    "What is a tilted uterus?", "Why does my dog tilt his head?"):
            with self.subTest(msg=msg):
                self.assertNotIn(reply(msg).note, ("school.seasons", "school.earth_tilt"))


class VetRowGateTest(unittest.TestCase):
    """pets.vet_visit takes check-ups, vaccines and shots only beside a pet word or the vet."""

    def test_people_get_the_adult_vaccine_answer(self):
        for msg in ("Which vaccines should grown ups get?", "My yearly physical is coming up. What shots will I need?",
                    "What immunizations do adults need to stay up to date?"):
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, "health.vaccines.adults_need")

    def test_pets_keep_their_vet_answers(self):
        for msg in ("What vaccines does my puppy need?", "My cat is due for her shots.",
                    "I'm taking my rabbit for a checkup next week. Any tips?"):
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, "health.vaccines.adults_need")

    def test_other_shots_are_not_vaccines(self):
        for msg in ("How many shots of espresso is too much?", "Should my kids get the flu shot?",
                    "Do I need any vaccines to travel to Thailand?"):
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, "health.vaccines.adults_need")


class FoodTypesAndDogParksTest(unittest.TestCase):
    def test_food_types(self):
        for msg in ("What are the different kinds of dog food?", "Which types of cat food can I buy?",
                    "What forms of pet food are sold in stores?"):
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, "pets.food.types")
        for msg in ("What types of human food are toxic to dogs?", "What are the best dog food brands?"):
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, "pets.food.types")

    def test_dog_friendly_trails_are_dog_parks(self):
        for msg in ("Where are some dog friendly hiking trails near me?",
                    "Are there any pet-friendly parks around here?"):
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, "places.dog_park")
        self.assertEqual(reply("Are there any dog-friendly restaurants near me?").note, "places.pet_friendly")


class PopularPetsTest(unittest.TestCase):
    def test_species_not_breeds(self):
        for msg in ("Which pets are the most common in American homes?", "What are popular pets to have these days?",
                    "What pets do people adopt from shelters most often?"):
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, "pets.popular_types")
        self.assertIn("rabbits", reply("What other pets can you adopt from shelters besides dogs?").text)

    def test_breed_name_and_fit_asks_keep_their_answers(self):
        for msg in ("What are the most popular dog breeds for families?", "What are the most popular pet names?",
                    "What are some popular pets for an apartment?"):
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, "pets.popular_types")


if __name__ == "__main__":
    unittest.main()
