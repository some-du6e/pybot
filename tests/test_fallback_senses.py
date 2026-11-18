"""Word senses (pybot/understanding/senses.py): a trigger word used in another sense must
not pick the fallback topic of its usual sense ("my toilet keeps running" is not about the
sport), the usual sense must still reach its topic, and the other senses that have a topic of
their own (pybot/topics/other_senses.py) reach it. All messages are invented."""

import re
import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.bot import warm
from pybot.understanding import senses
from pybot.understanding.normalize import make_turn


def _module():
    warm()
    return [m for m in registry.modules() if m.name == "fallback"][0]


def topic_id(msg):
    t = _module().topic(make_turn(msg))
    return t.id if t else None


class OtherSenseTest(unittest.TestCase):
    # (message, the usual-sense topic it used to get and must not get)
    CASES = [
        ('My toilet keeps running all night, how do I fix it?', 'fitness.running'),
        ("The kitchen faucet keeps running even when it's turned off.", 'fitness.running'),
        ("We're running out of milk and I can't go to the store until tomorrow.", 'fitness.running'),
        ("I'm running low on money this month. How can I cut back?", 'fitness.running'),
        ('My laptop is running really hot. Is that bad?', 'fitness.running'),
        ("What's the longest running TV show ever?", 'fitness.running'),
        ("I'm thinking of running for student council. Any advice for my speech?", 'fitness.running'),
        ('My son has a runny nose and is running a fever. What should I do?', 'fitness.running'),
        ('How do I keep my small business running smoothly?', 'fitness.running'),
        ("Is it safe to leave the dishwasher running when I'm out?", 'fitness.running'),
        ('I got waitlisted at my dream school. What should I do?', 'sleep.dreams'),
        ('I just landed my dream job! How do I get ready for the first week?', 'sleep.dreams'),
        ('How do I become a substitute teacher?', 'food.swaps'),
        ('Does it matter which college I go to?', 'school.matter'),
        ('No matter what I do, my tomatoes keep dying. Any ideas?', 'school.matter'),
        ('Our substitute teacher left no plans. What can the class do?', 'food.swaps'),
        ("I've just started watching Formula 1. How does a race weekend work?", 'edu.math'),
        ('Is Formula E slower than Formula One?', 'edu.math'),
        ("We're switching our baby to a new formula. Any tips?", 'edu.math'),
        ('How many scoops of formula go in a bottle for a newborn?', 'edu.math'),
        ('Who composed The Four Seasons?', 'school.seasons'),
        ('Have you ever stayed at a Four Seasons hotel? Are they worth it?', 'school.seasons'),
        ("What's the past tense of swim?", 'health.stress'),
        ('What is the future tense in Spanish?', 'health.stress'),
        ("Which syllable gets stressed in the word computer?", 'health.stress'),
        ("How do engineers measure the stress on a steel beam?", 'health.stress'),
        ('How do I organize my garden shed?', 'home.garden_start'),
        ('How do I iron a dress shirt without a crease?', 'health.vitamins'),
        ('My hard drive is almost full. What can I delete?', 'transport.general'),
        ("What's the best way to cool down a hot room?", 'fitness.warmup'),
        ('I have a cold sore on my lip. What can I do?', 'health.immune'),
        ('How do I deal with a cold shoulder from a coworker?', 'shop.deals'),
        ('Have you seen the trailer for the new Marvel movie?', 'hobbies.hiking'),
        ("We're thinking of buying a travel trailer. Is it worth it?", 'hobbies.hiking'),
        ('Is a trampoline safe for a 4 year old?', 'transport.transit'),
        ('I caught a virus and I feel awful. How long does it last?', 'tech.security'),
        ('How do I deal with a difficult coworker?', 'shop.deals'),
        ("How do I deal with my toddler's tantrums?", 'shop.deals'),
        ("What's a good way to deal with jet lag?", 'shop.deals'),
        ("I can't deal with the heat this summer. Any tips?", 'shop.deals'),
        ('How do I build a raised garden bed out of wood planks?', 'fitness.core'),
        ("What's the best way to deal with fleas in the house?", 'shop.deals'),
        ('How can I deal with my anxiety before a flight?', 'shop.deals'),
        ("How should I deal with my teenager's attitude?", 'shop.deals'),
        ("What's the deal with daylight saving time?", 'shop.deals'),
        ('Is it a big deal if I miss one workout?', 'shop.deals'),
        ("I'm trying to work out a schedule for my family. Any tips?", 'fitness.kids'),
        ('My hard drive is making clicking noises. Is it dying?', 'transport.general'),
        ('What should I wear to watch a soccer match?', 'fashion.colors'),
        ('My iron leaves brown marks on my clothes. How do I clean it?', 'health.vitamins'),
        ('What golf irons are good for beginners?', 'health.vitamins'),
        ("Have you been to Olive Garden? What's good there?", 'home.garden_start'),
        ('My son is in tenth grade and struggling with chemistry.', 'travel.camping'),
        ('Is a trampoline worth buying for the backyard?', 'transport.transit'),
        ('What do whales eat besides plankton?', 'fitness.core'),
        ("What's the difference between the police and the authorities?", 'hobbies.reading'),
        ('How do I make crispy spring rolls at home?', 'home.general'),
        ('My toilet keeps running. What should I check?', 'fitness.running'),
        ('How do you deal with homesickness at college?', 'shop.deals'),
        ("It's not a big deal, but my cat keeps scratching the couch.", 'shop.deals'),
        ('We keep running out of time on weekends. How do I plan better?', 'fitness.running'),
        ('The dryer is running but not heating up.', 'fitness.running'),
        ("I'm running behind on my thesis. How do I catch up?", 'fitness.running'),
        ("Should I keep the AC running while I'm at work?", 'fitness.running'),
        ('My mom is running for mayor! How can I help her campaign?', 'fitness.running'),
        ("I'm running errands all weekend, any tips to save time?", 'fitness.running'),
        ('When do I use the present perfect tense?', 'health.stress'),
        ('How many tenses are there in English?', 'health.stress'),
        ('My kids are driving me nuts this summer.', 'transport.general'),
        ('How do I cool down my car quickly in summer?', 'fitness.warmup'),
        ("What's the fastest way to cool down a hot drink?", 'fitness.warmup'),
        ('Can I use pallet wood planks for a shelf?', 'fitness.core'),
        ('Is it a virus or bacteria if my throat hurts?', 'tech.security'),
        ("What's the difference between a 7 iron and a 9 iron?", 'health.vitamins'),
        ('What should I order at Olive Garden?', 'home.garden_start'),
        ('Any ideas for a garden party menu?', 'home.garden_start'),
        ('I want to reflect on my goals for next year.', 'school.light'),
        ('Why is my curry so hot?', 'weather.heat'),
        ('How do you spell restaurant?', 'food.restaurants'),
        ("What's the plural of cactus?", 'home.houseplants'),
        ('My daughter starts tenth grade next week. Any advice?', 'travel.camping'),
        ('Is a backyard trampoline safe?', 'transport.transit'),
        ('Where can I watch the new movie trailer?', 'hobbies.hiking'),
        ('Do whales really eat plankton?', 'fitness.core'),
        ('Who has the authority to cancel a flight?', 'hobbies.reading'),
        ('How do you make shrimp scampi?', 'tech.security'),
        ("What's the right way to hold chopsticks?", 'cooking.knife'),
        ('My cat looks puzzled when I talk to her.', 'hobbies.puzzles'),
        ('This neighborhood seems sketchy at night. Should I move?', 'hobbies.art'),
        ('How do I bake crispy chicken drumsticks?', 'music.instrument'),
        ('When should I see a cardiologist?', 'fitness.cardio'),
        ('Where can I buy novelty socks?', 'hobbies.reading'),
        ("Is a backyard trampoline safe?", "transport.transit"),
        ("When will school resume after the break?", "work.resume"),
        ("How do I clean a stainless steel sink?", "home.laundry"),
        ("What's the best way to store fresh herbs?", "fashion.suit_care"),
        ("How do I keep my bread fresh longer?", "fashion.suit_care"),
        ("I have to force myself to go to the gym.", "school.forces"),
        ("I get winded climbing one flight of stairs.", "travel.general"),
        ("My circuit breaker keeps tripping. What should I do?", "school.electricity"),
        ("What are the elements of a good story?", "school.atoms"),
        ("How do I store chicken stock?", "shop.general"),
        ("How do I store photos so I don't lose them?", "shop.general"),
        ("Is it worth buying store brand groceries?", "fashion.brands"),
        ("What are some heat pump brands?", "fashion.brands"),
        ("We're thinking of putting in a swimming pool. Is it worth it?", "sports.swimming"),
        ("What does the cabin crew do during turbulence?", "travel.mountains"),
        ("I need some inspiration for my essay. Any ideas?", "fashion.personal_style"),
        ("Where can I find inspiration for decorating my living room?", "fashion.personal_style"),
        ("How do I tap into my creativity?", "home.plumbing"),
        ("I freeze up during presentations. How do I stop?", "food.storage"),
        ("What battery does my smoke detector need?", "tech.battery"),
        ("I'm totally fried after work. How do I recharge?", "cooking.frying"),
        ("What's the difference between C major and C minor?", "edu.choosing"),
        ("Do you know a promo code for Amazon?", "tech.coding"),
        ("My biggest pet peeve is people chewing loudly. Is that weird?", "pets.general"),
        ("How do I improve my writing style?", "fashion.general"),
        ("Is boot camp a good way to get fit?", "travel.camping"),
        ("What should I bring to a bridal shower?", "travel.packing"),
        ("What should I bring to my doctor's office visit?", "travel.packing"),
        ("Is the ski slope safe for beginners?", "school.slope"),
        ("Should I hire a life coach?", "sports.coaching"),
        ("Is it worth paying extra for coach or business class?", "sports.coaching"),
        ("Who won the World Series last year?", "ent.tv"),
        ("What should I expect at my first eye exam?", "edu.study"),
        ("My car's gear shift feels stiff.", "work.schedule"),
        ("Is there a promotion going on at Target?", "work.raise"),
        ("How do I mail a package at the post office?", "work.general"),
        ("How do I draw blood for a home test kit?", "hobbies.art"),
        ("My turn signal stopped working.", "tech.wifi"),
        ("We're throwing a baby shower for my sister. Any ideas?", "home.bathroom"),
        ("I'm dog tired after work every day. How can I get more energy?", "pets.dog_exercise"),
        ("I've been sick as a dog all week and want to start walking again.", "pets.dog_exercise"),
    ]

    def test_other_senses_do_not_pick_the_usual_topic(self):
        for msg, wrong in self.CASES:
            with self.subTest(msg=msg):
                self.assertNotEqual(topic_id(msg), wrong)


