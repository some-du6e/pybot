import unittest

from pybot import Bot
from pybot.knowledge.geography import capitals as capitals_data
from pybot.knowledge.places import countries_africa, countries_americas, countries_asia, countries_europe


def ask(msg):
    return Bot(seed=5).respond(msg)


class PlaceAnswers(unittest.TestCase):
    def says(self, msg, *needles):
        r = ask(msg)
        self.assertEqual(r.module, "places", msg + " -> " + r.module + ": " + r.text)
        for n in needles:
            self.assertIn(n, r.text, msg)
        return r

    def silent(self, msg):
        r = ask(msg)
        self.assertNotEqual(r.module, "places", msg + " -> " + r.text)

    def test_where_is_a_country(self):
        self.says("Where is Uruguay?", "South America", "Argentina", "Montevideo")
        self.says("where's laos located", "Southeast Asia", "landlocked")
        self.says("Hey, where exactly is Burkina Faso on the map?", "West Africa")
        self.says("Where are the Maldives?", "Indian Ocean")
        self.says("Can you tell me where Slovenia is?", "Central Europe", "Ljubljana")
        self.says("What part of the world is Mongolia in?", "Russia", "China")
        self.says("where in the world is tuvalu", "Pacific")
        self.says("Where is Holland?", "Netherlands", "North Sea")
        self.says("Where is the Ivory Coast?", "West Africa")

    def test_where_is_a_capital_city(self):
        self.says("Where is Nairobi?", "capital of Kenya", "East Africa")
        self.says("Where's Ulaanbaatar?", "Mongolia")
        self.says("What country is Lima in?", "Peru")
        self.says("Which country is Hanoi located in?", "Vietnam")
        self.says("Where is Mexico City?", "capital of Mexico")

    def test_continent(self):
        self.says("Which continent is Egypt in?", "Africa", "Asia")
        self.says("What continent is Vietnam on?", "Asia")
        self.says("Which continent is the USA in?", "North America")
        self.says("what continent does chile belong to", "South America")
        self.says("Kazakhstan is in which continent?", "Central Asia", "Europe")
        self.says("Which continent is Russia part of?", "Europe and Asia")
        self.says("I always forget: what continent is Ghana in?", "Africa")

    def test_continent_yes_no(self):
        self.says("Is Mexico in South America?", "No.", "North America")
        self.says("Is Turkey in Europe or Asia?", "Europe", "Asia")
        self.says("Is Kenya in Africa?", "Yes.", "Africa")
        self.says("Is Fiji in Australia?", "No.", "Oceania")
        self.says("Is Panama in Central America?", "Yes.")

    def test_language(self):
        self.says("What language do they speak in Brazil?", "Portuguese")
        self.says("What language is spoken in Austria?", "German")
        self.says("whats the official language of colombia", "Spanish")
        self.says("What languages do people in Belgium speak?", "Dutch", "French")
        self.says("What do they speak in Iran?", "Persian")
        self.says("What language does Ethiopia use?", "Amharic")
        self.says("What is Haiti's official language?", "Haitian Creole", "French")
        self.says("Which languages are spoken in India?", "Hindi", "English")
        self.says("What's the main language in the Philippines?", "Filipino")

    def test_currency(self):
        self.says("What currency does Thailand use?", "baht")
        self.says("What money do they use in Poland?", "złoty")
        self.says("What's the currency of Croatia?", "euro", "kuna")
        self.says("What is the currency in the UK called?", "pound")
        self.says("Which currency is used in Ecuador?", "US dollar")
        self.says("What is Sweden's currency?", "krona")
        self.says("what do they use for money in kenya", "shilling")

    def test_ancient_places(self):
        self.says("For history class: what continent was ancient Greece on?", "Europe")
        self.says("Where was Sumer located?", "Iraq")
        self.says("Where did the Aztecs live?", "Mexico")
        self.says("Which continent did the Olmecs live on?", "North America")
        self.says("Where was the Mali Empire?", "West Africa", "Timbuktu")
        self.says("What modern country was Carthage in?", "Tunisia")
        self.says("Where was the Byzantine Empire?", "Constantinople")
        self.says("Where did the Hittites come from?", "Anatolia")
        self.says("Where is Great Zimbabwe?", "Zimbabwe")
        self.says("Where was the Indus Valley civilization?", "Pakistan")
        self.silent("Where did you go on vacation?")
        self.silent("Where were you last night?")

    def test_landmarks_and_cities(self):
        self.says("Where is the Great Barrier Reef?", "Australia")
        self.says("whereabouts is the leaning tower of pisa", "Pisa", "Italy")
        self.says("Which country is Angkor Wat in?", "Cambodia")
        self.says("Which state is the Grand Canyon in?", "Arizona")
        self.says("In which country is Mount Kilimanjaro?", "Tanzania")
        self.says("What continent is the Gobi Desert in?", "Asia")
        self.says("Where can I see the Mona Lisa?", "Louvre")
        self.says("Where is Victoria Falls?", "Zambia", "Zimbabwe")
        self.says("What city is the Space Needle in?", "Seattle")
        self.says("What state is Chicago in?", "Illinois")
        self.says("Where's Dubai?", "United Arab Emirates")
        self.says("Where is Lake Titicaca located?", "Peru", "Bolivia")
        self.says("Where are the Andes?", "South America")
        self.silent("Where can I find a good plumber?")
        self.silent("Where can I find cheap flights?")
        self.silent("What state is your order in?")

    def test_pronoun_takes_the_country_from_the_message(self):
        self.says("My pen pal lives in Bhutan. Where is it?", "Himalayas")

    def test_near_misses_stay_silent(self):
        for msg in ("Where is the best beach in Peru?", "Where is my passport?", "Where are you from?",
                    "Where is the party tonight?", "What language should I learn first?",
                    "Which language is easiest to learn?", "How much money do I need for a week in Japan?",
                    "Where is Jordan Peterson from?", "Is it cold in Antarctica?", "Where do you keep the cash?",
                    "What country has the most people?", "What language is spoken by the most people?",
                    "Tell me about Europe.", "Where's the nearest bank?", "Where should I go in Spain?"):
            self.silent(msg)


class MultipleCapitals(unittest.TestCase):
    def test_countries_with_several_capitals(self):
        for msg in ("Does any country have more than one capital?", "Which country has three capital cities?",
                    "Is it true some countries have two capitals?"):
            r = ask(msg)
            self.assertIn("South Africa", r.text, msg)
            self.assertIn("Pretoria", r.text, msg)
        self.assertNotIn("Pretoria", ask("How do I use capital letters correctly?").text)


class PlaceTables(unittest.TestCase):
    def test_every_row_is_complete_and_named_like_capitals(self):
        names = {row[0] for row in capitals_data.COUNTRIES}
        for table in (countries_africa, countries_asia, countries_europe, countries_americas):
            for row in table.COUNTRIES:
                self.assertEqual(len(row), 5, row)
                self.assertIn(row[0], names, row[0])
                for field in row[1:]:
                    self.assertTrue(field and field == field.strip(), row)


if __name__ == "__main__":
    unittest.main()
