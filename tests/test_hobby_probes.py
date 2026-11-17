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
    ("I've been knitting for a few months and my stitches are always too tight. How do I fix that?",
     "hobby.skill.knitting.tension"),
    ("I've been doing photography for a while and want to take it more seriously. What's next?",
     "hobby.photography.improve"),
    ("Are Pokemon cards a good investment?", "hobbies.collect.investment"),
    ("I'm thinking of starting a book club. How do I get started?", "hobby.book_club.start"),
    ("What are some good books for a book club to discuss?", "hobbies.book_club.picks"),
    ("What should I bring on my first kayaking trip?", "hobbies.paddling.what_to_bring"),
    ("I make candles as a hobby. How can I start selling them?", "hobbies.life.sell_crafts"),
    ("I'm interested in beekeeping. What do I need to get started?", "hobby.beekeeping.supplies"),
    ("Is beekeeping expensive to start?", "hobby.beekeeping.cost"),
    ("I'd like to try bonsai. How do I get started?", "hobby.bonsai.start"),
    ("Is bonsai hard for a beginner?", "hobby.bonsai.hard"),
    ("How much does it cost to get into 3D printing?", "hobby.3d_printing.cost"),
    ("How do I get started with metal detecting?", "hobby.metal_detecting.start"),
    ("I'm interested in fly fishing. Is it hard to learn?", "hobby.fishing.hard"),
    ("I want to start fishing as a hobby. Where do I begin?", "hobby.fishing.start"),
    ("I want to get into flower arranging. What supplies do I need?", "hobby.flower_arranging.supplies"),
    ("I'm interested in candle making but is it safe to do at home?", "hobbies.crafts.candle_safety"),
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
    ("I've been drawing every day for months but I've hit a plateau. Any tips?", "hobby.drawing.improve"),
    ("My crochet stitches are really tight. How can I loosen them?", "hobby.skill.knitting.tension"),
    ("Is it smart to invest in baseball cards?", "hobbies.collect.investment"),
    ("My friends and I started a reading group. What should we read first?", "hobbies.book_club.picks"),
    ("I knit hats as a hobby. Could I sell them at a craft fair?", "hobbies.life.sell_crafts"),
    ("How long until a new beehive makes honey?", "hobby.beekeeping.time"),
    ("What kind of printer should I buy to try 3D printing as a beginner? Is it hard?", "hobby.3d_printing.hard"),
]
NOT = [
    ("How do I install homebrew on my Mac?", "hobby.homebrewing."),
    ("How do I juggle work and school without burning out?", "hobby.juggling."),
    ("We're moving house next month. How should I pack the chess set and the bed?", "hobbies.chess."),
    ("Will the airport metal detector go off because of my knee implant?", "hobby.metal_detecting."),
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
