import re
import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.bot import warm
from pybot.core.types import Context
from pybot.understanding import predicate
from pybot.understanding.normalize import make_turn


def pred(msg):
    p = predicate.parse(make_turn(msg))
    return (p.family, p.neg) if p else None


def fallback_reply(msg, seed=0):
    warm()
    fb = [m for m in registry.modules() if m.name == "fallback"][0]
    return fb.propose(make_turn(msg), Context(seed, {}, []))[0].text


class ParseTest(unittest.TestCase):
    CASES = [
        ("Is coffee bad for you?", ("healthy", True)),
        ("Are eggs healthy?", ("healthy", False)),
        ("Is it unhealthy to eat pasta every night?", ("healthy", True)),
        ("I just started drinking green tea. Is it good for you?", ("healthy", False)),
        ("Is it safe to swim right after eating?", ("safe", False)),
        ("Is hiking dangerous?", ("safe", True)),
        ("My son wants to play rugby. Is it a dangerous sport?", ("safe", True)),
        ("Is chocolate bad for dogs?", ("safe", True)),
        ("Is it risky to travel alone in South America?", ("safe", True)),
        ("Is it okay to nap in the afternoon?", ("okay", False)),
        ("Is it bad to sleep with the TV on?", ("okay", True)),
        ("Is it fine to wear sneakers to the office?", ("okay", False)),
        ("Is it rude to leave a party early?", ("polite", True)),
        ("Would it be inappropriate to wear jeans to a funeral?", ("polite", True)),
        ("Is it weird to go to a comedy show alone?", ("normal", True)),
        ("I'm learning to swim as an adult. Is it embarrassing?", ("normal", True)),
        ("Is it common to feel tired after a long flight?", ("normal", False)),
        ("I'm interested in pickleball. Is it popular?", ("popular", False)),
        ("Is soccer popular in the United States?", ("popular", False)),
        ("Is golf a popular sport?", ("popular", False)),
        ("I'm thinking of getting solar panels. Are they worth it?", ("worth", False)),
        ("Is it worth buying an electric car?", ("worth", False)),
        ("Are designer handbags a waste of money?", ("worth", True)),
        ("Is it a good idea to buy a used car?", ("idea", False)),
        ("Would it be a bad idea to quit my job before finding another one?", ("idea", True)),
        ("Is Python a good first language?", ("good", False)),
        ("I love board games. Are they good for kids?", ("good", False)),
        ("Is walking good exercise?", ("good", False)),
        ("Should I stretch before running?", ("should", False)),
        ("Should we book the hotel now?", ("should", False)),
        ("Do I need a visa to visit Canada?", ("need", False)),
        ("Do I need to warm up before lifting weights?", ("need", False)),
        ("Is it necessary to wear a helmet when cycling?", ("need", False)),
        ("Do plants need sunlight to grow?", ("need", False)),
        ("Is sunscreen necessary on cloudy days?", ("need", False)),
        ("Do I have to tip the movers?", ("need", False)),
        ("Can I freeze cooked rice?", ("can", False)),
        ("Can hamsters live together?", ("can", False)),
        ("Is it possible to learn a language in six months?", ("can", False)),
        ("Can you get sick from being cold?", ("can", False)),
        ("Is knitting hard to learn?", ("hard", False)),
        ("I'm going to Paris. Is the metro easy to use?", ("hard", True)),
        ("Is yoga good for beginners?", ("hard", True)),
        ("I'm 45. Am I too old to learn the piano?", ("late", False)),
        ("Is it too late to plant tomatoes?", ("late", False)),
        ("I'm thinking of buying an air purifier. Do they really work?", ("works", False)),
        ("Does stretching help prevent injuries?", ("works", False)),
        ("I've been feeling stressed. Can exercise help?", ("works", False)),
        ("Is meditation effective for anxiety?", ("works", False)),
        ("Is eight hours of sleep enough?", ("enough", False)),
        ("Can I get enough protein on a vegan diet?", ("enough", False)),
        ("I'm planning a trip to Iceland. Is it expensive?", ("cost", False)),
        ("Is it cheaper to cook at home?", ("cost", True)),
        ("Is it legal to drive barefoot?", ("legal", False)),
        ("Are e-scooters allowed on the sidewalk?", ("legal", False)),
        ("Is it illegal to swim in a lake?", ("legal", True)),
        ("Is bamboo fabric eco-friendly?", ("eco", False)),
        ("Is it a problem if my cat skips a meal?", ("worry", False)),
        ("Should I be worried about my dog's cough?", ("worry", False)),
        ("I was wondering if it's safe to eat raw cookie dough.", ("safe", False)),
        ("Do you think I should get a dog?", ("should", False)),
    ]

    # Requests and other asks shaped like yes/no questions: no predicate, so replies stay as they were.
    NOT_YESNO = [
        "Do you have any tips?",
        "Can you recommend a good restaurant in Rome?",
        "Can you help me plan a trip to Spain?",
        "Do you know any good books about history?",
        "Is there a good app for budgeting?",
        "Could you suggest some ideas for a birthday party?",
        "Would you recommend a laptop for college?",
        "Can you tell me about the Eiffel Tower?",
        "Do you have any suggestions for a rainy day?",
        "Are there any good hiking trails near Denver?",
        "Can you give me a recipe for pancakes?",
        "Is there a way to make bread without yeast?",
        "Can you explain how photosynthesis works?",
        "Do you know of any fun games for kids?",
        "Could you help me write a cover letter?",
        "Can you suggest a healthy breakfast?",
        "Do you have a favorite movie?",
        "What are some healthy snacks?",
        "How do I stay safe while hiking?",
        "Should I fly or take the train to Chicago?",
        "Is it better to run in the morning or the evening?",
        "Is fast food cheaper than cooking at home?",
        "Are frozen vegetables as good as fresh ones?",
        "Is it true that goldfish have a three second memory?",
        "Is it normal to feel tired after lunch?",
        "Is a tomato a fruit?",
        "Do you think it's because of the cold weather?",
    ]

    def test_families(self):
        for msg, want in self.CASES:
            self.assertEqual(pred(msg), want, msg)

    def test_requests_are_not_verdict_asks(self):
        for msg in self.NOT_YESNO:
            self.assertIsNone(pred(msg), msg)

    def test_flip(self):
        self.assertEqual(predicate.flip("Yes, it's safe."), "No, it's safe.")
        self.assertEqual(predicate.flip("Not really: it's easy."), "Yes: it's easy.")
        self.assertEqual(predicate.flip("Generally, yes: fine."), "Generally, no: fine.")
        self.assertEqual(predicate.flip("Usually, yes: harmless."), "Usually not: harmless.")
        self.assertEqual(predicate.flip("It depends on the dog."), "It depends on the dog.")
        self.assertEqual(predicate.flip("Notable fact."), "Notable fact.")


