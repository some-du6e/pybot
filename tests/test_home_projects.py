"""Decorating, improvement, energy and household asks (pybot/knowledge/home/furnishing.py, improvements.py,
eco_living.py, household.py; task #49) in the ways people ask them, and near misses from art class, color
theory, fashion, travel, cooking, games, work and cars that must stay off them. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeProjectsTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefixes, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "knowledge" and (c.note or "").startswith(prefixes)
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_decorating(self):
        self.lands("home.furnish.modern_look", ["Our living room looks so dated. How can I make it more modern?"])
        self.lands("home.furnish.throw_pillows", ["How many throw pillows should go on a sectional, and how do I mix them?"])
        self.lands("home.furnish.arrange_furniture", ["We just moved and I can't figure out the furniture layout in our living room. Any advice?"])
        self.lands("home.furnish.reading_nook", ["I'd love a cozy reading nook under the stairs in our house. How do I set one up?"])
        self.lands("home.furnish.bedroom_colors", ["What's the best paint color for a bedroom if I want it to feel calm?"])
        self.lands("home.furnish.kids_room", ["My daughter's room needs a makeover. Any ideas?"])
        self.lands("home.furnish.tv_mount", ["We're mounting our TV in the living room. What height should it be?"])
        self.lands("home.furnish.fall_decor", ["I want to decorate for autumn without spending much. Any ideas?"])
        self.lands("home.furnish.christmas_decor", ["This is our first Christmas in the new house. How should we decorate for Christmas?"])
        self.lands("home.furnish.outdoor_lighting", ["What kind of patio lighting looks nice in the evening?"])
        self.lands("home.furnish.brighten_room", ["Our basement apartment is so dark. How can I make it feel brighter?"])

    def test_sizes(self):
        self.lands("home.furnish.coffee_table_size", ["How big should a coffee table be for an 84-inch sofa?"])
        self.lands("home.furnish.dining_table_size", ["What size dining table seats six people comfortably?"])

    def test_improvements(self):
        self.lands("home.improve.paint_quantity", ["How many gallons of paint does a small bedroom take?"])
        self.lands("home.improve.paint_wet_rooms", ["Which paint finish works best in a steamy bathroom?"])
        self.lands("home.improve.paint_dry_rooms", ["What kind of paint finish is best for a bedroom?"])
        self.lands("home.improve.exterior_paint", ["What's the best weather for painting the outside of my house?"])
        self.lands("home.improve.laminate_diy", ["Is it hard to lay vinyl plank flooring yourself?"])
        self.lands("home.improve.tile_diy", ["Can a beginner tile a kitchen backsplash?"])
        self.lands("home.improve.hang_shelves", ["How do I mount floating shelves on drywall?"])
        self.lands("home.improve.remodel_cost", ["Roughly how much does a kitchen renovation cost?"])
        self.lands("home.improve.remodel_start", ["We want to redo our bathroom. What's the first step?"])
        self.lands("home.improve.bathroom_refresh", ["How can I spruce up my bathroom on a small budget?"])
        self.lands("home.improve.wallpaper_idea", ["Is wallpaper a good idea for a living room accent wall?"])
        self.lands("home.improve.wallpaper_remove", ["What's the easiest way to remove old wallpaper?"])
        self.lands("home.improve.front_door", ["Is a fiberglass or wood front door better?"])

    def test_energy_and_air(self):
        self.lands("home.green.eco_friendly", ["How can our family live more sustainably at home?",
                                               "I want to make my house more eco-friendly. What can I do?"])
        self.lands("home.eco.indoor_air", ["The air in my apartment feels stuffy. How do I improve it?"])
        self.lands("home.eco.insulation_worth", ["Do I need more insulation in my attic?"])
        self.lands("home.eco.energy_audit", ["What happens during a home energy assessment?"])
        self.lands("home.eco.dehumidifier_need", ["Would a dehumidifier help my damp basement?"])
        self.lands("home.eco.dishwasher_features", ["What should I look for when buying a dishwasher?"])
        self.lands("home.eco.tankless", ["Is a tankless water heater worth it?"])

    def test_household(self):
        self.lands("home.own.insurance", ["What does home insurance usually cover?"])
        self.lands("home.own.rent_out_room", ["We want to rent out our spare room. What should we think about?"])
        self.lands("home.own.pool", ["Is putting in a pool in the backyard worth it?"])
        self.lands("home.own.fireplace", ["We've never used a wood stove before. How do we use it safely?"])
        self.lands("home.clean.oven_natural", ["What's the best way to clean a greasy oven with baking soda?"])
        self.lands("home.clean.where_to_start", ["Guests are coming this weekend and the house is a mess. Where do I start cleaning?"])
        self.lands("home.declutter.downsize_self", ["We're moving to a smaller apartment. How do we decide what stuff to keep?"])
        self.lands("home.yard.deck_care", ["How often should I stain my wood deck to protect it?"])
        self.lands("home.odor.musty_closet", ["Our hall closet has a musty smell. How do I fix it?"])
        self.lands("home.clean.wood_floors", ["We had new hardwood floors installed last week. How should we clean them?"])

    def test_near_misses(self):
        self.avoids(("home.furnish.", "home.improve.", "home.eco.", "home.own."), [
            "I'm painting a picture of my bedroom for art class. What colors should I use?",
            "I'm learning about color theory in school. What colors are complementary?",
            "I'm getting into painting as a hobby. What type of paint should I start with?",
            "I'm learning to paint with watercolors. How much paint should I use?",
            "I'm learning about modern art. Who are some famous modern artists?",
            "I'm trying to be more sustainable with my fashion choices. Any tips?",
            "How can I reduce my carbon footprint when I travel?",
            "I'm trying to improve the air quality in my car. Any tips?",
            "I'm going on a ski trip. Do I need insulated boots?",
            "Can I put wooden spoons in the dishwasher?",
            "I'm going to a pool party. What should I bring?",
            "I want to learn to play pool. Any tips?",
            "I'm decorating cookies for Christmas. Any ideas?",
            "I'm buying a new TV. What size should I get?",
            "I'm painting my nails. What colors are popular this fall?"])
        self.avoids(("home.clean.where_to_start", "home.clean.oven_natural", "home.declutter.downsize_self",
                     "home.yard.deck_care", "home.odor.musty_closet"), [
            "How do I roast vegetables in the oven?",
            "I'm deep cleaning my car. Where should I start?",
            "My company is downsizing. How do I prepare for layoffs?",
            "My presentation deck needs cleaning up. Any tips?",
            "My gym bag smells musty. What should I do?"])
        self.avoids(("travel.",), ["I'm cleaning my house for the holidays. Where should I start?"])
        self.avoids(("shopping.trip.",), ["I'm planning a garage sale. How do I prepare?"])
        self.avoids(("education.",), ["I'm planning to create a reading nook in my house. Any ideas?"])


if __name__ == "__main__":
    unittest.main()
