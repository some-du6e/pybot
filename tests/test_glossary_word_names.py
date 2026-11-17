import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=7).respond(msg)


class WordNames(unittest.TestCase):
    """A leading "word", "term" or "phrase" is part of the name unless it follows "the"."""

    def test_names_that_start_with_word(self):
        for msg, term in (("What is a word processor?", "word processor"),
                          ("whats a word search", "word search"),
                          ("Grandma gave me a book of word searches. What are they exactly?", "word search"),
                          ("What does word of mouth mean?", "word of mouth"),
                          ("My son's teacher keeps talking about the word wall. What is a word wall?", "word wall"),
                          ("What is a word cloud?", "word cloud"),
                          ("what are word clouds", "word cloud"),
                          ("What is a word problem in math?", "word problem"),
                          ("My daughter is learning word families at school. What is a word family?",
                           "word family"),
                          ("Have you heard of word association?", "word association"),
                          ("Can you tell me what a term paper is?", "term paper"),
                          ("What are term limits?", "term limit"),
                          ("What is a phrase book?", "phrasebook")):
            reply = ask(msg)
            self.assertEqual(reply.module, "glossary", msg)
            self.assertTrue(reply.note.endswith(":" + term), (msg, reply.note))

    def test_the_word_still_names_the_next_word(self):
        for msg, term in (("What does the word hyperbole mean?", "hyperbole"),
                          ("What is the meaning of the word onomatopoeia?", "onomatopoeia"),
                          ("what does the term photosynthesis mean in biology", "photosynthesis")):
            reply = ask(msg)
            self.assertEqual(reply.module, "glossary", msg)
            self.assertTrue(reply.note.endswith(":" + term), (msg, reply.note))

    def test_no_definition_of_the_last_word(self):
        # These used to drop "word" and define "processor" or a rain cloud.
        for msg in ("What is a word processor?", "What's a word cloud?", "What is word art?"):
            self.assertNotIn("CPU", ask(msg).text, msg)
            self.assertNotIn("water droplets", ask(msg).text, msg)

    def test_earlier_sentence_names(self):
        reply = ask("I keep hearing the term inflation on the news. What is it?")
        self.assertTrue(reply.note.endswith(":inflation"), reply.note)
        reply = ask("My daughter is really into word art. What is it?")
        self.assertNotEqual(reply.note, "glossary.it:art")

    def test_word_for_asks_get_no_definition(self):
        for msg in ("What is the word for happy?", "What's the term for a baby kangaroo?",
                    "What is the word for when you can't sleep?"):
            self.assertNotEqual(ask(msg).module, "glossary", msg)


if __name__ == "__main__":
    unittest.main()
