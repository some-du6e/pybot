import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.bot import warm
from pybot.modules import fallback
from pybot.understanding.live import is_live
from pybot.understanding.normalize import make_turn


def _module():
    warm()
    return [m for m in registry.modules() if m.name == "fallback"][0]


def topic_id(msg):
    t = _module().topic(make_turn(msg))
    return t.id if t else None


def propose(msg, seed=0):
    from pybot.core.types import Context
    return _module().propose(make_turn(msg), Context(seed, {}, []))[0]


class LiveAndLocalTest(unittest.TestCase):
    LIVE = [
        "When is the next bus to the airport?",
        "What's the weather like today in Boston?",
        "Are there any good pizza places near me?",
        "Is it going to rain tomorrow?",
        "What festivals are happening this weekend in my town?",
        "Is the pharmacy on Main Street open today?",
        "What shipping options do you offer?",
        "I'm visiting my aunt. What's the fastest way to get to the city center from the station?",
        "Are there any farmers markets in my area?",
        "What's the traffic like on the highway right now?",
        "How much are tickets for the science museum?",
        "I'm looking for music festivals this summer. Do you know any good ones?",
        "Should I bring an umbrella today?",
        "Is there a storm warning for tonight?",
        "When does the last train to Brooklyn leave?",
        "Are there any delays on the Red Line?",
        "What time does Target close tonight?",
        "Is the new Zelda game out yet?",
        "Who won the game last night?",
        "Where is my package? It was supposed to come yesterday.",
        "Is it cold outside right now?",
    ]

    def test_live_asks_keep_the_honest_reply(self):
        for msg in self.LIVE:
            self.assertTrue(is_live(make_turn(msg)), msg)
            c = propose(msg)
            self.assertIn(c.text, fallback.GENERIC_Q + fallback.GENERIC_S, msg)
            self.assertEqual(c.score, 0.01)

    def test_time_words_alone_are_not_live(self):
        for msg in ["I'm cooking for friends tonight. Any tips for plating?",
                    "I've got a big game tomorrow and I'm really nervous. Any tips?",
                    "A storm is coming tonight. How should I prepare?",
                    "I'm going hiking tomorrow, what should I pack?",
                    "My mom's birthday is this weekend. Any gift ideas?"]:
            self.assertFalse(is_live(make_turn(msg)), msg)
            self.assertNotIn(propose(msg).text, fallback.GENERIC_Q + fallback.GENERIC_S, msg)

    def test_local_crafts_abroad_are_not_local(self):
        self.assertFalse(is_live(make_turn("I'm visiting Peru next month. What local dishes should I try?")))


