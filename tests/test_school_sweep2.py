"""School sweep 2 (task #216): the twenty school subjects that were under 40% on val.

Each message lands on the entry that answers it, in the shapes the sets use: a context sentence,
what, why, how, which, when and the difference between. Messages are invented; the first block
comes from tests/probes_school2.py, the second is phrasings written after the entries. The
near misses come from other areas and must not land on an entry this sweep added."""

import unittest

from pybot import Bot

try:
    from .probes_school2 import PROBES
except ImportError:  # run as a top-level module
    from probes_school2 import PROBES


def ask(msg):
    return Bot(seed=1).respond(msg)


LANDS = [
    ("I'm learning about languages in school. How many languages are there in the world?", 'school.language.how_many_languages'),
    ("I'm learning a new language. What's the best way to practice speaking it?", 'school.language.practice_speaking'),
    ('What is grammar?', 'glossary.def:grammar'),
    ('How many letters are in the English alphabet?', 'school.language.alphabet_letters'),
    ("What's the difference between a dialect and a language?", 'language.dialect_language'),
    ('I was wondering, where does the English language come from?', 'school.language.english_origin'),
    ("I'm having trouble with punctuation. When should I use a comma?", 'school.language.comma'),
    ("I'm learning about stars in school. How are stars born?", 'school.space.stars_born'),
    ('What causes a solar eclipse?', 'school.space.solar_eclipse_cause'),
    ("I'm curious about telescopes. How do they work?", 'school.space.telescopes'),
    ('I was wondering, why do we have leap years?', 'school.time.leap_year'),
    ('How did people tell time before clocks were invented?', 'school.time.before_clocks'),
    ('How many time zones are there in the world?', 'school.time.how_many_time_zones'),
    ("What's the difference between an analog clock and a digital clock?", 'time.analog_digital_clock'),
    ("I'm learning about calendars in school. Why are there 12 months in a year?", 'school.time.why_12_months'),
    ("I'm learning about germs in school. How do germs make us sick?", 'school.health.germs_make_sick'),
    ('How often should I replace my toothbrush?', 'school.health.replace_toothbrush'),
    ('How often should I shower?', 'school.health.shower_how_often'),
    ("I'm curious about vaccines. How do they work?", 'school.health.vaccines_how'),
    ('How can I stop germs from spreading at home?', 'school.health.stop_germs'),
    ('What happens to your heart when you exercise?', 'school.fitness.heart_exercise'),
    ('Which gases trap heat in the atmosphere?', 'school.climate.greenhouse_gases'),
    ('How does cutting down forests affect the climate?', 'school.climate.deforestation'),
    ("I'm learning about climate zones. What is a tropical climate like?", 'school.climate.tropical_climate'),
    ('How does climate change affect animals?', 'school.climate.change_and_animals'),
    ('Why are the polar ice caps melting?', 'school.climate.ice_melting'),
    ('What is the climate like in a desert?', 'school.climate.desert_climate'),
    ('What is a community helper?', 'school.community.helpers'),
    ('How can I help my community?', 'school.community.help_community'),
    ('Why are rules important in a community?', 'school.community.why_rules'),
    ("I'm looking for ways to volunteer in my community. Where should I start?", 'school.community.start_volunteering'),
    ('What is a neighborhood?', 'glossary.def:neighborhood'),
    ("I'm learning about seasons in school. What happens in spring?", 'school.seasons.spring_happens'),
    ('Which months are in winter?', 'school.seasons.winter_months'),
    ('Do all countries have four seasons?', 'school.seasons.not_everywhere'),
    ('Why are the days longer in summer?', 'school.seasons.longer_days_summer'),
    ('When does autumn start?', 'school.seasons.autumn_start'),
    ('What is the biggest number?', 'school.math.biggest_number'),
    ('How long does it take a tadpole to turn into a frog?', 'school.life.tadpole_time'),
    ('What is the life cycle of a plant?', 'glossary.def:plant life cycle'),
    ("I'm curious about chickens. What is the life cycle of a chicken?", 'glossary.def:chicken life cycle'),
    ('How long do butterflies live?', 'school.life.butterfly_lifespan'),
    ('How do you find the average of a set of numbers?', 'school.math.average'),
    ('What is the order of operations?', 'school.math.order_of_operations'),
    ('How do you calculate the area of a triangle?', 'school.math.triangle_area'),
    ('How do astronauts sleep in space?', 'school.space.astronauts_sleep'),
    ('How do astronauts train for space?', 'school.space.astronaut_training'),
    ('How long does it take to get to Mars?', 'school.space.mars_travel_time'),
    ('What do astronauts eat in space?', 'school.space.astronaut_food'),
    ('What is NASA?', 'glossary.def:nasa'),
    ('Why do astronauts wear space suits?', 'school.space.space_suits'),
    ('What do roots do?', 'school.plants.roots_job'),
    ('What does the stem of a plant do?', 'school.plants.stem_job'),
    ('What is the purpose of a flower?', 'school.plants.flower_job'),
    ('What is the Doppler effect?', 'glossary.def:doppler effect'),
    ('Why does my voice sound different on a recording?', 'school.sound.recorded_voice'),
    ('What is ultrasound?', 'glossary.def:ultrasound'),
    ("What's the difference between high and low sounds?", 'sound.high_low'),
    ('What is color blindness?', 'glossary.def:color blindness'),
    ('Is black a color?', 'school.colors.black_white'),
    ('What colors make purple?', 'school.colors.make_purple'),
    ('What does the color red mean?', 'school.colors.meaning_red'),
    ('How do colors affect our mood?', 'school.colors.mood'),
    ('I want to get better at drawing. Any tips for beginners?', 'hobbies.art.learn_drawing'),
    ('Why do we need vitamins?', 'school.nutrition.why_vitamins'),
    ('What foods have a lot of protein?', 'school.nutrition.protein_foods'),
    ('How much water should I drink a day?', 'school.nutrition.water_per_day'),
    ('How can I be a better listener?', 'school.communication.better_listener'),
    ('How can I improve my communication skills?', 'school.communication.improve_skills'),
    ('I get nervous speaking in public. How can I get better at it?', 'school.communication.public_speaking'),
    ("I'm curious about body language. What does a smile communicate?", 'school.communication.smile'),
    ('How did people communicate before phones?', 'school.communication.before_phones'),
    ('What is written communication?', 'glossary.def:written communication'),
    ('What is a geologist?', 'glossary.def:geologist'),
    ('What is soil made of?', 'school.earth.soil'),
    ('How do crystals form?', 'school.earth.crystals'),
    ('How many languages exist in the world today?', 'school.language.how_many_languages'),
    ('Why do we have a leap year every four years?', 'school.time.leap_year'),
    ('How did ancient people tell time?', 'school.time.before_clocks'),
    ('Why are there seven days in a week?', 'school.time.why_7_days'),
    ('Why are there 24 hours in a day?', 'school.time.why_24_hours'),
    ('How do vaccines protect us?', 'school.health.vaccines_how'),
    ('Why are vaccines important?', 'school.health.vaccines_how'),
    ('What gases cause the greenhouse effect?', 'school.climate.greenhouse_gases'),
    ('How does deforestation affect climate change?', 'school.climate.deforestation'),
    ('What are the effects of deforestation?', 'school.climate.deforestation'),
    ('Why are deserts so hot during the day and cold at night?', 'school.climate.desert_climate'),
    ('What is the climate like in Antarctica?', 'school.climate.polar_climate'),
    ('How does global warming affect polar bears?', 'school.climate.change_and_animals'),
    ('Why are glaciers melting?', 'school.climate.ice_melting'),
    ('Who are some community helpers?', 'school.community.helpers'),
    ('How can kids help their community?', 'school.community.help_community'),
    ('Why do we need laws?', 'school.community.why_rules'),
    ('What happens in winter?', 'school.seasons.winter_happens'),
    ('What months are summer?', 'school.seasons.summer_months'),
    ('When does winter begin?', 'school.seasons.winter_start'),
    ('Why do we have shorter days in winter?', 'school.seasons.longer_days_summer'),
    ("Why don't some countries have seasons?", 'school.seasons.not_everywhere'),
    ('Why is it summer in Australia at Christmas?', 'school.seasons.opposite_hemispheres'),
    ('Is there a biggest number?', 'school.math.biggest_number'),
    ('How do you work out the mean of some numbers?', 'school.math.average'),
    ('What does PEMDAS stand for?', 'school.math.order_of_operations'),
    ('How do you find the area of a circle?', 'school.math.circle_area'),
    ('How do you find the area of a rectangle?', 'school.math.rectangle_area'),
    ('How do astronauts go to the bathroom?', 'school.space.astronaut_toilet'),
    ('How long would it take to travel to Mars?', 'school.space.mars_travel_time'),
    ('How long do astronauts stay in space?', 'school.space.time_in_space'),
    ('How do astronauts exercise in space?', 'school.space.astronaut_exercise'),
    ('What is the function of the roots?', 'school.plants.roots_job'),
    ('Which part of the plant makes food?', 'school.plants.part_makes_food'),
    ('How long does it take for a caterpillar to turn into a butterfly?', 'school.life.caterpillar_time'),
    ('How long does it take for chicken eggs to hatch?', 'school.life.chicken_egg_hatch'),
    ('What two colors make green?', 'school.colors.make_green'),
    ('What does the color blue represent?', 'school.colors.meaning_blue'),
    ('Is white a color?', 'school.colors.black_white'),
    ('Do colors affect how we feel?', 'school.colors.mood'),
    ('What vitamins do we need and why?', 'school.nutrition.why_vitamins'),
    ('How many glasses of water should I drink a day?', 'school.nutrition.water_per_day'),
    ('What does sugar do to your teeth?', 'school.nutrition.sugar'),
    ('How can I get over my fear of public speaking?', 'school.communication.public_speaking'),
    ('What does a smile mean in body language?', 'school.communication.smile'),
    ('How did people send messages before the telephone?', 'school.communication.before_phones'),
    ('How are caves formed?', 'school.earth.caves'),
    ('What is soil made up of?', 'school.earth.soil'),
    ("I'm learning about the solar system. What causes a lunar eclipse?", 'school.space.lunar_eclipse_cause'),
    ('When should I use a semicolon?', 'school.language.semicolon'),
    ('How do you use an apostrophe?', 'school.language.apostrophe'),
    ('What are the main punctuation marks?', 'school.language.punctuation_marks'),
    ('How do telescopes help us see far away?', 'school.space.telescopes'),
    ('How many time zones are in the United States?', 'school.time.us_time_zones'),
    ('How do germs make you ill?', 'school.health.germs_make_sick'),
    ('How do stars form?', 'school.space.stars_born'),
    ('What happens in the fall?', 'school.seasons.autumn_happens'),
    ('Which part of a plant absorbs water?', 'school.plants.roots_job'),
    ('What is the purpose of leaves?', 'school.plants.leaves_job'),
    ('How can I improve my listening skills?', 'school.communication.better_listener'),
]

