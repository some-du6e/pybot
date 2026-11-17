import unittest

from pybot import Bot
from pybot.modules import sports_injuries as I
from pybot.understanding.normalize import make_turn

MOD = "sports_injuries"


class SportsInjuriesTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=5).respond(msg)

    def says(self, msg, note, *needles):
        c = self.ask(msg)
        self.assertEqual((c.module, c.note), (MOD, note), "%s -> %s" % (msg, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_ours(self, msg):
        c = self.ask(msg)
        self.assertNotEqual(c.module, MOD, "%s -> %s" % (msg, c.text[:80]))

    def test_treat(self):
        self.says("I jammed my finger playing basketball. How should I treat it?", "jammed_finger.treat", "buddy-tape")
        self.says("My ankle rolled during the volleyball match. What should I do?", "ankle_sprain.treat", "four steps")
        self.says("I think I have a concussion from a hockey game. What now?", "concussion.treat", "sit it out")
        self.says("Got a dead leg in rugby yesterday, any advice?", "thigh_bruise.treat", "massage")
        self.says("What's the best way to deal with a groin strain?", "groin_strain.treat", "Copenhagen")
        self.says("I think I tore my ACL skiing. Do I need surgery?", "acl_tear.treat", "reconstruction")

    def test_prevent_time_play(self):
        self.says("How can I stop getting tennis elbow?", "tennis_elbow.prevent", "two-handed backhand")
        self.says("How do soccer players avoid hamstring strains?", "hamstring_strain.prevent", "Nordic")
        self.says("How long does turf toe take to heal?", "turf_toe.time", "two to six weeks")
        self.says("My daughter got hit in the head at her game. When can she play again?", "concussion.time",
                  "return-to-play")
        self.says("Is it okay to keep playing with a pulled hamstring?", "hamstring_strain.play", "pain-free")
        self.says("My son has Osgood-Schlatter. Can he still play basketball?", "osgood_schlatter.play", "growing")

    def test_what(self):
        self.says("What is golfer's elbow?", "golfers_elbow.what", "inner side")
        self.says("What are the signs of a concussion?", "concussion.what", "dizziness")
        self.says("I'm a volleyball player and my knee aches below the kneecap. What could it be?",
                  "jumpers_knee.what", "patellar")

    def test_inferred_from_body_part_and_sport(self):
        self.says("My elbow has been hurting since I started playing pickleball. What can I do?",
                  "tennis_elbow.treat", "counterforce")
        self.says("I'm a swimmer and my shoulder is really sore. What's causing it?", "swimmers_shoulder.what",
                  "rotator cuff")
        self.says("My shoulder hurts every time I pitch. Any tips?", "rotator_cuff.treat", "band exercises")
        self.says("I fell snowboarding and my wrist is swollen. Is it broken?", "wrist_injury.treat", "scaphoid")

    def test_near_misses(self):
        self.not_ours("Who won the UCL final this year?")
        self.not_ours("How do I set up an ACL on my router?")
        self.not_ours("My dog tore his ACL. What should I do?")
        self.not_ours("Should I do ankle rolls before I run?")
        self.not_ours("I have tennis elbow. Which racket should I buy?")
        self.not_ours("My elbow hurts when I type all day. What can I do?")
        self.not_ours("I'm going to a hockey game tonight. What should I bring?")

    def test_every_row_is_reachable(self):
        # Each row's first name, said in a sentence, reaches the module through its keywords.
        samples = {"tennis_elbow": "tennis elbow", "golfers_elbow": "golfer's elbow", "pitchers_elbow": "Tommy John",
                   "jammed_finger": "a jammed finger", "ankle_sprain": "a sprained ankle",
                   "swimmers_shoulder": "swimmer's shoulder", "rotator_cuff": "a rotator cuff tear",
                   "acl_tear": "a torn ACL", "mcl_sprain": "an MCL sprain", "meniscus_tear": "a meniscus tear",
                   "hamstring_strain": "a pulled hamstring", "groin_strain": "a groin strain",
                   "calf_strain": "a calf strain", "pulled_muscle": "a pulled muscle", "concussion": "a concussion",
                   "turf_toe": "turf toe", "stress_fracture": "a stress fracture", "jumpers_knee": "jumper's knee",
                   "osgood_schlatter": "Osgood-Schlatter", "severs_disease": "Sever's disease",
                   "dislocated_shoulder": "a dislocated shoulder", "wrist_injury": "a sprained wrist",
                   "thigh_bruise": "a charley horse", "hip_flexor": "a hip flexor strain"}
        ids = [r["id"] for r in I._load()]
        self.assertEqual(sorted(ids), sorted(samples))
        for rid, name in samples.items():
            msg = "How do I treat %s?" % name
            self.assertTrue(I.KEYWORDS & make_turn(msg).wordset, msg)
            self.says(msg, rid + ".treat")


if __name__ == "__main__":
    unittest.main()
