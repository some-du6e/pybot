"""Third aspects of everyday cooking topics (pybot/knowledge/cooking/third_aspects.py and the legume rows of
techniques.PAIRINGS, task #772). Invented messages, never dev prompts, and the near misses that must stay with
the general entries."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class ThirdAspectsTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def misses(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, note, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_gluten_status(self):
        self.lands("cooking.third.gluten_status", [
            "Is oatmeal gluten free? My sister was just diagnosed with celiac.",
            "Does barley have gluten in it?",
            "Is polenta gluten-free?"])
        self.assertIn("certified gluten-free", ask("Are rolled oats gluten free?").text)
        self.assertTrue(ask("Does bulgur contain gluten?").text.startswith("No"))
        self.misses("cooking.third.gluten_status", [
            "Is soy sauce gluten free?",
            "My gluten-free bread is always dense and crumbly. Is there something I can add?"])

    def test_flour_swaps(self):
        self.lands("cooking.third.alt_flour_swap", [
            "Could I use oat flour in my pancakes in place of white flour?",
            "Can almond meal replace regular flour in brownies?"])
        self.assertIn("1/4 cup", ask("Can I sub coconut flour for regular flour in banana bread?").text)

    def test_pans_and_frying(self):
        self.lands("cooking.third.stainless_sticking", [
            "Why do my eggs always get stuck to my stainless steel skillet?"])
        self.lands("cooking.third.fried_crisp", [
            "My fried fish goes soggy a few minutes after it comes out of the pot. What am I doing wrong?"])
        self.lands("cooking.third.buttermilk_soak", [
            "Do I really need to marinate chicken thighs in buttermilk before I fry them?"])
        self.misses("cooking.third.fried_crisp", ["How do I reheat fried chicken so it stays crispy?"])
        self.misses("cooking.third.buttermilk_soak", ["I have no buttermilk for my biscuits. What can I use instead?"])

    def test_tools(self):
        self.lands("cooking.third.knife_storage", ["Is a magnetic strip a good way to store my chef's knife?"])
        self.lands("cooking.third.brush_material", ["Should I buy a silicone basting brush or a bristle one?"])
        self.lands("cooking.third.board_smell", ["My chopping board smells like onions even after washing. Help?"])
        self.misses("cooking.third.knife_storage", ["How often should I sharpen my kitchen knives?"])

    def test_shows(self):
        self.lands("cooking.third.food_documentaries", ["Can you recommend a documentary about chefs or restaurants?"])
        self.lands("cooking.third.travel_food_shows", [
            "Any TV series where the host travels around the world eating street food?"])
        self.misses("cooking.third.food_documentaries", ["What's a good nature documentary to watch with my kids?"])

    def test_diets_and_occasions(self):
        self.lands("cooking.third.dairy_free_dessert", [
            "My nephew has a milk allergy. What sweet treat could I bake for his party?"])
        self.lands("cooking.third.baking_sweeteners", ["Which sugar substitute works best in cookies for keto?"])
        self.lands("cooking.third.pot_roast_cut", ["Which cut of meat should I buy for a pot roast?"])
        self.lands("cooking.third.make_ahead_dessert", [
            "We're hosting a dinner party Friday. Which desserts can I prepare the day before?"])
        self.lands("cooking.third.special_breakfast", [
            "I want to surprise my husband with breakfast in bed on Father's Day. What should I make?"])
        self.lands("cooking.third.cheap_cuts", ["How do I cook tough cuts of beef so they come out tender?"])
        self.lands("cooking.third.recipe_cards", [
            "My mom's old recipe cards are stained and falling apart. How can I preserve them?"])

    def test_spice_pairings(self):
        c = ask("Which spices go well with red lentils?")
        self.assertEqual(c.note, "cooking.tech.spice_pairings")
        self.assertIn("cumin", c.text)
        self.assertIn("green beans", ask("What seasonings go well with green beans?").text)


if __name__ == "__main__":
    unittest.main()
