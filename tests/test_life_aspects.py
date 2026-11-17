"""Life science aspects (task #12): plants, habitats, ecosystems and food chains.

Each message lands on the entry that answers it. Messages are invented (tests/probes_env.py and
phrasings written after the entries); none are dev prompts. Near misses come from other senses of
the same words (power plants, restaurant chains, houseplant care, a basketball player named Wilt)
and must not land on an entry from pybot/knowledge/school/life_aspects.py."""

import unittest

from pybot import Bot
from pybot.knowledge.school import life_aspects


def ask(msg):
    return Bot(seed=1).respond(msg)


MINE = {e["id"] for e in life_aspects.ENTRIES}

LANDS = [
    # plants
    ("I'm learning about plants in school. How do plants make their food?", "school.plants.how_make_food"),
    ("Do plants eat anything?", "school.plants.how_make_food"),
    ("What gas do plants give off?", "school.plants.oxygen"),
    ("How do trees make oxygen?", "school.plants.oxygen"),
    ("Do plants breathe like we do?", "school.plants.breathe"),
    ("I'm learning about plants in school. How do plants get water?", "school.plants.get_water"),
    ("How does water get from the roots to the leaves?", "school.plants.get_water"),
    ("Why do plants need water?", "school.plants.need_water"),
    ("Why do plants wilt?", "school.plants.why_wilt"),
    ("What does a seed need to sprout?", "school.plants.seed_needs"),
    ("What do seeds need to germinate?", "school.plants.seed_needs"),
    ("How does a seed grow into a plant?", "school.plants.seed_to_plant"),
    ("What is inside a seed?", "school.plants.inside_seed"),
    ("Why do leaves change color in the fall?", "school.plants.leaves_change_color"),
    ("What makes autumn leaves turn red?", "school.plants.leaves_change_color"),
    ("Why do plants grow toward the light?", "school.plants.toward_light"),
    ("Why do sunflowers face the sun?", "school.plants.toward_light"),
    ("Can plants grow without soil?", "school.plants.without_soil"),
    ("How do plants reproduce?", "school.plants.reproduce"),
    ("Are there plants that eat insects?", "school.plants.carnivorous"),
    ("Why do roses have thorns?", "school.plants.defenses"),
    ("How do plants protect themselves from animals?", "school.plants.defenses"),
    ("How do cacti survive without much water?", "school.plants.cactus_survive"),
    ("Why are flowers so colorful?", "school.plants.flowers_colors"),
    ("What do the petals of a flower do?", "school.plants.petals"),
    ("Do plants sleep at night?", "school.plants.sleep"),
    ("Can plants feel pain?", "school.plants.feel_pain"),
    ("How do trees get so tall?", "school.plants.trees_tall"),
    ("I'm learning about plants in school. Why are they important?", "school.plants.why_important"),
    # photosynthesis and soil
    ("I'm learning about photosynthesis in school. Why is it important?", "school.eco.photosynthesis_matter"),
    ("I'm learning about photosynthesis. Where does it happen?", "school.photosynthesis.where"),
    ("What does photosynthesis need?", "school.photosynthesis.needs"),
    ("What are the products of photosynthesis?", "school.photosynthesis.products"),
    ("What is the equation for photosynthesis?", "school.photosynthesis.equation"),
    ("Can photosynthesis happen in the dark?", "school.photosynthesis.night"),
    ("I'm learning about soil in school. What is it made of?", "school.soil.made_of"),
    ("How is soil formed?", "school.soil.formed"),
    ("Why is soil so important?", "school.soil.important"),
    # habitats
    ("What lives in a desert ecosystem?", "school.habitat.desert_life"),
    ("How do animals survive in the desert?", "school.habitat.desert_survive"),
    ("What animals live in the tundra?", "school.habitat.tundra_life"),
    ("How do animals adapt to the cold tundra?", "school.habitat.tundra_survive"),
    ("I'm learning about the rainforest in school. What animals live there?", "school.habitat.rainforest_life"),
    ("What kinds of animals live in the ocean?", "school.habitat.ocean_life"),
    ("What plants and animals live in a forest?", "school.habitat.forest_life"),
    ("What animals live on the savanna?", "school.habitat.grassland_life"),
    ("What lives in a pond?", "school.habitat.pond_life"),
    # ecosystems
    ("Why are ecosystems important?", "school.eco.why_important"),
    ("How do ecosystems stay balanced?", "school.eco.balance"),
    ("How do humans affect ecosystems?", "school.eco.human_impact"),
    ("What is the largest ecosystem on Earth?", "school.eco.largest"),
    ("What are the living and nonliving parts of an ecosystem?", "school.eco.parts"),
    ("I'm learning about biomes in school. How many are there?", "school.eco.how_many"),
    ("Why are coral reefs important?", "school.eco.coral_reefs_matter"),
    ("Why is the Amazon rainforest so important?", "school.eco.rainforest_matter"),
    ("How do trees help the environment?", "school.eco.trees_help"),
    ("Why is pollination important?", "school.eco.pollination_matter"),
    # food chains
    ("What is at the top of the food chain?", "school.food_chain.top"),
    ("What is at the bottom of a food chain?", "school.food_chain.bottom"),
    ("Why do food chains start with plants?", "school.food_chain.why_start_plants"),
    ("Can you give me an example of a food chain?", "school.food_chain.example"),
    ("Where does the energy in a food chain come from?", "school.food_chain.energy_source"),
    ("How much energy passes to the next level of a food chain?", "school.food_chain.energy_transfer"),
    ("What happens if a producer is removed from a food chain?", "school.food_chain.removed"),
    ("What would happen to an ecosystem if one species went extinct?", "school.food_chain.removed"),
    ("What do the arrows in a food chain show?", "school.food_chain.arrows"),
    ("Are humans at the top of the food chain?", "school.food_chain.humans"),
    ("Why are decomposers important?", "school.food_chain.decomposers_matter"),
    ("What role do decomposers play in a food chain?", "school.food_chain.decomposers_matter"),
    ("I'm learning about food chains. What are some examples of producers?", "school.food_chain.producer_examples"),
    ("What are producers, consumers and decomposers?", "school.food_chain.three_roles"),
    ("How are food chains and food webs related?", "school.food_chain.chain_web_link"),
    ("What is an ocean food chain?", "school.food_chain.ocean"),
    ("Can you give me an example of a desert food chain?", "school.food_chain.desert"),
    ("What does a pond food chain look like?", "school.food_chain.pond"),
]

