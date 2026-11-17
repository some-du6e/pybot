"""Cooking for someone with a diet or an allergy (pybot/knowledge/cooking/diets.py; task #152), and the
asks about the same words that must stay with other entries: symptoms, the diet itself, swaps, kosher
salt, pets. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class CookingDietsTest(unittest.TestCase):
    def lands(self, eid, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, eid, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def test_guests_with_a_diet(self):
        self.lands("cooking.diet.nut_allergy", [
            "My niece has a peanut allergy and is staying with us. What meals can I make?",
            "One of the kids coming for lunch is allergic to tree nuts. What should I serve?"])
        self.lands("cooking.diet.egg_allergy", [
            "My roommate is allergic to eggs. What can I cook for dinner?"])
        self.lands("cooking.diet.dairy_free", [
            "My husband is lactose intolerant. Any dinner ideas?",
            "I'm hosting brunch and a friend has a dairy allergy. What should I make?"])
        self.lands("cooking.diet.celiac", [
            "My coworker has celiac disease and is coming to our potluck. What dish should I bring?"])
        self.lands("cooking.diet.keto", [
            "My dad is doing keto. What can I cook for him this weekend?"])
        self.lands("cooking.diet.diabetic", [
            "My grandmother is diabetic and is coming over for dinner. What should I make?"])
        self.lands("cooking.diet.kosher", [
            "Our new neighbors keep kosher. What could I make if I invite them for dinner?"])
        self.lands("cooking.diet.halal", [
            "A friend who eats halal is coming over for dinner. What should I cook?"])
        self.lands("cooking.diet.shellfish_allergy", [
            "My partner is allergic to shellfish. What can I make for our date night dinner?"])
        self.lands("cooking.diet.pescatarian", [
            "My sister is pescatarian and is coming for dinner. What should I make?"])
        self.lands("cooking.diet.mixed_needs", [
            "I'm hosting a dinner party and several guests have food allergies. How do I plan the menu?"])

    def test_gluten_free_baking(self):
        self.lands("cooking.diet.gluten_free_baking", [
            "Can I make banana bread for my nephew who has celiac disease?",
            "What's the best flour for gluten-free muffins?",
            "I want to bake a cake without gluten for my mom. Do I need a special recipe?",
            "My friend is gluten intolerant. Can I still make pancakes for her?"])
        self.assertTrue(ask("Do I need a special flour for gluten-free pancakes?").text.startswith("Yes,"))
        self.assertTrue(ask("How do I make gluten-free sugar cookies?").text.startswith("Regular flour"))

    def test_answers_name_dishes_first(self):
        text = ask("My niece has a peanut allergy and is staying with us. What meals can I make?").text
        self.assertTrue(text.startswith("Plenty of meals are naturally nut-free"), text)
        self.assertIn("pork", ask("Our new neighbors keep kosher. What could I make for dinner?").text)

    def test_near_misses(self):
        for m in ("What are the symptoms of a peanut allergy?",
                  "Is the keto diet good for losing weight?",
                  "Can I use kosher salt instead of table salt?",
                  "My dog has a food allergy. What should I feed him?",
                  "I'm allergic to eggs. What can I use instead of eggs in a cake?",
                  "I'm lactose intolerant. Which milk alternative is best in coffee?",
                  "How do I know if I have celiac disease?",
                  "Where can I buy halal meat near me?",
                  "Is gluten-free bread healthier than regular bread?",
                  "Where can I buy gluten-free bread?",
                  "My son's school is nut free. What can I pack for his lunch?"):
            c = ask(m)
            self.assertFalse((c.note or "").startswith("cooking.diet."), "%r -> %s" % (m, c.note))


if __name__ == "__main__":
    unittest.main()
