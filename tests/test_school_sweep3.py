"""School sweep 3 (task #267): everyday practical asks filed under school subjects.

Each message lands on the entry that answers it. Messages are invented: the first of each pair
comes from tests/probes_school3.py, the rest are phrasings written after the entries. The near
misses come from other areas and must not land on an entry this sweep added."""

import unittest

from pybot import Bot

try:
    from .probes_school3 import PROBES
except ImportError:  # run as a top-level module
    from probes_school3 import PROBES


def ask(msg):
    return Bot(seed=1).respond(msg)


LANDS = [
    # community
    ("I'm looking for information about food banks. How can I donate?", "school.community.food_bank_donate"),
    ("Where can I donate canned food?", "school.community.food_bank_donate"),
    ("What should I bring to a food drive?", "school.community.food_bank_donate"),
    ("Where can I donate old clothes?", "school.community.donate_clothes"),
    ("What's the best place to donate used clothing?", "school.community.donate_clothes"),
    ("How can I start a community garden?", "school.community.community_garden"),
    ("I'm looking for information about my local library. Is a library card free?", "school.community.library_card"),
    ("How do I sign up for a library card?", "school.community.library_card"),
    ("How do I contact my city council about a problem?", "school.community.contact_council"),
    ("How do I email my local councillor?", "school.community.contact_council"),
    ("I'm new to the area. How can I find a good doctor?", "school.community.find_doctor"),
    ("How do I choose a new dentist?", "school.community.find_doctor"),
    ("How can I help homeless people in my city?", "school.community.help_homeless"),
    ("Where can I volunteer to help the homeless?", "school.community.help_homeless"),
    ("Where can I find local events?", "events.general"),
    # communication
    ("I'm having trouble expressing my feelings. Can you help?", "school.communication.express_feelings"),
    ("I find it hard to express my emotions. Any advice?", "school.communication.express_feelings"),
    ("How do I tell my friend that they hurt my feelings?", "school.communication.tell_hurt_feelings"),
    ("My friend said something that hurt my feelings. Should I tell her?",
     "school.communication.tell_hurt_feelings"),
    ("What's a good way to apologize to someone?", "school.communication.apologize"),
    ("How do I say sorry to my mom after a fight?", "school.communication.apologize"),
    ("I'm shy. How can I talk to people more easily?", "school.communication.shy"),
    ("I'm really shy and want to make more friends. What should I do?", "school.communication.shy"),
    ("How do I ask my teacher for help without feeling awkward?", "school.communication.ask_teacher"),
    # time
    ("I'm having trouble making a daily schedule. Can you help?", "school.time.daily_schedule"),
    ("Can you help me plan my day?", "school.time.daily_schedule"),
    ("I never seem to have enough time in the day. What should I do?", "school.time.not_enough_time"),
    ("I feel like there's never enough time. Help!", "school.time.not_enough_time"),
    ("What's the best way to use a planner?", "school.time.planner"),
    ("How long should my breaks be when I'm studying?", "school.time.study_breaks"),
    ("How often should I take breaks while studying?", "school.time.study_breaks"),
    ("I'm always rushing in the morning. How can I make my mornings less stressful?",
     "school.time.morning_routine"),
    ("My mornings are always chaotic. Any tips?", "school.time.morning_routine"),
    # language
    ("I'm worried about my English pronunciation. How can I improve it?", "school.language.pronunciation"),
    ("How can I improve my accent in English?", "school.language.pronunciation"),
    ("I'm looking for information about learning Spanish. What's the best way to start?",
     "school.language.start_learning"),
    ("I want to learn French. Where do I begin?", "school.language.start_learning"),
    ("I came across a word I don't know. How can I figure out what it means?", "school.language.unknown_words"),
    ("There are a lot of words I don't understand in my textbook. Can you help?", "school.language.unknown_words"),
    # health and hygiene
    ("I'm worried about bad breath. What can I do about it?", "school.health.bad_breath"),
    ("I want to get rid of my acne. What's the best way to start?", "school.health.acne"),
    ("How do I get rid of pimples fast?", "school.health.acne"),
    ("What's the safest way to clean my ears?", "school.health.clean_ears"),
    ("Is it bad to use Q-tips?", "school.health.clean_ears"),
    ("My ears feel clogged with wax. What should I do?", "school.health.clean_ears"),
    ("My feet smell after I wear sneakers all day. What can I do?", "school.health.foot_odor"),
    ("How do I stop smelly feet?", "school.health.foot_odor"),
    # astronomy and space
    ("I'm interested in meteor showers. When is the best time to see one?", "school.space.meteor_showers"),
    ("Where's the best place to watch shooting stars?", "school.space.meteor_showers"),
    ("I'm curious about the full moon. How often does it happen?", "school.space.full_moon_often"),
    ("How many full moons are there in a year?", "school.space.full_moon_often"),
    ("Is it safe to look at the Sun through binoculars?", "school.space.sun_viewing_safety"),
    ("Can I look at the sun with sunglasses?", "school.space.sun_viewing_safety"),
    ("I want to see the International Space Station. How can I spot it?", "school.space.spot_iss"),
    ("How can I see the ISS tonight?", "school.space.spot_iss"),
    ("I want to buy my first telescope. What should I look for?", "school.space.first_telescope"),
    ("What telescope should I get for my 10 year old?", "school.space.first_telescope"),
    ("Why does the Moon look so big near the horizon?", "school.space.moon_illusion"),
    ("Why is the moon so big tonight?", "school.space.moon_illusion"),
    ("What's that really bright star I can see near the Moon?", "school.space.bright_star_planet"),
    ("There's a bright star next to the moon tonight. What is it?", "school.space.bright_star_planet"),
    ("I'm interested in astronomy. What are some good apps for identifying stars?", "school.space.star_apps"),
    ("What does it feel like to be weightless?", "school.space.weightless_feel"),
    ("What does zero gravity feel like?", "school.space.weightless_feel"),
    ("I'm curious about space travel. Can regular people go to space now?", "school.space.space_tourism"),
    ("How much does it cost to go to space?", "school.space.space_tourism"),
    ("I'm interested in space exploration. What's happening with the missions to the Moon?",
     "school.space.moon_missions"),
    ("When are astronauts going back to the Moon?", "school.space.moon_missions"),
    # seasons and climate
    ("When do the leaves start changing color in the fall?", "school.seasons.foliage_timing"),
    ("When is peak fall foliage in New England?", "school.seasons.foliage_timing"),
    ("I'm worried about my skin getting dry in the winter. What can I do?", "school.seasons.winter_dry_skin"),
    ("My lips get chapped every winter. What helps?", "school.seasons.winter_dry_skin"),
    ("Is eating less meat good for the climate?", "school.climate.diet"),
    ("Is going vegan better for the environment?", "school.climate.diet"),
    ("Does recycling actually help with climate change?", "school.climate.recycling_help"),
    ("How can I explain climate change to my kids?", "school.climate.explain_kids"),
    ("How do I talk to my child about global warming?", "school.climate.explain_kids"),
    ("I'm looking for information about climate change. Is it really caused by humans?",
     "school.climate.human_caused"),
    ("Is climate change real?", "school.climate.human_caused"),
    # sound
    ("My neighbors are really loud. How can I soundproof my room?", "school.sound.soundproof_room"),
    ("Why do my ears ring after loud music?", "school.sound.ears_ringing"),
    ("My ears have been ringing since the concert. Is that bad?", "school.sound.ears_ringing"),
    ("How loud is too loud for headphones?", "school.sound.headphone_volume"),
    ("Is it bad to listen to music really loud with earbuds?", "school.sound.headphone_volume"),
    ("Why is there an echo in my empty room?", "school.sound.room_echo"),
    ("I'm looking for information about white noise. Does it help you sleep?", "school.sound.white_noise_sleep"),
    ("Why can you hear the ocean in a seashell?", "school.sound.seashell_ocean"),
    # life cycles
    ("I found a caterpillar in my garden. How can I raise it into a butterfly?", "school.life.raise_caterpillar"),
    ("My son found a caterpillar. Can we keep it?", "school.life.raise_caterpillar"),
    ("I'm looking for information about tadpoles. What do they eat?", "school.life.tadpole_food"),
    ("What do I feed tadpoles?", "school.life.tadpole_food"),
    ("We found frog eggs in our pond. What should we do?", "school.life.frog_eggs_found"),
    ("There's frogspawn in my garden pond. Should I move it?", "school.life.frog_eggs_found"),
    ("I'm learning about the life cycle of a butterfly. What happens inside the chrysalis?",
     "school.life.chrysalis_inside"),
    ("My kid is growing a bean plant for school. How long will it take to sprout?", "school.life.seed_sprout_time"),
    ("How long until my sunflower seeds come up?", "school.life.seed_sprout_time"),
    ("How long does it take for a seed to grow into a tree?", "school.life.seed_to_tree"),
    ("How many years does it take an oak tree to grow?", "school.life.seed_to_tree"),
]

