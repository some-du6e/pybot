"""Second aspects of everyday cooking topics (pybot/knowledge/cooking/second_aspects.py, task #772).
Invented messages, never dev prompts: the cause, timing, care or make-ahead side of a topic, and the
near misses that must stay with the general entries."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class SecondAspectsTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def misses(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, note, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_poached_eggs(self):
        self.lands("cooking.aspect.poach_falls_apart", [
            "Every time I poach an egg the white goes everywhere. What am I doing wrong?",
            "My poached eggs come out wispy and stringy, how do I fix that?"])
        self.lands("cooking.aspect.poach_time", [
            "How many minutes should I poach eggs if I want the yolk soft?"])
        self.lands("cooking.aspect.poach_ahead", [
            "I'm making eggs Benedict for ten people. Can I poach the eggs in advance?"])
        self.misses("cooking.aspect.poach_time", ["Can my dog eat poached eggs?"])

    def test_roast_vegetables(self):
        self.lands("cooking.aspect.roast_veg_crisp", [
            "My oven roasted veggies always end up mushy. Why?",
            "How do I get my roasted Brussels sprouts really crispy?"])
        self.lands("cooking.aspect.roast_veg_time", [
            "How long does broccoli take to roast in the oven?",
            "Can I roast potatoes, carrots and zucchini together on one sheet pan?"])
        c = ask("How long should I roast cauliflower florets?")
        self.assertIn("Cauliflower", c.text)
        self.misses("cooking.aspect.roast_veg_time", [
            "How long do I roast a whole chicken with potatoes?",
            "What temperature should I roast vegetables at?"])

    def test_frosting_and_writing(self):
        self.lands("cooking.aspect.frosting_heat", [
            "It's going to be 90 degrees at the picnic. Will my buttercream melt?",
            "Why does the frosting slide off my layer cake?"])
        self.lands("cooking.aspect.cake_writing", [
            "Any tips for piping my son's name on his birthday cake?"])
        self.misses("cooking.aspect.frosting_heat", [
            "How do I make hot pink frosting?", "Can I use warm milk in my frosting?"])

    def test_grill(self):
        self.lands("cooking.aspect.grill_grates_clean", [
            "What's the best way to get the gunk off my barbecue grates?",
            "My grill grates are rusty. Can I still use them?"])
        self.lands("cooking.aspect.grill_sticking", [
            "Why does my chicken always stick to the grill?"])
        self.misses("cooking.aspect.grill_grates_clean", [
            "How do I get barbecue sauce stains out of my shirt?", "How do I clean my oven racks?"])

    def test_knives_pans_boards(self):
        self.lands("cooking.aspect.knife_dishwasher", ["Can my chef's knife go in the dishwasher?"])
        self.lands("cooking.aspect.knife_sharpen_often", ["How do I know when my knife needs sharpening?"])
        self.lands("cooking.aspect.nonstick_oven", ["Is my nonstick skillet oven safe?"])
        self.lands("cooking.aspect.nonstick_replace", ["The coating on my non-stick pan is peeling. Should I toss it?"])
        self.lands("cooking.aspect.board_separate", ["Is it okay to cut raw chicken and salad on the same board?"])
        self.lands("cooking.aspect.board_wood_clean", ["My bamboo cutting board smells like onions. How do I clean it?"])
        self.misses("cooking.aspect.board_separate", ["What are the different types of cutting boards?"])

    def test_lentils_gluten(self):
        self.lands("cooking.aspect.lentil_types", ["Should I use red or green lentils for soup?"])
        self.lands("cooking.aspect.lentil_soak", ["Do lentils need soaking before I cook them?"])
        self.lands("cooking.aspect.soy_sauce_gluten", ["Does soy sauce have gluten in it?"])
        self.lands("cooking.aspect.xanthan", ["How much xanthan gum do I add to gluten-free bread?"])
        self.lands("cooking.aspect.gf_crumbly", ["My gluten free cake always falls apart when I slice it."])
        self.misses("cooking.aspect.lentil_types", ["What grain should I serve with my lentils?"])

    def test_meals_and_hosting(self):
        self.lands("cooking.aspect.make_ahead_bake", ["Can I assemble a lasagna the night before and bake it later?"])
        self.lands("cooking.aspect.party_quantities", [
            "How much food should I make for 25 guests at a graduation party?",
            "We're hosting a potluck. How much food per person should we plan?"])
        self.lands("cooking.aspect.pot_roast_appliance", ["How long does a pot roast take in the slow cooker?"])
        self.lands("cooking.aspect.braise_tough", ["My brisket came out chewy even though it braised for hours. Why?"])
        self.lands("cooking.aspect.soup_simmer_time", ["How long do I need to simmer homemade chicken broth?"])
        self.lands("cooking.aspect.soup_freeze", ["Can I freeze my chicken soup with the noodles already in it?"])
        self.lands("cooking.aspect.rotisserie_dinner", ["I picked up a rotisserie chicken. What can I turn it into?"])
        self.lands("cooking.aspect.protein_breakfast", ["I'm sick of eggs. Any high protein breakfast ideas?"])
        self.lands("cooking.aspect.cake_egg_count", ["What happens if I put an extra egg in my cake batter?"])
        self.misses("cooking.aspect.party_quantities", ["How much food do people waste every year?"])
        self.misses("cooking.aspect.soup_simmer_time", ["How long does chicken soup last in the fridge?"])

    def test_cooking_shows(self):
        self.lands("cooking.aspect.show_audition", ["How do you apply to be on MasterChef?"])
        self.lands("cooking.aspect.show_scripted", ["Is Chopped scripted or is it real?"])
        self.misses("cooking.aspect.show_audition", [
            "Who are the contestants on MasterChef this season?", "What cooking shows are on TV tonight?"])


if __name__ == "__main__":
    unittest.main()
