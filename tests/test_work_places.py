"""Commuting asks, what a workplace is like, and doing well at work (pybot/knowledge/work/)."""

import unittest

from pybot import Bot


def entry(msg):
    return Bot(seed=3).respond(msg).note or ""


class WorkPlacesTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(entry(msg), want)

    def avoid(self, cases):
        prefixes = ("work.commute.", "work.environment.", "work.performance.", "work.softskill.", "work.remote.time",
                    "work.business_partner", "work.mentor.", "work.first_day.restaurant",
                    "work.first_day.hospital", "work.first_day.factory", "work.first_day.retail",
                    "work.first_day.construction", "work.first_day.call_center")
        for msg in cases:
            with self.subTest(msg=msg):
                self.assertFalse(entry(msg).startswith(prefixes), entry(msg))

    def test_commute(self):
        self.check([
            ("My train ride to work is an hour. What can I do on my commute to pass the time?",
             "work.commute.make_better"),
            ("Traffic on my drive to work is making me miserable. How can I make it less stressful?",
             "work.commute.stress"),
            ("Gas is so expensive. How can I spend less on commuting?", "work.commute.cost"),
            ("I want to start riding my bike to work. What are the advantages?", "work.commute.cycling_benefits"),
            ("Is walking to the office every day good for you? What are the benefits?", "work.commute.walking_benefits"),
            ("Why should I walk to work instead of driving?", "work.commute.walking_benefits"),
            ("What are the benefits of walking to work?", "work.commute.walking_benefits"),
            ("I'm thinking about biking to work instead of driving. What are the benefits?",
             "work.commute.cycling_benefits"),
        ])

    def test_environments(self):
        self.check([
            ("I got a job offer at a warehouse. What's it like working there day to day?", "work.environment.factory"),
            ("What is it like to work in a call center?", "work.environment.call_center"),
            ("I'm thinking about a career in construction. What's the work environment like?",
             "work.environment.construction"),
            ("I'm starting a new job at a grocery store. What happens on the first day?", "work.first_day.retail"),
            ("I got hired as a line cook. What should I expect on my first shift?", "work.first_day.restaurant"),
        ])

    def test_performance(self):
        self.check([
            ("How can I be more successful at my job?", "work.performance.improve"),
            ("I feel like I'm in a dead-end job. What should I do?", "work.performance.stuck"),
        ])

    def test_career_growth_and_hours(self):
        self.check([
            ("How do I become better known in my industry? I want to build my reputation.", "work.career.personal_brand"),
            ("Would a career counselor help me figure out my next move?", "work.career.coach"),
            ("I'm going to my first networking event. How do I approach people?", "work.career.networking_events"),
            ("I work full time. Can I study for an MBA while working?", "work.career.continuing_education"),
            ("My internship starts Monday. How can I turn it into a job offer?", "work.career.internship_tips"),
            ("My boss wants me to do extra shifts every week. Should I?", "work.schedule.overtime_worth"),
            ("Where can I find a holiday job this winter?", "work.jobs.seasonal"),
            ("I'm considering going part-time. What are the downsides?", "work.schedule.part_time_pros_cons"),
            ("Do part-time workers get health insurance or paid time off?", "work.schedule.part_time_benefits"),
            ("How does a compressed work week work?", "work.schedule.four_day_week"),
            ("I just became self-employed. How do I structure my day?", "work.schedule.freelance_hours"),
            ("What kinds of jobs are there at a charity?", "work.jobs.nonprofit"),
        ])

    def test_workplace_and_boss(self):
        self.check([
            ("I got an offer from a tech startup. What is it like to work there?", "work.environment.startup"),
            ("What are the red flags of a toxic workplace?", "work.environment.good_workplace"),
            ("My cubicle setup gives me neck pain. How do I make it more ergonomic?",
             "work.environment.comfortable_desk"),
            ("How can I decorate my cubicle without going overboard?", "work.environment.personalize_desk"),
            ("How can I improve the quality of my work so my manager notices?", "work.performance.quality"),
            ("We got a new manager and her style is very different. How do I adjust?", "work.manager.new_boss"),
            ("What are the basic rules of office etiquette?", "work.communication.professionalism"),
        ])

    def test_skills_and_people_round5(self):
        self.check([
            ("How do I get better at negotiating deals with vendors at work?", "work.softskill.negotiation"),
            ("What's the best way to keep projects on time and on budget at my job?",
             "work.softskill.project_management"),
            ("How can I write clearly in reports for my manager?", "work.softskill.writing"),
            ("I used to love my job but now I'm unhappy at work. What can I change?", "work.performance.satisfaction"),
            ("Will my company pay for a certification? How do I ask?", "work.performance.training"),
            ("My co-founder and I have a different vision for the startup. What should we do?",
             "work.business_partner"),
            ("I have my first meeting with my mentor next week. What should we talk about?",
             "work.mentor.relationship"),
            ("I'm leaving my job soon. How do I keep in touch with my old coworkers?", "work.former_colleagues"),
            ("Half my team works in India and half in Texas. How do we handle the time zones?",
             "work.remote.time_zones"),
            ("I want to become a better boss for my staff. Where do I start?", "work.team.better_manager"),
            ("My inbox is out of control at work. How do I manage my email?", "work.communication.email_overload"),
        ])

    def test_near_misses(self):
        self.avoid([
            "I'm going to a nice restaurant for my anniversary. What should I expect?",
            "My dad is in the hospital for surgery. What should I bring when I visit?",
            "What's the traffic like on my commute right now?",
            "My car is stuck in the snow. What should I do?",
            "How can I improve my performance in basketball?",
            "What are some key factors that affect job performance?",
            "I'm going back to school shopping for my kids. Any tips?",
            "I'm going to a tech conference next week. What should I pack?",
            "I'm looking for a part-time job as a student. Any ideas?",
            "How do I decorate my home office for Christmas?",
            "I'm looking for ways to improve my business's online presence.",
            "I'm presenting at a conference next month. Any tips?",
            "How do I deal with a toxic workplace?",
            "How do time zones work?",
            "Is it safe to walk to work after dark?",
            "Should I walk or drive to the grocery store?",
            "My partner and I disagree on everything. What should we do?",
            "I'm negotiating the price of a used car. Any tips?",
            "Should I pay for training classes for my puppy?",
        ])


if __name__ == "__main__":
    unittest.main()
