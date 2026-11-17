"""Physics facets (task #13): which color goes with a feeling, and the sound asks the basics miss.

Each message lands on the entry that answers it. Messages are invented (tests/probes_physics.py and
phrasings written after the entries); none are dev prompts. Near misses use the same words for
decorating, clothes, lights, cars and apartments, and must not land on an entry from
pybot/knowledge/school/color_feelings.py or sound_facets.py."""

import unittest

from pybot import Bot
from pybot.knowledge.school import color_feelings, energy_facets, light_facets, sound_facets


def ask(msg):
    return Bot(seed=1).respond(msg)


ENTRIES = color_feelings.ENTRIES + sound_facets.ENTRIES + light_facets.ENTRIES + energy_facets.ENTRIES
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
    ("Why is the sky blue?", "school.light.sky_blue"),
    ("My daughter wants to know what makes the sky look blue during the day. Can you explain it simply?",
     "school.light.sky_blue"),
    ("What color is the sky on Mars?", "school.light.mars_sky"),
    # energy
    ("Can you give me an example of potential energy turning into kinetic energy?",
     "school.energy.potential_to_kinetic"),
    ("What are some examples of kinetic energy?", "school.energy.kinetic_examples"),
    ("Where does the energy in our food come from?", "school.energy.food_from_sun"),
    ("Is coal a renewable resource?", "school.energy.renewable_coal"),
    ("Is nuclear energy renewable or nonrenewable?", "school.energy.renewable_nuclear"),
    ("Is water a renewable resource?", "school.energy.renewable_water"),
    ("Why are fossil fuels called non-renewable?", "school.energy.fossil_why_nonrenewable"),
    ("What are the advantages of solar energy?", "school.energy.solar_pros"),
    ("What are the disadvantages of wind power?", "school.energy.wind_cons"),
    ("What are the pros and cons of nuclear power?", "school.energy.nuclear_pros_cons"),
    ("What's bad about fossil fuels?", "school.energy.fossil_cons"),
    ("What are the benefits of renewable energy?", "school.energy.renewable_pros"),
    ("Can energy be created or destroyed?", "school.energy.conservation"),
    ("Where does the energy go when a car brakes?", "school.energy.conservation"),
    ("What energy changes happen in a flashlight?", "school.energy.device_flashlight"),
    ("What type of energy does a toaster use?", "school.energy.device_toaster"),
    ("What type of energy do nuclear plants use?", "school.energy.device_nuclear_plant"),
    ("What kind of energy does a moving car have?", "school.energy.moving_objects"),
    ("I'm learning about energy. What are some examples of energy transfer?", "school.energy.transfer_examples"),
    ("Why is it important to save energy?", "school.energy.why_save"),
    ("What is energy measured in?", "school.energy.units"),
    ("Where does most of the energy on Earth come from?", "school.energy.earth_from_sun"),
    ("How do solar panels create energy?", "school.energy.solar_panels_how"),
    # electricity
    ("Why is copper used in electrical wires?", "school.electricity.copper_wires"),
    ("Why are wires covered in plastic?", "school.electricity.wire_coating"),
    ("What does a switch do in a circuit?", "school.electricity.switch"),
    ("Is lightning a kind of electricity?", "school.electricity.lightning"),
    ("Who discovered electricity?", "school.electricity.who_discovered"),
    ("What happens if a circuit is broken?", "school.electricity.broken_circuit"),
    ("Is water a conductor of electricity?", "school.electricity.water_conductor"),
    # heat
    ("Why does a metal spoon get hot in hot soup?", "school.heat.spoon_conduction"),
    ("Why does hot air rise?", "school.heat.hot_air_rises"),
    ("Why does a hot air balloon float?", "school.heat.hot_air_rises"),
    ("What happens to particles when you heat them?", "school.heat.particles"),
    ("How does the sun heat the Earth?", "school.heat.sun_heats_earth"),
    ("How does heat from the sun travel to Earth?", "school.heat.sun_heats_earth"),
    # personal-context asks that name one variable
    ("The thunder came 12 seconds after the lightning. How close is the storm?", "school.sound.thunder_distance"),
    ("We counted to nine between the flash of lightning and the thunder. How far away is it?",
     "school.sound.thunder_distance"),
    ("Why does my violin string sound higher when I tighten the peg?", "school.sound.pitch_cause"),
    ("Why does blowing over a bottle with more water make a higher sound?", "school.sound.pitch_cause"),
    ("The gym at my school has bare walls and is really echoey. Why does that happen?", "school.sound.empty_room_echo"),
    ("My son asked why wax paper lets some light through. What is that called?", "school.light.what_called"),
    ("Why is my shadow so short at lunchtime and long after dinner?", "school.light.shadow_length"),
    ("Why do I keep getting shocked by my car door?", "school.electricity.doorknob_shock"),
    ("My wooden spoon stays cool but the metal one gets really hot. Why is that?", "school.heat.spoon_conduction"),
    ("When will we have fusion power plants?", "school.energy.fusion_when"),
    ("I'm repainting my bedroom. What's the opposite of blue on the color wheel?", "school.colors.opposite_on_wheel"),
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
    "What are the benefits of the solar system?",
    "What are the disadvantages of nuclear families?",
    "Are solar panels worth it for my house?",
    "My upstairs is always hot because heat rises, what can I do?",
    "How do I replace a light switch?",
    "Is it safe to shower during lightning?",
    "How can I save energy at home?",
    "Which energy companies have the cheapest green energy plans?",
    "How do I feel less tired and get more energy?",
    "The holidays are right around the corner. Any tips for staying calm?",
    "There's a great bakery just around the corner from my office. What should I order?",
    "How do I clean frosted glass shower doors?",
    "I have dark shadows under my eyes, what helps?",
    "My outlet sparked when I plugged in the toaster, is that dangerous?",
    "Why does wax paper not stick to food?",
    "What color should my wedding invitations be for a romantic feel?",
    "What paint color is closest to sky blue?",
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
