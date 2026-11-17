"""School event and teaching aspect rows (knowledge/education/school_event_aspects.py, teach_aspects.py)
and the FutureLearn and Khan Academy verdicts: invented asks reach their row, look-alikes do not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_IDS = ("education.event.", "education.teach.flipped_aspects", "education.teach.peer_teaching_aspects",
        "education.teach.group_grading", "education.teach.tiered_reading", "education.learn.",
        "education.verdict.futurelearn", "education.verdict.khan_academy", "education.teach.group_forming",
        "education.platform.", "education.aspect.memory_palace", "education.aspect.read_before_lecture",
        "education.aspect.annotate", "education.aspect.planner_or_app", "education.aspect.homework_timing",
        "education.aspect.rewrite_notes", "education.aspect.video_lecture_notes", "education.aspect.homework_triage",
        "education.aspect.formula_sheet")


def _only_these():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [e for e in real() if str(e.get("id", "")).startswith(_IDS)]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_these()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("My little boy is playing a lion in the class play. How can I make his costume cheaply?",
     "education.event.play_costume", "ears"),
    ("She's a sunflower in the spring musical, any costume ideas I can make at home?",
     "education.event.play_costume", "petals"),
    ("My daughter got the lead in the school play and keeps forgetting her lines. How can I help her learn them?",
     "education.event.play_lines", "cue"),
    ("My son is really nervous about being on stage for the school play tomorrow.",
     "education.event.show_nerves", None),
    ("How can my kid get better at the three-legged race before field day?", "education.event.race_practice",
     "ankle"),
    ("My son hates sports day because he is not sporty. How do I make it less scary?",
     "education.event.sports_day_nerves", None),
    ("What should I pack for my daughter's sports day?", "education.event.sports_day_pack", "water bottle"),
    ("I always look stiff in pictures. How do I pose for my senior portraits?", "education.event.photo_posing",
     None),
    ("How much should I expect to pay for senior pictures?", "education.event.senior_photo_when", "$150"),
    ("What props should I bring to my senior photo shoot?", "education.event.senior_photo_when", "jersey"),
    ("How much should we charge for cupcakes at the school bake sale?", "education.event.bake_sale_pricing", None),
    ("How do I keep our preschool holiday party inclusive for families who don't celebrate Christmas?",
     "education.event.inclusive_party", None),
    ("What tools do teachers use to record videos for a flipped classroom?", "education.teach.flipped_aspects",
     "Loom"),
    ("Half my class never watches the flipped lesson videos. How do I hold them accountable?",
     "education.teach.flipped_aspects", "Edpuzzle"),
    ("My students goof off during peer tutoring. How do I keep them on task?",
     "education.teach.peer_teaching_aspects", "roles"),
    ("What's a fair way to grade group projects when one student does all the work? I teach 10th grade.",
     "education.teach.group_grading", "peer rating"),
    ("How do I differentiate a novel study for readers at very different reading levels in my class?",
     "education.teach.tiered_reading", None),
    ("My niece gets upset and gives up when I help her with fractions. How do I tutor her?",
     "education.learn.tutor_frustrated", "she can already"),
    ("Where can I get scholarly articles for free for my biology paper?", "education.learn.scholarly_sources",
     "Google Scholar"),
    ("Which leadership workshop should I choose with my company's training budget?", "education.learn.pick_seminar",
     None),
    ("Do FutureLearn certificates cost money?", "education.verdict.futurelearn", None),
    ("Is Khan Academy good for my son? He's in 3rd grade.", "education.verdict.khan_academy", "grade 3"),
    ("My daughter only got a small part in the spring musical and she's so disappointed. What can I say?",
     "education.event.no_part", "she gets noticed"),
    ("Is it okay to film the school concert and post it on Facebook?", "education.event.record_show", None),
    ("My grad cap keeps slipping off my curly hair. How do I make it stay on during commencement?",
     "education.event.grad_cap_secure", "bobby pins"),
    ("Should I do my hair and makeup myself for my senior pictures?", "education.event.senior_photo_when",
     "trial"),
    ("How do I stop the same friends from always choosing their own groups? I teach 6th grade.",
     "education.teach.group_forming", None),
    ("Can I earn college credit with an edX course?", "education.platform.certificate_value", "MicroMasters"),
    ("Do employers care about Udemy certificates?", "education.platform.certificate_value", "project"),
    ("Is the memory palace a good way to study for a biology test?", "education.aspect.memory_palace", None),
    ("Is it smarter to do the assigned reading before or after the lecture?",
     "education.aspect.read_before_lecture", None),
    ("How should I annotate poems for my literature class?", "education.aspect.annotate", "underline"),
    ("Is a paper planner or an app better for keeping track of college assignments?",
     "education.aspect.planner_or_app", None),
    ("Should my kids do their homework right after school or after they play outside?",
     "education.aspect.homework_timing", None),
    ("I want to get more out of Duolingo. How many minutes per day is enough to make progress?",
     "education.platform.duolingo_daily", "15 to 30"),
    ("I'm scared of losing my Duolingo streak. Does it even matter for learning?",
     "education.platform.duolingo_streak", None),
    ("How many hours a week does a Coursera course take?", "education.platform.course_length", "4 to 6 weeks"),
    ("How much time should my 4 year old spend on educational apps on the iPad?",
     "education.platform.app_screen_time", None),
    ("Is it worth rewriting my notes after every lecture?", "education.aspect.rewrite_notes", None),
    ("I can't focus during recorded lectures. How should I take notes?", "education.aspect.video_lecture_notes",
     "pause"),
    ("I have four assignments all due Friday. How do I prioritize?", "education.aspect.homework_triage", None),
    ("Should I make a cheat sheet of physics equations to study?", "education.aspect.formula_sheet", None),
    ("Can I keep my cap and gown after commencement or do I return it?", "education.event.gown_keep_return", None),
    ("How far in advance should I send grad party invitations?", "education.event.grad_party_invites", "weeks"),
    ("How do we promote our school fun run so more families sign up?", "education.event.fundraiser_promo", None),
    ("Is online tutoring as effective as in-person for a 9 year old?",
     "education.learn.online_vs_inperson_tutor", None),
]

MISSES = [
    "What should I dress up as for the Halloween costume party?",
    "My dog hates wearing his costume",
    "I can never remember the lyrics to the songs I play on guitar",
    "My son is nervous to play in his first soccer game",
    "Who won the horse race on Saturday?",
    "Where can I take family photos this fall?",
    "How do I network at a conference?",
    "My group members are not doing their part on our project. What should I do?",
    "How do I start a bake sale business from home?",
    "I only got to play for five minutes in the basketball game and I'm upset",
    "Can I get a credit card with no credit history?",
    "Where can I buy a cute baseball cap for summer?",
    "My wedding planner app keeps crashing",
    "How do I keep my graduation gown from wrinkling?",
    "My essay is due tomorrow and I have not started. Where do I start with it?",
    "How do I promote my Etsy shop?",
    "How much screen time is too much for a teenager?",
]


class EducationEventTeachAspectsTest(unittest.TestCase):
    def test_hits(self):
        for msg, eid, needle in HITS:
            note, text = route(msg)
            self.assertEqual(note, eid, msg)
            if needle:
                self.assertIn(needle, text, msg)

    def test_misses(self):
        for msg in MISSES:
            note, _ = route(msg)
            self.assertEqual(note, "", msg)

    def test_tassel_side_ask_leads_with_the_side(self):
        from pybot.modules.knowledge import MODULE
        found = MODULE.propose(make_turn("Is my tassel supposed to go on the left or right before the ceremony?"),
                               Context(1, {}, []))
        self.assertTrue(found[0].text.startswith("It starts on the right"))
        found = MODULE.propose(make_turn("What does moving the tassel mean at graduation?"), Context(1, {}, []))
        self.assertTrue(found[0].text.startswith("Moving the tassel marks"))

    def test_khan_adult_keeps_general_answer(self):
        note, text = route("Is Khan Academy good for an adult relearning algebra?")
        self.assertEqual(note, "education.verdict.khan_academy")
        self.assertIn("Adults", text)


if __name__ == "__main__":
    unittest.main()
