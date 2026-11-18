"""Other aspects of everyday sleep topics (task #826): a busy mind at bedtime, coffee naps and oversleeping
naps, napping norms at work, shower timing, restless-legs remedies and treatment, fixed versus natural
wake-up, one late night, weekend catch-up, a TV in the bedroom, dark bedrooms and dark paint, and dream
asks (an ex, lucid dreaming, a blank dream journal, the falling-dream myth). Invented messages, never dev
prompts."""

import unittest

from pybot import Bot

# message -> the start of the note (row:cell, or the dream row) that should answer it
EXPECT = [
    ("I lie awake stressing about my exams. How do I stop my mind from spinning when I go to bed?",
     "sleep.stress:"),
    ("My head keeps whirring at bedtime. Any tips?", "sleep.stress:"),
    ("Has anyone tried a coffee nap? What is it?", "sleep.caffeine:keyed"),
    ("My afternoon naps keep turning into two hours. How do I stop oversleeping?", "sleep.naps:keyed"),
    ("Is it weird to nap in the staff room on my lunch break at the office?", "sleep.naps:keyed"),
    ("Is it better to shower in the morning or at night if I want to sleep well?", "sleep.bath:keyed"),
    ("Will a warm bath ease my restless legs?", "sleep.restless_legs:keyed"),
    ("Is a bar of soap under the sheets for restless legs a real thing?", "sleep.restless_legs:keyed"),
    ("What's the usual treatment for restless legs syndrome?", "sleep.restless_legs:keyed"),
    ("Should I wake up at a set time or whenever my body wakes on its own?", "sleep.schedule:keyed"),
    ("We're going to a concert and won't be home until 1am. How do I stop it messing up my sleep schedule?",
     "sleep.schedule:keyed"),
    ("Is it possible to make up for lost sleep on the weekend?", "sleep.schedule:keyed"),
    ("Is it bad to have a television in my bedroom?", "sleep.screens:keyed"),
    ("Does a TV in the bedroom affect how well you sleep?", "sleep.screens:keyed"),
    ("Do I need total darkness to sleep well?", "sleep.light:keyed"),
    ("Is a deep charcoal bedroom too dark, or is it fine for sleep?", "sleep.bedroom:keyed"),
    ("Why do I keep dreaming about my ex boyfriend?", "dreams.ex"),
    ("I want to try lucid dreaming. Can a dream diary help me?", "dreams.lucid"),
    ("I've kept a dream diary for a week but I barely remember anything. Is something wrong?",
     "dreams.journal_blank"),
    ("Can you really die if you die in your dream?", "dreams.die_myth"),
    ("Why do I wake up just before I land in my falling dreams?", "dreams.landing"),
    # siblings of the everyday asks: the afternoon dip, what short sleep does, melatonin with a drink, the phone
    # alarm across the room, sleep after a night shift, car naps, nap or early night, game-day naps, social jet
    # lag, older people napping
    ("Why do I always get so drowsy after lunch?", "sleep.afternoon_dip:"),
    ("How does not getting enough sleep affect your health?", "sleep.deprivation:keyed"),
    ("Is it okay to have a beer after taking melatonin?", "sleep.melatonin:keyed"),
    ("Will leaving my phone on the other side of the room help me get out of bed?", "sleep.screens:keyed"),
    ("Is it better to sleep straight after a night shift or stay up until the afternoon?", "sleep.shift_work:keyed"),
    ("Can I nap in my truck on my break?", "sleep.naps:keyed"),
    ("I slept badly. Should I take a nap or have an early night?", "sleep.naps:keyed"),
    ("Should I take a nap before my tournament this afternoon?", "sleep.naps:keyed"),
    ("Is social jet lag a real thing?", "sleep.schedule:keyed"),
    ("My grandfather dozes off in his chair all afternoon. Is that normal for his age?", "sleep.age:keyed"),
]

# near misses: message -> wording of a new cell that must not answer it
AVOID = [
    ("What size TV should I get for my bedroom?", "not ideal for sleep"),
    ("I keep waking up after 2 hours of sleep. Is my sleep schedule off?", "One late night"),
    ("I keep waking up after 2 hours of sleep. Is my sleep schedule off?", "Set an alarm for about 25"),
    ("I've been staying up until 3am every night. How do I fix my sleep schedule?", "One late night"),
    ("Is it normal to get restless legs after a long run?", "gentle calf and hamstring"),
    ("I binge shows on my laptop in bed. Is that why I can't sleep?", "TV in the bedroom"),
    ("My computer keeps crashing every afternoon. Why?", "post-lunch dip"),
    ("I play video games all night and then nap. Is that bad?", "naps help athletes"),
    ("Should I charge my phone across the room at night?", "switch the alarm off"),
]


class TwinAspects(unittest.TestCase):
    def test_rows(self):
        for msg, want in EXPECT:
            note = Bot(seed=0).respond(msg).note
            self.assertTrue(note.startswith(want), "%r -> %r, want %r" % (msg, note, want))

    def test_near_misses(self):
        for msg, wording in AVOID:
            text = Bot(seed=0).respond(msg).text
            self.assertNotIn(wording, text, "%r -> %r" % (msg, text))

    def test_one_late_night_answer(self):
        text = Bot(seed=0).respond("I'm out at a party until 3am on Friday. How do I keep my sleep schedule on "
                                   "track?").text
        self.assertIn("morning after", text)


if __name__ == "__main__":
    unittest.main()
