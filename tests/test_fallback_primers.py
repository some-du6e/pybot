"""Topic primers stay general (task #146): a parent topic's slot must fit every ask on its
topic, and one-question specifics live in subtopics with their own triggers. All messages are
invented, never dev prompts."""

import unittest

from tests.test_fallback import propose, topic_id

# (old one-question text, asks that used to get it and must not any more)
OLD_SPECIFICS = [
    ("easiest instruments to start", [
        "How many keys does a piano have?",
        "How often should I change the strings on my acoustic guitar?",
        "What's in a standard drum kit?",
        "My guitar sounds weird. How do I tune it properly?"]),
    ("cruise at about 10 to 12 km", [
        "It's my first time on a plane next week. Any advice?",
        "I'm taking a plane to see my grandparents. How do I stay comfortable?",
        "What's the best seat on a plane for a long flight?"]),
    ("economy, compact, midsize", [
        "How old do you have to be to rent a car?",
        "Any tips for renting a car in Italy?",
        "I'm picking up a rental car tomorrow. What should I check?"]),
    ("Arrive 2 hours early", [
        "I have a nine hour layover in Doha. Any ideas?",
        "What happens if I miss my connecting flight?",
        "Is a two hour layover enough time?"]),
    ("Roll your clothes", [
        "We're going camping next weekend. What should we bring?",
        "What gear do I need for my first camping trip?",
        "My luggage got lost on the way to Rome. What do I do?"]),
    ("Keep your system and apps updated", [
        "Can I take snacks through airport security?",
        "How long are the security lines at airports usually?",
        "Are there rules for liquids in carry-on bags at airport security?"]),
]

ROUTES = [
    ("I want to pick up an instrument but don't know which one to choose.", "music.instrument_choice"),
    ("Is the violin harder than the cello for an adult beginner?", "music.instrument_choice"),
    ("I just got an electric guitar for my birthday. Where do I start?", "music.guitar"),
    ("How many frets does a guitar have?", "music.guitar"),
    ("I'm switching from guitar to bass guitar. How is it different?", "music.bass_guitar"),
    ("Should my daughter learn on a digital piano?", "music.piano"),
    ("A few keys on our old piano are sticky. How do I clean them?", "music.piano_care"),
    ("My son wants a drum kit for his birthday. What should we get?", "music.drums"),
    ("How do you tune a ukulele?", "music.tuning"),
    ("What chords does a ukulele beginner learn?", "music.ukulele"),
    ("I'm thinking about learning the trumpet. Any tips?", "music.wind"),
    ("When should I put new strings on my guitar?", "music.strings"),
    ("What was the earliest musical instrument?", "music.history"),
    ("Who composed Fur Elise?", "music.classical"),
    ("Where did jazz music come from?", "music.jazz"),
    ("When did rap music start?", "music.hip_hop"),
    ("My ears were ringing after a rock concert. Is that bad?", "music.hearing"),
    ("I'd like to join a local choir. What's it like?", "music.choir"),
    ("How do I get a song out of my head? It's been stuck in my head all day.", "music.earworm"),
    ("What mic should I buy to record my songs at home?", "music.recording"),
    ("I've got a long layover in Amsterdam. Can I leave the airport?", "travel.layover"),
    ("Can I bring my own food on the plane through airport security?", "travel.airport_security"),
    ("Where is the cheapest place to exchange currency?", "travel.currency"),
    ("Should I use my debit card or cash when traveling in Europe?", "travel.money"),
    ("How can we take a vacation on a tight budget?", "travel.budget"),
    ("Do I need an eSIM for my trip to Japan?", "travel.phone_abroad"),
    ("I get really anxious about flying. How can I calm down on the plane?", "travel.fear_of_flying"),
    ("Is a window seat or an aisle seat better on a long flight?", "travel.plane_seat"),
    ("How much should I tip in restaurants when traveling in France?", "travel.tipping"),
    ("What should I pack for a weekend at a campsite?", "travel.camping_gear"),
    ("What kind of car should I rent for a family of five?", "travel.rental_car_types"),
    ("How long does it take to get a passport for the first time?", "travel.passport_apply"),
    ("Where can I find cheap hotels in London?", "travel.cheap_stays"),
    ("How do I become a pilot?", "transport.pilot"),
]

# near misses: a trigger used in another sense or another kind of ask
NOT_ROUTES = [
    ("My neighbor plays loud music every night. What can I do?", "music.hearing"),
    ("Is cooking easier than baking?", "music.instrument_choice"),
    ("How do I tune up my bike for spring?", "music.tuning"),
    ("I'm sending my son to summer camp. What should he pack?", "travel.camping_gear"),
    ("How do I pay off my credit card debt?", "travel.money"),
    ("How can I save money on groceries?", "travel.budget"),
    ("What's the best seat in a movie theater?", "travel.plane_seat"),
    ("How do I keep my phone plan cheap?", "travel.phone_abroad"),
]


class PrimerTest(unittest.TestCase):
    def test_parent_slots_do_not_answer_with_one_question_specifics(self):
        for old, asks in OLD_SPECIFICS:
            for msg in asks:
                self.assertNotIn(old, propose(msg).text, msg)

    def test_specifics_have_their_own_topics(self):
        for msg, want in ROUTES:
            self.assertEqual(topic_id(msg), want, msg)

    def test_near_misses_stay_out(self):
        for msg, wrong in NOT_ROUTES:
            self.assertNotEqual(topic_id(msg), wrong, msg)

    def test_fact_asks_lead_with_the_fact(self):
        self.assertTrue(propose("How many keys are on a piano?").text.startswith("A standard piano has 88 keys"))
        self.assertIn("Madonna", propose("Who is the best-selling female singer of all time?").text[:40])
        self.assertTrue(propose("Who wrote the Moonlight Sonata?").text.startswith("Beethoven"))


if __name__ == "__main__":
    unittest.main()
