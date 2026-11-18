"""Sweet, breakfast and drink asks (pybot/knowledge/food/sweets_drinks.py). Loads only that file's
entries into a private Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import sweets_drinks
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in sweets_drinks.ENTRIES]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_this_file()


def answer(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


def route(msg):
    return answer(msg)[0]


class SweetsDrinksTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("Three bananas are going black on my counter. Any dessert I could make tonight?", "food.desserts.by_fruit"),
            ("What sweet treat can I bake with all these blueberries?", "food.desserts.by_fruit"),
            ("Got my first ice cream machine for my birthday, which recipe should I start with?",
             "food.ice_cream_maker.first_batch"),
            ("My homemade gelato gets rock hard and full of ice crystals. Why?", "food.ice_cream.icy"),
            ("My nephew has celiac. What birthday cake could I bake for him?", "food.cake.gluten_free"),
            ("How come my waffles never come out crispy?", "food.waffles.crisp"),
            ("Bored of plain toast, what toppings should I try?", "food.toast.toppings"),
            ("What temperature should the water be for oolong?", "food.tea.steeping"),
            ("Is rooibos caffeinated?", "food.tea.herbal_caffeine"),
            ("We tried champurrado at a market. What is in it?", "food.hot_chocolate.mexican"),
            ("Hot cocoa or hot chocolate, which is the richer one?", "food.hot_chocolate.vs_cocoa"),
            ("My hot chocolate tastes watery. How do I make it creamier?", "food.hot_chocolate.richer"),
            ("Which tapas are simple enough for a party at home?", "food.spanish.tapas_home"),
            ("How do I get a crispy bottom on my paella?", "food.spanish.paella_home"),
            ("Can you suggest a simple French pastry to impress guests?", "food.french.dessert_easy"),
            ("My crepes stick to the pan and rip apart. What am I doing wrong?", "food.crepes.tearing"),
            ("First time going to a brasserie, what should I order?", "food.bistro.menu"),
            ("The restaurant has a prix fixe option. How does that work?", "food.menu.prix_fixe"),
            ("How do I know which vegetables are in season in my area?", "food.seasonal.where_you_live"),
        ]
        for msg, entry in cases:
            self.assertEqual(route(msg), entry, msg)

    def test_answer_follows_the_named_fruit_and_tea(self):
        self.assertIn("cobbler", answer("I have ripe nectarines, what dessert should I make?")[1])
        self.assertIn("clafoutis", answer("What's a good dessert to make with cherries?")[1])
        self.assertIn("175 F", answer("How long do I steep sencha?")[1])
        self.assertIn("10", answer("How long should hibiscus steep?")[1])
        self.assertIn("banana", answer("What can I put on peanut butter toast?")[1])
        self.assertIn("tasting menu", answer("What is a tasting menu?")[1].lower())

    def test_near_misses_stay_out(self):
        for msg in [
            "How do I store bananas so they last longer?",
            "Are apples good for weight loss?",
            "Which ice cream maker is worth buying?",
            "Is gluten-free bread healthier?",
            "How do I write a toast for my sister's wedding?",
            "Which toaster should I buy?",
            "How do I grow tea plants in my garden?",
            "Is cocoa powder good for you?",
            "Where are the best tapas bars in Madrid?",
            "Should I get a French bulldog?",
            "Which bistro table fits a small balcony?",
            "What's the difference between a bistro and a regular restaurant?",
            "What fruit is in season in July?",
            "How many calories are in a banana?",
        ]:
            self.assertEqual(route(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
