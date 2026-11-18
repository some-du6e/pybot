"""What people ask after a definition (pybot/knowledge/school/after_definitions.py,
family/cousin_kinds.py, technology/language_tech.py), asked on their own and as follow-ups to
"What is X?", where the definition's glossary area lets the follow-up layer read the term
(pybot/memory/followup.py), plus near misses that must not land on them. Messages are invented."""

import unittest

from pybot import Bot

PREFIXES = ("school.sound.vibrations_to_sound", "school.sound.needs_medium", "school.earth.magnetic_field_changes",
            "school.community.", "school.water.not_all_runoff", "school.water.runoff_matters", "school.eco.protect",
            "school.life_cycles.", "school.maths.y_intercept", "school.matter.air_is_matter",
            "school.chem.atoms_molecules", "school.genetics.cloning", "school.body.liver_digestion",
            "school.earth.quakes_anywhere", "school.machines.first_used", "school.time.same_everywhere",
            "school.chem.how_many_elements", "school.climate.tundra_people", "family.cousins.kinds",
            "family.cousins.ages", "technology.digital_communication.", "technology.nlp.translation")


def ask(*turns):
    bot = Bot(seed=1)
    for t in turns:
        c = bot.respond(t)
    return c


class AfterDefinitionsTest(unittest.TestCase):
    def lands(self, entry, *chats):
        for chat in chats:
            turns = chat if isinstance(chat, tuple) else (chat,)
            c = ask(*turns)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (turns, c.module, c.note, c.text[:80]))

    def avoids(self, *messages):
        for m in messages:
            c = ask(m)
            self.assertFalse((c.note or "").startswith(PREFIXES), "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_sound(self):
        self.lands("school.sound.vibrations_to_sound", "How does a vibration turn into sound we can hear?",
                   "My son asked how sound waves make sound. What do I tell him?")
        self.lands("school.sound.needs_medium", "Can sound travel through solids like a wooden table?",
                   ("What is a sound wave?", "So does it need a medium to travel?"))

    def test_earth_and_water(self):
        self.lands("school.earth.magnetic_field_changes", "Has Earth's magnetic field always been this strong?",
                   "Does the magnetic north pole move over time?")
        self.lands("school.earth.quakes_anywhere", "Could an earthquake hit anywhere, even in the middle of a continent?")
        self.lands("school.water.not_all_runoff", "Where does rainwater go after a storm?",
                   "Does all the rain turn into runoff or does some soak in?")
        self.lands("school.water.runoff_matters", "Why does runoff matter to the environment?",
                   ("What is runoff?", "Is it important?"))
        self.lands("school.climate.tundra_people", "Do people actually live on the tundra?",
                   ("What is the tundra?", "Do people live there?"))

    def test_communities(self):
        self.lands("school.community.types", "What different types of communities are there?",
                   ("What is a community?", "What are the different types?"))
        self.lands("school.community.online", "What exactly is a virtual community?")
        self.lands("school.community.diversity_benefits", "Why is diversity good for a town?")

    def test_life_science(self):
        self.lands("school.life_cycles.factors", "Does temperature affect an insect's life cycle?",
                   ("I'm learning about life cycles. What is a life cycle?", "What factors can affect it?"))
        self.lands("school.life_cycles.human_effects", "How does pollution affect the life cycle of frogs?")
        self.lands("school.eco.protect", "How can kids help protect ecosystems?")
        self.lands("school.genetics.cloning", "How does cloning work with animals?")
        self.lands("school.body.liver_digestion", "What does the liver do in digestion?")

    def test_maths_matter_time(self):
        self.lands("school.maths.y_intercept", "How do you find the y-intercept of a line?")
        self.lands("school.matter.air_is_matter", "Does air have weight?", "Is gas a form of matter?")
        self.lands("school.chem.atoms_molecules", "Are molecules made of atoms?")
        self.lands("school.chem.how_many_elements", "How many elements are known today?")
        self.lands("school.machines.first_used", "When were simple machines invented?",
                   ("What is a simple machine?", "When were they first used?"))
        self.lands("school.time.same_everywhere", "Does time pass the same for everyone?")

    def test_family_and_tech(self):
        self.lands("family.cousins.kinds", "What kinds of cousins are there?",
                   ("What is a cousin?", "How many kinds are there?"))
        self.lands("family.cousins.ages", "Can a cousin be years older than me?")
        self.lands("technology.digital_communication.forms", "Is email a form of digital communication?",
                   ("What is digital communication?", "Is social media a form of it?"))
        self.lands("technology.nlp.translation", "Can NLP translate between languages?")

    def test_near_misses(self):
        self.avoids("Can I clone my hard drive to a new SSD?", "How do I cook chicken liver?",
                    "Where did my dog run off to?", "What's the best way to find online communities for knitting?",
                    "Why is diversity important in the workplace?", "What kind of community events are there?",
                    "What is the life cycle of a product?", "Is the time the same everywhere in Europe?",
                    "What kind of gift should I get my cousin?", "Why is my washing machine vibrating so loudly?",
                    "Is my phone's magnetic field bad for my credit cards?", "How do I collect rainwater for my garden?",
                    "How many elements are in a fire alarm system?", "What is the human life cycle?")


if __name__ == "__main__":
    unittest.main()
