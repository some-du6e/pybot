"""Ancient history, inventors, local history and space asks (pybot/knowledge/school/history_ancient.py,
history_inventors.py, history_local.py, space_aspects.py), asked plainly and inside a story, and near
misses from travel, home, family and tech that must not land on them. Messages are invented."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class SchoolHistorySpaceTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefixes, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "knowledge" and (c.note or "").startswith(prefixes)
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_rivers_and_egypt(self):
        self.lands("school.history.river_civilizations", [
            "Why did the first civilizations start next to rivers?",
            "My daughter wants to know why ancient people always settled by rivers. What's the reason?"])
        self.lands("school.history.nile", [
            "Why was the Nile so important to ancient Egypt?",
            "How did the Nile floods help Egyptian farmers?"])
        self.lands("school.history.fertile_crescent", ["Where is the Fertile Crescent and why is it called that?"])
        self.lands("school.history.sumerians", ["What did the Sumerians invent?",
                                                 "We're reading about Mesopotamia in class. What were they known for?"])
        self.lands("school.history.rosetta_stone", ["Why is the Rosetta Stone so famous?"])
        self.lands("school.history.hieroglyphs", ["How do you read Egyptian hieroglyphs?"])
        self.lands("school.history.mummies", ["How did the Egyptians make mummies?",
                                               "Why did ancient Egyptians mummify their dead?"])
        self.lands("school.history.egypt_food", ["What kind of food did the ancient Egyptians eat?"])
        self.lands("school.history.famous_pharaohs", ["Who was the first pharaoh of Egypt?",
                                                       "Who are the most famous pharaohs?"])
        self.lands("school.history.king_tut", ["Why is King Tut so famous?", "When was Tutankhamun's tomb found?"])
        self.lands("school.history.sphinx", ["Who built the Sphinx and why?"])
        self.lands("school.history.dating_finds", ["How do scientists figure out how old ancient pottery is?"])

    def test_other_civilizations(self):
        self.lands("school.history.roman_inventions", ["What did the ancient Romans give us?",
                                                        "What inventions came from ancient Rome?"])
        self.lands("school.history.chinese_inventions", ["What were the ancient Chinese known for inventing?",
                                                          "What did ancient China invent?"])
        self.lands("school.history.greek_contributions", ["What did the ancient Greeks invent?"])

    def test_inventors(self):
        self.lands("school.inventors.light_bulb", ["Did Edison really invent the light bulb?",
                                                    "Who invented the lightbulb?"])
        self.lands("school.inventors.telephone", ["Who made the first telephone?",
                                                   "Was the phone invented by Alexander Graham Bell?"])
        self.lands("school.inventors.printing_press", ["Why was the printing press such a big deal?"])
        self.lands("school.inventors.wheel", ["Who invented the wheel?", "How old is the wheel as an invention?"])
        self.lands("school.inventors.steam_engine", ["Who invented the first steam engine?"])
        self.lands("school.inventors.paper", ["When was paper invented?"])
        self.lands("school.inventors.writing", ["Who invented writing?", "Where did the alphabet come from?"])

    def test_local_history(self):
        self.lands("school.history.house_age", ["Is there a way to find out when my house was built?"])
        self.lands("school.history.local_past", [
            "How can I find old photos of what my town looked like in the 1920s?",
            "Where can I research the history of our neighborhood?"])

    def test_space(self):
        self.lands("school.space.black_hole_nearest", ["What's the closest black hole to Earth?",
                                                         "Is there a black hole near us?"])
        self.lands("school.space.black_hole_danger", ["Could a black hole ever destroy Earth?"])
        self.lands("school.space.black_hole_fall_in", ["What happens to you if you fall into a black hole?"])
        self.lands("school.space.neutron_star", ["What exactly is a neutron star?"])
        self.lands("school.space.neutron_star_vs_black_hole", ["Is a neutron star the same as a black hole?"])
        self.lands("school.space.webb", ["What has the James Webb Space Telescope discovered?"])
        self.lands("school.space.webb_vs_hubble", ["Is the Webb telescope better than Hubble?"])
        self.lands("school.space.people_on_mars", ["Has anyone ever been to Mars?",
                                                    "When will astronauts land on Mars?"])
        self.lands("school.space.north_star", ["How do I find Polaris in the sky?"])
        self.lands("school.space.station_speed", ["How fast does the ISS orbit Earth?"])
        self.lands("school.space.station_trip", ["How long does it take a rocket to reach the space station?"])

    def test_near_misses(self):
        self.avoids(("school.history.", "school.inventors.", "school.space."), [
            "We're going on a Nile cruise in March. What should we pack?",
            "My mummy always makes me soup when I'm sick.",
            "Which light bulbs are best for a reading lamp?",
            "My first apartment has really dim light bulbs. How do I brighten the living room?",
            "My son just got his first phone. Any tips for setting limits?",
            "When should I rotate the wheels on my car?",
            "Any tips for writing my first cover letter?",
            "When do kids usually start learning the alphabet?",
            "Where can I download free books from Project Gutenberg?",
            "What is China known for? I'm planning a trip there.",
            "Our house was built in 1950. How can I tell if it has lead pipes?",
            "Is my neighborhood safe to walk at night?",
            "Who wrote the song Uptown Funk with Bruno Mars?",
            "How do I set a goal that becomes my north star at work?",
            "What toilet paper is best for septic tanks?"])


if __name__ == "__main__":
    unittest.main()
