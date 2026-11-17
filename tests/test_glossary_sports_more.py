"""Hockey, Olympic and basketball terms (pybot/glossary/sports_hockey.py, sports_olympics.py,
sports_basketball.py). Invented messages, none copied from the eval sets."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class SportsGlossaryMore(unittest.TestCase):
    CASES = [
        # hockey
        ("My son plays hockey. What is a slap shot?", "slap shot"),
        ("I'm new to watching the NHL. What does icing mean, and what's a one-timer?", "one-timer"),
        ("I'm learning about ice hockey. What is the crease?", "goalie"),
        ("What's a Zamboni?", "resurfaces the ice"),
        ("What are the Original Six in hockey?", "Original Six"),
        ("What is an empty net goal in hockey?", "pulled its goalie"),
        ("What is a short-handed goal?", "penalty box"),
        ("I'm a new hockey fan. What's a major penalty?", "five minutes"),
        ("What was the Miracle on Ice?", "1980"),
        ("What does plus minus mean in hockey?", "even strength"),
        ("What is the Conn Smythe Trophy?", "playoffs"),
        ("What is sledge hockey?", "sleds"),
        ("Have you heard of bandy?", "ball"),
        # Olympics
        ("I'm interested in the Olympics. What is the IOC?", "International Olympic Committee"),
        ("What is the Olympic Village?", "athletes stay"),
        ("What is the Olympic oath?", "compete fairly"),
        ("I'm watching the Winter Olympics. What is the biathlon?", "rifle"),
        ("We watched the Olympics last night. What is the luge?", "feet first"),
        ("I'm interested in the Winter Games. What is skeleton?", "head first"),
        ("What is the modern pentathlon?", "fencing"),
        ("What is an Olympic-size swimming pool?", "50 m"),
        ("What were the ancient Olympic Games?", "776 BC"),
        ("What are the Commonwealth Games?", "Commonwealth"),
        ("What does citius altius fortius mean?", "Faster, Higher, Stronger"),
        ("What is a photo finish?", "camera"),
        # basketball
        ("I'm learning about basketball. What is a pick and roll?", "screen"),
        ("What is a rebound in basketball?", "missed shot"),
        ("I just started watching the NBA. What is goaltending?", "on its way down"),
        ("What's a zone defense in basketball?", "area"),
        ("I'm a basketball fan. What's the Dream Team?", "1992"),
        ("What is 3x3 basketball?", "half-court"),
        ("What is a layup?", "one foot"),
        ("What is the paint in basketball?", "three seconds"),
        ("What's a flagrant foul?", "excessive"),
        ("I play pickup basketball at the park. What's a charge?", "offensive foul"),
        # a sport word in front of the term, slang, gear, trophies
        ("What does a hockey goalie do?", "goalie"),
        ("What is a hockey period?", "20 minutes"),
        ("What is a basketball rebound?", "missed shot"),
        ("My son just started hockey. What does bar down mean?", "crossbar"),
        ("I'm new to hockey. What is a neck guard used for?", "throat"),
        ("What are hockey breezers?", "padded shorts"),
        ("What is the Hart Trophy?", "MVP"),
        ("I'm getting into field hockey. What is a penalty corner?", "backline"),
        ("What is the PWHL?", "Women's"),
    ]

    def test_definitions(self):
        for msg, needle in self.CASES:
            r = ask(msg)
            self.assertEqual(r.module, "glossary", msg)
            self.assertIn(needle.lower(), r.text.lower(), msg)

    def test_other_senses_stay_out(self):
        for msg in ("What is a screen?", "What's the key to a happy marriage?", "What is a rebound relationship?",
                    "What is a slot machine?", "What's a top shelf liquor?", "What is checking in a bank?",
                    "What is a block in Minecraft?", "What does steal mean in poker?", "What is a pick?",
                    "What is an apple turnover?", "What is a charge on my credit card?",
                    "What is interference in physics?", "What is a floater in my eye?", "What's a bonus at work?",
                    "What is a skeleton made of?", "What is a period in grammar?", "What is a curve in math?"):
            r = ask(msg)
            self.assertFalse(r.module == "glossary" and any(w in r.text.lower() for w in (
                "hockey", "basketball", "olympic", "nba")), (msg, r.text))


if __name__ == "__main__":
    unittest.main()
