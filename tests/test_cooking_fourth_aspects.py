"""Fourth aspects of everyday cooking topics (pybot/knowledge/cooking/fourth_aspects.py and the disposal phrases in
cooking/frying.py, task #972). Invented messages, never dev
prompts, and the near misses that must stay with the general entries."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class FourthAspectsTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def misses(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, note, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_knife_skills(self):
        self.lands("cooking.fourth.knife_skills", [
            "Which knife skills should a new cook practice first?",
            "I'm hopeless in the kitchen. What are the basic knife cuts I should know?"])
        self.misses("cooking.fourth.knife_skills", ["How often should I sharpen my chef's knife?",
                                                    "Where can I take a knife skills class near me?"])

    def test_slow_cooker(self):
        self.lands("cooking.fourth.slow_cooker_ahead", [
            "Any crockpot dinners I can prep the night before a busy day?",
            "What are some good slow cooker freezer meals?"])
        self.lands("cooking.fourth.slow_cooker_frozen", [
            "Can frozen chicken go straight into the crock pot?",
            "Do I have to thaw a roast before it goes in the slow cooker?"])
        self.assertIn("pressure cooker", ask("Can I cook a frozen roast in my slow cooker?").text)
        self.misses("cooking.fourth.slow_cooker_ahead", ["How long do chicken breasts take in a slow cooker?"])

    def test_pot_roast(self):
        self.lands("cooking.fourth.pot_roast_veg", [
            "When do the potatoes and carrots go into a pot roast?",
            "My pot roast vegetables always turn to mush. When should I add them?"])
        self.lands("cooking.fourth.pot_roast_gravy", [
            "My pot roast juices are too thin. How do I turn them into gravy?",
            "How do I thicken the gravy for a chuck roast?"])
        self.misses("cooking.fourth.pot_roast_gravy", ["How do I make turkey gravy?"])
        self.misses("cooking.fourth.pot_roast_veg", ["What sides go well with pot roast?"])

    def test_grill_and_boards(self):
        self.lands("cooking.fourth.charcoal_heat", [
            "How do I keep my charcoal grill at a steady temperature?",
            "What do the vents on a kettle grill do?"])
        self.misses("cooking.fourth.charcoal_heat", ["How do I light a charcoal grill without lighter fluid?",
                                                     "Should I buy a gas grill or a charcoal one?"])
        self.lands("cooking.fourth.board_materials", [
            "Is it okay to chop vegetables on a marble cutting board?",
            "Thinking about getting a bamboo chopping board. Good idea?"])
        self.assertIn("dull", ask("Should I use a glass cutting board?").text)
        self.lands("cooking.fourth.board_sliding", ["How do I keep my cutting board from slipping when I chop?"])
        self.misses("cooking.fourth.board_materials", ["How do I clean a bamboo cutting board?"])

    def test_lentils_gluten_free_soup(self):
        self.lands("cooking.fourth.lentils_rice", ["How do you make mujadara?",
                                                   "Can rice and lentils be cooked in the same pot?"])
        self.misses("cooking.fourth.lentils_rice", ["Are rice and lentils a complete protein?"])
        self.lands("cooking.fourth.gf_gravy", ["How can I thicken gravy for my celiac nephew?"])
        self.lands("cooking.fourth.gf_appetizers", ["Any easy gluten-free finger foods I can bring to a party?"])
        self.misses("cooking.fourth.gf_appetizers", ["What's a good gluten-free dinner for a friend?"])
        self.lands("cooking.fourth.herb_timing", ["Should fresh basil go in at the start or at the end of a sauce?",
                                                  "When do I put the bay leaves in my stew?"])
        self.misses("cooking.fourth.herb_timing", ["What herbs go well with lamb?"])
        self.lands("cooking.fourth.bland_soup", ["My vegetable soup tastes so bland. What can I add?"])
        self.misses("cooking.fourth.bland_soup", ["My soup is way too salty. How do I fix it?"])

    def test_frying(self):
        self.lands("cooking.fourth.fry_oil_temp", ["What temperature should my oil be for frying wings?",
                                                   "How hot does the oil need to be for donuts?"])
        self.assertIn("twice", ask("How hot should the oil be for homemade french fries?").text)
        self.misses("cooking.fourth.fry_oil_temp", ["What temperature should fried chicken be inside?"])
        self.assertIn("sink", ask("What's the right way to throw out old frying oil?").text)
        self.misses("cooking.fry.reuse_oil", ["Which oil should I use to fry chicken wings?"])

    def test_tools_eggs_measures(self):
        self.lands("cooking.fourth.blender_batter", ["Will a blender work instead of a mixer for muffin batter?"])
        self.misses("cooking.fourth.blender_batter", ["Can I make a smoothie in my blender?"])
        self.lands("cooking.fourth.clean_pastry_brush", ["What's the best way to wash a silicone basting brush?"])
        self.lands("cooking.fourth.microwave_poach", ["Is there a way to poach eggs in the microwave?"])
        self.misses("cooking.fourth.microwave_poach", ["What's the best way to poach an egg?"])
        self.lands("cooking.fourth.old_measures", [
            "My nana's handwritten recipes use teacups of flour. How do I convert them?"])
        self.misses("cooking.fourth.old_measures", ["How many grams are in a cup of flour?"])
        self.lands("cooking.fourth.beef_tenderloin", ["Any tips for roasting a whole beef tenderloin for Christmas?"])
        self.misses("cooking.fourth.beef_tenderloin", ["How long do I roast a pork tenderloin?"])

    def test_where_show(self):
        self.assertIn("Netflix", ask("Where do I stream the Great British Bake Off?").text)
        self.assertIn("Peacock", ask("Which app has Top Chef?").text)
        self.misses("cooking.fourth.where_show", ["What are some popular cooking shows?",
                                                  "Where can I find chopped tomatoes in the store?"])


if __name__ == "__main__":
    unittest.main()