class FallbackVerdictTest(unittest.TestCase):
    # (message, start of the reply): the verdict comes first and flips for the opposite word.
    CASES = [
        ("Is coffee bad for you?", "No,"),
        ("Is it okay to drink coffee every day?", "Yes,"),
        ("Is green tea healthy?", "Yes,"),
        ("Is it safe to swim right after eating?", "Yes,"),
        ("Is it dangerous to go swimming after lunch?", "No,"),
        ("Is it weird to go to the movies by myself?", "No,"),
        ("Is it strange to see a concert alone?", "No,"),
        ("I'm thinking about taking up knitting. Is it hard to learn?", "No,"),
        ("Is crochet easy for beginners?", "Yes,"),
        ("I'm going camping for the first time. Is it safe to camp alone?", "Generally, yes"),
        ("Is hiking dangerous?", "Generally, no"),
        ("Do I need a passport to fly to Mexico?", "Yes,"),
        ("Do I need a visa for Thailand?", "It depends"),
        ("Am I too old to learn guitar at 50?", "No,"),
        ("Is it too late to learn Spanish at 60?", "No,"),
        ("I'm 40. Is it too late to start playing the drums?", "No,"),
        # the generic instrument cells; guitar and piano have only hard and late cells of their own
        ("Can I teach myself an instrument with YouTube?", "Yes,"),
        ("Is it worth learning an instrument as an adult?", "Yes,"),
        ("Are solar panels worth it?", "Usually, yes"),
        ("Is meal prep worth the effort?", "Yes,"),
        ("Is it cheaper to cook at home than eat out?", None),
        ("I'm trying to save money. Is it cheaper to cook at home?", "Yes,"),
        ("Is buying in bulk cheaper?", "Yes,"),
        ("Do I need an expensive camera to get into photography?", "No,"),
        ("Is sunscreen necessary when it's cloudy?", "Yes,"),
        ("Is it bad to sleep with the TV on?", "Yes:"),
        ("Is it okay to scroll in bed before sleeping?", "Not really"),
        ("Is it okay to take a nap every afternoon?", "Yes,"),
        ("Is melatonin safe?", "Generally, yes"),
        ("Can you catch a cold from going outside with wet hair?", "Not directly"),
        ("Is it a good idea to buy a used car?", "Yes,"),
        ("Are board games good for kids?", "Yes,"),
        ("Is running bad for your knees?", "No,"),
        ("Is it safe to go running in the rain?", "Yes,"),
        ("Is yoga good for beginners?", "Yes,"),
        ("Do air purifiers really work?", "Yes,"),
        ("Do I need primer before painting my bedroom?", "Not always"),
        ("Is it hard to start composting?", "No,"),
        ("Are eggs bad for you?", "No,"),
        ("Is pasta unhealthy?", "No,"),
        ("Is it safe to eat undercooked chicken?", "No,"),
        ("Is rare steak safe to eat?", "Yes,"),
        ("Is it safe to leave cooked food out overnight?", "No,"),
        ("Is snoring dangerous?", "Usually not"),
        ("Is travel insurance worth it?", "Usually, yes"),
        ("Is it safe to travel by plane?", "Yes,"),
        ("Is Python a good first language to learn?", "Yes,"),
        ("Am I too old to learn to code?", "No,"),
        ("Do I need an emergency fund?", "Yes,"),
        ("Is it hard to learn Japanese?", "It depends"),
        ("Can I get enough protein as a vegetarian?", "Yes,"),
        ("Is it okay to ask my boss for a raise?", "Yes,"),
        ("Is it safe for teenagers to lift weights?", "Yes,"),
        ("Do I need a fishing license?", "Usually, yes"),
        ("Do I need to floss every day?", "Yes,"),
        ("Are cruises safe?", "Yes,"),
    ]

    # Same topics, asks the cells were not written for: the topic's own tip answers.
    KEEP_TIP = [
        "Is coffee safe during pregnancy?",
        "Is it okay to give my dog coffee?",
        "Can I freeze bread dough?",
        "Is memory foam good for back pain?",
        "Is a smartphone camera good enough for travel photos?",
        "Are protein shakes healthy?",
    ]

    def test_verdict_first(self):
        for msg, start in self.CASES:
            text = fallback_reply(msg)
            if start is None:
                continue
            self.assertTrue(text.startswith(start), "%s -> %s" % (msg, text))

    def test_cells_stay_in_their_lane(self):
        for msg in self.KEEP_TIP:
            text = fallback_reply(msg)
            self.assertFalse(re.match(r"(?:Yes|No|Not really|Generally|Usually)\b", text), "%s -> %s" % (msg, text))