class EveryAreaTest(unittest.TestCase):
    CASES = [
        ("My terrier keeps barking at the mailman, how do I stop it?", "pets.barking"),
        ("We just brought home a rescue kitten. How do I help her settle in?", "pets.new_pet"),
        ("My twin daughters argue all the time, is that normal?", "family.siblings"),
        ("Any ideas for celebrating my parents' 40th anniversary?", "family.anniversary"),
        ("There's black mildew in the corner of my shower, how do I get rid of it?", "home.bathroom"),
        ("My kitchen sink drains really slowly. What can I try before calling a plumber?", "home.plumbing"),
        ("Any ideas for a healthy snack I can take to the office?", "food.snacks"),
        ("What are some classic Thai dishes I should try?", "food.thai"),
        ("What oil should I use to deep fry fish?", "cooking.frying"),
        ("How long do I boil potatoes for mash?", "cooking.potatoes"),
        ("I rolled my ankle playing football, what should I do?", "health.sprain"),
        ("How much water should a grown man drink in a day?", "health.hydration"),
        ("What should I eat to build muscle?", "fitness.muscle_food"),
        ("How many days a week should I lift to build muscle?", "fitness.muscle"),
        ("I keep skipping the gym. How do I stay motivated to work out?", "fitness.motivation"),
        ("Why do I keep having nightmares about falling?", "sleep.dreams"),
        ("My laptop has gotten really slow, what can I do?", "tech.slow_device"),
        ("Is it safe to use the same password everywhere?", "tech.security"),
        ("How do I ask my boss for a raise?", "work.raise"),
        ("Any tips for a video job interview next week?", "work.interview"),
        ("Any tips for taking better notes in lectures?", "edu.notes"),
        ("What are good apps to help my 5 year old learn to read?", "edu.kids_apps"),
        ("How can I find coupon codes before I buy things online?", "shop.deals"),
        ("How do I beat jet lag after a long flight to Tokyo?", "travel.jet_lag"),
        ("What should I put in my carry-on for a two-week trip?", "travel.packing"),
        ("How often should I change the oil in my car?", "transport.car_care"),
        ("Is it worth buying an electric car if I can charge at home?", "transport.ev"),
        ("How should I prepare for a hurricane?", "weather.storm_safety"),
        ("Why is the sky blue?", "weather.sky_blue"),
        ("Can you recommend a good board game for four players?", "ent.board_games"),
        ("I want to start knitting, where do I begin?", "hobbies.needlework"),
        ("Is ukulele easier than guitar for a beginner?", "music.instrument_choice"),
        ("Who is the greatest basketball player of all time?", "sports.basketball"),
        ("What should I wear to a job interview at a bank?", "fashion.interview"),
        ("How do I keep my wool suit from wrinkling on a trip?", "fashion.suit_care"),
        ("Can you explain how the water cycle works?", "school.water_cycle"),
        ("What are the three types of rock?", "school.rocks"),
        ("How do polar bears stay warm in the Arctic?", "school.polar_bears"),
        ("What's the time difference between New York and London?", "school.time_zones"),
        ("My cat is bored. What kind of pet toys are safest?", "pets.toys"),
        ("What are some healthy food options for an older dog?", "pets.food"),
        ("What are the benefits of adopting an older cat from a shelter?", "pets.adopt_senior"),
        ("What are good brands of running sneakers?", "fashion.sneakers"),
        ("What colors of scarves are in style this winter?", "fashion.scarves"),
        ("Any tips for finding parking at a busy mall?", "transport.parking"),
        ("Do I need to book a cab in advance for a 5am flight?", "transport.taxi"),
        ("Can you suggest some hidden gem destinations in Europe?", "travel.hidden_gems"),
        ("What are some benefits of buying in bulk at Costco?", "food.bulk"),
        ("How much should I keep in an emergency fund?", "money.emergency_fund"),
        ("What's the fastest way to pay off my credit card debt?", "money.debt"),
        ("How do I cook a steak in a pan?", "cooking.steak"),
        ("I'm out of eggs. What can I use instead of eggs in muffins?", "cooking.substitutes"),
        ("How do I write a resignation letter?", "work.quitting"),
        ("My car won't start this morning. How do I jump start it?", "transport.jump_start"),
        ("The airline lost my luggage. What should I do?", "travel.lost_luggage"),
        ("What causes thunder and lightning?", "weather.storm_science"),
        ("My dog is the jealous type. How do I introduce him to our new kitten?", "pets.introductions"),
        ("My kitchen trash can smells awful. How do I get rid of the odor?", "home.odors"),
        ("I'm new to the gym. Which machines should I use for my legs?", "fitness.legs"),
        ("I want to eat healthier but I can't control my portions.", "food.portions"),
        ("What color tie goes with a black suit for a wedding?", "fashion.wedding"),
        ("How can I keep my apartment cool without AC?", "home.keep_cool"),
        ("How do I get a red wine stain out of my carpet?", "home.carpet"),
        ("What's the best way to hang a heavy mirror?", "home.hanging"),
        ("Is it worth putting solar panels on my house?", "home.solar"),
        ("How do I drive safely on icy roads?", "transport.winter_driving"),
        ("The check engine light came on. What does it mean?", "transport.warning_lights"),
        ("How long is a marathon?", "sports.marathon"),
        ("What's a good sport for my 5 year old?", "sports.kids"),
        ("Can you recommend some good horror movies?", "ent.horror"),
        ("Which streaming service has the best shows?", "ent.streaming"),
        ("What music streaming app is best?", "music.streaming"),
    ]

    def test_unseen_messages_find_their_topic(self):
        for msg, want in self.CASES:
            self.assertEqual(topic_id(msg), want, msg)

    def test_topical_replies_are_short_and_low(self):
        for msg, _ in self.CASES:
            c = propose(msg)
            self.assertLess(c.score, 0.1, msg)
            self.assertLessEqual(len(c.text), 300, msg)
            self.assertTrue(c.note, msg)

    def test_real_answers_still_win(self):
        # a module with a real answer beats the topical fallback
        c = Bot(seed=1).respond("hello")
        self.assertEqual(c.module, "smalltalk")