NEAR_MISSES = [
    "How does a power plant make electricity?",
    "What are the best fast food chains?",
    "Which restaurant chains have healthy food?",
    "How do I fix my supply chain problems at work?",
    "How often should I water my plants?",
    "Why is my houseplant drooping?",
    "Why are the leaves on my lemon tree turning yellow?",
    "When do the leaves change color in Vermont?",
    "How many points did Wilt Chamberlain score in one game?",
    "Who was Wilt?",
    "Are plants good for my bedroom?",
    "What plants are poisonous to cats?",
    "How often should I water my cactus?",
    "How do I get rid of garden pests?",
    "Where can I buy potting soil?",
    "What is the best soil for tomatoes?",
    "How do I get soil stains out of jeans?",
    "What's the best desert to visit in the US?",
    "Can you recommend a good dessert?",
    "What is the best sea food restaurant near me?",
    "Is it safe to swim in the ocean with jellyfish?",
    "How does plastic pollution affect sea animals?",
    "How do I balance work and life?",
    "How do I keep my aquarium balanced?",
    "What is a decision tree?",
    "How do I plant a tree in my yard?",
    "How do I make a family tree?",
    "What's the climate like in the desert?",
    "I live near a river. What fish can I catch there?",
    "I'm living near the forest. Is it a good place to hike?",
    "Are there dangerous animals in the forest where we're camping?",
    "What happens if I remove a link from my website?",
    "Which country is the top producer of coffee?",
    "Should we follow the food pyramid?",
    "Should I drink only water to grow muscles?",
    "How can I get energy from vegetables?",
    "What are dirt bikes made of?",
    "What makes up the cost of living?",
    "What's the relationship between producers and consumers in economics?",
    "Where does the energy go when I exercise at a high level?",
    "Which plants help you breathe better at night?",
    "Why is Amazon important for small businesses?",
    "Can you give me an example of a chain email?",
    "What brands are at the top for consumers?",
    "How do I adapt to living in the desert heat after moving to Phoenix?",
]


class LifeAspectsTest(unittest.TestCase):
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

    def test_wilt_is_still_the_player_when_named(self):
        self.assertEqual(ask("Who was Wilt?").note, "wilt_chamberlain.bio")

    def test_answers_are_short(self):
        for e in life_aspects.ENTRIES:
            for a in e["answers"]:
                self.assertLess(len(a), 460, e["id"])


if __name__ == "__main__":
    unittest.main()
