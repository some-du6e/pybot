"""Music lists with a qualifier (pybot/knowledge/music/qualified.py), instrument families x aspect
(knowledge/music/instrument_families.py) and world instruments (pybot/glossary/music_world.py): invented
asks and near misses, never dev prompts. One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, entry the reply must come from, a word the reply must contain)
CASES = [
    ("Can you name some great women singers I should check out?", "music.qualified.performers", "Adele"),
    ("Who are the most famous female rappers?", "music.qualified.performers", "Missy Elliott"),
    ("I want to hear some powerful male vocalists. Who are the best?", "music.qualified.performers", "Freddie"),
    ("Who is the greatest guitar player of all time?", "music.qualified.performers", "Hendrix"),
    ("Any famous rock drummers I should know about?", "music.qualified.performers", "Bonham"),
    ("Who are some legendary bass players?", "music.qualified.performers", "Jamerson"),
    ("My daughter loves piano. Who are some famous pianists she could listen to?", "music.qualified.performers",
     "Lang Lang"),
    ("Who are the top jazz saxophonists?", "music.qualified.performers", "Coltrane"),
    ("Which film composers are the best?", "music.qualified.performers", "John Williams"),
    ("Which girl groups were the biggest ever?", "music.qualified.performers", "Spice Girls"),
    ("Who are the best songwriters ever, in your view? Name a few.", "music.qualified.performers", "Dylan"),
    ("Which classical guitarists are worth listening to?", "music.qualified.performers", "Segovia"),
    ("Give me some good songs for a rainy afternoon, when it rains I want something cozy.", "music.qualified.songs",
     "Riders on the Storm"),
    ("We need a playlist for my son's 5th birthday party, any good kid friendly songs?", "music.qualified.songs",
     "Baby Shark"),
    ("Can you recommend some classic 70s songs?", "music.qualified.songs", "Hotel California"),
    ("Which 60s songs should everyone know?", "music.qualified.songs", "Hey Jude"),
    ("I want some songs to listen to while jogging.", "music.qualified.songs", "Born to Run"),
    ("What's a good mother son dance song for our wedding?", "music.qualified.songs", "Simple Man"),
    ("My grandma passed away. What songs are appropriate for a memorial service?", "music.qualified.songs",
     "Tears in Heaven"),
    ("Any uplifting songs to get me through a tough week?", "music.qualified.songs", "Eye of the Tiger"),
    ("What are some spooky songs for a Halloween party?", "music.qualified.songs", "Thriller"),
    ("What songs are good for a graduation slideshow?", "music.qualified.songs", "Time of Your Life"),
    ("Can you recommend some upbeat music for cleaning the house?", "music.qualified.songs", "Mr. Blue Sky"),
    ("What are some famous cover songs that are better than the original?", "music.qualified.songs", "Hallelujah"),
    ("I'm learning French. What are some beloved French songs?", "music.qualified.songs", "Piaf"),
]

# Share a role, occasion or decade word with the rows but are about something else.
NEAR_MISSES = [
    "Who is the lead singer of Queen?",
    "Who is the drummer for the Foo Fighters?",
    "How do I become a session guitarist?",
    "How much should I pay a DJ for my wedding?",
    "Who are the top cocoa producers in the world?",
    "What's the best voice assistant for an older parent?",
    "What are some good duo costumes for Halloween?",
    "Does listening to music while running improve your performance?",
    "What are some good music classes for kids?",
    "Is music good for a baby's brain?",
    "What are some good summer music festivals in Europe?",
    "What's the best waterproof speaker to use in the shower?",
    "What are some good country songs for summer?",
    "What are some popular 80s bands?",
    "What are some good album covers from the 70s?",
]


# (message, module, entry or term the reply must come from, a word the reply must contain)
FAMILY_CASES = [
    ("My son just joined the school band. Which percussion instruments are most common?", "knowledge",
     "music.family.percussion", "drum"),
    ("What is the biggest instrument in the string family?", "knowledge", "music.family.strings", "double bass"),
    ("Which string instrument is the easiest for an adult beginner?", "knowledge", "music.family.strings",
     "ukulele"),
    ("Can you name some woodwind instruments?", "knowledge", "music.family.woodwind", "clarinet"),
    ("Which woodwind plays the highest notes?", "knowledge", "music.family.woodwind", "piccolo"),
    ("What is the lowest brass instrument?", "knowledge", "music.family.brass", "tuba"),
    ("How do brass instruments make sound?", "knowledge", "music.family.brass", "buzz"),
    ("I'm curious about wind instruments. Which one is the oldest?", "knowledge", "music.family.wind", "flute"),
    ("What are the oldest keyboard instruments?", "knowledge", "music.family.keyboard", "organ"),
    ("What is the loudest instrument in an orchestra?", "knowledge", "music.family.orchestra_superlatives",
     "brass"),
    ("Which instruments play the highest notes in the orchestra?", "knowledge",
     "music.family.orchestra_superlatives", "piccolo"),
    ("Can you suggest some world music I could explore?", "knowledge", "music.qualified.world_genres", "samba"),
    ("What is a tabla?", "glossary", "glossary.def:tabla", "India"),
    ("I just bought a kalimba. What is it exactly?", "glossary", "glossary.it:kalimba", "thumb"),
    ("What are bagpipes?", "glossary", "glossary.def:bagpipes", "drones"),
    ("What is a steel drum?", "glossary", "glossary.def:steel drum", "Trinidad"),
    ("What's a cajón?", "glossary", "glossary.def:cajon", "Peru"),
    ("I'm seeing my favorite band live on Friday. Any tips for taking photos at the concert?", "knowledge",
     "music.concert.photography", "shutter"),
    ("I want to get into rap. Do you know anything about hip hop?", "glossary", "glossary.explain:hip hop",
     "Kendrick"),
]

# Share a family or superlative word but ask something else.
FAMILY_NEAR_MISSES = [
    "What's the difference between a woodwind and a brass instrument?",
    "What are the four sections of a symphony orchestra?",
    "What is the largest orchestra in the world?",
    "Is a percussion massage gun good for sore muscles?",
    "How do I polish a brass doorknob?",
    "I'm interested in learning about keyboard shortcuts. Which are the most common?",
]


class MusicQualifiedTest(unittest.TestCase):
    def test_cases(self):
        for msg, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), ("knowledge", want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith("music.qualified."), msg + " -> " + got.note)


class MusicFamiliesTest(unittest.TestCase):
    def test_cases(self):
        for msg, module, want, word in FAMILY_CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), (module, want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in FAMILY_NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith("music.family.") or got.note.startswith("music.qualified."),
                             msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
