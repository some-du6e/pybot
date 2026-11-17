"""Sleep disorders, sleep diaries, alarms, "what factors affect sleep" and theme-less dream asks
(dream journals, other cultures, Freud and Jung, predicting the future). Invented messages, never
dev prompts."""

import unittest

from pybot import Bot

# message -> the row (and cell) that should answer it
EXPECT = [
    # sleep disorders as a group
    ("I've been sleeping terribly. Which sleep disorders are the most common?", "sleep.disorders:keyed"),
    ("What kinds of sleep disorders do people get?", "sleep.disorders:tip"),
    ("Could you list some sleeping disorders for me?", "sleep.disorders:tip"),
    ("How many different sleep disorders exist?", "sleep.disorders:amount"),
    ("I wake up a lot and snore. Could I have a sleep disorder?", "sleep.disorders:yes"),
    ("What are the warning signs of a sleep disorder?", "sleep.disorders:keyed"),
    ("What is the usual treatment for sleep disorders?", "sleep.disorders:keyed"),
    ("Can a sleep disorder be serious?", "sleep.disorders:keyed"),
    ("Is narcolepsy considered a sleep disorder?", "sleep.disorders:keyed"),
    # sleep diaries
    ("My doctor wants me to keep a sleep diary. Any tips?", "sleep.diary:"),
    ("Is a sleep log worth keeping?", "sleep.diary:"),
    # factors that affect sleep
    ("What are the biggest factors that influence how well people sleep?", "sleep.causes:why"),
    ("What can affect your sleep at night?", "sleep.causes:why"),
    ("I sleep badly lately. What sorts of things disrupt sleep?", "sleep.causes:why"),
    # alarms
    ("Which alarm tone is easiest to wake up to?", "sleep.morning:keyed"),
    ("I always sleep through my alarm, help!", "sleep.morning:keyed"),
    ("Are wake up lights any good for dark mornings?", "sleep.morning:keyed"),
    ("Is a gentle alarm better for waking up?", "sleep.morning:keyed"),
    # sleep stages
    ("Roughly how long does one sleep cycle last?", "sleep.stages:keyed"),
    ("How much REM sleep does an adult need?", "sleep.stages:keyed"),
    ("How many hours of deep sleep is normal?", "sleep.stages:amount"),
    ("Any tips for getting deeper sleep?", "sleep.stages:tip"),
    # a short night, an all-nighter
    ("I barely slept last night. How do I make it through the workday?", "sleep.short_night:tip"),
    ("I stayed up all night finishing a project. How do I recover from that?", "sleep.short_night:keyed"),
    ("I got about three hours of sleep. How can I stay focused in class?", "sleep.short_night:tip"),
    # what sleep does, and doing without it
    ("What happens to the brain while we sleep?", "sleep.importance:why"),
    ("How long can humans survive without sleep?", "sleep.importance:keyed"),
    ("How can you tell if you're sleep deprived?", "sleep.importance:keyed"),
    # named methods, chronotypes, the bedroom, "what does it mean if"
    ("Have you heard of the military method for falling asleep?", "sleep.relaxation:keyed"),
    ("I'm a total night owl. Can I train myself to be a morning person?", "sleep.morning:"),
    ("How cold should a bedroom be at night?", "sleep.temperature:amount"),
    ("What does it mean when you feel sleepy all day?", "sleep.waking_tired:why"),
    ("I'm having trouble sleeping. What's a good bedtime routine to follow?", "sleep.routine:"),
    # the body clock
    ("Is it true that we all have a biological clock that controls sleep?", "sleep.body_clock:yes"),
    ("I feel exhausted lately. Does the body really have a built-in clock?", "sleep.body_clock:yes"),
    ("How does your circadian rhythm actually work?", "sleep.body_clock:why"),
    ("I keep waking up at odd hours. Is my internal clock messed up?", "sleep.body_clock:keyed"),
    ("How can I reset my internal clock after vacation?", "sleep.schedule:"),
    # morning routines
    ("I want a healthier morning routine. What should I do first when I wake up?", "sleep.morning_routine:keyed"),
    ("How much time should I set aside for a morning routine?", "sleep.morning_routine:amount"),
    ("Is having a morning routine actually worth it?", "sleep.morning_routine:yes"),
    ("I'm not a morning person and struggle to get up. What morning routine would help?",
     "sleep.morning_routine:keyed"),
    # masks, windows, a mind that won't switch off, beginners
    ("Would an eye mask help me sleep through the early sunrise?", "sleep.light:keyed"),
    ("Should I sleep with a window cracked open for fresh air?", "sleep.temperature:keyed"),
    ("I can't sleep because my brain won't switch off at night. Any advice?", "sleep.stress:"),
    ("I sleep badly so I want to try meditating at night. Any tips for beginners?", "sleep.relaxation:"),
]

