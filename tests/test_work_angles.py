"""Work angle rows (knowledge/work/angles.py, task #611), the short-podcast row and the paid-lunch row:
invented asks about one part of a work topic reach their row, and look-alike messages do not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

from pybot.knowledge.work import angles

IDS = {e["id"] for e in angles.ENTRIES} | {"ent.podcasts.short_episodes", "work.breaks.lunch_paid"}


def _rows_only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [e for e in real() if e.get("id") in IDS]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _rows_only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


HITS = [
    ("My team lead throws charts at us every Monday. How do I tell if the statistics are misleading?",
     "work.data.question_numbers"),
    ("Everyone in my department trusts the dashboard numbers blindly. How do I sanity check them?",
     "work.data.question_numbers"),
    ("There's nowhere green near my office. Where can I walk on my lunch break?", "work.break.walk_where"),
    ("I work in a busy city center. Any good routes for a short walk on my coffee break?", "work.break.walk_where"),
    ("Do lunch breaks usually count toward my paid hours?", "work.breaks.lunch_paid"),
    ("My employer is cutting my hours to 25 a week. Do I lose my health insurance?",
     "work.schedule.switch_to_part_time"),
    ("If I go part time after the baby, will I keep my benefits?", "work.schedule.switch_to_part_time"),
    ("I'm 16 and want a job at a grocery store. Is it easy to get with no experience?", "work.retail.first_job"),
    ("Which store jobs hire teenagers with no experience?", "work.retail.first_job"),
    ("How much does it cost to leave my car at a park and ride?", "work.commute.park_and_ride_cost"),
    ("Is the park and ride lot by the station free?", "work.commute.park_and_ride_cost"),
    ("I got a job as a research lab assistant. What clothes are allowed in the lab?", "work.lab.what_to_wear"),
    ("Two coworkers talk over everyone in our standups. How do I get the quieter people to participate?",
     "work.meetings.quiet_people"),
    ("I got an offer at a warehouse. Is that kind of job dangerous?", "work.manufacturing.safety"),
    ("Are factory jobs risky for your health long term?", "work.manufacturing.safety"),
    ("Every afternoon around 3 pm I start nodding off at my desk. What helps?", "work.energy.afternoon_dip"),
    ("I work hard but I feel invisible to upper management. How do I get noticed?", "work.visibility.get_noticed"),
    ("Are there healthcare jobs with no patient contact?", "work.healthcare.no_patients"),
    ("I'm a single dad. Which medical jobs have regular hours with no night shifts?",
     "work.healthcare.family_hours"),
    ("What are red flags to watch for in a job interview?", "work.interview.culture_red_flags"),
    ("Is a WeWork membership worth the money for a freelancer?", "work.coworking.cost"),
    ("How much is a day pass at a coworking space?", "work.coworking.cost"),
    ("I have a first coffee chat with a new mentor tomorrow. How should I prepare?", "work.mentor.first_meeting"),
    ("What are the signs of burnout at work?", "work.burnout.signs"),
    ("Working from home every day is making me feel isolated. Any advice?", "work.remote.loneliness"),
    ("My manager gave me a bad performance review. What should I do now?", "work.review.bad_review"),
    ("How far back should my resume go?", "work.resume.how_far_back"),
    ("Should I put my high school jobs on my resume?", "work.resume.how_far_back"),
    ("Is working two part-time jobs better than one full-time job?", "work.schedule.two_part_time_jobs"),
    ("Can a career quiz really tell me what job I'd like?", "work.career.quizzes"),
    ("I walk to work every day. What shoes are best for my commute?", "work.commute.walking_shoes"),
    ("My boss told me I'm not a good listener. How do I get better at active listening at work?",
     "work.communication.active_listening"),
    ("I work long shifts and feel guilty about missing my son's recitals. How do working parents manage?",
     "work.parent.guilt"),
    ("Any short podcasts for a 10-minute commute?", "ent.podcasts.short_episodes"),
    ("Recommend some podcasts with quick episodes I can finish on my break.", "ent.podcasts.short_episodes"),
]

MISSES = [
    "What's a good data plan for my phone?",
    "Where can I go hiking near Denver this weekend?",
    "What's the best way to walk my dog on my lunch break?",
    "How many hours a week is full-time?",
    "I'm looking for a part-time job with benefits. Any ideas?",
    "What's a good store for teen clothes?",
    "How do park and ride lots work?",
    "What should I wear to walk my lab in the rain?",
    "How do I speak up more in meetings?",
    "Is it safe to reset my phone to factory settings?",
    "My toddler crashes every afternoon. Should she still nap?",
    "My restaurant got a bad review on Yelp. How should I respond?",
    "How do I start a podcast?",
    "What is a coworking space?",
    "How do I find a mentor at work?",
    "Is Marie Curie's lab still radioactive?",
    "My kids feel bad about missing the school trip. How do I cheer them up?",
    "I'm choosing between two job offers. Which should I take?",
]


class WorkAnglesTest(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg), want)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(route(msg), IDS)


if __name__ == "__main__":
    unittest.main()