class CellTableTest(unittest.TestCase):
    OPENERS = re.compile(r"(?:Yes|No|Not really|Not at all|Generally, (?:yes|no)|Usually, yes|Usually not)\b")

    def test_cells_are_well_formed(self):
        topics = {}
        for mod in registry.data_modules("pybot.topics"):
            for t in getattr(mod, "TOPICS", ()):
                topics[t["id"]] = t
        cells = []
        for mod in registry.data_modules("pybot.topics"):
            for tid, c in getattr(mod, "YESNO", {}).items():
                self.assertIn(tid, topics)
                cells.extend((tid, k, v) for k, v in c.items())
        for tid, t in topics.items():
            if isinstance(t.get("yesno"), dict):
                cells.extend((tid, k, v) for k, v in t["yesno"].items())
        self.assertGreater(len(cells), 100)
        for tid, key, value in cells:
            if key == "not":
                continue
            self.assertIn(key.split(":")[0], predicate.FAMILIES, tid + " " + key)
            for text in ((value,) if isinstance(value, str) else value):
                self.assertLessEqual(len(text), 250, tid + " " + key)
                # a yes or no in the opening clause must be an opener the flip understands
                first = re.split(r"[:;.]", text, 1)[0].lower()
                if key.split(":")[0] in predicate.FLIPPED and not self.OPENERS.match(text):
                    self.assertNotRegex(first, r"\b(?:yes|no|not)\b", tid + " " + key)


