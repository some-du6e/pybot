"""compose/answer.py: lead with the unit that answers a single-fact ask (docs/compose.md).

The texts here are written for these tests, so the cases don't move when topic tables change.
"""
import unittest

from pybot.compose.answer import answer_first, clauses, sentences, stand_alone
from pybot.modules import fallback
from pybot.understanding.normalize import make_turn

PLANETS = ("Our solar system has eight planets, from Mercury out to Neptune. Jupiter is the biggest, "
           "and Mercury is the smallest and closest to the Sun. Saturn has the most famous rings, "
           "made of ice and rock.")
SKELETON = ("An adult skeleton has 206 bones, and a newborn baby has nearly 300 that fuse together "
            "over time. The femur in the thigh is the longest bone, and the stirrup in the middle "
            "ear is the smallest.")
ROME = ("Ancient Rome grew from a small town on the Tiber River into an empire around the "
        "Mediterranean. Its army built roads and forts across Europe, and the western half of "
        "the empire fell in AD 476.")
LONG_WAR = ("The Hundred Years' War was a long fight between England and France over the French "
            "crown. It actually lasted 116 years, from 1337 to 1453, and Joan of Arc became its "
            "best-known hero.")
LADYBIRD = ("Many animals change shape as they grow up, which is called metamorphosis. A ladybird "
            "hatches from an egg, crawls about as a spotty larva, rests as a pupa and then flies "
            "off as an adult. The first stage for nearly all insects is the egg.")
CLOCKS = ("Clocks around the world are set to about 24 time zones, each roughly one hour apart. "
          "Chicago runs on Central Time, one hour behind New York and two hours ahead of Los "
          "Angeles.")
MATTER = ("Matter is anything that has mass and takes up space, from air to rocks. Its three "
          "common states are solid, liquid and gas, and heating or cooling moves it from one "
          "state to another.")
SOUND = ("Sound is a vibration that travels through air, water or solids as a wave. Pitch is how "
         "high or low a sound is, and it depends on how fast the wave vibrates.")
GENES = ("Genes are short stretches of DNA that you inherit, half from each parent. A dominant "
         "gene shows up even if you carry only one copy, while a recessive gene only shows when "
         "you get a copy from each parent.")
ENERGY = ("Energy is what makes things move, heat up or light up, and it can change from one "
          "form to another. Solar and wind power are renewable, so they won't run out like coal, "
          "oil and gas.")
OCEANS = ("Earth has five oceans: the Pacific, Atlantic, Indian, Southern and Arctic. The Pacific "
          "is the largest and deepest, and the Arctic is the smallest and shallowest.")
DINOSAURS = ("Dinosaurs lived on Earth for about 165 million years. An asteroid that hit Mexico 66 "
             "million years ago wiped most of them out, and birds are their living relatives.")
SEASONS = ("There are four seasons: spring, summer, autumn and winter. Seasons happen because "
           "Earth is tilted, so each half of the planet leans toward the Sun for part of the year.")
MOON = ("The Moon is Earth's only natural satellite, about a quarter as wide as Earth. Neil "
        "Armstrong became the first person to walk on it in July 1969.")
VOLCANO = ("A volcano is an opening in the crust where melted rock, gas and ash escape. Mauna Loa "
           "in Hawaii is the largest active volcano on Earth, and Ojos del Salado in Chile is the "
           "highest.")
COMPASS = ("A compass has a magnetized needle that can spin freely. The needle points north "
           "because Earth itself acts like a giant magnet.")
PRESS = ("The printing press, the steam engine and the light bulb changed how people lived and "
         "worked. Johannes Gutenberg built the first printing press with movable type around 1440.")
MOUNTAINS = ("Mountains form when plates in Earth's crust push together and fold the rock upward. "
             "Mount Everest in the Himalayas is the highest, at 8,849 meters above sea level.")
HEART = ("Your heart is a muscle about the size of your fist that pumps blood around your body. "
         "It beats around 100,000 times a day, and arteries carry the blood away from it.")
