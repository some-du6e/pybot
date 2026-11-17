"""'I'm having issues with my cat. <problem>' openers, sitters and trips, spaying, dog noise fear,
cats and dogs together, adult house soiling and dog groomers. All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class PetProblemsTest(unittest.TestCase):
    # (message, entry or pet_species cell that must answer it)
    CASES = [
        ("I'm having some trouble with my cat. She throws up after every meal.", "cat.vomiting"),
        ("I have a question about my guinea pig. How often should I clean the cage?", "guinea_pig.cleaning"),
        ("I'm having problems with my rabbit. He won't use his litter box.", "rabbit.litter"),
        ("We're planning a holiday next month. Who can look after our cat?", "cat.sitter"),
        ("I need somebody to feed my hamster while I'm away. Any suggestions?", "hamster.sitter"),
        ("How old should my kitten be before she's spayed?", "kitten.spay"),
        ("Is it a good idea to get my rabbit neutered?", "rabbit.spay"),
        ("We're getting our dog fixed next week. What should we expect?", "pets.dogs.spay_neuter"),
        ("Our dog shakes and hides every time there's thunder.", "pets.dogs.noise_fear"),
        ("Our new kitten is terrified of our golden retriever. How do we help them live together?",
         "pets.cat_dog_peace"),
        ("My 5 year old lab has started having accidents in the house.", "pets.dogs.house_soiling"),
        ("How do I find a good groomer for my shih tzu?", "dog.groomer"),
        ("Our cat has been acting really depressed since the move.", "cat.sad"),
        ("My pet seems so down lately. How can I cheer them up?", "pet.sad"),
        ("Why does my pet keep scratching himself?", "pet.fleas"),
        ("I'd like a pet that doesn't need a lot of attention. What would you suggest?", "pet.busy"),
        ("We're thinking about fostering a puppy. What does that involve?", "puppy.foster"),
        ("What chores can a 10 year old handle for a family cat?", "pets.kids_chores"),
        ("Which diseases are common in senior dogs?", "pets.dogs.senior_health"),
        ("My beagle is getting older. What should I expect as he ages?", "pets.dogs.getting_old"),
        ("How will I know when it's time to put our old lab to sleep?", "pets.dogs.end_of_life"),
        ("Our elderly terrier wanders and paces at night. Is that dementia?", "pets.dogs.cognitive_decline"),
        ("My dog is going blind. How can I help her get around?", "pets.dogs.hearing_sight"),
        ("Our old dog keeps slipping on the hardwood floor. Any ideas?", "pets.dogs.senior_mobility"),
        ("How much should I walk my senior golden retriever?", "pets.dogs.senior_exercise"),
    ]

    def test_each_case_reaches_its_answer(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, note)

    # (message, answer it must not get)
    NEAR_MISSES = [
        ("My dog loves running in the rain during storms.", "pets.dogs.noise_fear"),
        ("My puppy keeps peeing in the house. What should I do?", "pets.dogs.house_soiling"),
        ("My cat has gained a lot of fur this winter.", "cat.weight"),
        ("Should we get a hamster?", "hamster.spay"),
        ("I'm planning a trip and need someone to watch my cat. What are my options?", "pets.pet_insurance"),
        ("I'm planning a trip and need someone to watch my cat. What are my options?", "pets.cat_food"),
        ("How often should I take my poodle to the groomer?", "dog.groomer"),
        ("I'm adopting a kitten next week. Any tips?", "kitten.adopt_process"),
        # How adopting works is not settling a rescue dog in.
        ("We want to adopt a dog from a shelter. How does the process work?", "pets.dogs.rescue_first_weeks"),
        ("My cat keeps scratching the couch. How do I stop it?", "cat.fleas"),
        ("My cat seems down after my other cat died.", "cat.sad"),
        ("What are the benefits of pets for children?", "pets.kids_chores"),
        ("My puppy cries when I put him down. Why?", "pets.dogs.end_of_life"),
        ("I'm looking for a dog that's good for my elderly mother.", "pets.dogs.senior_exercise"),
        ("Can dogs see in color?", "pets.dogs.hearing_sight"),
    ]

    def test_near_misses(self):
        for msg, note in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, note)


if __name__ == "__main__":
    unittest.main()
