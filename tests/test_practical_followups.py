"""Practical follow-ups across topics: gear or a gym for exercises (knowledge/fitness/no_gear_needed.py),
guided tours (travel/guided_tours.py) and finding or reaching elected officials
(school/representatives.py). Each answers the ask alone and right after a first message that set
the topic, and keeps off near misses."""

import unittest

from pybot.core.bot import Bot


def play(*turns):
    bot = Bot(seed=0)
    out = None
    for t in turns:
        out = bot.respond(t)
    return out


class ExerciseGear(unittest.TestCase):
    def test_no_equipment_for_listed_moves(self):
        for turns in (("What are some good bodyweight exercises I can do at home?",
                       "Do I need any equipment for these exercises?"),
                      ("Give me a quick morning stretching routine.", "Can I do these stretches anywhere?"),
                      ("Can I do this workout anywhere?",)):
            self.assertEqual(play(*turns).note, "fitness.gear.none_needed", turns)

    def test_no_gym_needed(self):
        for turns in (("Do I need to join a gym to start swimming?",),
                      ("What are some fun sports to play with friends?", "Do I need a gym membership to play these?")):
            r = play(*turns)
            self.assertEqual(r.note, "fitness.gym.not_needed", turns)
            self.assertIn("don't need a gym", r.text)

    def test_near_misses(self):
        for msg in ("Do I need any equipment to start golfing?", "Which gym should I join to lose weight?",
                    "I want to start beekeeping. Do I need any special equipment for it?",
                    "Do I need to eat anything before these workouts?"):
            self.assertNotIn(play(msg).note, ("fitness.gear.none_needed", "fitness.gym.not_needed"), msg)


class GuidedTours(unittest.TestCase):
    def test_tours_available(self):
        for turns in (("I'm visiting Rome next month. What are the must-see sights?",
                       "Are there any guided tours for these places?"),
                      ("Are there free walking tours in Barcelona?",)):
            self.assertEqual(play(*turns).note, "travel.tour.any_available", turns)

    def test_length_cost_and_what_it_is_like(self):
        self.assertEqual(play("We're spending a day in Prague.", "How long do these tours usually last?").note,
                         "travel.tour.how_long")
        self.assertEqual(play("How long does a tour of the Vatican take?").note, "travel.tour.how_long")
        self.assertEqual(play("How much does a walking tour in Paris cost?").note, "travel.tour.cost")
        self.assertEqual(play("What's a food tour like?").note, "travel.tour.what_like")

    def test_concert_and_campus_tours_are_not_sightseeing(self):
        for msg in ("How long is the Taylor Swift tour?", "How much do tickets for her world tour cost?",
                    "How long does a college campus tour take?"):
            self.assertFalse((play(msg).note or "").startswith("travel.tour."), msg)


class Representatives(unittest.TestCase):
    def test_find_who_represents_me(self):
        for turns in (("How do I find out who my state representative is?",),
                      ("Who is my congressman?",),
                      ("I want to know more about my local government. What does a city council do?",
                       "How can I find out who my council members are?")):
            r = play(*turns)
            self.assertEqual(r.note, "civic.officials.find_mine", turns)
            self.assertIn("usa.gov", r.text)

    def test_contact_and_open_meetings(self):
        self.assertEqual(play("How do I contact my senator about a bill?").note, "civic.officials.contact")
        self.assertEqual(play("Are city council meetings open to the public?").note, "civic.council.meetings_open")

    def test_near_misses(self):
        for msg in ("How many senators does each state have?", "How do I become a sales representative?",
                    "Who was the first female senator?"):
            self.assertFalse((play(msg).note or "").startswith("civic.officials"), msg)


class RoundTwo(unittest.TestCase):
    def test_discounts_for_students_and_seniors(self):
        for turns in (("How much is a day pass on the city tram?", "Are there any discounts for students or seniors?"),
                      ("Do museums give discounts to seniors and students?",)):
            r = play(*turns)
            self.assertEqual(r.note, "shopping.deal.students_seniors", turns)
            self.assertIn("students and seniors", r.text)
        self.assertNotEqual(play("At what age do you qualify for senior discounts?").note,
                            "shopping.deal.students_seniors")

    def test_no_epipen_and_injured_pet(self):
        self.assertEqual(play("My coworker is allergic to shellfish and just ate shrimp.",
                              "What if she doesn't have an EpiPen with her?").note, "health.first_aid.no_epipen")
        self.assertNotEqual(play("How do I use an EpiPen?").note, "health.first_aid.no_epipen")
        self.assertEqual(play("What should I do if my puppy is bleeding from a cut?").note,
                         "pets.first_aid.injured_pet")
        self.assertNotEqual(play("I got hurt playing with my dog. What should I do?").note,
                            "pets.first_aid.injured_pet")

    def test_picnic_areas_and_starting_weight(self):
        self.assertEqual(play("We're hiking at the state park on Sunday.", "Is there anywhere to picnic, like tables?").note,
                         "travel.park.picnic_areas")
        self.assertNotEqual(play("What foods should I pack for a picnic in the park?").note, "travel.park.picnic_areas")
        self.assertEqual(play("I just bought my first kettlebell.", "What weight should I start with?").note,
                         "fitness.gear.start_weight")
        self.assertNotEqual(play("What weight should I lose to be healthy?").note, "fitness.gear.start_weight")


if __name__ == "__main__":
    unittest.main()
