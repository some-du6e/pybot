"""Holds the hobbies sweep's probes (tests/probes_hobbies.py, task #204) to the entries that answer
them. Probe messages are invented, never dev prompts; a failure here means a change moved one of
them off its answer, so check the new reply before updating the entry name."""

import os
import sys
import unittest

from pybot import Bot

sys.path.insert(0, os.path.dirname(__file__))
from probes_hobbies import PROBES  # noqa: E402

# probe -> the entry (Candidate.note) that answers it
EXPECT = [
    ("I'd like to start making my own clothes. Where should I begin?", "hobby.sewing.start"),
    ("What are the basic embroidery stitches I should learn first?", "hobby.embroidery.techniques"),
    ("Can I make pottery at home without a kiln?", "hobbies.pottery.no_kiln"),
    ("How much does a pottery class usually cost?", "hobby.pottery.cost"),
    ("How long does it take to learn calligraphy?", "hobby.calligraphy.time"),
    ("How do the pieces move in chess?", "hobbies.chess.piece_moves"),
    ("What's a good chess opening for beginners?", "hobbies.chess.openings"),
    ("Any tips for doing a 1000-piece jigsaw puzzle?", "hobby.jigsaw.start"),
    ("How do I solve a crossword puzzle when I'm stuck?", "hobby.crosswords.solve"),
    ("I'm interested in sudoku. What's the best strategy for beginners?", "hobby.sudoku.solve"),
    ("How do you solve a Rubik's cube?", "hobby.rubiks_cube.solve"),
    ("How long does it take to learn to solve a Rubik's cube?", "hobby.rubiks_cube.time"),
    ("I'm interested in learning to juggle. How do I start?", "hobby.juggling.start"),
    ("I'm interested in birdwatching. What do I need to get started?", "hobby.birdwatching.supplies"),
    ("How do I identify the birds in my backyard?", "hobbies.birds.identify"),
    ("How do I get started with model trains?", "hobby.model_trains.start"),
    ("I want to build a model airplane. Where do I start?", "hobby.model_aircraft.start"),
    ("I'm interested in brewing my own beer at home. What equipment do I need?", "hobby.homebrewing.supplies"),
    ("Is homebrewing beer hard?", "hobby.homebrewing.hard"),
    ("How long does it take to make homemade wine?", "hobby.winemaking.time"),
    ("What's a good first knitting project for a beginner?", "hobby.knitting.first"),
    ("I want to start collecting stamps. How do I get started?", "hobby.collect.stamps.start"),
    ("I'm having trouble learning the rules of chess.", "chess.rules"),
]

# Unseen phrasings of the same asks, and near misses that belong to other areas.
MORE = [
    ("My husband wants to try making his own beer. What does he need?", "hobby.homebrewing.supplies"),
    ("How long does homebrewed beer take before you can drink it?", "hobby.homebrewing.time"),
    ("I'd love to try making wine at home. Where do I start?", "hobby.winemaking.start"),
    ("How hard is it to learn juggling?", "hobby.juggling.hard"),
    ("What's the fastest way to get better at sudoku?", "hobby.sudoku.improve"),
    ("How does the knight move in chess?", "hobbies.chess.piece_moves"),
    ("Is there any way to fire clay without a kiln?", "hobbies.pottery.no_kiln"),
]
NOT = [
    ("How do I install homebrew on my Mac?", "hobby.homebrewing."),
    ("How do I juggle work and school without burning out?", "hobby.juggling."),
    ("We're moving house next month. How should I pack the chess set and the bed?", "hobbies.chess."),
]


class HobbyProbesTest(unittest.TestCase):
    def test_probes_are_held(self):
        for msg, _ in EXPECT:
            self.assertIn(msg, PROBES, msg)

    def test_probe_entries(self):
        for msg, note in EXPECT + MORE:
            self.assertEqual(Bot(seed=1).respond(msg).note, note, msg)

    def test_near_misses(self):
        for msg, prefix in NOT:
            self.assertFalse((Bot(seed=1).respond(msg).note or "").startswith(prefix), msg)


if __name__ == "__main__":
    unittest.main()
