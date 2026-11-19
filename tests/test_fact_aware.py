"""Answers that use the fact the user puts in front of the ask (task #941): a nut allergy before a
bake or a party, lactose intolerance before breakfast or coffee, a gluten-free guest, diabetes
before dessert, a cat or dog before plants (pybot/knowledge/cooking/allergy_treats.py,
pybot/knowledge/pets/plant_safety.py). Invented messages, plus near misses that keep their entries."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class FactAwareTest(unittest.TestCase):
    def lands(self, eid, messages, says=None):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, eid, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))
            if says:
                self.assertIn(says, c.text, m)

    def test_nut_allergy_bakes_and_parties(self):
        self.lands("cooking.allergy.nut_free_bakes", [
            "My nephew is allergic to tree nuts and I'm making brownies for his scout troop.",
            "Our daughter has a severe peanut allergy, what cupcakes could I bake for her class?"])
        self.lands("cooking.allergy.nut_free_bakes", [
            "My son has a peanut allergy and wants muffins for breakfast, any ideas?"], says="your son")
        self.lands("cooking.allergy.nut_free_chocolate", [
            "What brand of chocolate is safe for a kid with a nut allergy?"], says="Enjoy Life")
        self.lands("cooking.allergy.nut_free_party", [
            "Throwing a playdate for five kids and one has a peanut allergy. What snacks should I serve?"])

    def test_dairy_gluten_and_diabetes(self):
        self.lands("cooking.allergy.dairy_free_breakfast", [
            "My husband just found out he's lactose intolerant. What can he have in the morning for breakfast?"])
        self.lands("cooking.allergy.dairy_free_coffee", [
            "I've cut out dairy, so what's a good milk for my morning latte?"], says="oat milk")
        self.lands("cooking.allergy.gluten_free_dinner", [
            "My girlfriend is gluten intolerant and I want to cook her a nice dinner. What should I make?"])
        self.lands("cooking.allergy.diabetic_dessert", [
            "My grandma has diabetes but loves something sweet after dinner. What dessert can I make her?"])

    def test_pets_and_plants(self):
        self.lands("pets.plants.safe_picks", [
            "We're getting a puppy soon. Which indoor plants won't hurt him?",
            "Our two cats nibble everything. What houseplants can we keep?"])
        self.lands("pets.plants.safe_picks", ["Buying flowers for my sister who has three cats. What should I get?"],
                   says="lilies")

    def test_near_misses_keep_their_entries(self):
        for m in ["My cat keeps chewing on my plants, how do I stop her?",
                  "My dog ate a leaf off my peace lily, should I call the vet?",
                  "My friend with a peanut allergy just ate a cookie and her lips are swelling. What do I do?",
                  "I'm hosting brunch and a guest is allergic to dairy. What should I make?",
                  "Which chocolate chips are best for cookies?"]:
            self.assertFalse(ask(m).note.startswith(("cooking.allergy.", "pets.plants.")), m)


if __name__ == "__main__":
    unittest.main()