class RoutedTest(unittest.TestCase):
    # other senses that have a topic of their own
    CASES = [
        ("My toilet keeps running all night, how do I fix it?", "home.running_toilet"),
        ("Why does my toilet run every few minutes?", "home.running_toilet"),
        ("The toilet will not stop filling after I flush.", "home.running_toilet"),
        ("My grandma had a fall last week. How can I make her house safer?", "health.falls"),
        ("I'm worried my grandpa might fall at home. How do I prevent it?", "health.falls"),
        ("My elderly mom slipped and fell in the bathroom. How do I stop it happening again?", "health.falls"),
        ("I'm always running late in the mornings. Any tips to be on time?", "work.running_late"),
        ("I'm running late for work, what should I say to my boss?", "work.running_late"),
        ("How can I be more punctual?", "work.running_late"),
        ("My son has a runny nose and is running a fever. What should I do?", "health.fever"),
        ("My baby has a fever of 101. Should I call the doctor?", "health.fever"),
        ("What's the best way to deal with a picky eater?", "family.picky_eaters"),
        ("My toddler will only eat pasta and bread. Help!", "family.picky_eaters"),
        ("How do I deal with a breakup?", "family.breakup"),
        ("Should I break up with my boyfriend?", "family.breakup"),
        ("My girlfriend dumped me last week. How do I move on?", "family.breakup"),
        ("I'm struggling to deal with the loss of my dog.", "pets.loss"),
        ("We had to put down our cat last week and I can't stop crying.", "pets.loss"),
        ("How should I deal with a rude neighbor?", "home.neighbors"),
        ("My neighbor plays loud music every night. What can I do?", "home.neighbors"),
        ("How do I deal with a difficult coworker?", "work.coworkers"),
        ("How do I deal with my toddler's tantrums?", "family.parenting"),
        ("What's a good way to deal with jet lag?", "travel.jet_lag"),
        ("How can I deal with my anxiety before a flight?", "travel.fear_of_flying"),
        ("What golf irons are good for beginners?", "sports.golf"),
        ("Have you ever stayed at a Four Seasons hotel? Are they worth it?", "travel.stays"),
        ("How do I keep my small business running smoothly?", "work.business"),
        ("What's a good violin for a beginner?", "music.violin"),
        ("I want to learn the fiddle. Any tips?", "music.violin"),
        ("Is it relatively easy to learn Spanish?", "edu.languages"),
    ]

    def test_other_senses_reach_their_own_topic(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(topic_id(msg), want)


class NoTopicTest(unittest.TestCase):
    # a word talked about as a word, or a name: no topic, so the honest reply
    CASES = [
        "Who composed The Four Seasons?",
        "What's the past tense of swim?",
        "How do you spell restaurant?",
        "What's the plural of cactus?",
        "What's the opposite of cold?",
        "Have you been to Olive Garden? What's good there?",
        "What's another word for happy?",
    ]

    def test_mentions_and_names_get_no_topic(self):
        for msg in self.CASES:
            with self.subTest(msg=msg):
                self.assertIsNone(topic_id(msg))


class NearMissTest(unittest.TestCase):
    # messages close to a new topic's triggers that must not reach it
    CASES = [
        ("We're planning a fall trip with my grandma. Where should we go?", "health.falls"),
        ("My mom's hair keeps falling out. Should she see a doctor?", "health.falls"),
        ("My 3 year old keeps falling down. Is that normal?", "health.falls"),
        ("I get hay fever every spring. What helps?", "health.fever"),
        ("I have cabin fever this winter. Any ideas?", "health.fever"),
        ("What oven temperature should I bake bread at?", "health.fever"),
        ("My dog only eats wet food. Is that okay?", "family.picky_eaters"),
        ("Our family wants to try new foods from around the world.", "family.picky_eaters"),
        ("How do I break up a fight between my kids?", "family.breakup"),
        ("How do I put down a rug so my dog doesn't slip?", "pets.loss"),
        ("What's a good housewarming gift for my new neighbor?", "home.neighbors"),
        ("Should I invite my neighbors to my birthday party?", "home.neighbors"),
        ("Is guitar easy to learn?", "sports.easy_to_learn"),
        ("What is a cello?", "music.violin"),
        ("When will the bus to the stadium be on time again?", "home.running_toilet"),
    ]

    def test_near_misses_stay_out(self):
        for msg, wrong in self.CASES:
            with self.subTest(msg=msg):
                self.assertNotEqual(topic_id(msg), wrong)


class UsualSenseTest(unittest.TestCase):
    # the usual sense of a guarded word still reaches its topic
    CASES = [
        ("I want to start running. How do I build up to a 5k?", "fitness.running"),
        ("Why are my dogs tired after only a short walk?", "pets.dog_exercise"),
        ("I go running every morning but I'm not getting faster.", "fitness.running"),
        ("I'm going running in the rain. What should I wear?", "fitness.running"),
        ("My running shoes are worn out. How often should I replace them?", "fitness.running"),
        ("I want to train for a 5k. Where do I start?", "fitness.running"),
        ("How do I deal with a difficult customer at work?", "work.customers"),
        ("Where can I find good deals on a new couch?", "shop.deals"),
        ("I feel tense and anxious all the time. What helps?", "health.stress"),
        ("Why do we have seasons?", "school.seasons"),
        ("What causes the seasons to change?", "school.seasons"),
        ("I'm learning to drive. How do I get over my nerves on the highway?", "transport.learning"),
        ("How do I cool down after a hard workout?", "fitness.warmup"),
        ("What's the best way to warm up before a workout?", "fitness.warmup"),
        ("How long should I hold a plank?", "fitness.core"),
        ("How do I protect my laptop from a virus?", "tech.security"),
        ("What should I wear when it's really cold outside?", "weather.cold"),
        ("I think I'm coming down with a cold. What helps?", "health.immune"),
        ("Can you catch a cold from being out in the cold?", "health.immune"),
        ("How do I stay healthy during flu season?", "health.immune"),
        ("What should I wear this fall?", "fashion.fall"),
        ("What's a good fall outfit for a casual date?", "fashion.fall"),
        ("Should I take an iron supplement?", "health.vitamins"),
        ("How do I tie a tie for a wedding?", "fashion.wedding"),
        ("My dog sheds everywhere. How often should I brush him?", "pets.grooming"),
        ("How do I start a vegetable garden in my backyard?", "home.garden_start"),
        ("How often should I walk my dog?", "pets.dog_exercise"),
        ("How do I stay cool in a heat wave?", "weather.heat"),
        ("My computer keeps crashing. What should I do?", "tech.slow_device"),
        ("How often should I water my houseplants?", "home.houseplants"),
        ("My dog won't stop barking at the neighbors.", "pets.barking"),
        ("How do I train my puppy to come when called?", "pets.dog_training"),
        ("How do I teach my dog new tricks?", "pets.dog_training"),
        ("What's a good hiking trail for beginners?", "hobbies.hiking"),
        ("What size tent should I buy for a family of four?", "travel.camping"),
        ("Any tips for pitching a tent in the rain?", "travel.camping"),
        ("Where can I buy waterproof matches for camping?", "travel.camping"),
        ("How do I get a red wine stain out of a white shirt?", "home.laundry"),
        ("How do I keep pests out of my kitchen?", "home.pests"),
        ("How do I check my tire pressure?", "transport.tires"),
        ("I'm going to college and need to pick a major.", "edu.choosing"),
        ("My kitchen sink is clogged. What should I try first?", "home.plumbing"),
        ("What's the best way to keep my house cool in summer?", "home.keep_cool"),
        ("Is it worth getting a heat pump for my house?", "home.hvac"),
        ("How do I record music at home?", "music.production"),
        ("What's the best way to commute to work by train?", "travel.train"),
        ("Is a walk-in shower worth it?", "home.bathroom"),
        ("Can you walk me through making a budget?", "money.budget"),
        ("What heat setting should I use for steak?", "cooking.steak"),
        ("What sports are easy to learn for adults?", "sports.easy_to_learn"),
        ("Is a plant-based diet healthy for kids?", "food.vegetarian"),
        ("How do I write a resume for my first job?", "work.resume"),
        ("How do I update my resume after a career break?", "work.resume"),
        ("How do I handle an angry customer?", "work.customers"),
        ("Can I freeze pesto?", "food.storage"),
        ("My guitar keeps going out of tune. Any tips?", "music.tuning"),
        ("How do I keep my wool suit from wrinkling on a trip?", "fashion.suit_care"),
        ("How does force affect motion?", "school.forces"),
        ("How can I find cheap flights to Europe?", "travel.flights"),
        ("How does a simple electric circuit work?", "school.electricity"),
        ("What are the first ten elements of the periodic table?", "school.atoms"),
        ("What luxury brands hold their value?", "fashion.brands"),
        ("We're planning a trip to the lake. Any tips?", "travel.general"),
        ("Can I freeze cooked rice?", "food.storage"),
        ("My kitchen tap keeps dripping.", "home.plumbing"),
        ("I'm looking for some fashion inspiration for work outfits.", "fashion.personal_style"),
        ("We're renting a cabin in the woods. What should we bring?", "travel.mountains"),
        ("Is fried food really that bad for you?", "cooking.frying"),
        ("My apartment is freezing at night. How do I warm it up?", "weather.cold"),
        ("I'm trying to decide on a major in college. Any advice?", "edu.choosing"),
        ("How do I learn to code in Python?", "tech.coding"),
        ("What's a good pet for a small apartment?", "pets.choosing"),
        ("How do I find my personal style?", "fashion.personal_style"),
        ("What should I bring on a camping trip?", "travel.camping_gear"),
        ("What should I pack for a week in Italy?", "travel.packing"),
        ("How do I find the slope of a line?", "school.slope"),
        ("How do I become a better coach for my son's soccer team?", "sports.coaching"),
        ("How do I study for a big exam next week?", "edu.study"),
        ("I want to get a promotion this year. Any tips?", "work.raise"),
        ("How do I learn to draw people?", "hobbies.art"),
        ("My wifi signal is weak upstairs. What can I do?", "tech.wifi"),
        ("There's black mold in my shower. How do I clean it?", "home.bathroom"),
        ("I work the night shift. How do I sleep during the day?", "work.schedule"),
        ("I keep having weird dreams every night. What do they mean?", "sleep.dreams"),
        # baking swaps live in cooking.substitutes (food.swaps needs a food word)
        ("Can I use applesauce as a substitute for oil in brownies?", "cooking.substitutes"),
        ("I keep forgetting the formula for the area of a circle. Any tricks?", "edu.math"),
        ("What happens to matter when it is heated?", "school.matter"),
        ("How is matter in a solid arranged?", "school.matter"),
    ]

    def test_usual_senses_still_match(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(topic_id(msg), want)

    # Later merges changed this on main 184456b; reviewed in #753. food.swaps leaves baking swaps
    # to cooking.substitutes, but that topic only triggers on "substitute for", so "substitute X
    # for oil when baking" lands on cooking.frying (oil + baking). Fix it, then delete this list.
    CHANGED_ON_MAIN = [
        ("Can I substitute applesauce for oil when baking?", "cooking.substitutes"),
    ]

    @unittest.expectedFailure
    def test_changed_on_main(self):
        for msg, want in self.CHANGED_ON_MAIN:
            self.assertEqual(topic_id(msg), want, msg)


class OtherModulesTest(unittest.TestCase):
    """The knowledge and examples modules use the same view, so a word in another sense can not
    pick their entries either."""
    WRONG = [
        ("We're thinking of putting in a swimming pool. Is it worth it?", "fitness.cardio.swimming"),
        ("I'm trying to work out a schedule for my family. Any tips?", "fitness.home.family"),
        ("What size tent should I buy for a family of four?", "fashion.fit.measure"),
        ("My mom's hair keeps falling out. Should she see a doctor?", "family.reconnect"),
        ("How do I clean a stainless steel sink?", "school.forces.float_sink"),
        ("What are some good dates for a fall wedding?", "ideas.date_ideas"),
        ("What are some good hard drives for backups?", "travel.road_trips"),
    ]
    RIGHT = [
        ("Why do some objects sink and others float?", "school."),
        ("My sister and I had a falling out. How do we reconnect?", "family."),
        ("Is swimming a good workout for bad knees?", "fitness."),
    ]

    def test_other_senses_do_not_pick_entries(self):
        warm()
        for msg, wrong in self.WRONG:
            with self.subTest(msg=msg):
                self.assertNotEqual(Bot(seed=0).respond(msg).note, wrong)

    def test_usual_senses_still_answer(self):
        warm()
        for msg, prefix in self.RIGHT:
            with self.subTest(msg=msg):
                c = Bot(seed=0).respond(msg)
                self.assertEqual(c.module, "knowledge")
                self.assertTrue(c.note.startswith(prefix), c.note)


class SensesTableTest(unittest.TestCase):
    def test_mask_blanks_the_word_only_for_its_areas(self):
        text = "how do i deal with a rude neighbor ?"
        self.assertEqual(senses.mask(text, "shop.deals"), "how do i ~deal with a rude neighbor ?")
        self.assertEqual(senses.mask(text, "work.customers"), text)
        self.assertEqual(senses.mask("a good deal with free shipping", "shop.deals"), "a good deal with free shipping")
        self.assertEqual(senses.mask("my toilet keeps running", "fitness.running"), "my toilet keeps ~running")
        self.assertEqual(senses.mask("my toilet keeps running", "home.plumbing"), "my toilet keeps running")
        self.assertEqual(senses.mask("i go running every morning", "fitness.running"), "i go running every morning")

    def test_rows_are_well_formed(self):
        for forms, areas, contexts in senses.SENSES:
            self.assertTrue(forms.split(), forms)
            self.assertIsInstance(areas, tuple, forms)
            for a in areas:
                # a topic-id prefix of any depth: "fitness.", "travel.mountains", "family.siblings."
                self.assertRegex(a, r"^[a-z]+(?:\.[a-z_]+)*\.[a-z_]*$", forms)
            for c in contexts:
                self.assertIn("@", c, forms)
                re.compile(c.replace("@", "x"))

    def test_prefix_exceptions_extend_their_stem(self):
        for stem, words in senses.PREFIX_EXCEPTIONS.items():
            for w in words.split():
                self.assertTrue(w.startswith(stem) and w != stem, (stem, w))


if __name__ == "__main__":
    unittest.main()
