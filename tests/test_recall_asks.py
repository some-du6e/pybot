"""Recall asks later in a conversation: the user's name, a kid's age and anything else they said,
asked after thanks or a lead-in ("Cool. What's my name again?", "Quick check, how old did I say
he is?", "Wait, what's my budget again?"). The module is called directly, so no full bot loads."""

import unittest

from pybot.core.types import Context
from pybot.modules.user_facts import MODULE
from pybot.understanding.normalize import make_turn


def talk(*messages):
    """The module's reply to the last message, after the earlier ones ("" when it stays out)."""
    memory, history, out = {}, [], ""
    for message in messages:
        got = MODULE.propose(make_turn(message), Context(0, memory, history))
        out = got[0].text if got else ""
        history.append((message, out or "Sure, here are a few ideas."))
    return out


class RecallAsksTest(unittest.TestCase):
    def test_name_after_thanks_and_lead_ins(self):
        for ask in ("Cool. What's my name again?", "Thanks! Do you remember my name?",
                    "Okay, thanks. Remind me, what's my name?", "Quick check, what did I say my name was?",
                    "Before I go, do you remember my name?", "Sorry, what's my name again?",
                    "Do you remember who you're talking to?", "Do you still know who I am?",
                    "Real quick, do you remember what I told you my name was?", "Cool thanks. Who am I again?"):
            self.assertIn("Tomasz", talk("Hey, I'm Tomasz. I need a gift for my wife.", "Something under $50?", ask),
                          ask)

    def test_kid_age_with_he_and_she(self):
        self.assertIn("8", talk("My son is 8 and wants to learn chess.", "Where do we start?", "How old did I say he is?"))
        self.assertIn("6", talk("Our daughter is 6 and scared of the dark.", "Any tips?",
                                "Thanks! Do you remember how old my daughter is?"))
        self.assertIn("9", talk("My son is allergic to eggs and his 9th birthday is Sunday.", "Cake ideas?",
                                "How old is he turning?"))
        # Nobody was said to be "he": not ours to answer.
        self.assertEqual(talk("I'm planning a surprise party.", "Any themes?", "How old is he turning?"), "")

    def test_other_facts_are_quoted_back(self):
        self.assertEqual(talk("I want a road bike but my budget is about $900.", "Which brands?",
                              "Wait, what's my budget again?"), "You said your budget is about $900.")
        self.assertEqual(talk("I'm Dana, a paramedic on rotating shifts, and I can't sleep after nights.",
                              "Should I use blackout curtains?", "Remind me, what's my job?"),
                         "You said you're a paramedic on rotating shifts.")
        self.assertIn("got a secondhand kayak", talk("I just got a secondhand kayak. How do I clean the hull?",
                                                     "What soap?", "What did I say I bought?"))
        self.assertIn("vegan", talk("We're road-tripping next week and I'm vegan, any snack ideas?", "Thanks!",
                                    "Quick check, what's my diet again?"))
        self.assertIn("flying from Lima", talk("How do I beat jet lag flying from Lima to Seoul?", "Thanks!",
                                               "Where did I say I'm flying from?"))
        self.assertIn("$40,000", talk("We're shopping for an SUV under $40,000.", "Any picks?",
                                      "And what was our budget again?"))

    def test_not_recall_asks(self):
        for ask in ("Can you remind me what the first step was again?", "Remind me what I should pack again?",
                    "Do you remember who won the World Cup in 2014?", "What's my best option for a cheap flight?",
                    "What did they say about the weather?"):
            self.assertEqual(talk("I'm going camping in Utah, what should I pack?", "What about food?", ask), "", ask)
        self.assertEqual(talk("I'm learning about photosynthesis for a test.", "What's chlorophyll?",
                              "Can you explain again how photosynthesis works for me?"), "")
        # Nothing said about it: no made-up quote.
        self.assertEqual(talk("How do I fix a squeaky door?", "And the hinge pins?", "What's my budget again?"), "")


if __name__ == "__main__":
    unittest.main()
