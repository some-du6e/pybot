import unittest

from pybot import Bot
from pybot.core import registry
from pybot.modules.glossary import MODULE as GLOSSARY


def ask(msg):
    return Bot(seed=7).respond(msg)


class GlossaryAnswers(unittest.TestCase):
    """Definition asks in many shapes, none of them copied from the eval sets."""

    CASES = [
        ("whats a burpee", "burpee"),
        ("So what exactly is photosynthesis?", "Photosynthesis"),
        ("Can you explain what a peninsula is?", "peninsula"),
        ("My kid asked me what a peninsula is and I had no idea.", "peninsula"),
        ("Quick question: what does HIIT stand for?", "high-intensity"),
        ("Do you know what umami is?", "Umami"),
        ("Define metaphor.", "metaphor"),
        ("What is the meaning of onomatopoeia?", "Onomatopoeia"),
        ("What is meant by biodiversity?", "Biodiversity"),
        ("What was the Cold War?", "Cold War"),
        ("What were the Middle Ages?", "Middle Ages"),
        ("I keep hearing about tectonic plates but I don't know what they are.", "plates"),
        ("Hey, what's a fulcrum?", "fulcrum"),
        ("What are decomposers?", "decomposer"),
        ("what is an isosceles triangle", "two sides"),
        ("What does REM sleep mean?", "rapid eye movement"),
        ("I'm into baking lately. What is a roux?", "roux"),
        ("What's a capsule wardrobe?", "capsule wardrobe"),
        ("I'm planning a trip to Japan. What is a ryokan?", "ryokan"),
        ("What is a stepsister?", "stepsister"),
        ("What does the word hyperbole mean?", "exaggeration"),
        ("Tell me, what's an omnivore?", "omnivore"),
        ("What are cumulus clouds and raindrops? Never mind, what is condensation?", "Condensation"),
        ("what is a VPN and how does it work?", "VPN"),
        ("What are HIIT workouts?", "HIIT"),
        ("What's sous vide cooking?", "Sous vide"),
        ("I've read about park and ride but I'm not sure how it works.", "Park and ride"),
    ]

    def test_definitions(self):
        for msg, needle in self.CASES:
            r = ask(msg)
            self.assertEqual(r.module, "glossary", msg)
            self.assertIn(needle.lower(), r.text.lower(), msg)

    def test_heard_of_says_yes(self):
        r = ask("Ever heard of tai chi?")
        self.assertTrue(r.text.startswith("Yes"))
        self.assertIn("Chinese", r.text)
        self.assertIn("Coursera", ask("Have you heard of Coursera? I want to take a course.").text)

    def test_it_refers_back_to_the_named_thing(self):
        self.assertIn("air fryer", ask("I keep seeing ads for air fryers. What are they?").text)
        self.assertIn("Pomodoro", ask("My friend keeps talking about the Pomodoro technique. What is that?").text)
        self.assertIn("Renaissance", ask("I'm reading about the Renaissance. What was it?").text)
        self.assertIn("magnets", ask("We started a unit on magnetism at school. What is it exactly?").text)

    def test_two_terms_together(self):
        text = ask("What are herbivores and carnivores?").text
        self.assertIn("herbivore", text)
        self.assertIn("carnivore", text)

    def test_used_for(self):
        self.assertIn("nails", ask("What do you use a hammer for?").text)
        self.assertIn("egg wash", ask("what's a pastry brush for").text)
        self.assertIn("direction", ask("What is a compass used for?").text)

    def test_explain_and_how_it_works(self):
        self.assertIn("heat", ask("How does a heat pump work?").text)
        self.assertIn("immune", ask("How do vaccines work?").text)
        self.assertIn("sunlight", ask("Can you tell me about photosynthesis?").text)
        self.assertIn("legs", ask("Do you know anything about restless leg syndrome?").text)
        self.assertIn("steep", ask("I'm stuck on the concept of slope in algebra. Can you explain it to me?").text)
        self.assertIn("fraction", ask("We're doing fractions in math class. Can you explain them?").text)
        self.assertEqual(ask("Can you explain the water cycle?").score, 0.70)

    def test_everyday_concepts(self):
        self.assertIn("Danish", ask("My sister keeps talking about hygge. What is it?").text)
        self.assertIn("phone", ask("I want to try a digital detox. What is it exactly?").text)
        self.assertIn("4 seconds", ask("What is box breathing?").text)
        self.assertIn("firstborn", ask("What is birth order?").text)
        self.assertIn("longer", ask("Have you heard of slow travel?").text)
        self.assertIn("Korean", ask("I just started watching K-dramas. What are they?").text)
        self.assertIn("plant", ask("We're studying plants. What is an adaptation?").text)
        self.assertIn("chocolate", ask("What's an Easter egg?").text)
        self.assertIn("hidden", ask("What is an Easter egg in a video game?").text)

    def test_live_values_need_no_article(self):
        self.assertIn("grains", ask("What is a pollen count?").text)
        self.assertIn("ultraviolet", ask("What does UV index mean?").text)

    def test_what_it_does(self):
        self.assertIn("nutrients", ask("I was wondering what the digestive system does.").text)
        self.assertIn("declutter", ask("What do professional organizers do?").text)
        self.assertIn("space", ask("My son wants to be an astronaut. What do they do?").text)
        self.assertIn("oxygen", ask("What is the main function of the lungs?").text)
        self.assertIn("short", ask("What's the significance of cherry blossoms in Japan?").text)

    def test_what_it_does_takes_the_use_text(self):
        # "What do they do?" about a named job or thing answers with what it does, not what it is.
        for msg, needle in (("I'm thinking about becoming a firefighter. What do they do?", "put out fires"),
                            ("My niece wants to become a pharmacist. What do they actually do?", "prescriptions"),
                            ("Our class is learning about park rangers. What is the role of them?", "trails"),
                            ("My friend is a zookeeper. What does that do?", "enclosures"),
                            ("I'm interested in astronauts. What is their job?", "spacewalks")):
            r = ask(msg)
            self.assertEqual(r.module, "glossary", msg)
            self.assertIn(needle, r.text, msg)
            self.assertIn("glossary.it_use:", r.note, msg)
        # Without use text the definition still answers "what does it do".
        self.assertIn("immune system", ask("I keep hearing about the immune system. What does it do?").text.lower())

    def test_what_it_is_used_for(self):
        self.assertIn("egg wash", ask("I was given a pastry brush. What is it used for?").text)
        self.assertIn("mandoline", ask("What is a mandoline? What is it used for?").text.lower())
        # "What is it for?" needs a definition that says what the thing is for, else the module stays quiet.
        self.assertNotEqual(ask("I'm reading about the Renaissance. What was it for?").module, "glossary")

    def test_symbolism_asks(self):
        for msg in ("What do cherry blossoms represent in Japanese culture?",
                    "Why is the cherry blossom so significant to the Japanese?",
                    "My daughter asked what sakura symbolize. Do you know?"):
            r = ask(msg)
            self.assertEqual(r.module, "glossary", msg)
            self.assertIn("symbol", r.text, msg)
        # A definition that says nothing about meaning does not answer what a thing stands for, and
        # the whole phrase must be a name: "the stripes on a zebra" is not "stripes".
        for msg in ("What does a hammer symbolize?", "What do the stripes on a zebra represent?",
                    "Why is a hammer so important?"):
            self.assertNotEqual(ask(msg).module, "glossary", msg)

    def test_qualifier_after_the_name(self):
        self.assertIn("food chain", ask("What are consumers in a food chain?").text)
        self.assertIn("work", ask("What does adaptability mean at work?").text)


