"""Animal senses (pybot/modules/animal_senses.py): how well dogs, cats and wild animals see, hear,
smell, taste and feel, the superlatives, and the pet care, behavior and food asks that must keep their
own answers. All messages are invented."""

import unittest

from pybot import Bot


def answer(msg):
    c = Bot(seed=3).respond(msg)
    return c.module, c.note, c.text


class AnimalSensesTest(unittest.TestCase):
    # (message, cell that must answer it)
    CASES = [
        ("Do dogs have good eyesight?", "dog.sight"),
        ("I'm learning about animal senses in class. How well can a dog see?", "dog.sight"),
        ("Are dogs really color blind?", "dog.color"),
        ("Do dogs see in black and white?", "dog.color"),
        ("What colors can my cat see?", "cat.color"),
        ("Can cats see in the dark?", "cat.dark"),
        ("How good is a cat's night vision?", "cat.dark"),
        ("Why do my cat's eyes glow in the dark?", "cat.glow"),
        ("How well can dogs hear compared to people?", "dog.hearing"),
        ("How good is a dog's sense of smell?", "dog.smell"),
        ("Can dogs smell fear?", "dog.detect"),
        ("Why are dogs' noses always wet?", "dog.wet_nose"),
        ("Can cats taste sweet things?", "cat.taste"),
        ("What are a cat's whiskers for?", "cat.touch"),
        ("Can my dog see the TV?", "dog.tv"),
        ("Are bats blind?", "bat.blind"),
        ("How do bats find their way in the dark?", "bat.navigate"),
        ("Can owls see at night?", "owl.dark"),
        ("Why can owls turn their heads so far around?", "owl.head"),
        ("How far can an eagle see?", "eagle.sight"),
        ("Why do snakes keep flicking their tongues?", "snake.tongue"),
        ("Can snakes hear?", "snake.hearing"),
        ("How do rattlesnakes sense heat?", "snake.heat"),
        ("How do sharks find their prey?", "shark.hunt"),
        ("Can bees see the color red?", "bee.color"),
        ("How do honeybees communicate with each other?", "bee.talk"),
        ("How do butterflies taste things?", "butterfly.taste"),
        ("Can fish hear sounds?", "fish.hearing"),
        ("How do dolphins use echolocation?", "dolphin.navigate"),
        ("How do elephants communicate over long distances?", "elephant.talk"),
        ("Can horses see behind them?", "horse.sight"),
        ("How do birds know where to migrate?", "bird.navigate"),
        ("How do ants find food?", "ant.hunt"),
        ("Which animal has the best sense of smell?", "best.smell"),
        ("What animal has the best hearing in the world?", "best.hearing"),
        ("Which animals have the sharpest eyesight?", "best.sight"),
        ("What senses do animals have that humans don't?", "general.extra"),
        ("How do nocturnal animals see in the dark?", "general.dark"),
    ]

    # Pet problems, behavior, food and other senses of the words: never this module.
    NEAR_MISSES = [
        "My dog is scared of loud noises, what can I do?",
        "My senior dog is going blind. How can I help him?",
        "My cat's eyes look cloudy, should I see a vet?",
        "My dog keeps shaking his head and scratching his ears.",
        "Why does my dog smell so bad after a walk?",
        "My cat has bad breath. What can I do?",
        "Are carrots good for my dog's eyes?",
        "How do I clean my dog's ears?",
        "Should I let my dog sniff everything on walks?",
        "Why does my dog sniff other dogs' butts?",
        "How do I cook salmon so it doesn't smell fishy?",
        "My dog's nose is dry and cracked. Is he sick?",
        "I want to see dolphins on my trip to Florida. Where should I go?",
        "Why do dogs stick out their tongues?",
        "I'm learning about the five senses. What are they?",
        "Can you hear me?",
        "What movies have dogs that can talk?",
        "Where can I buy a baseball bat that feels good?",
        "We're going on safari in Kenya. Which animals are we likely to see?",
        "Where is the best place to see whales in Alaska?",
        "What animals can kids see at a petting zoo?",
        "Why does my dog howl at night?",
        "My cat runs around like crazy in the dark. Why?",
    ]

    def test_cells(self):
        for msg, cell in self.CASES:
            module, note, text = answer(msg)
            self.assertEqual((module, note), ("animal_senses", cell), msg)
            self.assertLess(len(text), 450, msg)

    def test_near_misses(self):
        for msg in self.NEAR_MISSES:
            self.assertNotEqual(answer(msg)[0], "animal_senses", msg)


if __name__ == "__main__":
    unittest.main()
