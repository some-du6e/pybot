"""Genetics, life-cycle, adaptation, animal and ecosystem aspects (task #16).

Each message reaches the entry that answers it, in a knowledge module built from these three files
only (no full-bot warm-up, so the test stays fast under load). Messages are invented, none are dev prompts;
most open with the story frames the twins use ("My kid asked me...", "My neighbor..."). Near
misses use other senses of the same words (night owls, camel coats, blending in at school,
taming frizzy hair, keeping wild animals out of a garden, Everglades trip timing) and must not
match any entry of heredity_cycles.py, adaptation_animals.py or life_science_more.py."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.school import adaptation_animals, heredity_cycles, life_science_more
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_ENTRIES = heredity_cycles.ENTRIES + adaptation_animals.ENTRIES + life_science_more.ENTRIES
MINE = {e["id"] for e in _ENTRIES}


def _mine_only():
    # A knowledge module holding only these files, so the test needs no full bot warm-up.
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(_ENTRIES)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _mine_only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""

LANDS = [
    # second round (life_science_more.py)
    ("How do genes get passed from parents to kids?", "school.genetics.how_passed"),
    ("What are some examples of dominant traits?", "school.genetics.dominant_examples"),
    ("My son has red hair like my grandpa, but neither of us do. Can a trait skip a generation?",
     "school.genetics.skip_generation"),
    ("Is height mostly genetic?", "school.genetics.height_any"),
    ("Is red hair a recessive trait?", "school.genetics.red_hair_any"),
    ("My kid asked why ducks don't get wet. How do their feathers work?", "school.adapt.duck_waterproof"),
    ("How do animals prepare for winter?", "school.adapt.winter_survival"),
    ("Which animals hibernate?", "school.adapt.which_hibernate"),
    ("Why do some animals play dead?", "school.adapt.play_dead"),
    ("My teacher said evolution takes millions of years. Is that true?", "school.adapt.evolution_speed"),
    ("Who was Charles Darwin?", "school.adapt.darwin"),
    ("Why do birds have different shaped beaks?", "school.adapt.bird_beaks"),
    ("Why can't you keep a wild rabbit as a pet?", "school.animals.wild_as_pet"),
    ("Were horses always domesticated?", "school.animals.horse_domesticated"),
    ("How do scientists decide if an animal is endangered?", "school.animals.endangered_listing"),
    ("What would happen if all the sharks disappeared?", "school.eco.sharks_gone"),
    ("My daughter wants to know why frogs start life in water.", "school.life.frogs_in_water"),
    ("Why do some plants die after one year?", "school.life.annual_perennial"),
    # genetics
    ("My uncle shows rabbits and says inbreeding causes problems. Why is that?", "school.genetics.inbreeding"),
    ("Is it bad to breed two dogs that are brother and sister?", "school.genetics.inbreeding_related"),
    ("My cousins are identical twins but they act totally different. Why, if they have the same genes?",
     "school.genetics.twins_differ"),
    ("Do identical twins have exactly the same DNA?", "school.genetics.twins_same_dna"),
    ("My neighbor just had twins. How do identical twins happen?", "school.genetics.twin_types"),
    ("Is personality more nature or nurture?", "school.genetics.nature_nurture"),
    ("Are we shaped more by our genes or environment?", "school.genetics.nature_nurture"),
    ("Can a kid inherit an accent from their parents?", "school.genetics.learned_inherited"),
    ("How many chromosomes do humans have?", "school.genetics.chromosomes"),
    ("What decides whether a baby is a boy or a girl?", "school.genetics.boy_or_girl"),
    ("What does DNA look like up close?", "school.genetics.dna_shape"),
    ("Who discovered DNA?", "school.genetics.dna_discovered"),
    ("How much DNA do we share with chimps?", "school.genetics.dna_shared"),
    ("Can you explain what a Punnett square is?", "school.genetics.punnett"),
    ("Are mutations always bad for you?", "school.genetics.mutation"),
    # life cycles
    ("We have a monarch chrysalis on our porch. How long until it hatches?", "school.life.chrysalis_length"),
    ("What happens to a tadpole's tail and gills as it grows?", "school.life.tadpole_changes"),
    ("Why do some insects go through metamorphosis at all?", "school.life.why_metamorphosis"),
    ("Does cold weather slow down a plant's life cycle?", "school.life.weather_plants"),
    ("Do all living things have a life cycle?", "school.life.all_living"),
    ("Why do frogs lay so many eggs?", "school.life.frog_many_eggs"),
    # adaptation
    ("My son saw a viceroy butterfly and thought it was a monarch. Why do they look the same?",
     "school.adapt.viceroy"),
    ("Why do hoverflies look like other insects?", "school.adapt.mimicry_why"),
    ("My daughter wants to know why polar bears are white. Is it camouflage?", "school.adapt.polar_bear_white"),
    ("Why do teachers call hibernation a behavioral adaptation?", "school.adapt.hibernation_behavioral"),
    ("Is migration a behavioral or physical adaptation for birds?", "school.adapt.migration_behavioral"),
    ("How do animals develop adaptations over time?", "school.adapt.how_happen"),
    ("Is there water in a camel's hump?", "school.adapt.camel_hump"),
    ("How do camels survive so long without water in the desert?", "school.adapt.camel_desert"),
    ("My cactus hardly ever needs watering. What adaptations let cacti live in the desert?",
     "school.adapt.cactus"),
    ("Why don't penguins freeze in Antarctica?", "school.adapt.penguin"),
    # animals
    ("Can a fox be domesticated if you raise it from a baby?", "school.animals.tame_wild"),
    ("Why can't people ride zebras like horses?", "school.animals.zebra_domesticate"),
    ("How did wolves become dogs?", "school.animals.dog_origin"),
    ("My son asked why so many animals are endangered. What are the reasons?", "school.animals.endangered_why"),
    ("What can kids do to help endangered animals?", "school.animals.endangered_help"),
    ("Can you name an endangered animal and tell me about it?", "school.animals.endangered_example"),
    # ecosystems
    ("What kind of ecosystem is the Everglades?", "school.eco.everglades"),
    ("They're bulldozing the field behind our house. What happens to the animals that lived there?",
     "school.eco.habitat_loss"),
]

NEAR = [
    "Can you give me a short explanation of how genes work?",
    "I inherited my grandma's recipe book. How do I preserve it?",
    "How do I keep my dog warm in the winter?",
    "How do I teach my dog to play dead?",
    "How has fashion evolved over the decades?",
    "What's the weather like in Darwin, Australia in July?",
    "My parrot's beak looks overgrown. Should I trim it?",
    "How do I roast a duck with crispy skin?",
    "Is it worth paying the annual fee for a credit card?",
    "When is the annual plant sale at the botanical garden?",
    "Can an ultrasound determine if it's a boy or a girl?",
    "My doctor says my high cholesterol is a genetic condition. What can I do?",
    "How tall should my desk be?",
    "I'm a night owl. How can I become a morning person?",
    "Is camel pose good for back pain?",
    "Does a camel coat go with black boots?",
    "My cousins are getting married next month, what gift should I get?",
    "My siblings and I want to adopt two puppies from the same litter. Is that a good idea?",
    "How can I blend in at my new school?",
    "Can I wear camouflage pants to a wedding?",
    "How do I tame my frizzy hair?",
    "My anxiety is out of control lately. How do I tame it?",
    "How do I keep wild animals out of my garden?",
    "My cactus is turning yellow, what should I do?",
    "Are the Pittsburgh Penguins playing tonight?",
    "How does cold weather affect my car battery?",
    "What's a good gift for a boy or girl turning five?",
    "Did the flu virus mutate this year?",
    "What's the best time to visit the Everglades to see wildlife?",
    "We want to cut down a tree in our yard. Do we need a permit?",
    "My chickens lay so many eggs. What can I do with them all?",
    "How do I tell if my pet chameleon is sick?",
    "Is the Sophie giraffe teether safe for my baby?",
]


class HeredityAdaptationTest(unittest.TestCase):
    def test_lands(self):
        for msg, want in LANDS:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg), want)

    def test_near_misses(self):
        for msg in NEAR:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg), "")


if __name__ == "__main__":
    unittest.main()
