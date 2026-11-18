"""Fallback ranking: the ask's own subject and words outrank object and context words.

Every message here is invented. LANDS must reach the named topic, KEEPS are near misses
where a ranking signal must not move the topic (modules/fallback_rank.py). On a failure,
top3() shows the three best topics with their ranking keys.
"""

import unittest

from pybot.core import registry
from pybot.core.bot import warm
from pybot.modules import fallback_rank
from pybot.understanding.normalize import make_turn


def _module():
    warm()
    return [m for m in registry.modules() if m.name == "fallback"][0]


def top3(msg):
    """The three best fallback topics for a message, one per line with its ranking key."""
    return "\n".join("  %-26s %s" % (t.id, key) for key, t in _module().rank(make_turn(msg))[:3])


def topic_id(msg):
    t = _module().topic(make_turn(msg))
    return t.id if t else None


def subject(msg):
    turn = make_turn(msg)
    return fallback_rank.subject(turn.text, " " + (turn.focus or turn.text) + " ")


class RankTest(unittest.TestCase):
    LANDS = [
        # the owned subject outranks topics matched only by context words
        ("My puppy is scared of the vacuum cleaner. What should I do?", "pets.fear"),
        ("My kitten is terrified of the new vacuum. How do I help her?", "pets.fear"),
        ("My dog is afraid of thunderstorms. How can I help him stay calm?", "pets.fear"),
        ("Our puppy panics during fireworks. Any advice?", "pets.fear"),
        ("My cat hides whenever we have guests over. What should I do?", "pets.fear"),
        ("There's a heat wave coming this week. How do I keep my dog cool?", "pets.heat"),
        ("It's going to be over 95 degrees this weekend. How do I keep my dog cool?", "pets.heat"),
        ("Is it too hot to walk my dog in the afternoon?", "pets.heat"),
        ("My dog barks at the TV every night. How do I get him to stop?", "pets.barking"),
        ("My puppy chewed through the laptop charger. Is he okay?", "pets.general"),
        ("My hamster escaped from his cage last night. How do I find him?", "pets.small_pets"),
        ("My tablet keeps freezing when I watch videos. What can I do?", "tech.slow_device"),
        ("My laptop keeps crashing when I run too many programs. How can I fix it?", "tech.slow_device"),
        ("My phone battery drains really fast when it's cold outside. Why?", "tech.battery"),
        ("My laptop gets really loud when I'm gaming. Why is that?", "tech.laptop"),
        ("My lawn is full of weeds after all the rain. How do I get rid of them?", "home.lawn"),
        # reviewed in #753: the ask clause names stretching, so it outranks the situation sentence
        ("My back hurts after running. Should I stretch more?", "fitness.flexibility"),
        ("My knees hurt after running. What should I do?", "fitness.running_injury"),
        # reviewed in #753: health.therapy names CBT and how to find a therapist
        ("I'm feeling anxious and burned out. What kinds of therapy could help?", "health.therapy"),
        ("My car battery is dead. How do I jump start it?", "transport.jump_start"),
        # the person after "for" is who the ask is for
        ("My sister just had a baby. What's a good gift for a new mom?", "family.gifts"),
        ("My best friend just had a baby. What's a nice gift for a new mom?", "family.gifts"),
        ("What's a good present for my grandma's 80th birthday?", "family.gifts"),
        ("Any gift ideas for my brother who just graduated?", "family.gifts"),
        # a longer phrase in the head of the ask outranks a word inside it
        ("I'm planning my daughter's birthday party. What are some fun party games for kids?", "ent.party_games"),
        ("What are some good party games for adults?", "ent.party_games"),
        # equal points: the narrower topic, then the head of the ask
        ("We're celebrating our 10th wedding anniversary. How should we celebrate it?", "family.anniversary"),
        ("I'm taking up jogging again but I'm scared of getting hurt. What are the usual injuries for runners?",
         "fitness.running_injury"),
        # a determiner inside a trigger phrase
        ("I'm driving in the snow for the first time. Any tips?", "transport.winter_driving"),
        ("Any tips for driving in the snow?", "transport.winter_driving"),
        ("What kind of a pet is good for a small apartment?", "pets.choosing"),
        # the ask clause, not the context
        ("I'm studying for my history exam. What's the best way to memorize dates?", "edu.memory"),
        ("I'm trying to remember everything for my biology exam. How can I memorize facts faster?", "edu.memory"),
        ("I'm starting at a new office next week. What should I wear on my first day?", "work.first_day"),
        ("I've got a job interview at a tech company. What should I wear?", "fashion.interview"),
        ("I'm going to a wedding this fall. What should I wear?", "fashion.wedding"),
        ("It's freezing this week. What should I wear to stay warm?", "weather.cold"),
        ("I'm going skiing for the first time. What should I wear?", "travel.ski"),
        ("We're going to the beach next week. What should we pack?", "travel.beach"),
        ("How do I get my dog to stop pulling on the leash?", "pets.dog_training"),
        ("How often should I bathe my dog?", "pets.grooming"),
        ("How much exercise does a border collie need?", "pets.dog_exercise"),
        ("How do I keep my houseplants alive in the winter?", "home.houseplants"),
        ("How often should I water my tomato plants?", "home.tomatoes"),
        ("My car's check engine light came on. What does it mean?", "transport.warning_lights"),
        ("How can I make my phone battery last longer?", "tech.battery"),
        ("My lower back hurts from sitting all day. Any tips?", "health.back_pain"),
        ("I'm stressed about work. What are some quick ways to relax?", "health.stress"),
        ("I'm hosting a game night. What are some good board games for six people?", "ent.board_games"),
        ("Can you recommend a good scary movie for Halloween?", "ent.horror"),
        ("How do I get rid of ants in the kitchen?", "home.pests"),
        ("How long should I boil eggs for soft yolks?", "cooking.eggs"),
        ("What can I use instead of butter in cookies?", "cooking.substitutes"),
    ]

    KEEPS = [
        # an owned subject in the context does not beat a topic the ask itself names
        ("My dog and I love hiking. What are some good trails for beginners?", "hobbies.hiking"),
        ("My dog loves the beach. What should I pack for a beach day with him?", "travel.beach"),
        ("My cat sleeps on my laptop all day. What laptop should I buy next?", "tech.laptop"),
        ("My husband wants to take up golf. What equipment does he need to start?", "sports.equipment"),
        ("My daughter wants to learn to swim. What age is best to start lessons?", "sports.swimming"),
        ("My son wants to play soccer. What age should kids start?", "sports.soccer"),
        ("My son broke his arm playing soccer. How long will it take to heal?", "sports.soccer"),
        # the owner's own worry is not a scared pet, a dog in heat is not hot weather
        ("I'm afraid my cat is overweight. How much should I feed her?", "pets.food"),
        ("I'm nervous about adopting a dog. Is it a big commitment?", "pets.choosing"),
        ("My dog goes into heat soon. What should I expect?", "pets.general"),
        # an entity topic still beats the bare aspect topic
        ("We're heading to the beach for spring break and I don't know what to pack.", "travel.beach"),
        ("What should I pack for a ski trip?", "travel.ski"),
        ("I'm going to a music festival this summer. What should I pack?", "ent.festival_packing"),
        # a longer phrase outside the head of the ask does not take over
        ("I keep clashing with my coworkers. Any tips for improving my communication skills?", "work.communication"),
        ("How many bones are in the human body?", "school.skeleton"),
        # a family member as the subject only breaks ties
        ("My daughter is struggling with her math homework. How can I help her?", "edu.homework"),
        ("What are some healthy snacks for kids?", "food.snacks"),
        ("My kids want a dog. What breed is good with children?", "pets.choosing"),
        # one subject each: no owned subject, or two kinds of subject
        ("My cat knocked my phone off the table. Is the screen fixable?", "tech.general"),
        ("I'm going camping next weekend. How do I keep my tent dry if it rains?", "travel.camping"),
        ("How much water should a grown man drink in a day?", "health.hydration"),
        ("What oil should I use to deep fry fish?", "cooking.frying"),
    ]

    def test_unseen_messages_land_on_their_topic(self):
        for msg, want in self.LANDS:
            self.assertEqual(topic_id(msg), want, msg + "\n" + top3(msg))

    # Later merges changed these on main 184456b; #753 reviewed them and moved the rest back above.
    # Left: a real gap (task #839). "What games work for" is not a pick ask (fallback._PICK_ASK),
    # so the picks topic is skipped and family.celebrations answers. Fix it, then delete this list.
    CHANGED_ON_MAIN = [
        ("We're having a birthday party for my son. What party games work for a group of 8 year olds?", "ent.party_games"),
    ]

    @unittest.expectedFailure
    def test_changed_on_main(self):
        for msg, want in self.CHANGED_ON_MAIN:
            self.assertEqual(topic_id(msg), want, msg + "\n" + top3(msg))

    def test_near_misses_keep_their_topic(self):
        for msg, want in self.KEEPS:
            self.assertEqual(topic_id(msg), want, msg + "\n" + top3(msg))

    def test_top3_shows_the_ranking(self):
        lines = top3("My puppy is scared of the vacuum cleaner. What should I do?").split("\n")
        self.assertEqual(len(lines), 3)
        self.assertIn("pets.fear", lines[0])