KANGAROOS = ("Kangaroos are marsupials, which means the mothers carry their babies in a pouch. "
             "They live in Australia, mostly in dry grasslands and open forests.")
SHAPES = ("A polygon is a flat shape with straight sides, like a triangle, square or hexagon. "
          "Shapes that fit together with no gaps, like a honeycomb, make a tessellation.")
VESSELS = ("Blood travels around the body in tubes called blood vessels. Arteries carry blood away "
           "from the heart and veins bring it back, while tiny capillaries link the two.")
GLACIERS = ("Glaciers are huge, slow rivers of ice that form where snow piles up for years. "
            "Together they hold about two thirds of Earth's fresh water.")
FLUIDS = ("Most adults need about 2 liters of fluids a day, more in hot weather or when "
          "exercising. Health guidelines put total water at about 2.7 liters for women and 3.7 "
          "for men.")
MILES = ("A marathon is 42.195 km, or 26.2 miles, and a half marathon is half that. The distance "
         "comes from the 1908 London Olympics, where the course was stretched to finish by the "
         "royal box.")
NAPS = ("Most toddlers nap once a day until about age three, usually after lunch. Without one, "
        "we see more meltdowns, and toddlers get cranky because they are overtired.")
STORMS = ("Hurricanes are giant spinning storms that form over warm ocean water. Each season the "
          "World Meteorological Organization names them from a list in alphabetical order.")


def lead(text, msg):
    return answer_first(text, make_turn(msg))


