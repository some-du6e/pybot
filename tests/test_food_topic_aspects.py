"""Second asks about everyday food topics (pybot/knowledge/food/topic_aspects.py). Loads only that
file's entries into a private Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import topic_aspects
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in topic_aspects.ENTRIES]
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


class TopicAspectsTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("Is a glass of OJ every morning bad for you?", "food.drinks.orange_juice_verdict"),
            ("Are cauliflower crusts worth it if I'm watching carbs?", "food.pizza.cauliflower_crust"),
            ("Can I drink chamomile every night?", "food.tea.herbal_daily"),
            ("I'm in a calorie deficit. Any snacks that keep me going?", "food.snacks.filling_low_calorie"),
            ("What healthy lunch can I pack for the office?", "food.lunch.healthy_work"),
            ("My husband can't handle spicy food. Which cuisine should we try?", "food.cuisine.mild"),
            ("Do cash back apps like Ibotta actually work?", "food.coupons.apps"),
            ("What should I set out for a hot cocoa toppings bar?", "food.hot_chocolate.toppings"),
            ("How is pound cake different from sponge cake?", "food.cake.pound_vs_sponge"),
            ("Is there a dress code at a brasserie?", "food.bistro.practical"),
            ("My smoothie comes out runny like juice. Fix?", "food.smoothie.thicken"),
            ("Can I make a smoothie with no dairy at all?", "food.smoothie.no_yogurt"),
            ("Why are my egg yolks grayish after boiling?", "food.eggs.green_yolk"),
            ("Why do my pork chops always turn out tough?", "food.pork_chops.juicy"),
            ("How do I keep chicken breast moist on the barbecue?", "food.grilled_chicken.juicy"),
            ("How do I check that my Thanksgiving turkey is cooked?", "food.whole_bird.done"),
            ("I just went vegan. Where will my protein come from?", "food.vegetarian.protein"),
            ("Are frozen berries fine for smoothies?", "food.smoothie.frozen_fruit"),
            ("Is juicing healthier than eating whole fruit?", "food.drinks.fruit_vs_juice"),
            ("Are superfoods like goji berries overrated?", "food.superfoods.worth"),
            ("What veggies should I put in a stir fry?", "food.stir_fry.vegetables"),
            ("Do you parboil potatoes before you roast them?", "food.roast_potatoes.parboil"),
            ("How often should I flip burgers on the grill?", "food.burgers.patties"),
            ("My girlfriend hates chocolate. What dessert should I bake for her birthday?", "food.desserts.no_chocolate"),
            ("How do I store homemade cookies so they don't go stale?", "food.cookies.stay_soft"),
        ]
        for msg, entry in cases:
            self.assertEqual(route(msg), entry, msg)

    def test_bistro_answer_follows_the_ask(self):
        self.assertIn("percent", answer("How much should I tip at a bistro?")[1])
        self.assertIn("walk-ins", answer("Do bistros take walk ins or should I book?")[1])

    def test_near_misses_stay_out(self):
        for msg in [
            "Which juice is best for a cold?",
            "How do I get orange juice stains out of a shirt?",
            "Is juice okay for my toddler?",
            "Is chamomile tea safe when pregnant?",
            "What snacks should I bring for my dog on a hike?",
            "What should I pack for my kid's school lunch?",
            "Is mild food poisoning dangerous?",
            "Should I wear a sweater in this mild weather?",
            "What's the best mild cheddar for mac and cheese?",
            "Can I use cocoa powder instead of chocolate in brownies?",
            "Which bistro table fits a small balcony?",
            "How do I make a smoothie bowl look pretty?",
            "How long do I grill chicken thighs?",
            "What sides go with a roast chicken?",
            "Which vegan protein powder tastes best?",
            "How do I clear cookies in Chrome?",
            "Can I freeze cookie dough?",
            "How many calories are in a veggie burger?",
            "Can my dog eat chocolate cookies?",
        ]:
            self.assertEqual(route(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
