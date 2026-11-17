"""Professional skills, productivity, stress, work-life balance and breaks (pybot/knowledge/work/)."""

import unittest

from pybot import Bot


def entry(msg):
    return Bot(seed=3).respond(msg).note or ""


class WorkWellbeingTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(entry(msg), want)

    def avoid(self, cases):
        """Near misses: the message must not get any of these workplace entries."""
        prefixes = ("work.softskill.", "work.productivity.", "work.stress.", "work.balance.", "work.break.")
        for msg in cases:
            with self.subTest(msg=msg):
                self.assertFalse(entry(msg).startswith(prefixes), entry(msg))

    def test_professional_skills(self):
        self.check([
            ("I want to grow as a leader at my company. How do I build leadership skills?", "work.softskill.leadership"),
            ("What are the qualities of a good manager?", "work.softskill.good_leader_traits"),
            ("I'm looking for ways to become a better problem solver at my job.", "work.softskill.problem_solving"),
            ("How can I think more critically at work?", "work.softskill.critical_thinking"),
            ("Our company keeps reorganizing. How do I cope with change at work?", "work.softskill.adaptability"),
            ("I'm looking for tips on being a better team player.", "work.softskill.teamwork"),
            ("How do I come up with fresh ideas for my job?", "work.softskill.creativity"),
            ("I'm so indecisive at work. How can I make decisions faster?", "work.softskill.decision_making"),
            ("I lose my temper at work sometimes. How can I manage my emotions better?",
             "work.softskill.emotional_intelligence"),
            ("I keep making careless mistakes in my reports at work. Any advice?",
             "work.softskill.attention_to_detail"),
            ("I'm so disorganized at the office. How do I keep track of everything?", "work.softskill.organization"),
            ("I'm looking to improve my Excel skills for my job.", "work.softskill.technical_skills"),
            ("I've lost motivation at my job lately. What can I do?", "work.softskill.motivation"),
            ("I have imposter syndrome at my new company. How do I feel more confident?", "work.softskill.confidence"),
            ("How do I set goals for my career this year?", "work.softskill.goals"),
        ])

    def test_productivity(self):
        self.check([
            ("I never have enough time at work. How do I manage my time better?", "work.productivity.time_management"),
            ("I'm having trouble concentrating at the office. Any tips?", "work.productivity.focus"),
            ("I keep putting off a big report at work. How do I get started?", "work.productivity.procrastination"),
            ("I have a tight deadline at work next week. How can I meet it?", "work.productivity.deadlines"),
            ("Everything feels urgent at work. How do I set priorities?", "work.productivity.prioritize"),
            ("I'm juggling five projects at work. How do I keep up?", "work.productivity.multitasking"),
        ])

    def test_stress(self):
        self.check([
            ("My job is really stressful. How can I cope with the pressure?", "work.stress.manage"),
            ("I'm completely burnt out from my job. What should I do?", "work.stress.burnout"),
            ("How can I avoid burnout in a demanding job?", "work.stress.prevent_burnout"),
            ("I'm swamped at work and can't keep up. Help!", "work.stress.overwhelmed"),
            ("I get the Sunday scaries every week before work. Any advice?", "work.stress.dread"),
            ("I made a big mistake at work today. What should I do?", "work.stress.mistake"),
            ("How can I practice mindfulness during a busy workday?", "work.stress.mindfulness"),
            ("I can't stop thinking about work when I get home. How do I switch off?", "work.stress.unwind_after_work"),
        ])

    def test_balance(self):
        self.check([
            ("How do I set boundaries so work doesn't take over my personal life?", "work.balance.boundaries"),
            ("My job leaves no time with my kids. How can I get more family time?", "work.balance.family_time"),
            ("I'm looking for tips for a better work-life balance.", "work.balance.general"),
            ("I keep answering emails after hours. How do I stop checking work email at night?",
             "work.balance.after_hours_email"),
            ("My coworkers keep dumping work on me. How do I say no politely?", "work.balance.say_no"),
            ("Is it okay to take a mental health day from work?", "work.balance.time_off"),
            ("How can I stay fit with a desk job and long hours?", "work.balance.exercise"),
            ("How do I find time for my hobbies with a full time job?", "work.balance.hobbies"),
            ("How do I look after myself when my job is so demanding?", "work.balance.self_care"),
        ])

    def test_breaks(self):
        self.check([
            ("How often should I take breaks during my shift at work?", "work.break.how_long"),
            ("What can I do on my coffee break to recharge?", "work.break.relax"),
            ("Is there a short meditation I can do on my lunch break?", "work.break.meditation"),
            ("I'd like to do something creative during my lunch break, like drawing. Ideas?", "work.break.creative"),
            ("What card games can we play with colleagues during our lunch break?", "work.break.games"),
            ("Is a short walk on my break at work good for me?", "work.break.walks"),
        ])

    def test_near_misses(self):
        self.avoid([
            "I'm stressed about my final exams. Any tips?",
            "How can I improve my balance on one foot?",
            "I'm looking for ways to relax in the evenings so I can sleep better.",
            "My son is struggling to adapt to his new school. How can I help?",
            "How do I set boundaries with my mother-in-law?",
            "I'm looking for creative activities for my kids during spring break.",
            "What's the best way to break a bad habit?",
            "I'm having trouble focusing while studying for exams.",
            "How do I stay motivated to go to the gym?",
            "I'm looking for ways to be more organized at home.",
            "How can I improve my child's problem-solving skills?",
            "How long should I rest between sets at the gym?",
            "How do I stop my dog from pulling on walks?",
            "My bank balance is low. How do I budget better?",
        ])


if __name__ == "__main__":
    unittest.main()
