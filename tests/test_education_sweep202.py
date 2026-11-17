"""Education sweep (task #202): learning a language, homework from the parent's side, focus while
studying and notes by hand or on a laptop.

PROBE_LANDS come from tests/probes_education.py, LANDS are phrasings written after the entries, and
NEAR_MISSES are messages from other areas that share a trigger word (body language, a shy child at a
party, a teen's phone, learning to drive, a programming language)."""

import unittest

from pybot import Bot

try:
    from .probes_education import PROBES
except ImportError:  # run as a top-level module
    from probes_education import PROBES

# What this sweep added or moved.
PREFIX = ("education.languages.", "education.homework.", "education.focus.", "education.notes.hand_or_laptop",
          "school.language.how_long_to_learn")


def ask(msg):
    return Bot(seed=1).respond(msg)


PROBE_LANDS = [
    ("I'm learning Spanish. How long will it take to become fluent?", "school.language.how_long_to_learn"),
    ("What's the fastest way to learn a new language?", "education.languages.fastest_way"),
    ("I'm learning Japanese. What's the best way to learn kanji?", "education.languages.writing_system"),
    ("Is Duolingo enough to become fluent?", "education.languages.app_enough"),
    ("I'm learning German but I'm too shy to speak. How can I practice conversation?",
     "education.languages.shy_speaking"),
    ("Can you learn a language just by watching TV shows?", "education.languages.from_shows"),
    ("I'm moving to France next year. How can I learn French quickly?", "education.languages.fastest_way"),
    ("How can I find a language exchange partner?", "education.languages.exchange_partner"),
    ("I'm learning Italian. How many words do I need to know to have a conversation?",
     "education.languages.words_needed"),
    ("Is it too late to learn a new language at 50?", "education.languages.best_age"),
    ("My son refuses to do his homework. What should I do?", "education.homework.refuses"),
    ("I'm a parent and I'm having trouble helping my daughter with her math homework. It's so different from how "
     "I learned.", "education.homework.new_math"),
    ("How much homework should a 4th grader have?", "education.homework.how_much"),
    ("My kid takes hours to finish homework every night. How can I help?", "education.homework.takes_too_long"),
    ("What's a good homework routine for elementary school kids?", "education.homework.routine"),
    ("My child gets frustrated and cries over homework. How can I help her?", "education.homework.tears"),
    ("Should I check my teenager's homework every night?", "education.homework.check"),
    ("How do I stay motivated to study when I'm tired all the time?", "education.focus.tired"),
    ("I'm having trouble concentrating in class. What can I do?", "education.focus.in_class"),
    ("How can I study for long hours without getting bored?", "education.focus.long_sessions"),
    ("Is it better to take notes by hand or on a laptop?", "education.notes.hand_or_laptop"),
    ("How can I be more confident when speaking in class?", "education.class.raise_hand"),
]

LANDS = [
    ("I want to learn Portuguese before my trip to Brazil. How long will it take me?",
     "school.language.how_long_to_learn"),
    ("How long until I can hold a basic conversation in French?", "school.language.how_long_to_learn"),
    ("I'm thinking of learning Mandarin. How many hours does it take?", "school.language.how_long_to_learn"),
    ("I've been using Duolingo for a year. Can it make me fluent?", "education.languages.app_enough"),
    ("Can I become fluent just using an app?", "education.languages.app_enough"),
    ("I'm learning Korean by watching K-dramas. Does that actually help?", "education.languages.from_shows"),
    ("Does watching movies with subtitles help you learn a language?", "education.languages.from_shows"),
    ("Where can I find native speakers to practice my English with?", "education.languages.exchange_partner"),
    ("How many words do you need to know to be fluent in a language?", "education.languages.words_needed"),
    ("I'm learning French but I get so nervous when I have to speak with native speakers.",
     "education.languages.shy_speaking"),
    ("I'm learning Spanish but native speakers talk so fast I can't understand them.",
     "education.languages.listening"),
    ("I'm learning Italian but I feel like I'm not making progress anymore. Any advice?",
     "education.languages.motivation"),
    ("I want to learn Russian but the alphabet looks scary. How do I learn it?", "education.languages.alphabet"),
    ("How do I memorize hiragana?", "education.languages.writing_system"),
    ("What's the quickest way to pick up some basic German before my vacation?", "education.languages.fastest_way"),
    ("What's a fast way to learn Spanish vocabulary?", "education.languages.vocabulary"),
    ("I'm struggling with French verb conjugations. Any tips?", "education.languages.grammar"),
    ("What is kanji?", "glossary.def:kanji"),
    ("I'm studying for the JLPT. What is it exactly?", "glossary.it:jlpt"),
    ("My second grader gets an hour of homework a night. Is that too much?", "education.homework.how_much"),
    ("How much homework is normal in middle school?", "education.homework.how_much"),
    ("My son says he has no homework but his teacher says he's missing assignments.", "education.homework.missing"),
    ("My daughter forgets to turn in her homework even when it's done.", "education.homework.missing"),
    ("How do I get my 10 year old to do homework without a fight?", "education.homework.refuses"),
    ("Homework takes me forever every night. How can I get it done faster?", "education.homework.takes_too_long"),
    ("My kid melts down every time he has to do math homework.", "education.homework.tears"),
    ("My son's math homework uses some new method I don't understand. How can I help him?",
     "education.homework.new_math"),
    ("Should I check my 7 year old's homework?", "education.homework.check"),
    ("How do I set up a homework station for my kids?", "education.homework.routine"),
    ("My son can't pay attention in class, his teacher says. What should I do?", "education.focus.in_class"),
    ("How can I make studying less boring?", "education.focus.long_sessions"),
    ("I work full time and I'm always too tired to study at night. Any tips?", "education.focus.tired"),
    ("Should I type my notes or write them by hand?", "education.notes.hand_or_laptop"),
    ("Is it better to take notes on an iPad or on paper?", "education.notes.hand_or_laptop"),
]

