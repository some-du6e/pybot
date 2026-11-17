"""Cooking item x aspect asks (modules/cook_items.py, tables in pybot/knowledge/cooking/items_*.py; task
#110) in the ways people ask them, and near misses that must stay off them. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class CookItemsTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual((c.module, c.note), ("cook_items", note), "%r -> %s %s: %s" % (m, c.module, c.note,
                                                                                            c.text[:80]))

    def avoids(self, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.module, "cook_items", "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_time_by_method(self):
        self.lands("chicken_thighs.time", ["How long do bone-in chicken thighs take in the oven?",
                                           "We're doing chicken thighs on the grill tonight. How long per side?"])
        self.lands("salmon.time", ["How long should salmon go in the air fryer?",
                                   "I bought some salmon fillets. How long do I bake them?"])
        self.lands("eggs.time", ["How many minutes for jammy soft boiled eggs?",
                                 "How long do I poach an egg?"])
        self.lands("potatoes.time", ["How long do baked potatoes take at 400?"])
        self.lands("chili.time", ["My chili is in the slow cooker. How long should it go on low?"])
        self.lands("whole_chicken.time", ["How long does it take to roast a whole chicken?"])
        self.assertIn("Grill", ask("How long does salmon take on the grill?").text)
        self.assertIn("air-fry", ask("How long should I cook chicken breasts in the air fryer?").text.lower())

    def test_done(self):
        self.lands("salmon.done", ["We're having salmon. How can I tell when it's cooked through?"])
        self.lands("banana_bread.done", ["How do you know when banana bread is done baking?"])
        self.lands("pork_chops.done", ["I'm frying pork chops. How do I know they're done?"])
        self.lands("shrimp.done", ["How can I tell if shrimp is cooked?"])

    def test_what_to_use(self):
        self.lands("lasagna.use", ["Making a lasagna for my in-laws this weekend. Which cheeses go in it?"])
        self.lands("fried_chicken.use", ["What oil is best for frying chicken?"])
        self.lands("potatoes.use", ["Which potatoes are best for roasting?"])
        self.lands("stew.use", ["What cut of beef should I buy for stew?"])
        self.lands("pizza.use", ["What cheese should I put on homemade pizza?"])
        self.lands("risotto.use", ["What kind of rice do you use for risotto?"])

    def test_storing_and_freezing(self):
        self.lands("avocado.store", ["How do I stop half an avocado going brown?"])
        self.lands("bananas.store", ["How should I store bananas so they don't ripen too fast?"])
        self.lands("tomatoes.store", ["Should tomatoes go in the fridge?"])
        self.lands("chili.freeze", ["I made way too much chili. Can I freeze it?"])
        self.lands("cookies.freeze", ["Can you freeze cookie dough?"])
        self.lands("butter.store", ["Is it okay to leave butter out on the counter?"])
        self.lands("bread.store", ["What's the best way to store homemade bread?"])

    def test_ripe_bad_texture(self):
        self.lands("avocado.ripe", ["How can you tell when an avocado is ripe?"])
        self.lands("ground_beef.bad", ["How can I tell if ground beef has gone bad?"])
        self.lands("rice.texture", ["Why does my rice always turn out mushy?"])
        self.lands("cookies.texture", ["How do I make my cookies chewy instead of crunchy?"])
        self.lands("chicken_wings.texture", ["How do I get crispy wings without frying them?"])
        self.lands("chili.thicken", ["My chili is too watery. How do I thicken it?"])

    def test_near_misses(self):
        self.avoids(["How do I clear the cookies in my browser?",
                     "We're flying to Turkey in May. How long should we stay in Istanbul?",
                     "Can my dog eat cooked chicken?",
                     "How long does it take to thaw a frozen turkey?",
                     "How long should I marinate steak?",
                     "Is it safe to give my baby mashed banana?",
                     "My tomato plants are wilting. How do I keep them alive?",
                     "What's the best way to make a pie chart in Excel?",
                     "How long does an Apple Watch battery last?",
                     "I want a salmon pink dress for the wedding. What shoes go with it?",
                     "My chickens stopped laying eggs. Why?"])


if __name__ == "__main__":
    unittest.main()