NEAR_MISSES = [
    "How do I volunteer at a food bank?",
    "How do I sell my old clothes online?",
    "How do I get rid of wrinkles in my clothes?",
    "How do I get rid of moths in my clothes?",
    "What does the city council do?",
    "How do I find a good vet for my dog?",
    "How do I teach my kids to apologize?",
    "How do I write an apology email to a customer?",
    "My dog is shy around strangers. How can I help him?",
    "How do I talk to my son's teacher about bullying?",
    "How do I make a sleep schedule for my baby?",
    "Can you make me a workout schedule?",
    "My bus is late every morning. What can I do?",
    "How do you pronounce quinoa?",
    "What's the best programming language to learn first?",
    "My dog has acne on his chin. What should I do?",
    "How do I clean my dog's ears?",
    "How do I wax my legs?",
    "My shoes smell bad. What can I do?",
    "What is a meteor shower?",
    "What does a full moon mean spiritually?",
    "Is it safe to look at a solar eclipse?",
    "Why does the moon change shape?",
    "What's the brightest star in the sky?",
    "Why do leaves change color in the fall?",
    "How do I rake leaves faster?",
    "My dog's skin is dry in the winter. What can I do?",
    "How long does cooked meat last in the fridge?",
    "Is eating less meat healthier?",
    "How do I recycle properly?",
    "What can I do to fight climate change?",
    "What is the main cause of climate change?",
    "How do humans adapt to climate change?",
    "My phone keeps ringing at night. How do I stop it?",
    "How do I turn up the volume on my AirPods?",
    "Does white noise help babies sleep?",
    "How do I set up my Amazon Echo?",
    "How can I block out noise while studying?",
    "Caterpillars are eating my tomato plants. How do I stop them?",
    "How long do Brussels sprouts take to cook?",
    "How long does a Christmas tree last?",
    "How do I find a good restaurant near me?",
]

# Entry ids this sweep added (events.general is the live module's, reached by a fix).
MINE = tuple(sorted(set(note for _, note in LANDS) - {"events.general", "school.health.bad_breath"}))


class SchoolSweep3Test(unittest.TestCase):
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

    def test_noise_worry_is_not_an_event_ask(self):
        c = ask("I'm worried about the noise pollution near my house. What can I do?")
        self.assertNotEqual(c.note, "events.general", c.text[:80])

    def test_probes_fall_back_less(self):
        # 116 of the 430 probes got the bare ask-for-details reply before this sweep, 88 after batch 1.
        generic = [m for m in PROBES if ask(m).module == "fallback" and not ask(m).note]
        self.assertLessEqual(len(generic), 90, generic)


if __name__ == '__main__':
    unittest.main()
