"""Hugging Face's PyBot demo conversation, played on one Bot: greet by name, answer the limescale
question, take "how long does that take" from that answer, and recall the name. Variants change the
introduction, the task, the follow-up and the recall ask."""

import re
import unittest

from pybot.core.bot import Bot

DURATION = re.compile(r"\b(?:hours?|minutes?|overnight)\b")


def play(*messages):
    bot = Bot(seed=0)
    return [bot.respond(m) for m in messages]


class DemoConversationTest(unittest.TestCase):
    def test_hugging_face_demo(self):
        hello, kettle, how_long, name = play("hi, i'm Sam", "my kettle is full of limescale, how do i get rid of it?",
                                             "how long does that take", "what's my name?")
        self.assertIn("Sam", hello.text)
        self.assertIn("vinegar", kettle.text)
        self.assertTrue(how_long.text.startswith("It takes about an hour."), how_long.text)
        self.assertIn("Sam", name.text)

    def test_variants(self):
        for intro, name, task, follow_up, recall in (
                ("Hello! My name is Priya.", "Priya", "How do I descale a kettle?", "how long will that take?",
                 "Do you remember my name?"),
                ("Hi there, this is Margaret.", "Margaret", "How can I get stains out of grout?",
                 "how long do I leave it on?", "what's my name again?"),
                ("Call me Jo.", "Jo", "How do I make cold brew coffee?", "How long does it need to steep?",
                 "What did I say my name was?"),
                ("hi i'm Alex, nice to meet you", "Alex", "how do I hard boil eggs?", "how long does that take?",
                 "can you remember my name?"),
                ("Hey, I'm Sam. How are you?", "Sam", "My shower head is clogged with limescale. How do I clean it?",
                 "how long should I soak it?", "What's my name?")):
            with self.subTest(intro=intro):
                replies = play(intro, task, follow_up, recall)
                self.assertIn(name, replies[0].text)
                # The duration comes from the last reply, or from a topic answer that states it
                # anew (boiled eggs have their own timing answer).
                self.assertNotIn(replies[2].module, ("fallback", "core.fallback"), replies[2].text)
                self.assertRegex(replies[2].text, DURATION)
                self.assertIn(name, replies[3].text)

    def test_name_never_given(self):
        self.assertIn("haven't told me your name", play("What's my name?")[0].text)

    def test_resting_time_is_not_how_long_pancakes_take(self):
        replies = play("hi, i'm Sam", "How do I make pancakes from scratch?", "how long does that take?")
        self.assertNotEqual(replies[2].module, "quantity_followup", replies[2].text)


if __name__ == "__main__":
    unittest.main()