class NearMissTest(unittest.TestCase):
    def test_prefixes_do_not_leak(self):
        self.assertEqual(topic_id("My little brother swallowed a coin, what should I do?"), "health.swallowed")
        self.assertEqual(topic_id("What are the basics of lab safety for my chemistry class?"), "school.lab_safety")
        self.assertNotEqual(topic_id("For example, how do I make my resume stand out?"), "edu.study")
        self.assertNotEqual(topic_id("How do you pronounce quinoa?"), "school.parts_of_speech")
        self.assertNotEqual(topic_id("I woke up with a stiff neck this morning"), "cooking.stir_fry")
        self.assertNotEqual(topic_id("I'm unclear on how to set up my new router"), "family.general")
        self.assertNotEqual(topic_id("We are raising a puppy and want to feed him well"), "pets.toxic_food")

    def test_context_words_do_not_steal_the_topic(self):
        self.assertEqual(topic_id("I have a new puppy at home and house training is going badly."), "pets.house_training")
        self.assertEqual(topic_id("I'm going to a music festival in July. What should I pack?"), "ent.festival_packing")
        self.assertNotEqual(topic_id("I'm planning a trip to the Grand Canyon. When should I visit?"), "school.landforms")
        self.assertNotEqual(topic_id("I want to learn a musical instrument but can't pick one."), "ent.theater")
        self.assertNotEqual(topic_id("My team at work keeps missing deadlines because nobody communicates."), "sports.coaching")

    def test_area_defaults_do_not_answer_questions_of_fact(self):
        # only the Family default matches, and its general tip can't answer this
        self.assertIn(propose("What is the oldest family business in the world?").text, fallback.GENERIC_Q)
        # but it still helps with a vague ask
        self.assertNotIn(propose("Things have been tense with my in-laws lately. Any advice?").text, fallback.GENERIC_Q)

    def test_no_topic_keeps_the_old_reply(self):
        c = propose("Hmm, what about that thing I mentioned?")
        self.assertIn(c.text, fallback.GENERIC_Q)

    def test_wanting_to_learn_gets_the_explanation(self):
        # The glossary answers it now, above the fallback's teacher topic.
        text = Bot(0).respond("I'm a teacher and I'm interested in learning more about flipped classrooms.").text
        self.assertIn("at home", text)

    def test_list_slots_answer_the_topic_not_one_question(self):
        # a list ask about senior pets' health must not get the adoption pitch
        self.assertNotIn("second chance", propose("What are some common health issues in senior cats?").text)

    def test_good_news_gets_congratulations(self):
        self.assertTrue(propose("We just adopted a puppy! Any tips for the first week?").text.startswith(
            "Congratulations on the new puppy!"))
        self.assertTrue(propose("I have a new kitten at home and she keeps hiding.").text.startswith(
            "Congratulations on the new kitten!"))


class TableTest(unittest.TestCase):
    def test_topics_are_well_formed(self):
        seen = set()
        for mod in registry.data_modules("pybot.topics"):
            for t in getattr(mod, "TOPICS", ()):
                self.assertNotIn(t["id"], seen)
                seen.add(t["id"])
                self.assertTrue(t.get("any"), t["id"])
                self.assertTrue(t.get("tip") or t.get("fact"), t["id"])
                for k in ("tip", "list", "howto", "fact", "yesno"):
                    for text in ((t[k],) if isinstance(t.get(k), str) else t.get(k) or ()):
                        # fashion.general's situation-first tip runs to about 350 characters.
                        self.assertLessEqual(len(text), 360, t["id"] + "." + k)
        self.assertGreater(len(seen), 300)


if __name__ == "__main__":
    unittest.main()
