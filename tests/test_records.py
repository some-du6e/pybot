import unittest

from pybot import Bot
from pybot.core import registry
from pybot.modules import records


def ask(msg):
    return Bot(seed=5).respond(msg)


class RecordAnswers(unittest.TestCase):
    def says(self, msg, *needles):
        r = ask(msg)
        self.assertEqual(r.module, "records", "%s -> %s %s" % (msg, r.module, r.note))
        for n in needles:
            self.assertIn(n, r.text, msg)
        return r

    def test_plain_asks(self):
        self.says("what's the highest mountain on earth", "Everest")
        self.says("Which is the longest river on the planet?", "Nile")
        self.says("What is the largest desert on Earth?", "Antarctica", "Sahara")
        self.says("whats the biggest island", "Greenland")
        self.says("What's the tallest waterfall anywhere?", "Angel Falls")
        self.says("Tell me the tallest building ever built.", "Burj Khalifa")
        self.says("What is the smallest bird in the world?", "bee hummingbird")
        self.says("Which is the deepest lake in the world?", "Baikal")
        self.says("What's the most populous country today?", "India")

    def test_world_ever_history_and_space_tails(self):
        self.says("What's the biggest animal that has ever lived?", "blue whale")
        self.says("What was the deadliest war in history?", "World War II")
        self.says("What is the brightest star in our night sky?", "Sirius")
        self.says("What's the largest moon in our solar system?", "Ganymede")
        self.says("What's the fastest thing in the universe?", "Light")
        self.says("What is the coldest place in the universe?", "Boomerang Nebula")
        self.says("What is the tallest mountain in our solar system?", "Olympus Mons")

    def test_body_and_science(self):
        self.says("Which bone in the body is the longest?", "femur")
        self.says("What's the tiniest bone in your body?", "stapes")
        self.says("What is the biggest muscle in your body?", "gluteus maximus")
        self.says("What's the largest internal organ?", "liver")
        self.says("What's the hardest part of the human body?", "enamel")
        self.says("What is the hardest mineral?", "Diamond")
        self.says("What's the most abundant element in the universe?", "Hydrogen")
        self.says("What's the most common element in the Earth's crust?", "Oxygen")
        self.says("What is the most common element in the human body?", "Oxygen")
        self.says("Which element is the lightest?", "Hydrogen")
        self.says("What's the rarest blood type?", "AB negative")

    def test_regions(self):
        self.says("What is the highest mountain in North America?", "Denali")
        self.says("What's Europe's longest river?", "Volga")
        self.says("What's the tallest mountain in the UK?", "Ben Nevis")
        self.says("What is the largest country in South America?", "Brazil")
        self.says("What's the biggest city in the United States?", "New York")
        self.says("What is the largest state in the U.S.?", "Alaska")
        self.says("What is the oldest university in America?", "Harvard")

    def test_context_and_reverse_forms(self):
        self.says("I'm doing a project on deserts. Which one is the biggest?", "Antarctica")
        self.says("We're studying oceans at school. What's the smallest one?", "Arctic")
        self.says("I love big cats. What's the largest one?", "tiger")
        self.says("Which snake is the longest?", "reticulated python")
        self.says("What kind of animal is the smartest?", "Chimpanzees")
        self.says("Which animal runs the fastest?", "cheetah")
        self.says("Which fish swims the fastest?", "sailfish")
        self.says("What tree grows the tallest?", "Hyperion")

    def test_most_counted_and_population(self):
        self.says("Which country has the most islands?", "Sweden")
        self.says("What country has the most time zones?", "France")
        self.says("Which continent has the most people?", "Asia")
        self.says("Which US state has the most people?", "California")
        self.says("What's the biggest country by population?", "India")
        self.says("Who has the most Oscars?", "Walt Disney")
        self.assertNotEqual(ask("Who has won the most Olympic medals?").module, "records")
        self.says("Which animal has the most legs?", "millipede")

    def test_people_language_culture(self):
        self.says("Who was the oldest person ever?", "Jeanne Calment")
        self.says("Who is the fastest man in the world?", "Usain Bolt")
        self.says("Who was the tallest man ever?", "Robert Wadlow")
        self.says("Which language is the most widely spoken?", "English", "Mandarin")
        self.says("What's the longest word in English?", "pneumonoultramicroscopicsilicovolcanoconiosis")
        self.says("What is the most common letter in the English alphabet?", "E is")
        self.says("What's the oldest known stone tool?", "Lomekwi")
        self.says("What is the best-selling book ever?", "Bible")
        self.says("What's the best selling song of all time?", "White Christmas")
        self.says("Which painting is the most expensive?", "Salvator Mundi")
        self.says("What's the most popular pet?", "Dogs")
        self.says("What is the most popular color in the world?", "Blue")
        self.says("What is the smartest dog breed?", "Border Collie")
        self.says("What's the fastest breed of dog?", "greyhound")

    def test_more_rows(self):
        self.says("Which animal in Africa is the most dangerous?", "hippopotamus")
        self.says("What's the most intelligent animal in the ocean?", "Dolphins")
        self.says("What is the largest carnivore on land?", "polar bear")
        self.says("Which river is the deepest?", "Congo")
        self.says("What's the weakest of the fundamental forces?", "Gravity")
        self.says("Which country is the newest?", "South Sudan")
        self.says("What's the oldest skyscraper in the world?", "Home Insurance Building")
        self.says("What alphabet is the most widely used?", "Latin")
        self.says("What's the hottest part of a flame?", "inner blue cone")

    def test_firsts(self):
        self.says("Who was the first human to go into space?", "Yuri Gagarin")
        self.says("When did people first travel to space?", "April 12, 1961")
        self.says("Who was the very first woman in space?", "Valentina Tereshkova")
        self.says("Which was the first satellite ever launched?", "Sputnik 1")
        self.says("Who were the first climbers to reach the summit of Everest?", "Hillary", "Tenzing")
        self.says("Who first reached the South Pole?", "Amundsen")
        self.says("Who was the first woman to reach the top of Mount Everest?", "Junko Tabei")
        self.says("Which nation was the first to let women vote?", "New Zealand")
        self.says("Who was the UK's first female prime minister?", "Margaret Thatcher")
        self.says("Who was the first Roman emperor?", "Augustus")
        self.says("What was the first civilization in history?", "Sumer")
        self.says("When was the first photo taken?", "Niépce")
        self.says("Who was the first person to break the four minute mile?", "Roger Bannister")

    def test_everyday(self):
        self.says("What's the biggest killer worldwide?", "Heart disease")
        self.says("Which allergy is the most common?", "Pollen")
        self.says("Which museum is the most visited?", "Louvre")
        self.says("What's the most common car colour?", "White")
        self.says("What is the most common family name in America?", "Smith")
        self.says("Who's the most followed celebrity on Instagram?", "Cristiano Ronaldo")
        self.says("What's the most viewed video on YouTube?", "Baby Shark")
        self.says("Which YouTuber is the most subscribed?", "MrBeast")

    def test_calendar(self):
        self.says("What's the longest night of the year?", "December solstice")
        self.says("When is the shortest night of the year?", "June solstice")
        self.says("What's the coldest month of the year?", "January")
        self.says("What is the shortest month?", "February")

    def test_yes_no(self):
        r = self.says("Is Mount Everest the highest mountain on Earth?", "Everest")
        self.assertTrue(r.text.startswith("Yes"))
        r = self.says("Is the cheetah the fastest land animal?", "cheetah")
        self.assertTrue(r.text.startswith("Yes"))
        r = self.says("Is the Sahara the largest desert in the world?", "Antarctica")
        self.assertTrue(r.text.startswith("Yes"))
        r = self.says("Is K2 the tallest mountain?", "Everest")
        self.assertFalse(r.text.startswith("Yes"))

    def test_near_misses_stay_quiet(self):
        for msg in (
                "What's the best laptop for me?",
                "What is the most important thing to focus on in my first week?",
                "It's my first time hosting Thanksgiving, any tips?",
                "What's the biggest mistake new gardeners make?",
                "What's the fastest way to get to the airport from downtown?",
                "What's the tallest mountain in Colorado?",
                "What is the second largest ocean?",
                "What are the three longest rivers in Europe?",
                "I just caught the biggest fish of my life!",
                "What's the oldest age you can start piano lessons?",
                "What's the most common cause of a headache?",
                "What's the smallest apartment I could live in comfortably?",
                "What should I pack to hike the highest mountain in my state?",
                "Is it safe to swim in the deepest part of the lake?",
                "What is the hardest thing about being a nurse?",
                "Who is the richest person in the world?",
                "What's the coldest month in Australia?",
                "What's the biggest dog for a small apartment?",
                "What's the oldest person alive today?",
                "What should I bring on my first day of school?",
                "What's the first thing I should do after a car accident?",
                "Who was the first American?",
                "What was the first book you ever read?",
                "Who was the first female president of the United States?"):
            r = ask(msg)
            self.assertNotEqual(r.module, "records", "%s -> %s" % (msg, r.text[:80]))


class RecordTables(unittest.TestCase):
    def test_rows_are_well_formed(self):
        records._load()
        nouns, counted, ids = {}, {}, set()
        mods = list(registry.data_modules("pybot.knowledge.records"))
        for mod in mods:
            nouns.update(getattr(mod, "NOUNS", {}))
            counted.update(getattr(mod, "COUNTED", {}))
        dims = set(records._RANKS.values()) | set("most " + k for k in counted)
        for mod in mods:
            for row in getattr(mod, "RECORDS", ()):
                self.assertNotIn(row["id"], ids, row["id"])
                ids.add(row["id"])
                keys = row["noun"] if isinstance(row["noun"], tuple) else (row["noun"],)
                for k in keys:
                    self.assertIn(k, nouns, row["id"])
                for d in row["dims"]:
                    self.assertIn(d, dims, row["id"])
                self.assertLessEqual(len(row["text"]), 340, row["id"])
                self.assertTrue(row["text"].endswith("."), row["id"])
        self.assertGreater(len(ids), 150)


if __name__ == "__main__":
    unittest.main()