class GlossarySenses(unittest.TestCase):
    def test_context_picks_the_meaning(self):
        self.assertIn("baseball", ask("I just started watching baseball. What is a pitch?").text)
        self.assertIn("vibrates", ask("We're doing sound in science. What is pitch?").text)
        self.assertIn("orchestra", ask("I went to my first symphony concert. What does a conductor do in an orchestra? "
                                       "What is a conductor?").text)
        self.assertIn("electricity", ask("What is a conductor?").text)
        self.assertIn("geometry", ask("what is a prism in geometry?").text)
        self.assertIn("rainbow", ask("What is a prism?").text)
        self.assertIn("iron", ask("I'm studying the layers of the Earth. What is the core?").text)
        self.assertIn("abs", ask("My trainer says I need a stronger core for my workouts. What is the core?").text)

    def test_ambiguous_without_context_stays_quiet(self):
        for msg in ("What is a virus?", "What is the core?", "What is a stock?", "What is a base?"):
            self.assertNotEqual(ask(msg).module, "glossary", msg)

    def test_the_cloud_is_computing(self):
        self.assertIn("servers", ask("What is the cloud?").text)
        self.assertIn("droplets", ask("What is a cloud?").text)


class TravelCultureTerms(unittest.TestCase):
    """Holidays, festivals and customs asked about in a trip or a chat (none copied from the eval sets)."""

    def test_festivals_and_customs(self):
        for msg, needle in (("We're flying to Delhi in March, right around Holi. What is Holi exactly?", "powder"),
                            ("Heading to Oaxaca in early November. What's Día de los Muertos?", "ofrendas"),
                            ("What's Songkran? My Thai friend invited me.", "water"),
                            ("Can you tell me what Oktoberfest is?", "Munich"),
                            ("Our hotel in Kyoto is near a shrine. What is a torii?", "Shinto"),
                            ("My coworker celebrates Diwali. What is it?", "lights"),
                            ("what is ramadan", "sunset"),
                            ("Have you heard of Kwanzaa?", "December 26"),
                            ("I'm off to Marrakech. What's a riad?", "courtyard"),
                            ("Going to Honolulu soon. What is a luau?", "feast"),
                            ("What is a siesta in Spain?", "lunch"),
                            ("What does pura vida mean?", "Costa Rica")):
            r = ask(msg)
            self.assertEqual(r.module, "glossary", msg)
            self.assertIn(needle.lower(), r.text.lower(), msg)

    def test_context_picks_the_meaning(self):
        self.assertIn("Venice", ask("We're spending three days in Venice. What is a gondola?").text)
        self.assertIn("cable car", ask("What is a gondola at a ski resort?").text)
        self.assertIn("wild animals", ask("What's a safari?").text)
        self.assertIn("browser", ask("What is Safari on my iPhone?").text)
        # "carnival" is also a funfair, so without a festival word it stays quiet.
        self.assertNotEqual(ask("What is a carnival?").module, "glossary")
        self.assertIn("Lent", ask("What is Carnival in Brazil?").text)