class PopularTest(unittest.TestCase):
    CASES = [
        ("Is knitting a popular hobby?", "knitting", "Yes"),
        ("I'm getting into jazz. Is it still popular today?", "jazz", "It still"),
        ("Are escape rooms popular with teenagers?", "escape_rooms", "Yes"),
        ("I love sushi. Is it popular outside Japan?", "sushi", "Yes"),
        ("My son plays Minecraft all day. Is it really that popular?", "minecraft", "Yes"),
        ("Is chess dying?", "chess", "No"),
        ("Do you think birdwatching is popular?", "birdwatching", "Yes"),
        ("Is country music big in Australia?", "country", "Yes"),
        ("Are e-bikes popular in Europe?", "ebikes", "Yes"),
        ("I'm thinking about a cruise. Are they popular?", "cruises", "Yes"),
    ]
    NOT_POPULAR = [
        "What are some popular hobbies?",
        "Who is the most popular K-pop group?",
        "Is pineapple pizza popular?",
        "Is roller skating popular?",
        "Is rock climbing dangerous?",
        "Is it common to feel nervous at karaoke?",
        "Is golf a popular sport?",
    ]

    def setUp(self):
        warm()
        self.mod = [m for m in registry.modules() if m.name == "popular"][0]

    def test_answers_verdict_first(self):
        for msg, rid, start in self.CASES:
            out = self.mod.propose(make_turn(msg), Context(0, {}, []))
            self.assertTrue(out, msg)
            self.assertEqual(out[0].note, rid, msg)
            self.assertTrue(out[0].text.startswith(start), "%s -> %s" % (msg, out[0].text))

    def test_other_asks_are_left_alone(self):
        for msg in self.NOT_POPULAR:
            self.assertEqual(self.mod.propose(make_turn(msg), Context(0, {}, [])), [], msg)


VERDICT_OPENER = re.compile(r"(?:Yes|No|Not really|Not always|Not directly|Generally|Usually|It depends)\b")


def module_reply(name, msg):
    warm()
    mod = [m for m in registry.modules() if m.name == name][0]
    out = mod.propose(make_turn(msg), Context(0, {}, []))
    return out[0].text if out else ""


class VerdictModuleTest(unittest.TestCase):
    # (message, start of the verdicts module's reply): keyed cells written for the sub-question.
    # Checked on the module itself: a specific module (cook_items, sleep_aspects, hobby_talk)
    # that answers the same ask verdict-first may win the turn, which is fine.
    CASES = [
        ("Can I freeze cooked rice?", "Yes, cooked rice"),
        ("Can you freeze milk?", "Yes, milk"),
        ("Is it okay to freeze bread?", "Yes, bread"),
        ("Can I freeze lettuce for later?", "Not really"),
        ("Is it safe to eat eggs after the expiration date?", "It depends on the label"),
        ("Should I stretch before running?", "Yes, but keep it dynamic"),
        ("Is it okay to take a nap in the afternoon?", "Yes, a short nap"),
        ("I'm thinking about taking up crochet. Is it hard to learn?", "No, knitting and crochet"),
    ]
    # Whichever module answers these, the bot's reply leads with the verdict.
    BOT_LEADS = [
        "Can I freeze cooked rice?",
        "Can you freeze milk?",
        "Is it okay to freeze bread?",
        "Can I freeze lettuce for later?",
        "Is it okay to take a nap in the afternoon?",
        "I'm thinking about taking up crochet. Is it hard to learn?",
        "Can I teach myself guitar with YouTube?",
        "Is it worth learning the piano as an adult?",
    ]

    def test_keyed_cells(self):
        for msg, start in self.CASES:
            text = module_reply("verdicts", msg)
            self.assertTrue(text.startswith(start), "%s -> %s" % (msg, text))

    def test_bot_leads_with_verdict(self):
        for msg in self.BOT_LEADS:
            c = Bot(seed=0).respond(msg)
            self.assertTrue(VERDICT_OPENER.match(c.text), "%s -> %s %s" % (msg, c.module, c.text))

    def test_context_topic_needs_a_pointing_ask(self):
        # the ask names its own subject (stream water), so the hiking safety cell must not answer
        c = Bot(seed=0).respond("I'm going hiking next week. Is it safe to drink water from streams?")
        self.assertNotEqual(c.module, "verdicts", c.text)


