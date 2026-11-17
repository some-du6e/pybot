"""What cultural symbols mean (pybot/knowledge/school/culture_symbols.py), tested on the knowledge module
alone so the file stays fast under load."""

import unittest

from pybot.core.types import Context
from pybot.modules.knowledge import MODULE as KNOWLEDGE
from pybot.understanding.normalize import make_turn


def note(msg):
    found = KNOWLEDGE.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class CultureSymbols(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        KNOWLEDGE.warm()

    def test_meaning_asks(self):
        for msg, want in [
            ("Why are sugar skulls part of the Day of the Dead?", "sugar_skulls"),
            ("What's the meaning of the orange marigolds on a Day of the Dead altar?", "marigolds_day_of_dead"),
            ("Why do Chinese brides wear red?", "red_china"),
            ("How much money goes in a red envelope for Chinese New Year?", "red_envelopes"),
            ("What does the dragon represent in Chinese culture?", "chinese_dragon"),
            ("My aunt has a lotus tattoo. What does it symbolize?", "lotus"),
            ("Why do Greek people hang a blue eye charm, the evil eye, by the door?", "evil_eye"),
            ("What's the significance of henna at Indian weddings?", "henna"),
            ("What does a koi tattoo mean?", "koi"),
            ("What is the story behind a thousand paper cranes?", "paper_cranes"),
            ("Why does the lucky cat wave its paw?", "lucky_cat"),
            ("Why is 8 a lucky number in China?", "lucky_eight"),
            ("Why do some buildings in Japan skip the 4th floor?", "unlucky_four"),
            ("Why do people in Canada wear poppies in November?", "poppy"),
            ("What is the purpose of a dreamcatcher?", "dreamcatcher"),
            ("Why do Irish people wear shamrocks on St Patrick's Day?", "shamrock"),
            ("Why is the bald eagle the national symbol of America?", "bald_eagle"),
            ("Why do kids hit a pinata at parties? What does it mean?", "pinata"),
            ("Why do people light diyas at Diwali?", "diwali_lamps"),
            ("Is white an unlucky color at a Chinese funeral?", "white_mourning"),
            ("What does the yin yang symbol mean?", "yin_yang"),
            ("Why do we carve pumpkins on Halloween?", "jack_o_lantern"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "school.culture." + want)

    def test_care_and_how_to_asks_go_elsewhere(self):
        for msg in [
            "How do I take care of koi in my pond?",
            "How do I fold a paper crane step by step?",
            "Are poppy seeds safe to eat?",
            "How long do I hold lotus pose in yoga?",
            "How do I get henna stains off my skin?",
            "Where can I see bald eagles in Alaska?",
            "What are some easy jack o lantern design ideas?",
            "Is red wine good for your heart?",
            "My dragon fruit isn't sweet. Why?",
        ]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("school.culture."), note(msg))


if __name__ == "__main__":
    unittest.main()
