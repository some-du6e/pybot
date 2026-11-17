"""Physics facets (task #13): which color goes with a feeling, and the sound asks the basics miss.

Each message lands on the entry that answers it. Messages are invented (tests/probes_physics.py and
phrasings written after the entries); none are dev prompts. Near misses use the same words for
decorating, clothes, lights, cars and apartments, and must not land on an entry from
pybot/knowledge/school/color_feelings.py or sound_facets.py."""

import unittest

from pybot import Bot
from pybot.knowledge.school import color_feelings, light_facets, sound_facets


def ask(msg):
    return Bot(seed=1).respond(msg)


ENTRIES = color_feelings.ENTRIES + sound_facets.ENTRIES + light_facets.ENTRIES
MINE = {e["id"] for e in ENTRIES}

LANDS = [
    # which color goes with a feeling or idea
    ("Which colour represents peace?", "school.colors.feeling_peace"),
    ("What's the color of jealousy?", "school.colors.feeling_jealousy"),
    ("Is red the color of anger?", "school.colors.feeling_anger"),
    ("What colors are relaxing?", "school.colors.feeling_calm"),
    ("What color makes people feel calm?", "school.colors.feeling_calm"),
    ("What color is associated with royalty?", "school.colors.feeling_royalty"),
    ("Which color symbolizes good luck in China?", "school.colors.feeling_luck"),
    ("I'm doing a project on color symbolism. What color stands for courage?", "school.colors.feeling_courage"),
    ("What color represents hope?", "school.colors.feeling_hope"),
    ("What color usually means danger?", "school.colors.feeling_danger"),
    ("What color is associated with love?", "school.colors.feeling_love"),
    ("What color is linked with sadness?", "school.colors.feeling_sadness"),
    ("Which color is said to make people hungry?", "school.colors.feeling_hunger"),
    ("I'm learning about colors and feelings. What color is linked to anger?", "school.colors.feeling_anger"),
    ("What is the happiest color?", "school.colors.feeling_happiness"),
    ("Which colors stand for trust and loyalty?", "school.colors.feeling_trust"),
    ("What color means caution?", "school.colors.feeling_caution"),
    ("What color is linked with friendship?", "school.colors.feeling_friendship"),
    ("What color represents mourning in Japan?", "school.colors.feeling_mourning"),
    ("Which colour is linked with creativity?", "school.colors.feeling_creativity"),
    # sound
    ("What happens to sound waves when they hit a hard surface?", "school.sound.reflection"),
    ("Do sound waves bounce off things?", "school.sound.reflection"),
    ("What materials absorb sound?", "school.sound.absorb"),
    ("Why does carpet absorb sound?", "school.sound.absorb"),
    ("Why do empty rooms echo?", "school.sound.empty_room_echo"),
    ("Why do you hear an echo in a canyon?", "school.sound.empty_room_echo"),
    ("What makes some sounds higher than others?", "school.sound.pitch_cause"),
    ("Why does a short string make a higher note than a long one?", "school.sound.pitch_cause"),
    ("Why do big drums make low sounds?", "school.sound.pitch_cause"),
    ("How do bats use echoes to find food?", "school.sound.bats_echoes"),
    ("Why do bats make clicking sounds to find their way in the dark?", "school.sound.bats_echoes"),
    ("Why can you hear someone talking around a corner?", "school.sound.around_corners"),
    ("How does sound travel?", "school.sound.how_it_travels"),
    ("How do sound waves move through the air?", "school.sound.how_it_travels"),
    ("Can sound travel through metal?", "school.sound.through_materials"),
    ("Can you hear underwater?", "school.sound.through_materials"),
    ("Does sound travel faster in solids or liquids?", "school.sound.speed_by_medium"),
    ("Does sound travel faster in air or in water?", "school.sound.speed_by_medium"),
    # light
    ("I'm learning about light. How does light travel?", "school.light.how_travels"),
    ("How does light get from the sun to the earth?", "school.light.how_travels"),
    ("Can you give me some examples of translucent materials?", "school.light.translucent_examples"),
    ("What are some opaque objects in a classroom?", "school.light.opaque_examples"),
    ("Name a few transparent materials.", "school.light.transparent_examples"),
    ("How do we see things?", "school.light.how_we_see"),
    ("Is the moon a source of light?", "school.light.moon_reflects"),
    ("Does the moon make its own light?", "school.light.moon_reflects"),
    ("What is white light made of?", "school.light.white_light"),
    ("When can you see a rainbow?", "school.light.rainbow_when"),
    ("Where should I stand to see a rainbow?", "school.light.rainbow_when"),
    ("How many colors are in a rainbow?", "school.light.rainbow_colors"),
    ("What is the order of colors in a rainbow?", "school.light.rainbow_colors"),
    ("Why can't we see in the dark?", "school.light.dark_vision"),
    ("Name some natural sources of light.", "school.light.natural_artificial"),
    ("What happens when light hits a mirror?", "school.light.mirror_reflection"),
    ("What happens when light hits a black object?", "school.light.hits_object"),
    ("What happens when light passes through glass?", "school.light.into_water_glass"),
    ("What is the opposite of red on the color wheel?", "school.colors.opposite_on_wheel"),
    ("What's the complementary color of blue?", "school.colors.opposite_on_wheel"),
    ("Which colors are opposite each other on the color wheel?", "school.colors.opposite_on_wheel"),
    ("Why does a red apple look red?", "school.light.looks_red"),
    ("Why do bananas look yellow?", "school.light.looks_yellow"),
    ("What color do you get when you mix all the colors of light?", "school.colors.mix_all"),
    ("What happens if you mix all the colors of paint together?", "school.colors.mix_all"),
    ("What are the primary colors of light?", "school.colors.primaries_light"),
    # glossary terms (pybot/glossary/physics_more.py)
    ("What is chemical energy?", "glossary.def:chemical energy"),
    ("I'm learning about energy. What is mechanical energy?", "glossary.def:mechanical energy"),
    ("What is biomass energy?", "glossary.def:biomass"),
    ("What is a joule?", "glossary.def:joule"),
    ("What is the sound barrier?", "glossary.def:sound barrier"),
    ("I'm learning about circuits. What is an open circuit?", "glossary.def:open circuit"),
    ("What does ROYGBIV stand for?", "glossary.def:roygbiv"),
    ("What is a light source?", "glossary.def:light source"),
]