class LeadsWithTheAnswerTest(unittest.TestCase):
    # (text, message, how the reply must start)
    CASES = [
        (PLANETS, "What is the biggest planet?", "Jupiter is the biggest planet."),
        (PLANETS, "Which planet is the largest?", "Jupiter is the biggest planet."),
        (PLANETS, "What's the smallest planet in our solar system?",
         "Mercury is the smallest planet and closest to the Sun."),
        (PLANETS, "Which planet is closest to the sun?", "Mercury is the smallest"),
        (PLANETS, "Which planet has the most famous rings?", "Saturn has the most famous rings"),
        (SKELETON, "What is the longest bone in the human body?", "The femur in the thigh is the longest bone."),
        (SKELETON, "What's the smallest bone in your body?",
         "The stirrup in the middle ear is the smallest bone."),
        (SKELETON, "My kid asked me which bone is the longest. Do you know?", "The femur"),
        (ROME, "When did the Roman Empire fall?", "The western half of the empire fell in AD 476."),
        (ROME, "I'm reading about ancient Rome. What year did it fall?", "The western half"),
        (LONG_WAR, "How long did the Hundred Years' War last?",
         "The Hundred Years' War actually lasted 116 years, from 1337 to 1453."),
        (LONG_WAR, "When did the Hundred Years' War start?", "The Hundred Years' War actually lasted"),
        (LADYBIRD, "What is the first stage in a ladybug's life cycle?", "The first stage for nearly all insects"),
        (LADYBIRD, "My daughter is studying insects. What's their first life stage?", "The first stage"),
        (CLOCKS, "I live in Chicago and my friend is in New York. What's the time difference?",
         "Chicago runs on Central Time"),
        (CLOCKS, "How many hours ahead of Los Angeles is Chicago?", "Chicago runs on Central Time"),
        (MATTER, "What are the three states of matter?", "Matter's three common states are solid"),
        (MATTER, "We're doing a science unit. Can you name the states of matter?", "Matter's three"),
        (SOUND, "What is pitch?", "Pitch is how high or low a sound is, and it depends on how fast"),
        (SOUND, "I'm learning about sound. What does pitch mean?", "Pitch is how high"),
        (GENES, "What is a recessive gene?", "A dominant gene shows up"),
        (GENES, "What's the difference between dominant and recessive genes?", "A dominant gene"),
        (ENERGY, "What are some renewable energy sources?", "Solar and wind power are renewable"),
        (OCEANS, "Which ocean is the biggest?", "The Pacific is the largest and deepest ocean."),
        (OCEANS, "What is the smallest ocean?", "The Arctic is the smallest and shallowest ocean."),
        (OCEANS, "What's the deepest ocean on Earth?", "The Pacific is the largest and deepest"),
        (DINOSAURS, "When did the dinosaurs die out?", "An asteroid that hit Mexico 66 million years ago"),
        (DINOSAURS, "How long ago did the dinosaurs disappear?", "An asteroid"),
        (SEASONS, "Why do we have seasons?", "Seasons happen because Earth is tilted"),
        (SEASONS, "What causes the seasons to change?", "Seasons happen because"),
        (MOON, "Who was the first person to walk on the moon?", "Neil Armstrong became the first person"),
        (MOON, "When did people first land on the Moon?", "Neil Armstrong"),
        (VOLCANO, "What is the biggest volcano in the world?", "Mauna Loa in Hawaii is the largest active volcano"),
        (VOLCANO, "Which volcano is the tallest?", "Ojos del Salado in Chile is the highest volcano."),
        (COMPASS, "Why does a compass point north?", "The needle points north because"),
        (PRESS, "Who invented the printing press?", "Johannes Gutenberg built the first printing press"),
        (PRESS, "When was the printing press invented?", "Johannes Gutenberg"),
        (MOUNTAINS, "What is the tallest mountain in the world?",
         "Mount Everest in the Himalayas is the highest mountain, at 8,849 meters"),
        (MOUNTAINS, "How tall is Mount Everest?", "Mount Everest in the Himalayas is the highest"),
        (HEART, "How many times does the heart beat each day?", "Your heart beats around 100,000 times a day"),
        (KANGAROOS, "Where do kangaroos live?", "Kangaroos live in Australia"),
        (SHAPES, "What is a tessellation?", "Shapes that fit together with no gaps"),
        (VESSELS, "What's the difference between arteries and veins?", "Arteries carry blood away"),
        (STORMS, "How do hurricanes get their names?", "Each season the World Meteorological Organization"),
        (STORMS, "Who names hurricanes?", "Each season the World Meteorological Organization"),
        (MILES, "Why is a marathon 26.2 miles?", "The distance comes from the 1908 London Olympics"),
        (NAPS, "Why do toddlers get cranky without a nap?", "Toddlers get cranky because"),
    ]

    def test_answer_leads(self):
        for text, msg, start in self.CASES:
            with self.subTest(msg=msg):
                self.assertTrue(lead(text, msg).startswith(start), lead(text, msg))

    def test_one_supporting_unit_at_most(self):
        for text, msg, _ in self.CASES:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(sentences(lead(text, msg))), 2)

    def test_subject_is_not_said_twice(self):
        out = lead(HEART, "How many times does the heart beat each day?")
        self.assertIn(". It is a muscle about the size of your fist", out)

    def test_reply_keeps_the_facts_it_moves(self):
        out = lead(PLANETS, "What is the biggest planet?")
        self.assertIn("Our solar system has eight planets", out)
        out = lead(CLOCKS, "I'm in Chicago and my cousin is in New York. What's the time difference?")
        self.assertIn("24 time zones", out)


