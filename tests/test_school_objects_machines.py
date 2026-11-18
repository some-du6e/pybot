"""Everyday objects, simple machines and measurement facets (task #771):
pybot/knowledge/school/objects_facets.py, machines_facets.py and measure_facets.py.

Messages are invented; near misses from other areas must keep their own answers."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


ROUTES = [
    ("We have two plungers under the sink and one has a flange. Which one is for the toilet?",
     "school.objects.plunger_types"),
    ("Is a flange plunger better than a cup plunger?", "school.objects.plunger_types"),
    ("Why did my microwave make sparks and little flashes inside?", "school.objects.microwave_sparks"),
    ("Is it safe to put a stainless steel spoon in the microwave?", "school.objects.metal_in_microwave"),
    ("Does pencil lead actually contain lead?", "school.objects.pencil_lead"),
    ("What's the difference between a 2B and an HB pencil?", "school.objects.pencil_grades"),
    ("How come pencils are usually painted yellow?", "school.objects.pencil_yellow"),
    ("Who came up with putting erasers on pencils?", "school.objects.pencil_eraser"),
    ("When should I use a rubber mallet instead of a claw hammer?", "school.objects.hammer_types"),
    ("Is a Phillips screwdriver the one with the cross, or is that a flathead?", "school.objects.screwdriver_types"),
    ("How does my toaster know when to pop up?", "school.objects.toaster_timer"),
    ("Should I unplug my toaster when I'm not using it?", "school.objects.toaster_plugged_in"),
    ("Why are egg cartons shaped like that?", "school.objects.egg_carton_shape"),
    ("Are milk cartons coated in wax?", "school.objects.milk_carton_coating"),
    ("What are the 3 classes of levers?", "school.machines.lever_classes"),
    ("What did Archimedes say about levers?", "school.machines.archimedes_lever"),
    ("What is Archimedes famous for?", "school.machines.archimedes"),
    ("How is a movable pulley different from a fixed one?", "school.machines.pulley_types"),
    ("Does using a ramp mean you do less work?", "school.machines.work_tradeoff"),
    ("How is a screw a kind of inclined plane?", "school.machines.screw_plane"),
    ("Is a steering wheel a wheel and axle?", "school.machines.is_wheel_axle"),
    ("What type of simple machine is a playground slide?", "school.machines.is_inclined_plane"),
    ("Is an axe a wedge?", "school.machines.is_wedge"),
    ("What simple machine is a crowbar?", "school.machines.is_lever"),
    ("What simple machine does a flagpole use?", "school.machines.is_pulley"),
    ("What kind of simple machine is a light bulb?", "school.machines.is_screw"),
    ("Which simple machines can you find on a bike?", "school.machines.bicycle"),
    ("Why do hiking trails zigzag up the side of a mountain?", "school.machines.switchbacks"),
    ("If my thermometer reads two degrees high every time, is it accurate or precise?",
     "school.measure.precise_not_accurate"),
    ("How can I calibrate my digital scale without any weights?", "cooking.measure.calibrate_scale"),
    ("How do I eyeball a tablespoon of olive oil?", "school.measure.estimate_spoon"),
    ("How many grams does a cup of flour weigh?", "school.measure.flour_cup_grams"),
    ("How do you estimate how tall a tree is?", "school.measure.tree_height"),
    ("Can I use a liquid measuring cup for flour?", "school.measure.dry_liquid_cups"),
    ("Is an Australian cup bigger than an American cup?", "school.measure.uk_us_cup"),
    ("What does one stick of butter weigh?", "school.measure.butter_stick"),
    ("My cakes keep burning. How do I know if my oven runs hot?", "school.measure.oven_temperature"),
    ("How do significant figures work?", "school.measure.sig_figs"),
    ("Why hasn't America switched to the metric system?", "school.measure.us_customary"),
]

# Near misses: none of the new entries may answer these.
AVOID = [
    "I hurt my arm on the rowing machine at the gym.",
    "Can I make pancakes without a tablespoon of sugar?",
    "What's the best kitchen scale to buy?",
    "How tall will my puppy get?",
    "What should I wear to watch the World Cup final?",
    "How do I clean my toaster oven?",
    "Can I recycle egg cartons?",
    "Is the knife set at Costco worth it?",
    "My son is in second class at school and struggling with reading.",
    "How do I fix a squeaky door hinge?",
    "How many teaspoons are in a tablespoon?",
]

NEW = ("school.objects.", "school.machines.", "school.measure.", "cooking.measure.")
OLD = frozenset(("school.measure.length", "school.measure.volume", "school.measure.weight",
                 "school.measure.temperature", "school.measure.room_area", "school.measure.ring_size",
                 "school.objects.microwave", "school.objects.zipper", "school.objects.bicycle",
                 "school.machines.scissors", "school.machines.wheelbarrow", "school.machines.ramp",
                 "school.machines.door_leverage", "school.machines.lever_lift", "school.machines.pulley_use"))


class ObjectsMachinesMeasureTest(unittest.TestCase):
    def test_routes(self):
        for msg, note in ROUTES:
            c = ask(msg)
            self.assertEqual((c.module, c.note), ("knowledge", note), "%r -> %s %s: %s" % (
                msg, c.module, c.note, c.text[:80]))

    def test_near_misses(self):
        for msg in AVOID:
            c = ask(msg)
            new = c.note.startswith(NEW) and c.note not in OLD
            self.assertFalse(new, "%r -> %s: %s" % (msg, c.note, c.text[:80]))

    def test_yes_no_leads(self):
        self.assertTrue(ask("Is a doorknob a simple machine?").text.startswith("Yes, a doorknob is a wheel and axle"))
        self.assertTrue(ask("What kind of simple machine is a doorknob?").text.startswith("A doorknob is a wheel"))
        self.assertTrue(ask("Do levers reduce the amount of work you do?").text.startswith("No,"))
        self.assertTrue(ask("Do simple machines make work easier?").text.startswith("Yes."))


if __name__ == "__main__":
    unittest.main()
