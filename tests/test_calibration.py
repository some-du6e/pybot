"""Score calibration: when the ask names its own subject, the knowledge entry that matched the
ask beats one that matched only the context ("I just started a new job. How do I deal with a
difficult coworker?" is about the coworker, not the first day). When the ask is bare or vague
("Any tips?", "some affordable options?") or points back ("get rid of them"), the context entry
still answers. See docs/calibration.md.

`close_calls(messages)` lists messages whose two best candidates (any module) are within 0.05:
    python3 -m tests.test_calibration "My message here" ...   (no arguments: this file's messages)
"""

import sys
import unittest

from pybot.core import router
from pybot.core.types import Context
from pybot.modules.knowledge import MODULE as KNOWLEDGE
from pybot.understanding import focus
from pybot.understanding.normalize import make_turn

# (message, entry id): the context names another entry's topic, the ask decides.
ASK_DECIDES = [
    ("My dog has fleas. Is it safe to give my dog bananas?", "pets.dogs.food_fruit"),
    ("I just adopted a puppy. What vaccines does he need?", "pets.dogs.vaccines"),
    ("I started lifting weights. How long should I rest between sets?", "fitness.gym.sets_reps"),
    ("My boss keeps micromanaging me. How do I ask for a raise?", "work.pay.raise"),
    ("I'm cutting back on sugar. What are some natural sweeteners?", "cooking.healthy.sugar_swap"),
    ("My coworker keeps taking credit for my work. How do I write a good cover letter?",
     "work.cover_letter.basics"),
    ("My cat keeps scratching the couch. How often should I clean the litter box?", "pets.cats.litter_box"),
    ("I just started a new job. How do I deal with a difficult coworker?", "work.conflict.difficult_coworker"),
    ("I'm going to a job fair next week. How do I make a good elevator pitch?", "work.search.elevator_pitch"),
    ("My dog keeps barking at night. How often should I take him to the vet?", "pets.dogs.vet_frequency"),
    ("I just adopted a rescue dog. How do I trim his nails?", "pets.dogs.nails"),
    ("My puppy is teething. When should I start crate training?", "pets.dogs.crate_training"),
    ("My dog pulls on the leash. What human foods are dangerous for dogs?", "pets.dogs.people_food"),
    ("I just adopted a puppy. How often should I feed him?", "pets.dogs.puppy_feeding"),
    ("I've started going to the gym. How much water should I drink during a workout?",
     "fitness.recovery.hydration"),
    ("I joined a gym last month. How much protein do I need to build muscle?", "fitness.muscle.protein"),
    ("I'm trying to lose weight. How many calories should I eat a day?", "fitness.weight.calories"),
    ("I've been running every day. How do I prevent blisters on my feet?", "fitness.injury.blisters"),
    ("We're moving into a new house. How do I get rid of mold in the bathroom?", "home.mold.remove"),
    ("I just moved into a new apartment. How do I get rid of the smell in the fridge?", "home.odor.fridge"),
    ("I'm starting a garden this spring. How do I keep rabbits out?", "home.garden.deer_rabbits"),
    ("I'm shopping for a new mattress. How long do mattresses last?", "home.appliance.mattress_lifespan"),
    ("My boss is really demanding. How do I negotiate a higher salary?", "work.offer.negotiate"),
    ("I've been working long hours. How do I avoid burnout?", "work.stress.prevent_burnout"),
    ("I'm hosting Thanksgiving this year. How long does it take to thaw a turkey?", "cooking.safety.thaw"),
    ("I'm making pasta tonight. How much salt should I add to the water?", "cooking.boil.pasta"),
    ("I'm hosting a dinner party on Saturday. How long should I roast a chicken?",
     "cooking.oven.whole_chicken"),
    ("I just started learning to cook. What knives do I really need?", "cooking.equip.knives"),
    ("I'm going to a job interview. Should I wear a tie?", "fashion.interview.tie"),
    ("My toddler throws tantrums. How do I get him to sleep through the night?",
     "family.parenting.sleep_through"),
]

