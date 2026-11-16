import unittest

from pybot import Bot
from pybot.core import registry
from pybot.understanding.normalize import normalize


def ask(msg):
    return Bot(seed=5).respond(msg)


class CompareMatchTest(unittest.TestCase):
    def assertPair(self, msg, pair_id):
        c = ask(msg)
        self.assertEqual((c.module, c.note), ("compare", pair_id), msg)

    def assertQuiet(self, msg):
        self.assertNotEqual(ask(msg).module, "compare", msg)

    def test_difference_between(self):
        self.assertPair("What's the difference between a latte and a cappuccino?", "coffee.espresso_drinks")
        self.assertPair("Is there any real difference between a sweet potato and a yam?", "produce.sweet_potato_yam")

    def test_reversed_order_gives_same_pair(self):
        self.assertPair("heat vs temperature", "science.heat_temperature")
        self.assertPair("temperature vs heat", "science.heat_temperature")
        self.assertPair("crocodiles or alligators, how do you tell them apart?", "animals.alligator_crocodile")

    def test_plurals_and_vs_spellings(self):
        self.assertPair("hurricanes versus tornadoes", "weather.hurricane_tornado")
        self.assertPair("Mitosis vs. meiosis?", "life.mitosis_meiosis")
        self.assertPair("mitosis v meiosis", "life.mitosis_meiosis")
        self.assertPair("How do frogs and toads differ?", "animals.frog_toad")

    def test_chat_speak(self):
        self.assertPair("whats the diff btwn mass n weight", "science.mass_weight")
        self.assertPair("wats the differnce between a lake and a pond", "geo.lake_pond")

    def test_other_shapes(self):
        self.assertPair("What sets a cheetah apart from a leopard?", "animals.cheetah_leopard_jaguar")
        self.assertPair("How can I tell a moth from a butterfly?", "animals.butterfly_moth")
        self.assertPair("I keep mixing up affect and effect.", "grammar.affect_effect")
        self.assertPair("Are a hare and a rabbit the same thing?", "animals.rabbit_hare")
        self.assertPair("Is a mile longer than a kilometer?", "measurement.kilometer_mile")
        self.assertPair("I can't decide between a hostel and a hotel for my trip.", "stay.hotel_hostel")

    def test_more_shapes(self):
        self.assertPair("What separates a hare from a rabbit?", "animals.rabbit_hare")
        self.assertPair("Is a cappuccino just another name for a latte?", "coffee.espresso_drinks")
        self.assertPair("What do frogs and toads have in common?", "animals.frog_toad")
        self.assertPair("I can never remember whether to write fewer or less.", "grammar.fewer_less")
        self.assertPair("Which one should I use for brownies, white sugar or brown sugar?", "sugar.white_brown")
        self.assertQuiet("My dog does not like wet or dry food.")

    def test_choices(self):
        self.assertPair("Should I get a cat or a dog?", "pets.cat_dog")
        self.assertPair("Yoga or pilates for someone just starting out?", "fitness.yoga_pilates")
        self.assertPair("Is it smarter to lease or buy my next car?", "car.lease_buy")
        self.assertPair("Can I use olive oil instead of vegetable oil?", "oil.olive_vegetable")

    def test_three_way_and_elliptical(self):
        self.assertPair("Can you explain igneous, sedimentary and metamorphic rocks and how they differ?",
                        "earth.rock_types")
        self.assertPair("What's the difference between wet and dry food for my kitten?", "pets.wet_dry_food")
        self.assertPair("What is the difference between red and white blood cells?", "life.red_white_blood_cells")

    def test_pair_named_in_context(self):
        self.assertPair("We covered weather and climate in class today. What's the difference between the two?",
                        "weather.weather_climate")

    def test_tight_pairs_need_the_words_side_by_side(self):
        self.assertPair("When do I use its vs it's?", "grammar.its_it_is")
        self.assertPair("Is it 'a' or 'an' before the word hour?", "grammar.a_an")
        self.assertQuiet("Its tail is longer than a cat's. What is the difference? It is a fox.")

    def test_joined_sides_rank_first(self):
        self.assertPair("Should I use flat or eggshell paint in my home office?", "home.paint_finishes")

    def test_near_misses_stay_quiet(self):
        self.assertQuiet("Can cats and dogs eat the same food?")
        self.assertQuiet("My dog won't eat wet or dry food, what should I do?")
        self.assertQuiet("Are there any vitamins or supplements that help with energy?")
        self.assertQuiet("What's the time difference between Chicago and Paris?")
        self.assertQuiet("How can I make a difference at my school?")
        self.assertQuiet("Should I paint the kitchen myself this weekend?")

    def test_unknown_pair_falls_through(self):
        self.assertQuiet("What's the difference between a zebra and a toaster?")
        self.assertQuiet("Is a submarine better than a kite?")


class CompareGlossaryTest(unittest.TestCase):
    """Unknown pairs whose sides are both glossary terms get both definitions. The terms are read
    from the glossary tables so the test does not depend on particular entries."""

    def two_terms(self):
        found = []
        for mod in registry.data_modules("pybot.glossary"):
            for t in getattr(mod, "TERMS", ()):
                if t.get("def") and not t.get("sense") and t["term"].isalpha() and len(t["term"]) > 4:
                    found.append(t)
                if len(found) == 2:
                    return found
        self.skipTest("glossary has fewer than two plain terms")

    def test_unknown_pair_of_glossary_terms(self):
        a, b = self.two_terms()
        c = ask("What's the difference between %s and %s?" % (a["term"], b["term"]))
        self.assertEqual(c.module, "compare")
        self.assertTrue(c.note.startswith("glossary:"), c.note)
        self.assertIn(a["def"][:25], c.text)
        self.assertIn(b["def"][:25], c.text)

    def test_choice_asks_and_unknown_sides_stay_quiet(self):
        a, b = self.two_terms()
        self.assertNotEqual(ask("Should I pick %s or %s?" % (a["term"], b["term"])).module, "compare")
        self.assertNotEqual(ask("What's the difference between %s and a flugelbinder?" % a["term"]).module,
                            "compare")


class CompareTableTest(unittest.TestCase):
    def test_entries_are_well_formed(self):
        ids = set()
        for mod in registry.data_modules("pybot.compare"):
            for e in getattr(mod, "PAIRS", ()):
                self.assertNotIn(e["id"], ids, e["id"])
                ids.add(e["id"])
                self.assertGreaterEqual(len(e["sides"]), 2, e["id"])
                answer = e["answer"]
                self.assertTrue(isinstance(answer, str) and 120 <= len(answer) <= 450, e["id"])
                side_of = {}
                for i, side in enumerate(e["sides"]):
                    for alias in side:
                        name = normalize(alias)
                        self.assertTrue(name, (e["id"], alias))
                        self.assertEqual(side_of.setdefault(name, i), i, (e["id"], alias))
        self.assertGreater(len(ids), 300)


if __name__ == "__main__":
    unittest.main()