NEAR_MISSES = [
    "I'm nervous about my job interview. How can I talk with better body language?",
    "My son keeps using bad language at school. What should I do?",
    "What's the fastest way to learn a programming language?",
    "I'm shy and I want to talk to my crush. What should I say?",
    "My daughter cries every morning before school. What should I do?",
    "My son refuses to eat vegetables. Any tips?",
    "Should I check my teenager's phone?",
    "How many words should a eulogy be?",
    "How many words are in the English language?",
    "How long does it take to learn to drive?",
    "How long does it take to learn piano?",
    "My kid is too shy to make friends at school.",
    "How can I learn the alphabet with my preschooler?",
    "How fast can I learn to type?",
    "What's the quickest way to get to the airport?",
    "I need a practice partner for tennis. Where can I find one?",
    "I'm learning Spanish and I want to watch some shows in Spanish. What should I watch?",
    "I have too much homework and I'm stressed out.",
    "What's the best age for kids to start piano lessons?",
]


class EducationSweep202Test(unittest.TestCase):
    def _check(self, rows):
        bad = []
        for msg, want in rows:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_probes_land(self):
        missing = [m for m, _ in PROBE_LANDS if m not in PROBES]
        self.assertFalse(missing, missing)
        self._check(PROBE_LANDS)

    def test_unseen_phrasings_land(self):
        self._check(LANDS)

    def test_near_misses_stay_away(self):
        bad = ["%r -> %s" % (m, ask(m).note) for m in NEAR_MISSES if ask(m).note.startswith(PREFIX)]
        self.assertFalse(bad, "\n".join(bad))

    def test_how_long_names_the_language_asked_about(self):
        self.assertIn("Italian", ask("I speak Spanish. How long will it take to learn Italian?").text)
        self.assertIn("2,200 hours", ask("How long does it take to learn Japanese?").text)
        self.assertIn("first language", ask("How long does it take to learn English?").text)

    def test_too_late_gets_a_verdict_and_kids_keep_the_age_answer(self):
        self.assertTrue(ask("Am I too old to learn Spanish at 45?").text.startswith("No,"))
        self.assertTrue(ask("What is the best age for kids to learn a second language?").text.startswith("Earlier"))

    def test_homework_amount_follows_the_grade(self):
        self.assertIn("40 minutes for a 4th grader", ask("How much homework should a 4th grader have?").text)
        self.assertIn("Very little", ask("How much homework should a kindergartner get?").text)
        self.assertIn("two hours", ask("How much homework should a 10th grader have?").text)

    def test_parent_and_student_get_their_own_answer(self):
        self.assertIn("teacher", ask("My daughter takes hours to finish her homework.").text)
        self.assertIn("your phone", ask("Homework takes me forever every night.").text)
        self.assertIn("For a teen", ask("Should I check my teenager's homework every night?").text)
        self.assertTrue(ask("Should I check my 7 year old's homework?").text.startswith("Yes"))

    def test_scripts_follow_the_language(self):
        self.assertIn("33 letters", ask("I want to learn Russian but the alphabet looks scary. How do I learn it?").text)
        self.assertIn("Hangul", ask("What's the best way to learn the Korean alphabet?").text)
        self.assertIn("46 basic characters", ask("How do I memorize hiragana?").text)


if __name__ == "__main__":
    unittest.main()