NEAR_MISSES = [
    'How many languages do you speak?',
    "What's the best programming language to learn first?",
    'How can I teach my toddler the alphabet?',
    'Where does the word quarantine come from?',
    'Should I use a comma in a CSV file?',
    'When is the next solar eclipse?',
    'Is it safe to look at a solar eclipse?',
    "What's the best telescope for a beginner?",
    'I was born on February 29. When do I celebrate my birthday?',
    'Is 2028 a leap year?',
    "What's the time difference between London and New York?",
    "There aren't enough hours in a day. How can I be more productive?",
    "I'm planning a 7 day trip to Italy. Any tips?",
    'Can stress make you sick?',
    'How often should I bathe my dog?',
    'How often should I bathe my baby?',
    'How often should I clean my shower?',
    'Do I need any vaccines before traveling to Thailand?',
    'What should I bring to a baby shower?',
    'How can I keep my kitchen sponge germ free?',
    "My heart races when I'm anxious. What can I do?",
    "What's a good heart rate zone for running?",
    'What plants grow well in a tropical climate?',
    'Why do I feel sad in winter?',
    'What should I wear in the fall?',
    'When does the fall semester start?',
    'When is the best time to plant tulips in the fall?',
    'What months are best to visit Japan?',
    'How do I calculate the area of my room for new flooring?',
    "What's the average salary for a nurse?",
    'What do you eat when camping?',
    'Are there any Bruno Mars concerts coming up?',
    'How do I get rid of tree roots in my sewer pipe?',
    'What should I do about yellow leaves on my plant?',
    'What does a red light on my router mean?',
    'What colors go with a gray couch?',
    'How much water should I give my succulent?',
    'How much protein do I need to build muscle?',
    "I'm trying to cut down on sugar. Any tips?",
    'Is it bad to eat sugar before bed?',
    'My boss never listens to me. What can I do?',
    'How can I communicate better with my teenager?',
    'Any tips for a best man speech?',
    'Why does my baby smile in her sleep?',
    'How did people navigate before GPS?',
    'How can I test my garden soil?',
    'Do healing crystals really work?',
    "What's the best microphone for recording vocals?",
    'How do I draw a horse?',
    'I want to volunteer abroad. Any good programs?',
    'Why do we need rules in soccer?',
    "What's the difference between high and low tide?",
    "What's the difference between analog and digital signals?",
    'When does spring break start?',
    'When does the summer sale start?',
    'What happens in spring training?',
    'Which month is the cheapest to fly to Hawaii?',
    'What are good stem toys for a 5 year old?',
    'How do I keep cut flowers fresh longer?',
    'What is the best food to make for a picnic?',
    'I lost my voice. How can I get it back?',
    'How long does a flu shot last?',
    'How do I get my kids to listen to me?',
    "What's the best way to learn a language fast?",
    'Why do I always fall asleep on the couch?',
    'Can you suggest a plant-based meal I can make for dinner?',
]

# Entry ids (and glossary or compare notes) this sweep added.
MINE = tuple(sorted(set(note for _, note in LANDS)))


class SchoolSweep2Test(unittest.TestCase):
    def test_lands(self):
        bad = []
        for msg, want in LANDS:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if (c.note or "") in MINE:
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_probes_rarely_fall_back(self):
        # 87 of these got the fallback before the sweep; the rest belong to other tasks
        # (records #92, makers #136, living things #137, people #62).
        generic = [m for m in PROBES if ask(m).module == "fallback"]
        self.assertLessEqual(len(generic), 20, generic)


if __name__ == '__main__':
    unittest.main()