class LeavesTextAloneTest(unittest.TestCase):
    # The opener already answers, nothing answers clearly, or the answer leans on the opener.
    CASES = [
        (PLANETS, "How many planets are there?"),
        (PLANETS, "Can you tell me about the solar system?"),
        (PLANETS, "What should I name my new puppy?"),
        (SKELETON, "How many bones are in an adult's body?"),
        (MATTER, "What is matter?"),
        (SOUND, "What is sound?"),
        (ROME, "Tell me about ancient Rome."),
        (ROME, "What is the capital of Italy?"),
        (MOON, "How wide is the Moon?"),
        (VOLCANO, "What is a volcano?"),
        (OCEANS, "How many oceans are there?"),
        (SEASONS, "What are the four seasons?"),
        (LADYBIRD, "What is metamorphosis?"),
        (CLOCKS, "How many time zones are there?"),
        (GLACIERS, "How much of Earth's fresh water is in glaciers?"),
        (KANGAROOS, "What is a marsupial?"),
        # the opener already gives a number; a sibling number with one more ask word isn't better
        (FLUIDS, "How much water should I drink each day?"),
        ("Jupiter is the biggest planet in our solar system.", "What is the biggest planet?"),
        ("", "What is the biggest planet?"),
    ]

    def test_unchanged(self):
        for text, msg in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(lead(text, msg), text)


class StandAloneTest(unittest.TestCase):
    def test_openers_and_pronouns(self):
        self.assertEqual(stand_alone("For example, Paris is in France"), "Paris is in France.")
        self.assertEqual(stand_alone("it melts at 0 C", "Ice"), "Ice melts at 0 C.")
        self.assertEqual(stand_alone("They live in Peru.", "Llamas"), "Llamas live in Peru.")
        self.assertEqual(stand_alone("Its tail is long.", "The lizard"), "The lizard's tail is long.")
        self.assertIsNone(stand_alone("It melts at 0 C."))
        self.assertIsNone(stand_alone("They live in Peru.", "The llama"))
        self.assertIsNone(stand_alone("Then it cools down."))
        self.assertIsNone(stand_alone("Together they cover most of the planet."))

    def test_splitting(self):
        self.assertEqual(len(sentences("Dr. Smith lives in the U.S. now. He likes it, e.g. the food.")), 2)
        s = "Asia is the largest, and Europe is one of the smallest continents"
        self.assertEqual([s[a:b] for a, b in clauses(s)], ["Asia is the largest", "and Europe is one of the smallest continents"])
        # a list after ", and" is not a clause
        s = "Bees visit roses, tulips, and other bright flowers"
        self.assertEqual(len(clauses(s)), 1)

    def test_series_keeps_its_and(self):
        text = ("Ancient Greece gave the world the Olympics and democracy. Greeks built temples, "
                "theaters and stadiums, wrote plays, and Athens became the first democracy.")
        self.assertTrue(lead(text, "What did the Greeks build?").startswith(
            "Greeks built temples, theaters and stadiums, and wrote plays."))
        text = ("The Moon landing was a huge moment. In 1969, Neil Armstrong walked on the Moon, "
                "and Buzz Aldrin followed him a few minutes later.")
        self.assertTrue(lead(text, "When did Neil Armstrong walk on the moon?").startswith(
            "In 1969, Neil Armstrong walked on the Moon."))


class FallbackUsesItTest(unittest.TestCase):
    class Topic(object):
        def __init__(self, id_):
            self.id = id_

    def test_which_asks(self):
        school, cook = self.Topic("school.planets"), self.Topic("cooking.frying")
        yes = [("What is the biggest planet?", school, "fact"),
               ("How many moons does Mars have?", school, "fact"),
               ("What are the six simple machines?", school, "tip"),
               ("How do I add fractions?", school, "tip"),
               ("How long should I fry an egg?", cook, "fact")]
        yes += [("Is Pluto a planet?", school, "tip"),
                ("I'm doing a project on Saturn.", school, "tip")]
        no = [("Any tips for frying eggs?", cook, "tip"),
              ("How do I fry an egg?", cook, "howto"),
              ("What are some easy fried snacks?", cook, "list"),
              ("Is it safe to fry with olive oil?", cook, "tip")]
        for msg, topic, slot in yes:
            with self.subTest(msg=msg):
                self.assertTrue(fallback._answers_first(make_turn(msg), topic, slot))
        for msg, topic, slot in no:
            with self.subTest(msg=msg):
                self.assertFalse(fallback._answers_first(make_turn(msg), topic, slot))


if __name__ == "__main__":
    unittest.main()
