"""Chemistry and matter facets (pybot/knowledge/school/chem_matter_facets.py), tested on the knowledge
module alone so the file stays fast under load. Messages are invented, none are dev prompts; near
misses use other senses of the same words (Rust the language, cleaning with vinegar, egg whites,
night sweats, cover letters)."""

import unittest

from pybot.core.types import Context
from pybot.knowledge.school import chem_matter_facets
from pybot.modules.knowledge import MODULE as KNOWLEDGE
from pybot.understanding.normalize import make_turn

MINE = {e["id"] for e in chem_matter_facets.ENTRIES}


def reply(msg):
    found = KNOWLEDGE.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


class ChemMatterFacets(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        KNOWLEDGE.warm()

    def test_lands(self):
        for msg, want in [
            ("My son wants to know what the atomic number of an element tells you.", "school.chem.atomic_number"),
            ("What do the numbers in each box of the periodic table mean?", "school.chem.atomic_number"),
            ("Why is the periodic table organized into groups and periods?", "school.chem.periodic_table_layout"),
            ("How do you read the periodic table?", "school.chem.periodic_table_layout"),
            ("Who invented the periodic table?", "school.chem.periodic_table_inventor"),
            ("Why is iron Fe on the periodic table?", "school.chem.element_symbols"),
            ("What do the letters on the periodic table stand for?", "school.chem.element_symbols"),
            ("We started balancing equations in chemistry. What's the point of it?", "school.chem.balancing_equations"),
            ("Can you show me how to balance a chemical equation?", "school.chem.balancing_equations"),
            ("What happens when you mix vinegar and baking soda?", "school.chem.baking_soda_vinegar"),
            ("How come the old nails in our fence rusted?", "school.chem.rust_why"),
            ("Is toasting bread a physical or chemical change?", "school.matter.change_kind"),
            ("Does an apple turning brown count as a chemical change?", "school.matter.change_kind"),
            ("Is tearing paper a chemical change?", "school.matter.change_kind"),
            ("Someone knocked over a beaker of acid in chemistry class. What's the right thing to do?",
             "school.chem.lab_spill"),
            ("My daughter got a cleaning chemical in her eye. What should we do?", "school.chem.chemical_in_eye"),
            ("Why do we need to tie back our hair in the chemistry lab?", "school.chem.lab_rule_why"),
            ("Why are you supposed to waft chemicals in the lab instead of smelling them?", "school.chem.lab_rule_why"),
            ("How can I get the salt out of salt water?", "school.matter.separate_mixture"),
            ("What's the best way to separate a mixture of salt and pepper?", "school.matter.separate_mixture"),
            ("How come oil and water won't mix?", "school.matter.oil_water"),
            ("Why is it easier to float in the Dead Sea?", "school.matter.float_salt_water"),
            ("What makes dry ice fog up like that?", "school.matter.dry_ice"),
            ("Why does my iced coffee cup sweat?", "school.matter.cold_glass_sweats"),
        ]:
            self.assertEqual(reply(msg)[0], want, msg)

    def test_answers_name_what_was_asked(self):
        self.assertTrue(reply("What's the atomic number of oxygen?")[1].startswith("Oxygen's atomic number is 8"))
        self.assertTrue(reply("Is melting chocolate a chemical change?")[1].startswith("No, it's a physical change"))
        self.assertTrue(reply("Is frying an egg a chemical change?")[1].startswith("Yes, it's a chemical change"))
        self.assertIn("salt hasn't", reply("Is dissolving salt in water a chemical change?")[1])
        self.assertIn("magnet", reply("How do you separate iron filings from sand?")[1])
        self.assertTrue(reply("Is there a way to separate sugar from sand?")[1].startswith("Yes: add warm water"))
        self.assertIn("Stainless steel", reply("Why does my knife rust when my stainless steel spoons don't?")[1])
        self.assertTrue(reply("Why do we balance chemical equations?")[1].startswith("Because atoms"))
        self.assertTrue(reply("Why do we wear goggles in the lab?")[1].startswith("Goggles"))

    def test_facts_get_no_follow_up_question(self):
        for msg in ["My kid asked if melting butter counts as a chemical change. What should I tell him?",
                    "My kid asked why oil floats on top of water. How do I explain that?"]:
            self.assertNotIn("?", reply(msg)[1], msg)

    def test_near_misses(self):
        for msg in ["Why is Rust so popular with programmers?",
                    "How do I get rust off my garden tools?",
                    "Can I unclog a drain with baking soda and vinegar?",
                    "How do I separate egg whites without breaking the yolk?",
                    "Should I keep my work and personal accounts separate?",
                    "What are the key elements of a good cover letter?",
                    "Why do I sweat so much when I sleep?",
                    "Why do my hands always feel cold?",
                    "My dog got shampoo in his eye during a bath.",
                    "Why does my car windshield fog up?",
                    "What's the difference between a physical change and a chemical change?"]:
            self.assertNotIn(reply(msg)[0], MINE, msg)


    def test_second_aspects(self):
        for msg, want in [
            ("Just how tiny is an atom?", "school.chem.atom_facets"),
            ("What are atoms made of?", "school.chem.atom_facets"),
            ("Who discovered the atom?", "school.chem.atom_facets"),
            ("Is mercury really a metal if it's a liquid?", "school.chem.mercury_metal"),
            ("What are the noble gases?", "school.chem.noble_gases"),
            ("Why don't noble gases react with anything?", "school.chem.why_react"),
            ("Why is sodium so reactive?", "school.chem.why_react"),
            ("Is burning wood exothermic or endothermic?", "school.chem.exo_endo"),
            ("My kid asked where the salt goes when it dissolves in water.", "school.matter.dissolving_why"),
            ("How do you calculate density?", "school.matter.density_calculate"),
            ("How come helium balloons rise?", "school.matter.helium_balloon"),
            ("Why do glass bottles crack when the water inside freezes?", "school.matter.water_expands_freezing"),
            ("What are the bubbles in boiling water made of?", "school.matter.boiling_bubbles"),
            ("Why do saucepans have wooden handles?", "school.heat.pot_handles"),
            ("Why does an ice cube melt quicker on a metal plate?", "school.heat.ice_melts_metal"),
        ]:
            self.assertEqual(reply(msg)[0], want, msg)
        self.assertIn("microscope", reply("Can you see an atom?")[1])
        self.assertIn("strong nuclear force", reply("What holds an atom together?")[1])
        self.assertIn("= 3 g/cm³", reply("What is the density of a rock with a mass of 300 g and a volume of 100 cm3?")[1])
        self.assertIn("floats in water", reply("Find the density of a 40 g block with a volume of 50 ml.")[1])
        self.assertTrue(reply("What's an endothermic reaction?")[1].startswith("Endothermic means"))

    def test_second_aspect_near_misses(self):
        for msg in ["Is Mercury the closest planet to the sun?",
                    "How do I fix a loose handle on my frying pan?",
                    "Why does my pasta water boil over?",
                    "How do I keep my pipes from freezing and bursting?",
                    "Why does helium make your voice squeaky?",
                    "Is my kid reacting badly to the new food?",
                    "What's the difference between an atom and a molecule?",
                    "Why does sugar dissolve faster in hot tea?"]:
            self.assertNotIn(reply(msg)[0], MINE, msg)

if __name__ == "__main__":
    unittest.main()
