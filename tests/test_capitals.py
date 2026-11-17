import unittest

from pybot import Bot
from pybot.knowledge.geography import capitals as data
from pybot.modules.capitals import MODULE as CAPITALS


def ask(msg):
    return Bot(seed=3).respond(msg)


class CapitalAnswers(unittest.TestCase):
    def says(self, msg, *needles):
        r = ask(msg)
        self.assertEqual(r.module, "capitals", msg)
        for n in needles:
            self.assertIn(n, r.text, msg)
        return r

    def test_forward_asks(self):
        self.says("whats the capital of kenya", "Nairobi")
        self.says("Hey, which city is the capital of Turkey?", "Ankara", "Istanbul")
        self.says("What's Brazil's capital city?", "Brasília")
        self.says("My son asked me the capital of Peru and I blanked. Do you know the capital of Peru?", "Lima")
        self.says("Can you tell me the capital of the Netherlands?", "Amsterdam", "The Hague")
        self.says("I'm studying for a geography quiz. What is the capital of Canada?", "Ottawa")
        self.says("capital of switzerland?", "Bern")

    def test_states_and_provinces(self):
        self.says("What's the capital of Pennsylvania?", "Harrisburg")
        self.says("What is the capital of the state of New York?", "Albany")
        self.says("What is the capital of British Columbia?", "Victoria")
        self.says("Which city is the capital of Queensland?", "Brisbane")

    def test_shared_names(self):
        self.says("What is the capital of Georgia?", "Atlanta", "Tbilisi")
        self.says("What's the capital of Georgia the country?", "Tbilisi")
        self.says("What is the capital of Washington state?", "Olympia")

    def test_yes_no_and_reverse(self):
        self.assertTrue(self.says("Is Toronto the capital of Canada?", "Ottawa").text.startswith("No"))
        self.assertTrue(self.says("Is Rome the capital of Italy?", "Rome").text.startswith("Yes"))
        self.assertTrue(self.says("Is the capital of Australia Sydney?", "Canberra").text.startswith("No"))
        self.says("Accra is the capital of which country?", "Ghana")
        self.says("Which state has Sacramento as its capital?", "California")

    def test_two_places(self):
        text = self.says("What are the capitals of Norway and Sweden?").text
        self.assertIn("Oslo", text)
        self.assertIn("Stockholm", text)

    def test_city_states_and_abbreviations(self):
        self.assertIn("city-state", self.says("What is the capital of Monaco?").text)
        self.assertNotIn("..", self.says("what is the capital of the usa", "Washington, D.C.").text)


class CapitalNearMisses(unittest.TestCase):
    def test_not_capital_questions(self):
        for msg in ("What is the capital of France known for?",
                    "What is venture capital?",
                    "How do I raise capital for my startup?",
                    "What is the capital of Atlantis?",
                    "Should I use a capital letter after a colon?",
                    "We're visiting the capital of Spain next week. What should we see?",
                    "What is the capital gains tax?"):
            self.assertNotEqual(ask(msg).module, "capitals", msg)


class CapitalData(unittest.TestCase):
    def test_rows_are_well_formed(self):
        for display, aliases, capital, note in data.COUNTRIES + data.STATES:
            self.assertTrue(display and capital, display)
            self.assertIsInstance(aliases, list)
            self.assertLess(len(note), 200, display)
            self.assertTrue(not note or note.endswith("."), display)

    def test_every_place_answers(self):
        CAPITALS.warm()
        for display, _, capital, _ in data.COUNTRIES + data.STATES:
            r = ask("What is the capital of %s?" % display)
            self.assertEqual(r.module, "capitals", display)
            self.assertIn(capital if capital not in data.CITY_STATES else "city-state", r.text, display)


if __name__ == "__main__":
    unittest.main()