class SignalTest(unittest.TestCase):
    def test_owned_things_are_subjects(self):
        self.assertEqual(subject("My puppy keeps chewing the rug. What should I do?"), ("pet", "puppy"))
        self.assertEqual(subject("How do I clean my laptop screen?"), ("device", "laptop"))
        self.assertEqual(subject("My car makes a squeaking noise when I brake."), ("vehicle", "car"))
        self.assertEqual(subject("We have a dog and a cat. Do they need baths?"), ("pet", "dog"))
        self.assertEqual(subject("My knee hurts when I climb stairs."), ("body", "knee"))

    def test_not_subjects(self):
        # a body part without an ailment is a workout ask
        self.assertIsNone(subject("How do I make my arms bigger?"))
        # two kinds of owned thing: no single subject
        self.assertIsNone(subject("My cat broke my phone. Can I fix it?"))
        # a family member the ask is for, or whose party it is, is not the subject
        self.assertIsNone(subject("What's a good gift for my mom?"))
        self.assertIsNone(subject("I'm planning my son's birthday party. Any ideas?"))
        self.assertEqual(subject("My toddler won't eat vegetables. Any tips?"), ("family", "toddler"))

    def test_head_ends_at_the_first_preposition(self):
        self.assertEqual(fallback_rank.head(" what are some common injuries for runners ? "),
                         " what are some common injuries ")
        self.assertEqual(fallback_rank.head(" how do storms get their names ? "), " how do storms get their names ? ")

    def test_topic_name_forms(self):
        self.assertTrue({"name", "named", "naming"} <= fallback_rank.forms("names"))
        self.assertNotIn("car", fallback_rank.forms("care"))
        self.assertIn("injury", fallback_rank.name_words("fitness.running_injury"))


if __name__ == "__main__":
    unittest.main()
