"""Workplace people skills: relationships, conflict, feedback and teams (pybot/knowledge/work/)."""

import unittest

from pybot import Bot


def entry(msg):
    return Bot(seed=3).respond(msg).note or ""


class WorkPeopleTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(entry(msg), want)

    def avoid(self, cases):
        """Near misses: the message must not get any workplace-skills entry."""
        prefixes = ("work.vendor.", "work.client.", "work.customer_service.", "work.team.", "work.coworkers.",
                    "work.manager.", "work.conflict.", "work.feedback.", "work.communication.", "work.meetings.")
        for msg in cases:
            with self.subTest(msg=msg):
                self.assertFalse(entry(msg).startswith(prefixes), entry(msg))

    def test_vendors_and_clients(self):
        self.check([
            ("Our packaging supplier has been late three times this quarter. What should I do?",
             "work.vendor.missed_deadlines"),
            ("The agency we hired keeps missing deadlines, and our contractor is behind schedule too.",
             "work.vendor.missed_deadlines"),
            ("Any advice on managing relationships with suppliers?", "work.vendor.relationship"),
            ("A customer screamed at me during my shift. How do I handle rude customers?", "work.client.difficult"),
            ("My client wants endless revisions on the logo. How do I push back?", "work.client.scope_changes"),
            ("How do I build rapport with new clients?", "work.client.relationship"),
            ("I just started as a cashier. How can I give great customer service?", "work.customer_service.skills"),
        ])

    def test_communication(self):
        self.check([
            ("Nobody on my team knows what the others are doing. How do we communicate better?",
             "work.team.communication"),
            ("What's the best way to talk to coworkers so they understand me?", "work.coworkers.communication"),
            ("How can I be a better listener in the workplace?", "work.coworkers.communication"),
            ("My supervisor gives vague instructions all the time. How should I communicate with her?",
             "work.manager.communication"),
            ("How do I get to know my colleagues better?", "work.coworkers.relationships"),
            ("How should I end an email to a client?", "work.communication.email"),
            ("I never speak up in meetings because I'm shy. How can I share my ideas at work?",
             "work.communication.speak_up"),
        ])

    def test_conflict(self):
        self.check([
            ("Me and a colleague had a falling out last week. How do we fix it?", "work.conflict.coworker"),
            ("Two employees on my team keep arguing. How do I mediate?", "work.conflict.between_employees"),
            ("A coworker keeps undermining me in front of others. What can I do?", "work.conflict.difficult_coworker"),
            ("One person on my team never pulls their weight. Should I say something?",
             "work.conflict.not_pulling_weight"),
            ("My coworker presented my work as his own. How do I handle that?", "work.conflict.credit"),
            ("There are rumors going around the office about me. What should I do?", "work.conflict.gossip"),
            ("Any tips for dealing with office politics?", "work.conflict.office_politics"),
            ("My manager checks on me every hour and watches my every move.", "work.conflict.micromanager"),
            ("My boss belittles me in meetings. What are my options?", "work.conflict.bad_boss"),
            ("How do I respectfully disagree with my manager?", "work.manager.disagree"),
            ("A colleague always talks over me in meetings.", "work.conflict.interrupting"),
            ("My chatty coworker stops by my desk all day. How do I get work done?", "work.conflict.chatty_coworker"),
        ])

    def test_feedback(self):
        self.check([
            ("What's a good way to give feedback to a coworker without upsetting them?", "work.feedback.give"),
            ("My boss criticized my report in front of the team. How do I take criticism better?",
             "work.feedback.receive"),
            ("My manager never gives feedback. How do I find out how I'm doing?", "work.feedback.ask"),
            ("I supervise a guy who is underperforming. How do I approach it?", "work.feedback.underperformer"),
        ])

    def test_teams_and_managing(self):
        self.check([
            ("How can my department collaborate better?", "work.team.teamwork"),
            ("Staff morale is low after the layoffs. How can I improve morale?", "work.team.morale"),
            ("We need some icebreaker ideas for our remote team.", "work.team.building"),
            ("I was promoted to team lead and now I manage my former peers. Any advice?", "work.team.new_manager"),
            ("How do I keep my employees motivated?", "work.team.motivate"),
            ("What should I bring to my one-on-one with my boss?", "work.team.one_on_one_with_manager"),
            ("As a manager, how often should I hold one-on-ones with my team?", "work.team.one_on_one_as_manager"),
            ("How can I recognize my team's hard work?", "work.team.recognition"),
            ("I feel undervalued at my job. What should I do?", "work.team.feel_unappreciated"),
            ("I'm terrible at delegating and end up doing everything myself.", "work.team.delegate"),
            ("Our weekly meetings drag on and on. How do we keep them short?", "work.meetings.better"),
            ("I have back to back meetings every day. How can I get time to focus?", "work.meetings.too_many"),
        ])

    def test_near_misses(self):
        self.avoid([
            "I'm having trouble communicating with my teenage daughter. Any tips?",
            "My husband and I keep arguing about chores. What should we do?",
            "My group project partner isn't doing their part. What should I do?",
            "Our volleyball team isn't communicating on the court. How can we fix that?",
            "How does communication work in dolphins?",
            "My kitchen remodel contractor is two weeks behind schedule. What can I do?",
            "How do I give feedback on my friend's short story?",
            "I get tension headaches at work. What can I do?",
            "I'm a soccer coach. What are some team building activities for my players?",
            "How do I delegate chores to my kids?",
            "My roommate is so rude to me. What should I do?",
            "What does it mean when a dog wags its tail?",
            "How can I motivate myself to study for exams?",
        ])


if __name__ == "__main__":
    unittest.main()
