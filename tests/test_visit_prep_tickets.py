"""Practical aspects people ask next: getting ready for a doctor's visit or a shot, insurance checks
before an appointment, transit tickets bought ahead and school play tickets
(pybot/knowledge/health/visit_prep.py, transport/transit_tickets.py,
education/school_play_tickets.py). Each must answer the ask alone and right after a first
message that set the topic, and keep off near misses."""

import unittest

from pybot.core.bot import Bot


def play(*turns):
    bot = Bot(seed=0)
    out = None
    for t in turns:
        out = bot.respond(t)
    return out


class VisitPrep(unittest.TestCase):
    def test_check_up_prep_alone_and_after_a_first_ask(self):
        for turns in (("How should I get ready for my yearly physical?",),
                      ("I'm seeing my GP on Friday for a check-up.", "Is there anything I should do beforehand?"),
                      ("I booked a doctor's appointment for my back pain.", "How do I prepare for it?")):
            self.assertEqual(play(*turns).note, "health.doctor.prepare_visit", turns)

    def test_insurance_checks_before_the_visit(self):
        r = play("I have a new doctor and I'm not sure my insurance covers him.",
                 "It's Cigna. Do I need to do anything before my appointment?")
        self.assertEqual(r.note, "health.doctor.insurance_before_visit")
        self.assertIn("in-network", r.text)

    def test_shot_prep(self):
        for turns in (("Do I need to do anything before getting my flu shot?",),
                      ("I'm getting my tetanus booster at the clinic tomorrow.", "Should I prepare in any way?")):
            self.assertEqual(play(*turns).note, "health.vaccine.prepare", turns)

    def test_near_misses_keep_their_own_answers(self):
        for turns in (("How should I prepare my dog for his vet appointment?",),
                      ("What shots do I need before my trip to Kenya?",),
                      ("How do I prepare for my job interview appointment?",)):
            self.assertNotIn(play(*turns).note, ("health.doctor.prepare_visit", "health.vaccine.prepare",
                                                 "health.doctor.insurance_before_visit"), turns)


class Tickets(unittest.TestCase):
    def test_transit_tickets_after_getting_around(self):
        for turns in (("We're visiting Lisbon in May. How do people get around the city?",
                       "Can we buy the tickets online before we go?"),
                      ("I ride the subway to work every day.", "Can I buy a weekly pass on my phone?")):
            r = play(*turns)
            self.assertEqual(r.note, "transport.transit.tickets_ahead", turns)

    def test_other_tickets_are_not_transit(self):
        for turns in (("We're going to a theme park on Saturday. Any tips?", "Can I get tickets online ahead?"),
                      ("I'm flying to Boston in June.", "Is it cheaper to buy my ticket early?"),
                      ("My bus passes my stop without stopping. What can I do?",)):
            self.assertNotEqual(play(*turns).note, "transport.transit.tickets_ahead", turns)

    def test_school_play_tickets(self):
        for turns in (("Is my son's school musical free to attend?",),
                      ("My daughter's class is putting on a spring play next week.", "Where can we get tickets?")):
            r = play(*turns)
            self.assertEqual(r.note, "education.event.play_tickets", turns)

    def test_broadway_is_not_a_school_play(self):
        r = play("My kids want to see Wicked on Broadway. Where do I get tickets?")
        self.assertNotEqual(r.note, "education.event.play_tickets")


if __name__ == "__main__":
    unittest.main()