class WeatherTerms(unittest.TestCase):
    """pybot/glossary/weather_climate.py (task #313); messages are invented."""

    def test_weather_terms(self):
        for msg, needle in (("What exactly is absolute zero?", "-273.15"),
                            ("My weather app shows a rain gauge reading. What is a rain gauge?", "container"),
                            ("What's a sun dog? I saw two bright spots by the sun this morning.", "ice crystals"),
                            ("What's graupel?", "pellets"),
                            ("What is the Paris climate agreement?", "2015"),
                            ("What are the dog days of summer?", "Sirius")):
            r = ask(msg)
            self.assertEqual(r.module, "glossary", msg)
            self.assertIn(needle, r.text, msg)

    def test_weather_senses(self):
        self.assertIn("Rocky", ask("We get warm chinook winds here in Calgary. What is a chinook?").text)
        self.assertNotEqual(ask("What is a Chinook?").module, "glossary")
        self.assertIn("slope", ask("We're going skiing in the backcountry. What is an avalanche?").text)
        self.assertNotEqual(ask("What is an avalanche?").module, "glossary")


class GlossaryNearMisses(unittest.TestCase):
    def test_not_definition_questions(self):
        for msg in ("What is the best kettlebell for beginners?",
                    "What is a kettlebell workout like?",
                    "What is the matter?",
                    "What's the time?",
                    "What is the time in Tokyo right now?",
                    "What is the weather like today?",
                    "What's your favorite color?",
                    "What is a good way to learn Spanish?",
                    "What's a popular dessert in France?",
                    "What is the capital of Japan?",
                    "What is the difference between a frog and a toad?",
                    "What is it like being a nurse?",
                    "My dog keeps barking at night. What is wrong with him?",
                    "What are some popular types of cakes?",
                    "What's up?",
                    "What is the moon made of?",
                    "What was the score last night?",
                    "I want to strengthen my core. What is it?",
                    "Can you tell me about your day?",
                    "Can you explain how to change a tire?",
                    "How does the stock market work?",
                    "What does a cat do all day?",
                    "What do you do for fun?",
                    "Tell me about the best places to visit in Italy.",
                    "What's the pollen count?",
                    "What is the UV index today?",
                    "What's the weather forecast for tomorrow?",
                    "What is the exchange rate for euros?",
                    "What is the time zone in Tokyo?",
                    "I'm interested in learning about communication in different cultures. Can you tell me about it?",
                    "Can you explain it? I mix up mass and weight, what is the difference?"):
            self.assertNotEqual(ask(msg).module, "glossary", msg)


class GlossaryData(unittest.TestCase):
    def test_tables_are_well_formed(self):
        allowed = {"term", "aka", "def", "use", "cause", "sense", "no_plural", "exact"}
        for mod in registry.data_modules("pybot.glossary"):
            for raw in getattr(mod, "TERMS", ()):
                self.assertTrue(set(raw) <= allowed, raw.get("term"))
                self.assertTrue(raw["term"] and raw["def"], mod.__name__)
                self.assertLess(len(raw["def"]), 480, raw["term"])
                self.assertLess(len(raw.get("use", "")), 480, raw["term"])

    def test_no_name_has_two_plain_entries(self):
        GLOSSARY.warm()
        for name, entries in GLOSSARY._index.items():
            plain = [t.term for t in entries if not t.sense]
            if len(entries) > 1:
                self.assertLessEqual(len(plain), 1, (name, plain))


if __name__ == "__main__":
    unittest.main()
