"""Narrow home asks (pybot/knowledge/home/narrow_asks.py, task #588) in ways people ask them, and near misses
that must stay on their own entries. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeNarrowAsksTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.note, entry, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_closets_and_clothes(self):
        self.lands("home.organize.small_closet", [
            "Our bedroom closet is really small and we both use it. How do we fit everything?",
            "We share a small closet. Any tips to make room for both of us?"])
        self.lands("home.organize.clothes_no_closet", [
            "I live in a dorm with no closet. Where do I put my clothes?",
            "My new flat has no wardrobe and my clothes are piled up everywhere. What can I do?"])
        self.avoids("home.organize.small_closet", ["How do I organize my linen closet?"])

    def test_art_height(self):
        self.lands("home.decor.art_height", [
            "How high above the sofa should a painting go?",
            "We got a framed poster for the hallway. What height should we hang it at?",
            "How high should I hang a mirror above my dresser?"])
        self.avoids("home.decor.art_height", ["How high should I hang my curtains?",
                                              "How high should I mount my TV on the wall?"])

    def test_paint_lap_marks(self):
        self.lands("home.paint.lap_marks", [
            "Why can I see roller marks on my wall after the paint dried?",
            "There are stripes on the living room wall where the roller overlapped. How do I fix that?"])
        self.avoids("home.paint.lap_marks", ["How do I clean streaks off my windows?",
                                             "My stainless fridge has streaks after cleaning it."])

    def test_outdoor_cushions(self):
        self.lands("home.furniture.outdoor_cushions", [
            "How do I keep my outdoor cushions from getting moldy?",
            "Our deck cushions are always wet after a storm. Where should we store them?"])
        self.avoids("home.furniture.outdoor_cushions", ["My couch cushions are flat. How do I fluff them up?"])

    def test_water_heater_check(self):
        self.lands("home.plumbing.water_heater_check", [
            "How do I know if my water heater is safe?",
            "What should I check on an old water heater?"])
        self.avoids("home.plumbing.water_heater_check", ["What temperature should my water heater be set to?"])

    def test_bathroom_moisture(self):
        self.lands("home.mold.bathroom_moisture", [
            "My bathroom has no window and it is always humid. What can I do?",
            "The bathroom gets so steamy after a shower that the paint is peeling. How do I stop it?"])
        self.avoids("home.mold.bathroom_moisture", ["Why does my bathroom mirror fog up?",
                                                    "How do I steam clean my shower tiles?"])

    def test_christmas_small_space(self):
        self.lands("home.furnish.christmas_small_space", [
            "I live in a tiny studio. How can I make it festive for Christmas?",
            "How do I decorate a small apartment for Christmas without it feeling cramped?"])
        self.avoids("home.furnish.christmas_small_space", ["What should I cook for Christmas dinner in my tiny kitchen?"])

    def test_replace_for_efficiency(self):
        c = ask("Is it worth upgrading my old washing machine to save on energy?")
        self.assertEqual(c.note, "home.appliance.replace_for_efficiency")
        self.assertIn("washer", c.text)
        c = ask("Our freezer is 20 years old. Would a new one lower my electric bill?")
        self.assertEqual(c.note, "home.appliance.replace_for_efficiency")
        self.assertIn("freezer", c.text)
        self.avoids("home.appliance.replace_for_efficiency", ["My dryer broke. Is it worth fixing or should I replace it?"])

    def test_tile_diy_cost(self):
        self.lands("home.improve.tile_diy_cost", [
            "Would I really save money tiling the kitchen backsplash myself?"])

    def test_more_aspects(self):
        for entry, msg in [
                ("home.furniture.outdoor_materials_weather", "We live near the coast. Does wicker or aluminum patio furniture last longer?"),
                ("home.furniture.rusty_metal", "Our wrought iron garden bench has rust spots. How do I fix it?"),
                ("home.decor.art_size", "How big should a painting be over a queen bed?"),
                ("home.paint.cutting_in", "How do I get clean lines painting along the ceiling without tape?"),
                ("home.improve.leave_to_a_pro", "What jobs around the house should I leave to a pro?"),
                ("home.window.privacy", "Our living room faces the street. What window shades give privacy but let light in?"),
                ("home.appliance.fridge_styles", "Should we get a side by side or a top freezer refrigerator?"),
                ("home.appliance.fridge_size", "How many cubic feet should a fridge be for two people?"),
                ("home.appliance.dishwasher_film", "Why are my wine glasses coming out of the dishwasher cloudy?"),
                ("home.hazard.lead_water", "Our house is from 1950. Could there be lead in the pipes?"),
                ("home.electrical.flickering_lights", "The bulbs in our hallway keep flickering. What causes that?"),
                ("home.mattress.back_pain", "Which mattress should I buy for my bad back?"),
                ("home.clean.granite", "How do I take care of my granite countertops?"),
                ("home.garden.long_blooming", "Which perennials keep blooming the longest?"),
                ("home.clean.paper_towel_swap", "I want to stop buying paper towels. What should I use?")]:
            self.lands(entry, [msg])
        c = ask("My dishwasher leaves a cloudy film on the plates.")
        self.assertNotIn("enjoy", c.text)
        self.avoids("home.hazard.lead_water", ["Can not drinking enough water lead to headaches?"])
        self.avoids("home.appliance.dishwasher_film", ["My glasses keep getting foggy when I wear a mask."])
        self.avoids("home.furniture.outdoor_materials_weather", ["Which is better for a kitchen table, wood or metal?"])
        self.avoids("home.mattress.back_pain", ["My lower back hurts when I get out of bed. What stretches help?"])

    def test_roommates_and_dim_rooms(self):
        self.lands("home.clean.roommate_chores", [
            "My flatmates never do the dishes. How do we share the cleaning fairly?"])
        self.avoids("home.clean.roommate_chores", ["How should my roommate and I split the rent?"])
        self.lands("home.furnish.dim_at_night", [
            "Our bedroom is so dim in the evenings with just the ceiling light. How can we brighten it?"])
        self.avoids("home.furnish.dim_at_night", ["What night light is best for a baby's room?"])

    def test_context_fixes(self):
        self.lands("home.garden.shade", ["Our yard only gets two or three hours of sunlight. What can I grow?"])
        self.avoids("home.garden.shade", ["My garden gets 8 hours of sun. What should I plant?"])
        self.lands("home.safety.fire_extinguisher", ["We got a fire extinguisher. How do we use it if there is a fire?"])
        self.lands("home.furniture.outdoor_care", ["What's the best way to clean patio furniture?"])
        self.lands("pets.cats.scratching_furniture", ["My kitten keeps scratching the side of my leather armchair."])
        self.lands("home.space.photo_library", [
            "I have thousands of photos on my phone. How do I organize them without spending hours?"])


if __name__ == "__main__":
    unittest.main()
