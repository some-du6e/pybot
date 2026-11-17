"""Pet asks with one specific angle: first aid, senior care, grooming, play, choosing a pet and cat
health (pybot/knowledge/pets/pet_first_aid.py, pet_senior.py, pet_grooming.py, pet_play.py,
pet_fit.py, cat_health.py, pet_vet_more.py, pet_behavior.py, pet_weight.py, pet_outdoors.py). All messages are invented."""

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
        ("My mom is in her 80s. Would a calm older dog suit her better than a puppy?", "pets.senior.older_pet_for_elderly"),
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
        ("My older cat seems thirsty all the time and the litter clumps are huge.", "pets.cats.excess_thirst"),
        ("Our 13 year old cat keeps getting skinnier but eats like crazy. Why?", "pets.cats.weight_loss"),
        ("Why does my old cat howl in the middle of the night?", "pets.cats.night_yowling"),
        ("Our vet wants to put my dog on a food trial for his itching. How does that work?",
         "pets.food.elimination_diet"),
        ("Is it a bad idea to leave a rope toy with my puppy while I'm out?", "pets.toys.rope_safety"),
        ("Why does the vet want a stool sample from my puppy?", "pets.vet.fecal_test"),
        ("Would hydrotherapy help my dog recover from hip surgery?", "pets.senior.swimming"),
        ("Should I get a Dremel or clippers for my dog's dark nails?", "pets.grooming.nail_tools"),
        ("What questions should I ask the rescue before adopting a cat?", "pets.adopt.questions_to_ask"),
        ("Is the dog park a good idea for my nervous little terrier?", "pets.dogs.dog_park_safety"),
        ("My dog goes crazy barking when the doorbell rings.", "pets.dogs.window_barking"),
        ("My cat panics and hisses at the vet every time. How can I help her?", "pets.vet.fear"),
        ("Can getting a cat help with loneliness after retirement?", "pets.benefits.stress"),
        ("Is it worth adopting a 10 year old cat if she may not live long?", "pets.senior.adopt_worry"),
        ("My kids play too rough with our new puppy. How do I teach them to be gentle?", "pets.kids.gentle"),
        ("We just adopted a dog from the pound. Will she be hard to train?", "pets.dogs.shelter_training"),
        ("My dog won't let me brush him at all. How do I get him used to the brush?", "pets.grooming.brushing_hate"),
        ("How do I know if my cat is a healthy weight?", "pets.weight.check"),
        ("My cat got chubby after she was spayed, what should I do?", "pets.weight.after_neuter"),
        ("How do I know if my dog has a food allergy or just dry skin?", "pets.food.allergy_signs"),
        ("Does my cat need to skip breakfast before her dental cleaning?", "pets.vet.fasting"),
        ("What are signs that my dog is hurting?", "pets.signs.pain"),
        ("My kitten's eye looks goopy and half closed.", "pets.cats.eye_problem"),
        ("Is it okay that my cat only eats kibble?", "pets.cats.dry_only"),
        ("Is tuna every day bad for my cat?", "pets.cats.fish_daily"),
        ("Why does my cat stare into space for minutes at a time?", "pets.cats.wall_staring"),
        ("My partner is allergic to cats. Can we still adopt one?", "pets.cats.owner_allergy"),
        ("Is it safe to let my dog rip apart plush toys?", "pets.toys.squeaky_safety"),
        ("Do tennis balls wear down a dog's teeth?", "pets.toys.tennis_balls"),
        ("My lab is obsessed with chewing sticks on walks. Is that bad?", "pets.dogs.sticks"),
        ("Is it safe to give my puppy an ice cube?", "pets.dogs.ice_cubes"),
        ("Should I still walk my dog when it's drizzling?", "pets.dogs.rain_walks"),
        ("What can I put on my dog's cracked paw pads?", "pets.dogs.paw_pads"),
        ("My dog suddenly started limping after the park. What should I do?", "pets.dogs.limping"),
        ("Is it okay to go hiking with my senior dog?", "pets.senior.hiking"),
        ("Can I bring my current dog to meet the rescue dog first?", "pets.adopt.meet_and_greet"),
        ("How much does it cost to adopt a cat from a shelter?", "pets.adopt.fees"),
        ("Is my 11 year old old enough to walk the dog by herself?", "pets.kids.walk_alone"),
        ("Can I use baby shampoo on my puppy?", "pets.grooming.human_shampoo"),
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
        ("How do I get my cat to drink more water?", "pets.cats.excess_thirst"),
        ("How do I help my cat lose weight?", "pets.cats.weight_loss"),
        ("My new kitten cries at night, what do I do?", "pets.cats.night_yowling"),
        ("Is it safe for my puppy to swim in the lake?", "pets.senior.swimming"),
        ("What questions should I ask the vet at my puppy's first visit?", "pets.adopt.questions_to_ask"),
        ("Is there a dog park near me?", "pets.dogs.dog_park_safety"),
        ("My dog barks when I leave him alone. What should I do?", "pets.dogs.window_barking"),
        ("I'm nervous about taking my dog to the vet tomorrow. How do I prepare?", "pets.vet.fear"),
        ("Do cats get lonely when I'm at work?", "pets.benefits.stress"),
        ("What are the health benefits of pumpkin for dogs?", "pets.benefits.stress"),
        ("How do I teach my puppy to be gentle with my toddler?", "pets.kids.gentle"),
        ("My dog won't let me brush his teeth. Any tips?", "pets.grooming.brushing_hate"),
        ("When should I spay my kitten?", "pets.weight.after_neuter"),
        ("My dog eats too fast. How do I slow him down?", "pets.vet.fasting"),
        ("What can I give my dog for pain?", "pets.signs.pain"),
        ("What should I pack for my dog on a hike?", "pets.senior.hiking"),
        ("My 13 year old dog limps in the mornings.", "pets.dogs.limping"),
        ("Can my dog eat ice cream?", "pets.dogs.ice_cubes"),
        ("Are bully sticks safe for puppies?", "pets.dogs.sticks"),
        ("My cat is allergic to chicken. What food should I buy?", "pets.cats.owner_allergy"),
    ]

    def test_near_misses(self):
        for msg, note in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, note)


if __name__ == "__main__":
    unittest.main()
