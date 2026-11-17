"""What goes with a dish (task #152): soup herbs by kind of soup (soup.season in
pybot/knowledge/cooking/items_dishes.py), sides for more mains (meals.sides.for_main in kitchen_tips.py),
and meal-idea asks for tonight (food.meals.ideas). Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class SoupSeasonTest(unittest.TestCase):
    def test_herbs_follow_the_soup(self):
        for msg, word in (("We're having chicken noodle soup tonight. Which herbs should I add?", "thyme"),
                          ("What spices go in tomato soup?", "basil"),
                          ("I'm making a pot of lentil soup. What seasoning does it need?", "cumin"),
                          ("What herbs go in butternut squash soup?", "sage"),
                          ("What seasonings work in potato leek soup?", "chives"),
                          ("How should I season a homemade soup?", "bay leaf")):
            c = ask(msg)
            self.assertEqual(c.note, "soup.season", "%r -> %s" % (msg, c.note))
            self.assertIn(word, c.text, msg)


class SidesTest(unittest.TestCase):
    def test_more_mains(self):
        for msg, start in (("I'm cooking red lentils tonight. What grain goes well with them?", "Lentils"),
                           ("What should I serve with crispy baked tofu?", "Tofu"),
                           ("We're having lamb chops on Sunday. What sides go with them?", "Lamb"),
                           ("What goes well with meatloaf?", "Meatloaf"),
                           ("Pizza night at our house. What side dishes go with pizza?", "Pizza"),
                           ("What goes well with a spinach quiche?", "Quiche"),
                           ("What do you serve with bratwurst?", "Sausages")):
            c = ask(msg)
            self.assertEqual(c.note, "meals.sides.for_main", "%r -> %s" % (msg, c.note))
            self.assertTrue(c.text.startswith(start), "%r -> %s" % (msg, c.text[:60]))

    def test_near_misses(self):
        self.assertTrue(ask("What goes well with lentil soup?").text.startswith("Soup"))
        self.assertFalse(ask("What goes well with green beans?").text.startswith("Beans"))
        self.assertNotEqual(ask("What wine goes with pizza?").note, "meals.sides.for_main")


class TonightTest(unittest.TestCase):
    def test_meal_for_tonight(self):
        for msg in ("I need a meal for tonight but I'm out of ideas. Any suggestions?",
                    "Not sure what to cook tonight. Can you give me some ideas?"):
            self.assertEqual(ask(msg).note, "food.meals.ideas", msg)
        self.assertNotEqual(ask("What should I wear tonight?").note, "food.meals.ideas")


if __name__ == "__main__":
    unittest.main()
