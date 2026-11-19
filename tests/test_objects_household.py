"""Household objects and home simple machines (pybot/knowledge/school/objects_household.py, task #789).

Messages are invented; near misses from other areas must keep their own answers."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HouseholdObjectsTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            self.assertFalse((c.note or "").startswith(prefix), "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_tools(self):
        self.lands("school.objects.allen_key", [
            "My new bookshelf came with an Allen wrench. What is it for?",
            "What's a hex key used for?"])
        self.lands("school.objects.spirit_level", [
            "What is a level used for?",
            "My dad's toolbox has a long bar with a bubble in a tube. What is that thing?"])
        self.lands("school.objects.stud_finder", [
            "We just bought our first home. What does a stud finder do?"])
        self.lands("school.objects.stud_without_finder", ["Is there a way to find studs without a stud finder?"])
        self.lands("school.objects.hammer_thumb", ["How do I hold a nail so I avoid smashing my fingers with the hammer?"])

    def test_kitchen(self):
        self.lands("school.objects.toaster_smell", ["Why does my new toaster stink like plastic?"])
        self.lands("school.objects.toaster_bagel", ["What is the bagel setting on a toaster for?"])
        self.lands("school.objects.toaster_uneven", ["Why is my toast darker on one side than the other in my toaster?"])
        self.lands("school.objects.toaster_lever", ["The lever on my toaster keeps popping up. Is it broken?"])
        self.lands("school.objects.toaster_clean", ["What's the best way to get crumbs out of a toaster?"])
        self.lands("school.objects.microwave_plastic", ["Can I microwave leftovers in a takeout container?"])
        self.lands("school.objects.foil_sides", ["Does it matter which side of the foil touches the food?"])

    def test_school_supplies(self):
        self.lands("school.objects.eraser_how", ["How do erasers actually remove pencil?"])
        self.lands("school.objects.mechanical_pencil", ["Is a mechanical pencil better than a wooden one for school?"])
        self.lands("school.objects.pencil_hexagon", ["Why are most pencils hexagonal?"])
        self.lands("school.inventors.pencil", ["When were pencils invented?"])
        self.lands("school.inventors.clock", ["Who made the first clock?"])
        self.lands("school.time.units_origin", ["Where did hours, minutes and seconds come from?"])

    def test_machines(self):
        self.lands("school.machines.wedge_examples", ["Can you give me some examples of wedges around the house?"])
        self.lands("school.machines.ramp_easier", ["Why does a ramp make it easier to move a heavy box into a van?"])
        self.lands("school.machines.seesaw", ["Why does a seesaw balance when the heavier kid sits closer to the middle?"])
        self.lands("school.machines.long_wrench", ["Why is it easier to loosen a stuck bolt with a long wrench?"])
        self.lands("school.machines.project_ideas", ["What simple machine could my daughter build for the science fair?"])

    def test_near_misses(self):
        self.avoids("school.machines.wedge", ["Which wedge heels are comfortable for a wedding?",
                                              "How do I hit a sand wedge out of a bunker?"])
        self.avoids("school.objects.toaster", ["How do I clean the inside of my toaster oven?"])
        self.avoids("school.objects.spirit_level", ["What level of education do I need to be a pilot?"])
        self.avoids("school.objects.hammer_thumb", ["I hit my thumb with a hammer and it's swollen. What should I do?"])
        self.avoids("school.machines.project_ideas", ["What do simple machines make easier?"])
        self.avoids("school.inventors.clock", ["Who invented the alarm clock?"])

    def test_compass_in_math(self):
        c = ask("My daughter's teacher says she needs one for math. What is a compass used for in math?")
        self.assertIn("circle", c.text)


if __name__ == "__main__":
    unittest.main()