NEAR_MISSES = [
    "What color should I paint my bedroom to make it calming?",
    "What color light helps you relax before bed?",
    "What color dress should I wear to a funeral?",
    "I'm so happy, I just painted my nails a bright color!",
    "What color is the power cord on a laptop usually?",
    "What paint colors work well in a small living room?",
    "What colors go well with navy pants?",
    "My new apartment echoes a lot, how can I fix that?",
    "My car makes a high-pitched noise when I brake, what is it?",
    "How do I soundproof my bedroom from my noisy neighbors?",
    "Which baseball bat sounds best when you hit the ball?",
    "There's construction around the corner and the noise is driving me crazy. What can I do?",
    "My dog makes a high-pitched whine at night, why?",
    "How do I set up my Amazon Echo in the living room?",
    "Why does my throat look red?",
    "Why do my eyes look red in photos?",
    "What color shirt goes with green pants?",
    "Is my government transparent about spending?",
    "What does the moon look like tonight?",
    "Can my cat see in the dark?",
    "What's the best light bulb for a reading lamp?",
    "Why do leaves look green?",
]


class PhysicsFacetsTest(unittest.TestCase):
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

    def test_answers_are_short(self):
        for e in ENTRIES:
            for a in e["answers"]:
                if not callable(a):
                    self.assertLess(len(a), 400, e["id"])


if __name__ == "__main__":
    unittest.main()
