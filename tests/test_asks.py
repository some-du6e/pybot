"""Spec for understanding/asks.py: question type, subject, focus, topic and asks.

Every message here is invented for the test (none comes from an eval set). The table is the
contract other modules build on, so change an expectation only when the new one is better.
"""

import time
import unittest

from pybot.understanding import asks
from pybot.understanding.normalize import make_turn

# (message, qtype, subject); subject None means "not checked"
CASES = [
    # definition
    ("What is photosynthesis?", "definition", "photosynthesis"),
    ("whats a haiku", "definition", "haiku"),
    ("what does 'procrastinate' mean?", "definition", "procrastinate"),
    ("Can you tell me what a peninsula is?", "definition", "peninsula"),
    ("My biology quiz is Friday and I was wondering what mitosis is.", "definition", "mitosis"),
    ("define gravity", "definition", "gravity"),
    ("What's the meaning of the word 'serendipity'?", "definition", "serendipity"),
    ("I keep hearing about blockchain. What is it?", "definition", "blockchain"),
    ("wat is a volcano", "definition", "volcano"),
    ("What are tectonic plates?", "definition", "tectonic plates"),
    # used_for
    ("What is a stethoscope used for?", "used_for", "stethoscope"),
    ("what does the pancreas do", "used_for", "pancreas"),
    ("What's the purpose of a router?", "used_for", "router"),
    ("what can i use baking soda for", "used_for", "baking soda"),
    ("I was wondering what the kidneys do.", "used_for", "kidneys"),
    # list
    ("What are some popular dog breeds?", "list", "dog breeds"),
    ("Name three planets.", "list", "planets"),
    ("What kinds of clouds are there?", "list", "clouds"),
    ("What are the main food groups?", "list", "food groups"),
    ("what r some good board games for 4 players", "list", "board games for 4 players"),
    ("Can you list some examples of renewable energy?", "list", "renewable energy"),
    ("What are the planets in the solar system?", "list", "planets in solar system"),
    ("Sourdough is my new obsession. What are some popular types of bread?", "list", "bread"),
    ("can you tell me about some famous painters", "list", "painters"),
    # comparison
    ("What's the difference between a virus and bacteria?", "comparison", "virus and bacteria"),
    ("Cats vs dogs, which make better pets?", "comparison", "cats and dogs"),
    ("Which is better for weight loss, running or swimming?", "comparison",
     "running and swimming"),
    ("Is tea healthier than coffee?", "comparison", "tea and coffee"),
    ("how is a crocodile different from an alligator", "comparison", "crocodile and alligator"),
    ("Should I buy a laptop or tablet for uni?", "comparison", "laptop and tablet for uni"),
    ("Not sure if I should rent or buy in Leeds.", "comparison", None),
    ("whats the diffrence between weather and climate", "comparison", "weather and climate"),
    # howto
    ("How do I change a flat tire?", "howto", "change flat tire"),
    ("how can i get better at chess", "howto", "get better at chess"),
    ("What's the best way to learn a new language?", "howto", "learn new language"),
    ("I want to grow chillies on my balcony but don't know where to begin.", "howto",
     "grow chillies on balcony"),
    ("Can you show me how to tie a tie?", "howto", "tie tie"),
    ("how to make cold brew coffee", "howto", "make cold brew coffee"),
    ("how do u make guacamole", "howto", "make guacamole"),
    ("Is there a way to remove red wine stains?", "howto", "remove red wine stains"),
    # advice
    ("Any tips for a long flight?", "advice", "long flight"),
    ("We're moving to Denver in March. Do you have any advice?", "advice",
     "moving to denver in march"),
    ("Can you recommend a good sci-fi book?", "advice", "sci fi book"),
    ("What should I wear to a job interview?", "advice", "wear to job interview"),
    ("I need some ideas for my daughter Mia's 7th birthday", "advice",
     "daughter mia's 7th birthday"),
    ("suggest a few healthy snacks", "advice", "healthy snacks"),
    ("Where can I buy cheap furniture?", "advice", "buy cheap furniture"),
    ("My laptop keeps overheating.", "advice", "laptop"),
    ("tips on saving money", "advice", "saving money"),
    ("any good podcasts about history", "advice", "podcasts about history"),
    ("recommend me a movie", "advice", "movie"),
    ("pls help me with my essay", "advice", "essay"),
    ("What would you recommend for a first-time visitor to Ljubljana?", "advice",
     "first time visitor to ljubljana"),
    ("Thinking of adopting a dog for my tiny flat. What breed would be best?", "advice",
     "breed"),
    ("I'm hungry, what are some quick dinner ideas?", "advice", "quick dinner"),
    ("I'm worried about my rabbit Biscuit. He hasn't touched his hay.", "advice", "rabbit biscuit"),
    ("Are there any good restaurants near the station?", "advice",
     "restaurants near station"),
    # yesno
    ("Is it safe to eat raw cookie dough?", "yesno", "safe to eat raw cookie dough"),
    ("Can dogs eat grapes?", "yesno", "dogs eat grapes"),
    ("Do I need a visa to visit Canada?", "yesno", "need visa to visit canada"),
    ("Will it rain tomorrow?", "yesno", "rain"),
    ("should i bring an umbrella", "yesno", "bring umbrella"),
    ("I was wondering if cats can really see in total darkness.", "yesno", "cats see in total darkness"),
    # why
    ("Why do cats purr?", "why", "cats purr"),
    ("how come the ocean is salty", "why", "ocean salty"),
    ("What causes thunder?", "why", "thunder"),
    ("why r my plants turning yellow", "why", "plants turning yellow"),
    ("What's the main reason leaves change color?", "why", "leaves change color"),
    # when
    ("When was the Eiffel Tower built?", "when", "eiffel tower built"),
    ("What's the best month to visit Iceland?", "when", "visit iceland"),
    ("At what age do babies start walking?", "when", "babies start walking"),
    ("what time does the sun set in december", "when", None),
    # quantity
    ("How many bones are in the human body?", "quantity", "bones in human body"),
    ("how long should i boil an egg", "quantity", "boil egg"),
    ("How much water should a dog drink a day?", "quantity", None),
    ("What temperature should I bake salmon at?", "quantity", "bake salmon"),
    ("how often should i water a cactus", "quantity", "water cactus"),
    ("How long would it take to drive to the moon?", "quantity", "drive to moon"),
    # opinion
    ("What's your favorite book?", "opinion", "book"),
    ("What do you think about electric cars?", "opinion", "electric cars"),
    ("Do you like jazz?", "opinion", "jazz"),
    ("hi, how are you today?", "opinion", None),
    ("Have you ever been to Italy?", "opinion", None),
    # explain
    ("How does a microwave work?", "explain", "microwave work"),
    ("Tell me about the Roman Empire.", "explain", "roman empire"),
    ("Can you explain how vaccines work?", "explain", "vaccines work"),
    ("What happens when you freeze water?", "explain", "freeze water"),
    ("I'm curious about the northern lights.", "explain", "northern lights"),
    # fact
    ("Who painted the Mona Lisa?", "fact", "painted mona lisa"),
    ("Where is Mount Kilimanjaro?", "fact", "mount kilimanjaro"),
    ("What is the capital of Australia?", "fact", "capital of australia"),
    ("Which planet is closest to the sun?", "fact", "planet closest to sun"),
    ("what's the tallest mountain in the world", "fact", "tallest mountain in world"),
    ("do you know where the nearest pharmacy is", "fact", "nearest pharmacy"),
    # request
    ("tell me a joke about cats", "request", "cats"),
    ("Write me a short poem about autumn.", "request", "autumn"),
    # statement
    ("I just adopted a kitten!", "statement", "kitten"),
    ("I finally finished my first marathon today.", "statement", "first marathon"),
    ("i love hiking in the mountains", "statement", "hiking in mountains"),
    ("", "statement", ""),
]