class EnoughTest(unittest.TestCase):
    # computed verdicts on the user's own numbers
    CASES = [
        ("Lights out at 10:45 pm, alarm at 6:15 am. Enough sleep?", "Yes, that's about 7.5 hours"),
        ("I fall asleep around midnight and get up at 8, is that enough?", "Yes, that's about 8 hours"),
        ("Only 5 hours most nights for me. Is that bad?", "Yes, it's on the short side"),
        ("Is 10 hours of sleep too much?", "Yes, a little"),
        ("My 9 year old gets 8 hours a night, is that enough?", "Probably not: 8 hours is less than the 9 to 12"),
        ("I'm 16 and I sleep 7 hours. Am I getting enough sleep?", "Probably not: 7 hours is less than the 8 to 10"),
        ("I work 10 hours a day and sleep 6. Is that okay?", "Probably not: 6 hours"),
        ("I had a bad week. I sleep 8 hours a night. Is that enough?", "Yes, 8 hours"),
        ("Four glasses of water daily, is that enough?", "Probably not: about 1 liter"),
        ("Roughly 2 liters of water a day, enough?", "Yes, 2 liters"),
        ("Gym 3 times a week, 30 minutes each. Enough?", "It's a good start"),
        ("A 20 minute run every day, is that enough exercise?", "Yes, that's about 140 minutes"),
        ("My watch says 5,000 steps a day. Enough?", "It's a good start: 5,000 steps"),
    ]
    LEFT_ALONE = [
        "How many hours of sleep do I need?",
        "I sleep 8 hours but I'm still tired. Is that normal?",
        "I study 3 hours a day. Is that enough?",
        "Is it bad to sleep with the TV on?",
    ]

    def test_computed_verdicts(self):
        for msg, start in self.CASES:
            text = module_reply("enough", msg)
            self.assertTrue(text.startswith(start), "%s -> %s" % (msg, text))
            self.assertLessEqual(len(text), 320, msg)

    def test_bot_answers_with_the_users_numbers(self):
        # steps asks are left out: knowledge transport.walking.steps_target (0.71) gives the
        # 7,000 to 10,000 target, which answers them too
        for msg, start in self.CASES:
            if "steps" in msg:
                continue
            c = Bot(seed=0).respond(msg)
            self.assertEqual(c.module, "enough", "%s -> %s %s" % (msg, c.module, c.text))

    def test_no_number_no_answer(self):
        for msg in self.LEFT_ALONE:
            self.assertNotEqual(Bot(seed=0).respond(msg).module, "enough", msg)


class SchoolCellTest(unittest.TestCase):
    CASES = [("Do plants need sunlight to grow?", "Yes, plants need light"),
             ("Do plants need water to survive?", "Yes, every plant needs water"),
             ("Does a plant need soil to grow?", "Not always")]

    def test_plants_need(self):
        for msg, start in self.CASES:
            text = module_reply("verdicts", msg)
            self.assertTrue(text.startswith(start), "%s -> %s" % (msg, text))

    def test_bot_answers_water_and_soil(self):
        # the sunlight ask goes to knowledge weather.sun.plants, which explains photosynthesis
        for msg, start in self.CASES[1:]:
            text = Bot(seed=0).respond(msg).text
            self.assertTrue(text.startswith(start), "%s -> %s" % (msg, text))


if __name__ == "__main__":
    unittest.main()