# (message, entry id): the ask is bare, vague or points back, so the context's entry answers.
CONTEXT_DECIDES = [
    ("My dog has fleas. What's the best way to get rid of them?", "pets.dogs.flea_treatment"),
    ("I'm looking for a new frying pan. Can you suggest some affordable options?", "cooking.equip.pan_choice"),
    ("I'm looking for a snack. Any healthy ideas?", "food.snacks.ideas"),
    ("My toddler won't eat vegetables. What can I do?", "family.parenting.picky_eaters"),
    ("I have a job interview on Friday. How should I prepare?", "work.interview.prepare"),
    ("My phone battery drains really fast. What should I do about it?",
     "technology.troubleshoot.phone_battery"),
    ("I want to get better at public speaking. Do you have any tips?", "school.communication.public_speaking"),
    ("I just adopted a puppy. What should I know?", "pets.dogs.before_getting"),
    ("My kitchen faucet is leaking. How do I fix it?", "home.plumbing.dripping_faucet"),
    ("My teenager won't talk to me. How do I get through to him?", "family.parenting.teen_distance"),
    ("I'm trying to save money on groceries. Any tips?", "food.grocery.save"),
    ("I'm starting a new job on Monday. Any advice?", "work.first_day.impression"),
    ("My dog has bad breath. How do I fix it?", "pets.dogs.bad_breath"),
    ("My kitchen sink smells bad. How do I fix it?", "home.plumbing.drain_smell"),
]


def knowledge_pick(msg):
    found = KNOWLEDGE.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


def candidates(msg):
    """Every module's candidates for `msg`, best first, as (score, module, note)."""
    turn, ctx = make_turn(msg), Context(1, {}, [])
    out = []
    for m in router.modules_for(turn):
        for c in m.propose(turn, ctx) or ():
            if c.text and c.text.strip():
                out.append((round(c.score, 3), c.module or m.name, c.note))
    return sorted(out, reverse=True)


def close_calls(messages, margin=0.05):
    """[(message, best, runner-up)] for the messages whose two best candidates are within `margin`:
    the replies a small score change elsewhere could flip."""
    out = []
    for msg in messages:
        found = candidates(msg)
        if len(found) > 1 and found[0][0] - found[1][0] <= margin:
            out.append((msg, found[0], found[1]))
    return out


class CalibrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        KNOWLEDGE.warm()

    def test_ask_decides(self):
        for msg, want in ASK_DECIDES:
            self.assertEqual(knowledge_pick(msg), want, msg)

    def test_context_decides(self):
        for msg, want in CONTEXT_DECIDES:
            self.assertEqual(knowledge_pick(msg), want, msg)

    def test_own_subject(self):
        yes = ["I'm starting a new job at a lab. Any tips for improving my communication skills?",
               "My cat scratches everything. How often should I take her to the vet?",
               "I'm planning a trip to Japan. What's the weather like in April?"]
        no = ["I'm looking for a new frying pan. Can you suggest some affordable options?",
              "I'm planning a trip to Japan. Any tips?",
              "I want to buy a laptop. Which laptop should I buy?",
              "My dog has fleas. What should I do?",
              "How do I clean grout?"]
        for msg in yes:
            self.assertIsNotNone(focus.own_subject(make_turn(msg)), msg)
        for msg in no:
            self.assertIsNone(focus.own_subject(make_turn(msg)), msg)

    def test_shared_words_do_not_tie_an_entry_to_the_ask(self):
        ask = focus.own_subject(make_turn("My dog has fleas. Can my dog eat bananas?"))
        self.assertFalse(ask.names(["dog"]))
        self.assertFalse(ask.names(["flea"], star=True))
        self.assertTrue(ask.names(["banana"], star=True))
        self.assertTrue(ask.names(["eat", "bananas"]))

    def test_close_calls(self):
        for msg, best, second in close_calls([m for m, _ in ASK_DECIDES + CONTEXT_DECIDES]):
            self.assertGreaterEqual(best[0], second[0])
            self.assertLessEqual(best[0] - second[0], 0.05 + 1e-9, msg)


if __name__ == "__main__":
    KNOWLEDGE.warm()
    for msg, best, second in close_calls(sys.argv[1:] or [m for m, _ in ASK_DECIDES + CONTEXT_DECIDES]):
        print("%s\n   %s %s %.2f  vs  %s %s %.2f" % ((msg,) + best[1:] + best[:1] + second[1:] + second[:1]))
