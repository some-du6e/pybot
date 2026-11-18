"""Other aspects of the travel and shopping topics: invented asks must reach the right entry in
knowledge/travel/twin_aspects.py and knowledge/shopping/twin_aspects.py, and near misses (a used car
haggle, bird migration, a phone overheating, a sleeper train, a beginner drone) must not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.shopping import twin_aspects as shopping_twins
from pybot.knowledge.travel import twin_aspects as travel_twins
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(travel_twins.ENTRIES) + list(shopping_twins.ENTRIES)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("Are Kit Kats from Japan okay to take home through customs?", "travel.customs.food_home"),
    ("Will customs take the salami I bought in Italy?", "travel.customs.food_home"),
    ("How many bottles of sake can I bring back from Japan?", "travel.customs.alcohol_home"),
    ("What's the duty-free allowance when I fly home from my trip to Spain?", "travel.customs.duty_free_allowance"),
    ("Where should we stay in New York with two kids?", "travel.nyc.where_to_stay"),
    ("When's the best month to see the wildebeest river crossings?", "travel.safari.great_migration"),
    ("How do you haggle with vendors at a bazaar in Istanbul?", "travel.markets.haggling"),
    ("What's the best way to keep my valuables safe at the beach?", "travel.beach.valuables"),
    ("Is the Paris metro safe late at night?", "travel.transit.night_safety"),
    ("Which is better, Summit One Vanderbilt or the Empire State Building?", "travel.nyc.observation_decks"),
    ("Can I bring my drone to Iceland?", "travel.drones.abroad"),
    ("What's a typical day like at a Vipassana retreat?", "travel.retreat.silent_day"),
    ("How can I find the hidden gems in a new city?", "travel.hidden_gems.how_to_find"),
    ("Where's the best place to go white water rafting?", "travel.adventure.where_to"),
    ("Universal or Disney World for a family with teens?", "travel.orlando.disney_or_universal"),
    ("Do I need the Paris Museum Pass for the Louvre?", "travel.paris.museum_pass"),
    ("Is it bad to try clothes on at a shop and then order them online?", "shopping.etiquette.showrooming"),
    ("When do winter coats go on clearance?", "shopping.sales.clearance_timing"),
    ("Why is the dairy section always in the back of the supermarket?", "shopping.store.milk_at_back"),
    ("Why do supermarkets put candy at the checkout?", "shopping.store.layout_tricks"),
    ("Is it tacky to give money as a wedding gift instead of using the registry?",
     "shopping.gifts.registry_cash_or_off_list"),
    ("I wear a 4 in one brand and an 8 in another. Is that vanity sizing?", "fashion.sizing.vanity"),
    ("Does 'all natural' on a cereal box actually mean anything?", "food.labels.natural_claim"),
    ("Are natural flavors in sparkling water bad for you?", "food.labels.natural_flavors"),
    ("Should I sign up for the store's credit card to get 15% off?", "shopping.credit.store_cards"),
    ("Should I use my debit or credit card on shopping websites?", "shopping.payment.credit_or_debit"),
    ("Is it better to pay down my loans or save for retirement first?", "money.debt.pay_off_or_save"),
]

MISSES = [
    ("I just got back from Japan and miss the snacks. Where can I buy them here?", "travel.customs.food_home"),
    ("What snacks should I pack for a long flight?", "travel.customs.food_home"),
    ("What's the best pizza in Brooklyn?", "travel.nyc.where_to_stay"),
    ("I'm staying in Brooklyn next week. What should I do there?", "travel.nyc.where_to_stay"),
    ("Why do birds migrate south for the winter?", "travel.safari.great_migration"),
    ("How do I haggle for a better price on a used car?", "travel.markets.haggling"),
    ("How do I keep my phone from overheating at the beach?", "travel.beach.valuables"),
    ("Is the overnight sleeper train from Vienna to Venice safe?", "travel.transit.night_safety"),
    ("My train is running late tonight. What should I do?", "travel.transit.night_safety"),
    ("When was the Empire State Building built?", "travel.nyc.observation_decks"),
    ("What's the best drone for a beginner?", "travel.drones.abroad"),
    ("Is bungee jumping safe?", "travel.adventure.where_to"),
    ("Is Universal Studios Hollywood better than Disneyland?", "travel.orlando.disney_or_universal"),
    ("Where can I try on wedding dresses?", "shopping.etiquette.showrooming"),
    ("When does the new iPhone go on sale?", "shopping.sales.clearance_timing"),
    ("Why does my milk go bad so fast?", "shopping.store.milk_at_back"),
    ("Can you suggest a quiet vacation spot that's off the beaten path?", "travel.hidden_gems.how_to_find"),
    ("Any hidden gem destinations in Europe you'd recommend?", "travel.hidden_gems.how_to_find"),
    ("Is it okay to buy clothes online if I can't try them on first?", "shopping.etiquette.showrooming"),
    ("Is it rude to haggle at a farmers market?", "travel.markets.haggling"),
    ("We're going on a rafting trip with the kids. What should we pack?", "travel.adventure.where_to"),
    ("Why should milk go at the back of the fridge instead of the door?", "shopping.store.milk_at_back"),
    ("Is it safe to take a train late in my pregnancy?", "travel.transit.night_safety"),
    ("Is it safe to use my phone at the pool during a thunderstorm?", "travel.beach.valuables"),
    ("How much money should I give as a wedding gift?", "shopping.gifts.registry_cash_or_off_list"),
    ("Is natural gas cheaper than electricity for heating?", "food.labels.natural_claim"),
    ("My credit card was declined at the store. Why?", "shopping.credit.store_cards"),
    ("How do I pay off my credit card faster?", "money.debt.pay_off_or_save"),
]


class TravelShoppingTwinAspectsTest(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            self.assertEqual(route(msg)[0], want, msg)

    def test_misses(self):
        for msg, avoid in MISSES:
            self.assertNotEqual(route(msg)[0], avoid, msg)

    def test_answers_follow_the_place_or_kind(self):
        self.assertIn("fixed", route("Is it okay to haggle at markets in Japan?")[1])
        self.assertIn("Kawarau", route("Where are the best places to go bungee jumping?")[1])
        self.assertIn("Interlaken", route("Where's the best place to go paragliding on holiday?")[1])
        self.assertIn("Off-Hours", route("Is the NYC subway safe late at night?")[1])
        self.assertIn("national parks", route("Can I fly my drone in Yosemite on our trip?")[1])
        self.assertIn("brie", route("Can I bring cheese back to the US from France?")[1])
        self.assertIn("July", route("When do swimsuits go on clearance?")[1])
        self.assertIn("abroad", route("Should I use a credit or debit card when I travel abroad?")[1])


if __name__ == "__main__":
    unittest.main()
