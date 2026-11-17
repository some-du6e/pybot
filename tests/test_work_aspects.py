import unittest

from pybot import Bot


def entry(msg):
    return Bot(seed=3).respond(msg).note or ""


class WorkAspectsTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(entry(msg), want)

    def test_aspects(self):
        self.check([
            ("Is it true that nonprofit salaries are really low?", "work.nonprofit.pay"),
            ("I'd love to work for a charity but money worries me. Do non-profit jobs pay less?", "work.nonprofit.pay"),
            ("I want to leave banking for the nonprofit sector. Where should I look for openings?",
             "work.nonprofit.find"),
            ("I'm an accountant curious about NGOs. Which roles would be a good fit for my background?",
             "work.nonprofit.skills_fit"),
            ("I keep working through lunch because I'm swamped. Is that a bad habit?", "work.break.real_lunch"),
            ("I eat lunch at my desk every day. How do I take a proper break?", "work.break.real_lunch"),
            ("A client still hasn't paid my invoice. How do I follow up without being rude?",
             "work.client.late_payment"),
            ("I'm a freelance designer and one customer always pays late. What can I do?", "work.client.late_payment"),
            ("Do factory jobs pay well these days?", "work.manufacturing.pay"),
            ("How much do cashiers make at grocery stores?", "work.retail.pay"),
            ("I start as a cashier at a supermarket on Monday. What does a typical shift look like?",
             "work.retail.shift"),
            ("I'm new on my team and ask too many questions. How do I get help without annoying people?",
             "work.coworker.ask_help"),
            ("I work long hours and barely see my kids. How can we get more quality time on weeknights?",
             "work.family.weekday_time"),
            ("I can't stop thinking about my job on weekends. How do I switch off?", "work.detach.weekend"),
            ("I get the Sunday scaries before every workweek. How do I stop dreading Monday?", "work.detach.weekend"),
            ("I always check work email on vacation. How do I actually unplug?", "work.detach.vacation"),
            ("Is it safe to leave my car at a park and ride all day?", "work.park_ride.safety"),
            ("How do I ask my boss for a compressed workweek?", "work.schedule.ask_compressed"),
            ("I want to keep my job but cut my hours. How do I ask my manager to go part-time?",
             "work.schedule.ask_part_time"),
            ("Which healthcare jobs can I get with a two-year degree?", "work.jobs.healthcare_two_year"),
            ("How do I show adaptability in a job interview?", "work.interview.adaptability"),
            ("I just got my first full-time job. How many vacation days do people usually get?",
             "work.pay.vacation_days"),
            ("I jump to conclusions at work. How can I make better decisions under pressure?",
             "work.softskill.decision_making"),
        ])

    def test_near_misses(self):
        for msg, wrong in [
            ("How much should I donate to charity each year?", "work.nonprofit.pay"),
            ("How do I find a good charity to donate to?", "work.nonprofit.find"),
            ("Should I pay retail price for a new couch?", "work.retail.pay"),
            ("How much does a CNC machine cost?", "work.manufacturing.pay"),
            ("How do I follow up with a client after a sales meeting?", "work.client.late_payment"),
            ("I'm on a diet and skip lunch. Is that okay?", "work.break.real_lunch"),
            ("I want to make the most of my weekend with my kids. Any ideas?", "work.family.weekday_time"),
            ("How do I relax on the weekend?", "work.detach.weekend"),
            ("Is it safe to park overnight at the airport?", "work.park_ride.safety"),
            ("How do I ask for help with my homework?", "work.coworker.ask_help"),
            ("How do I ask my manager for a raise without bothering him?", "work.coworker.ask_help"),
            ("What should I expect from a sales associate interview?", "work.retail.shift"),
            ("Can I get health insurance at community college?", "work.jobs.healthcare_two_year"),
            ("How do I check my email on vacation without roaming fees?", "work.detach.vacation"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(entry(msg), wrong)


if __name__ == "__main__":
    unittest.main()