class AskTypeTest(unittest.TestCase):
    def test_table(self):
        bad = []
        for msg, qtype, subject in CASES:
            t = make_turn(msg)
            if t.qtype != qtype or (subject is not None and t.subject != subject):
                bad.append("%r -> %s %r (want %s %r)" % (msg, t.qtype, t.subject, qtype, subject))
        self.assertEqual(bad, [])

    def test_every_type_is_covered(self):
        self.assertEqual(sorted(set(q for _, q, _ in CASES)), sorted(asks.QTYPES))

    def test_focus_is_the_ask_clause(self):
        self.assertEqual(make_turn("Starving after the gym, what are some quick meal ideas?").focus,
                         "what are some quick meal ideas ?")
        self.assertEqual(make_turn("My cat Luna is fluffy. How often should I brush her?").focus,
                         "how often should i brush her ?")
        self.assertEqual(make_turn("I'm hosting a games night, but I'm not sure what to serve.").focus,
                         "i am not sure what to serve")
        # no question mark: the sentence with the request, not the trailing detail
        self.assertEqual(make_turn("I'm looking for a winter coat. I live in Winnipeg.").focus,
                         "i am looking for a winter coat")

    def test_bare_ask_takes_topic_from_context(self):
        t = make_turn("I'm trying to spend under $80 a week on food. Do you have any suggestions?")
        self.assertEqual((t.qtype, t.subject, t.topic),
                         ("advice", "spend under 80 week on food", "spend under 80 week on food"))
        t = make_turn("I'm reading up on volcanoes for my science fair. Can you help me?")
        self.assertEqual(t.subject, "volcanoes for science fair")
        t = make_turn("I'm still confused about the difference between sleet and hail. "
                      "Can you explain it?")
        self.assertEqual((t.qtype, t.subject), ("comparison", "sleet and hail"))
        t = make_turn("I'm going camping in Yosemite with my cousins and I'm not sure what to pack.")
        self.assertEqual((t.qtype, t.subject), ("advice", "camping in yosemite with cousins"))

    def test_two_asks(self):
        t = make_turn("What is a quasar and how is it formed?")
        self.assertEqual(t.asks, (("definition", "quasar"), ("explain", "quasar")))
        self.assertEqual((t.qtype, t.subject), ("definition", "quasar"))
        t = make_turn("What's the capital of Bhutan? And what language do they speak there?")
        self.assertEqual([q for q, _ in t.asks], ["fact", "fact"])
        self.assertEqual(t.focus, "what language do they speak there ?")
        t = make_turn("I'm visiting Rome with my grandad. What should I see, and where should I eat?")
        self.assertEqual([q for q, _ in t.asks], ["advice", "advice"])
        self.assertEqual(make_turn("What is a comet?").asks, (("definition", "comet"),))
        self.assertEqual(make_turn("I just got back from Spain.").asks, ())

    def test_sentences(self):
        self.assertEqual(asks.split_sentences("Hi Dr. Lee. Is it bad? Thanks!"),
                         [("Hi Dr. Lee.", False), ("Is it bad?", True), ("Thanks!", False)])
        self.assertEqual(make_turn("I like tea. Do you?").sentences, ("i like tea", "do you ?"))
        self.assertEqual(asks.split_sentences("It costs 3.5 dollars"), [("It costs 3.5 dollars", False)])

    def test_old_api_unchanged(self):
        t = make_turn("I'm SO tired, what's up?")
        self.assertEqual(t.text, "i am so tired what is up ?")
        self.assertTrue(t.question)

    def test_fast(self):
        msgs = [m for m, _, _ in CASES] * 3
        for m in msgs:
            asks.parse(m)
        t0 = time.process_time()
        for m in msgs:
            asks.parse(m)
        per_msg_ms = (time.process_time() - t0) * 1000.0 / len(msgs)
        self.assertLess(per_msg_ms, 0.5)


if __name__ == "__main__":
    unittest.main()