# Tiredness put down to diet or water: health knowledge, not the sleep table.
FATIGUE = [
    ("I've been exhausted for weeks. Could my diet be the reason?", "health.fatigue.diet"),
    ("I'm always tired. Could I be dehydrated?", "health.fatigue.dehydration"),
]

DREAMS = [
    ("I want to start a dream diary. Any tips?", "dreams.journal"),
    ("I sleep badly so I'm going to write down my dreams every morning to understand my sleep.",
     "dreams.journal"),
    ("Do people in other cultures see dreams the same way we do?", "dreams.cultures"),
    ("What did ancient civilizations believe dreams meant?", "dreams.cultures"),
    ("What was Carl Jung's view of dreams?", "dreams.theories"),
    ("What did Freud's theory say about dreaming?", "dreams.theories"),
    ("Can dreams really predict the future?", "dreams.future"),
]

# Share words with the new rows but belong elsewhere.
NEAR_MISSES = [
    ("The smoke alarm in my hallway keeps chirping at night. What should I do?", "sleep_aspects"),
    ("Our burglar alarm went off while we were asleep. Is that normal?", "sleep_aspects"),
    ("My dream is to study ancient history at university. Any advice?", "sleep_dreams"),
    ("I keep a journal about my workouts. How do I stay motivated?", "sleep_dreams"),
    ("My puppy was up all night crying. How do I settle him?", "sleep_aspects"),
    ("I ran a half marathon yesterday. How do I recover?", "sleep_aspects"),
    ("What color should I paint my bedroom?", "sleep_aspects"),
    ("Good morning! What should I cook for breakfast?", "sleep_aspects"),
    ("I'm 38 and my biological clock is ticking. Should I freeze my eggs?", "sleep_aspects"),
    ("My kitchen clock stopped working. How do I fix it?", "sleep_aspects"),
    ("I'm so tired after my shift. Any quick meal ideas for dinner?", "sleep_aspects"),
    ("How do I make my kids' morning routine less chaotic?", "sleep_aspects"),
    ("I'm tired of my diet. Any new healthy recipes?", "sleep_aspects"),
]


class SleepDisordersAlarmsTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=3).respond(msg)

    def test_rows(self):
        for msg, want in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.module, "sleep_aspects", "%s -> %s %s" % (msg, c.module, c.note))
            self.assertTrue(c.note.startswith(want), "%s -> %s" % (msg, c.note))
            self.assertLess(len(c.text), 450, msg)

    def test_dream_asks(self):
        for msg, want in DREAMS:
            c = self.reply(msg)
            self.assertEqual(c.note, want, "%s -> %s %s" % (msg, c.module, c.note))

    def test_fatigue_causes(self):
        for msg, want in FATIGUE:
            self.assertEqual(self.reply(msg).note, want, msg)

    def test_journal_plan_beats_the_sleep_complaint(self):
        c = self.reply("I can't sleep lately, so I'm thinking of keeping a dream journal. Good idea?")
        self.assertEqual(c.note, "dreams.journal")

    def test_near_misses(self):
        for msg, module in NEAR_MISSES:
            self.assertNotEqual(self.reply(msg).module, module, msg)

    def test_dream_themes_still_win(self):
        self.assertEqual(self.reply("I wrote in my dream journal that I was falling. What does it mean?").note,
                         "dreams.falling")


if __name__ == "__main__":
    unittest.main()
