"""Pet asks with one specific angle: first aid, senior care, grooming, play, choosing a pet and cat
health (pybot/knowledge/pets/pet_first_aid.py, pet_senior.py, pet_grooming.py, pet_play.py,
pet_fit.py, cat_health.py). All messages are invented."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class PetSpecificsTest(unittest.TestCase):
    # (message, entry that must answer it)
    CASES = [
        ("Our puppy stepped on a thorn and his pad is bleeding.", "pets.first_aid.cut_bleeding"),
        ("My cat has a small cut on her ear from the fence, how do I clean it?", "pets.first_aid.cut_bleeding"),
        ("I trimmed my dog's nails too short and one is bleeding. Help!", "pets.first_aid.nail_quick"),
        ("My cat got stung by a wasp on her paw, what do I do?", "pets.first_aid.sting"),
        ("Is it worth doing blood work on my 12 year old dog every year?", "pets.senior.bloodwork"),
        ("We're adopting a 9 year old cat. How expensive are vet bills for older cats?", "pets.senior.costs"),
        ("Is glucosamine safe for my 8 year old cat with stiff hips?", "pets.senior.joint_supplements"),
        ("Do joint supplements really work for a senior dog?", "pets.senior.joint_supplements"),
        ("Has anyone tried acupuncture for their cat's arthritis?", "pets.senior.acupuncture"),
        ("My senior cat doesn't want to play anymore, what toys would she like?", "pets.senior.cat_play"),
        ("My grandma is 82, should she get a kitten or an adult cat?", "pets.senior.older_pet_for_elderly"),
        ("My cat's long fur has matted clumps on her belly, how do I remove them?", "pets.grooming.mats"),
        ("What brush should I use for my husky's shedding?", "pets.grooming.undercoat_brush"),
        ("Are there plastic free shampoo bars for cats?", "pets.grooming.eco_shampoo"),
        ("What toys float for a dog who loves the pool?", "pets.toys.floating"),
        ("My dog solves his Kong in seconds, how can I make it last longer?", "pets.toys.harder_puzzle"),
        ("My indoor cat is overweight and lazy, how do I get him to exercise?", "pets.cats.indoor_exercise"),
        ("My kitten ate a few pieces of a plastic toy. Is that dangerous?", "pets.toys.swallowed_plastic"),
        ("I travel for work a lot, is it okay to get a cat?", "pets.cats.busy_owner"),
        ("What does it take for a dog to become a therapy dog?", "pets.dogs.therapy_certification"),
        ("Are there rescues for a specific breed like huskies?", "pets.adopt.breed_rescue"),
        ("How do vets treat hyperthyroidism in cats?", "pets.cats.hyperthyroid"),
        ("Is radioactive iodine safe for my cat's thyroid?", "pets.cats.radioiodine"),
        ("Can indoor cats get heartworm?", "pets.cats.indoor_heartworm"),
    ]

    def test_each_case_reaches_its_answer(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, note)

    # (message, answer it must not get)
    NEAR_MISSES = [
        ("How much should I cut back my dog's food?", "pets.first_aid.cut_bleeding"),
        ("I cut my finger on glass while walking the dog.", "pets.first_aid.nail_quick"),
        ("Can my dog eat honey?", "pets.first_aid.sting"),
        ("How much does it cost to own a puppy?", "pets.senior.costs"),
        ("Does fish oil help my dog's itchy skin?", "pets.senior.joint_supplements"),
        ("How do I teach my dog to settle on his mat?", "pets.grooming.mats"),
        ("How often should I brush my golden retriever?", "pets.grooming.undercoat_brush"),
        ("What food should I feed my hyperthyroid cat?", "pets.cats.hyperthyroid"),
        ("Does my dog need heartworm medicine in winter?", "pets.cats.indoor_heartworm"),
        ("I live in a small apartment, where should I put the litter box?", "pets.cats.busy_owner"),
        ("How do I register my cat as an emotional support animal?", "pets.dogs.therapy_certification"),
        ("My 2 year old cat sleeps all day. Is that normal?", "pets.senior.cat_play"),
        ("Should I get a puppy or an older dog for my family with young kids?", "pets.senior.older_pet_for_elderly"),
    ]

    def test_near_misses(self):
        for msg, note in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, note)


if __name__ == "__main__":
    unittest.main()
