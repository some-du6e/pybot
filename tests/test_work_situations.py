"""Work situations and rights (pybot/knowledge/work/situations.py, rights.py). All messages are
invented; near misses about home, school, the gym or pets keep their own areas."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=4).respond(msg).note or ""


class WorkSituationsTest(unittest.TestCase):
    CASES = [
        ("Our company rolled out a new CRM and I can't keep up. How do I adapt faster?", "work.change.adapt"),
        ("We're going through a reorganization at work. How do I cope with all the change?", "work.change.adapt"),
        ("I feel guilty taking vacation because my team is so busy. How do I get over it?", "work.time_off.guilt"),
        ("I need to learn Excel fast for my new job. Where should I start?", "work.skills.excel"),
        ("My company wants everyone back in the office. How can I ask to keep working from home?",
         "work.remote.stay_remote"),
        ("My open office is so loud I can't focus. Any tips?", "work.focus.noise"),
        ("My toddler keeps interrupting my Zoom calls when I work from home. What can I do?", "work.remote.kids"),
        ("I think I've outgrown my mentor. How do I end the mentorship politely?", "work.mentor.end"),
        ("I'm considering four 10-hour days at work. What are the downsides?", "work.schedule.four_tens_downsides"),
        ("I'm always exhausted at work by Thursday. How can I keep my energy up?", "work.energy.workweek"),
        ("Are lunch breaks usually paid?", "work.breaks.lunch_paid"),
        ("How long does it take to study for the PMP exam?", "work.cert.pmp_hours"),
        ("Our supplier is raising prices by 10%. How do I negotiate?", "work.vendor.price_increase"),
        ("I faint at the sight of blood. What healthcare jobs could I do?", "work.jobs.healthcare_no_blood"),
        ("I'm a new waitress and the dinner rush overwhelms me. Tips?", "work.restaurant.rush"),
        ("Angry customers on the phone really rattle me. How do I stay calm?", "work.customer_service.angry_callers"),
        ("A client keeps asking for extra work that's not in the contract. How do I push back?",
         "work.client.scope_changes"),
        ("My boss told me my emails ramble. How do I write shorter, clearer emails at work?",
         "work.communication.email"),
        ("How much notice should I give when I quit?", "work.rights.notice"),
        ("I think I'm about to be fired. What should I do?", "work.rights.might_be_fired"),
        ("Can my boss fire me for being sick?", "work.rights.fired_for_reason"),
        ("My manager keeps making inappropriate comments about my looks.", "work.rights.harassment"),
        ("I'm going on maternity leave soon. What should I know?", "work.rights.parental_leave_plan"),
        ("I'm starting a new job. How do I choose a health insurance plan through my employer?",
         "work.rights.employer_health_insurance"),
        ("I work in a warehouse. How can I stay safe at work?", "work.rights.safety"),
        ("I got hurt at work. What should I do?", "work.rights.injured"),
        ("I'm starting a new job. What benefits should I ask about?", "work.rights.benefits_to_ask"),
        ("I'm having some issues with my coworker. We just don't seem to get along.", "work.conflict.coworker"),
        ("My boss calls me late at night about small stuff. How can I set a boundary?",
         "work.boundaries.boss_after_hours"),
        ("Is it realistic to break into tech in my 40s?", "work.careers.too_old_to_switch"),
        ("I just got hired as a CNC operator. What will I be doing all day?", "work.jobs.cnc_operator"),
    ]
    NEAR_MISSES = [
        "How do I keep up with my kids' schedules?",
        "I feel guilty eating dessert. Is that normal?",
        "I'm going to the gym and always get sweaty. What should I wear?",
        "Is it worth getting the PMP certification?",
        "How do I excel at my new job?",
        "My landlord wants more notice before I move out. How much notice is required?",
        "Someone keeps harassing me online. What can I do?",
        "What are the health benefits of green tea?",
        "Any safety tips for biking to work?",
        "Which health insurance company is best?",
        "My sister and I never got along. How do I fix it?",
        "Is it too late to learn piano at 40?",
        "My ex keeps texting me late at night. How do I make him stop?",
    ]

    def test_situations(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        mine = set(want for _, want in self.CASES)
        for msg in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(note(msg), mine)


if __name__ == "__main__":
    unittest.main()
