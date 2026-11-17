"""Education sweep (task #202): learning a language, homework from the parent's side, focus while
studying, notes by hand or on a laptop, degrees and certificates, trade school, paying for school,
adults going back, majors and applications, homeschooling, grades and tests, tutoring and clubs,
teacher asks and parents helping kids learn at home.

PROBE_LANDS come from tests/probes_education.py, LANDS are phrasings written after the entries, and
NEAR_MISSES are messages from other areas that share a trigger word (body language, a shy child at a
party, a teen's phone, learning to drive, a programming language, a job-offer scam, a wedding's cost,
a fantasy-football trade, a boss who won't reply)."""

import unittest

from pybot import Bot

try:
    from .probes_education import PROBES
except ImportError:  # run as a top-level module
    from probes_education import PROBES

# What this sweep added or moved.
PREFIX = ("education.languages.", "education.homework.", "education.focus.", "education.notes.hand_or_laptop",
          "school.language.how_long_to_learn", "education.degrees.", "education.trades.", "education.aid.",
          "education.returning.", "education.choose.", "education.college.essay_length",
          "education.college.common_app_checklist", "education.homeschool.", "education.grades.",
          "education.exams.english_tests", "education.exams.retakes", "education.exams.sleep_before",
          "education.tutor.", "education.school.clubs", "education.teach.motivate_students",
          "education.teach.mindfulness", "education.teach.ell", "education.teach.classroom_culture",
          "education.teach.struggling_students", "education.teach.kindness", "education.teach.writing",
          "education.teach.brain_breaks", "education.teach.own_time", "education.teach.topic_lesson",
          "education.home.", "education.class.no_reply", "edu.big_small_college", "edu.certificate_diploma")


def ask(msg):
    return Bot(seed=1).respond(msg)


PROBE_LANDS = [
    ("I'm learning Spanish. How long will it take to become fluent?", "school.language.how_long_to_learn"),
    ("What's the fastest way to learn a new language?", "education.languages.fastest_way"),
    ("I'm learning Japanese. What's the best way to learn kanji?", "education.languages.writing_system"),
    ("Is Duolingo enough to become fluent?", "education.languages.app_enough"),
    ("I'm learning German but I'm too shy to speak. How can I practice conversation?",
     "education.languages.shy_speaking"),
    ("Can you learn a language just by watching TV shows?", "education.languages.from_shows"),
    ("I'm moving to France next year. How can I learn French quickly?", "education.languages.fastest_way"),
    ("How can I find a language exchange partner?", "education.languages.exchange_partner"),
    ("I'm learning Italian. How many words do I need to know to have a conversation?",
     "education.languages.words_needed"),
    ("Is it too late to learn a new language at 50?", "education.languages.best_age"),
    ("My son refuses to do his homework. What should I do?", "education.homework.refuses"),
    ("I'm a parent and I'm having trouble helping my daughter with her math homework. It's so different from how "
     "I learned.", "education.homework.new_math"),
    ("How much homework should a 4th grader have?", "education.homework.how_much"),
    ("My kid takes hours to finish homework every night. How can I help?", "education.homework.takes_too_long"),
    ("What's a good homework routine for elementary school kids?", "education.homework.routine"),
    ("My child gets frustrated and cries over homework. How can I help her?", "education.homework.tears"),
    ("Should I check my teenager's homework every night?", "education.homework.check"),
    ("How do I stay motivated to study when I'm tired all the time?", "education.focus.tired"),
    ("I'm having trouble concentrating in class. What can I do?", "education.focus.in_class"),
    ("How can I study for long hours without getting bored?", "education.focus.long_sessions"),
    ("Is it better to take notes by hand or on a laptop?", "education.notes.hand_or_laptop"),
    ("How can I be more confident when speaking in class?", "education.class.raise_hand"),
    ("Are online degrees respected by employers?", "education.degrees.online_respected"),
    ("How do I know if an online course is legit?", "education.degrees.course_legit"),
    ("Can I get a job with just an online certificate?", "education.degrees.certificate_job"),
    ("Is a Google career certificate worth it?", "education.degrees.google_certificate"),
    ("How much does a master's degree cost?", "education.degrees.cost"),
    ("How long does it take to get an associate degree?", "education.degrees.how_long"),
    ("Is a community college degree respected?", "education.degrees.community_college_respected"),
    ("What's the difference between a certificate and a diploma?", "edu.certificate_diploma"),
    ("What are the most useful college majors?", "education.choose.useful_majors"),
    ("Should I go to a big university or a small college?", "edu.big_small_college"),
    ("I'm trying to decide between two colleges. What should I consider?", "education.college.choose"),
    ("Is it okay to start college undecided?", "education.college.major"),
    ("Can I change my major later?", "education.college.major"),
    ("How long should a college essay be?", "education.college.essay_length"),
    ("I'm filling out the Common App. What do I need to have ready?", "education.college.common_app_checklist"),
    ("I'm a student and I'm worried about student loans. How can I avoid too much debt?",
     "education.aid.avoid_debt"),
    ("How do I write a scholarship essay?", "education.aid.scholarship_essay"),
    ("Are there scholarships for adults going back to school?", "education.aid.adult_scholarships"),
    ("Should I take out private student loans?", "education.aid.private_loans"),
    ("I'm taking the TOEFL next month. Any tips?", "education.exams.english_tests"),
    ("How many times can you take the SAT?", "education.exams.retakes"),
    ("I failed a class this semester. What should I do?", "education.grades.failed_class"),
    ("My grades are slipping. How can I get back on track?", "education.study.grades"),
    ("I'm a mom and I want to finish my degree. How can I manage it with kids?", "education.returning.with_kids"),
    ("I dropped out of college years ago. Can I go back?", "education.returning.dropped_out"),
    ("Can I go to college online while working full time?", "education.returning.online_while_working"),
    ("I'm thinking about trade school instead of college. Is it a good idea?", "education.trades.vs_college"),
    ("What are the best trades to learn?", "education.trades.best"),
    ("How much does trade school cost?", "education.trades.cost"),
    ("How much does a tutor cost?", "education.study.tutor"),
    ("I want to become a tutor. How do I get started?", "education.tutor.become"),
    ("My daughter is nervous about her first day of high school. How can I help?",
     "education.parents.new_school_level"),
    ("What clubs should I join in high school?", "education.school.clubs"),
    ("What are the pros and cons of homeschooling?", "education.homeschool.pros_cons"),
    ("Is homeschooling legal everywhere?", "education.homeschool.legal"),
    ("How do homeschooled kids make friends?", "education.homeschool.social"),
    ("What curriculum is best for homeschooling?", "education.homeschool.curriculum"),
    ("I'm a teacher and I'm looking for ways to motivate my students. Any ideas?",
     "education.teach.motivate_students"),
    ("I'm a teacher and I'm interested in using mindfulness in my classroom. How can I start?",
     "education.teach.mindfulness"),
    ("I'm a teacher and I'm looking for ways to support English language learners in my class.",
     "education.teach.ell"),
    ("I'm a teacher and I'm looking for ways to build a positive classroom culture.",
     "education.teach.classroom_culture"),
    ("I'm a teacher and I'm looking for ways to help students who are struggling.",
     "education.teach.struggling_students"),
    ("I'm a teacher and I want to teach my students about kindness. Any activities?", "education.teach.kindness"),
    ("I'm a teacher and I'm looking for ways to teach writing to my students.", "education.teach.writing"),
    ("I'm a teacher and I'm looking for some good brain break ideas.", "education.teach.brain_breaks"),
    ("I'm a teacher and I'm looking for ways to manage my time better.", "education.teach.own_time"),
    ("I'm a teacher and I'm looking for some end of the year activities.", "education.school.last_day"),
    ("I'm a teacher and I need ideas for teaching about climate change.", "education.teach.topic_lesson"),
    ("I'm looking for ways to make learning fun for my kids at home.", "education.home.learning_fun"),
    ("I'm a parent and I'm looking for ways to help my child with reading. Any suggestions?",
     "education.home.help_reading"),
    ("I'm looking for ways to help my child with math at home.", "education.home.help_math"),
    ("I'm looking for some educational activities for my toddler.", "education.home.learning_fun"),
    ("I'm looking for ways to get my kids excited about science.", "education.home.science"),
    ("I'm studying for my SATs and I'm feeling really stressed. Do you have any tips?",
     "education.exams.test_anxiety"),
    ("I'm having trouble with my online class. The professor isn't responding to my emails. What should I do?",
     "education.class.no_reply"),
    ("I'm studying for my final exams. How many hours should I sleep the night before?",
     "education.exams.sleep_before"),
]

LANDS = [
    ("I want to learn Portuguese before my trip to Brazil. How long will it take me?",
     "school.language.how_long_to_learn"),
    ("How long until I can hold a basic conversation in French?", "school.language.how_long_to_learn"),
    ("I'm thinking of learning Mandarin. How many hours does it take?", "school.language.how_long_to_learn"),
    ("I've been using Duolingo for a year. Can it make me fluent?", "education.languages.app_enough"),
    ("Can I become fluent just using an app?", "education.languages.app_enough"),
    ("I'm learning Korean by watching K-dramas. Does that actually help?", "education.languages.from_shows"),
    ("Does watching movies with subtitles help you learn a language?", "education.languages.from_shows"),
    ("Where can I find native speakers to practice my English with?", "education.languages.exchange_partner"),
    ("How many words do you need to know to be fluent in a language?", "education.languages.words_needed"),
    ("I'm learning French but I get so nervous when I have to speak with native speakers.",
     "education.languages.shy_speaking"),
    ("I'm learning Spanish but native speakers talk so fast I can't understand them.",
     "education.languages.listening"),
    ("I'm learning Italian but I feel like I'm not making progress anymore. Any advice?",
     "education.languages.motivation"),
    ("I want to learn Russian but the alphabet looks scary. How do I learn it?", "education.languages.alphabet"),
    ("How do I memorize hiragana?", "education.languages.writing_system"),
    ("What's the quickest way to pick up some basic German before my vacation?", "education.languages.fastest_way"),
    ("What's a fast way to learn Spanish vocabulary?", "education.languages.vocabulary"),
    ("I'm struggling with French verb conjugations. Any tips?", "education.languages.grammar"),
    ("What is kanji?", "glossary.def:kanji"),
    ("I'm studying for the JLPT. What is it exactly?", "glossary.it:jlpt"),
    ("My second grader gets an hour of homework a night. Is that too much?", "education.homework.how_much"),
    ("How much homework is normal in middle school?", "education.homework.how_much"),
    ("My son says he has no homework but his teacher says he's missing assignments.", "education.homework.missing"),
    ("My daughter forgets to turn in her homework even when it's done.", "education.homework.missing"),
    ("How do I get my 10 year old to do homework without a fight?", "education.homework.refuses"),
    ("Homework takes me forever every night. How can I get it done faster?", "education.homework.takes_too_long"),
    ("My kid melts down every time he has to do math homework.", "education.homework.tears"),
    ("My son's math homework uses some new method I don't understand. How can I help him?",
     "education.homework.new_math"),
    ("Should I check my 7 year old's homework?", "education.homework.check"),
    ("How do I set up a homework station for my kids?", "education.homework.routine"),
    ("My son can't pay attention in class, his teacher says. What should I do?", "education.focus.in_class"),
    ("How can I make studying less boring?", "education.focus.long_sessions"),
    ("I work full time and I'm always too tired to study at night. Any tips?", "education.focus.tired"),
    ("Should I type my notes or write them by hand?", "education.notes.hand_or_laptop"),
    ("Is it better to take notes on an iPad or on paper?", "education.notes.hand_or_laptop"),
    ("Do employers take online degrees seriously?", "education.degrees.online_respected"),
    ("Is this coding bootcamp legit or a scam?", "education.degrees.course_legit"),
    ("How many years is a PhD?", "education.degrees.how_long"),
    ("How much does college cost per year?", "education.degrees.cost"),
    ("Is it embarrassing to go to community college?", "education.degrees.community_college_respected"),
    ("Should I go to a small liberal arts college or a big state school?", "edu.big_small_college"),
    ("I want to switch my major to nursing. Is it too late?", "education.college.major"),
    ("How many words is the Common App essay?", "education.college.essay_length"),
    ("Is it smart to take out private loans for college?", "education.aid.private_loans"),
    ("Can a single mom get grants to go back to school?", "education.aid.adult_scholarships"),
    ("How do I prepare for the IELTS?", "education.exams.english_tests"),
    ("How many times can I take the ACT?", "education.exams.retakes"),
    ("I'm failing calculus. What should I do?", "education.grades.failed_class"),
    ("How do I start a tutoring business?", "education.tutor.become"),
    ("Which clubs should I join as a college freshman?", "education.school.clubs"),
    ("How long is trade school?", "education.trades.how_long"),
    ("Do you need a teaching degree to homeschool?", "education.homeschool.legal"),
    ("How many hours a day should I homeschool?", "education.homeschool.hours"),
    ("How much does homeschooling cost?", "education.homeschool.cost"),
    ("I left college five years ago. How do I go back?", "education.returning.dropped_out"),
    ("Can I study online while working a full-time job?", "education.returning.online_while_working"),
    ("I'm a student and my professor is not responding to my emails.", "education.class.no_reply"),
]

NEAR_MISSES = [
    "I'm nervous about my job interview. How can I talk with better body language?",
    "My son keeps using bad language at school. What should I do?",
    "What's the fastest way to learn a programming language?",
    "I'm shy and I want to talk to my crush. What should I say?",
    "My daughter cries every morning before school. What should I do?",
    "My son refuses to eat vegetables. Any tips?",
    "Should I check my teenager's phone?",
    "How many words should a eulogy be?",
    "How many words are in the English language?",
    "How long does it take to learn to drive?",
    "How long does it take to learn piano?",
    "My kid is too shy to make friends at school.",
    "How can I learn the alphabet with my preschooler?",
    "How fast can I learn to type?",
    "What's the quickest way to get to the airport?",
    "I need a practice partner for tennis. Where can I find one?",
    "I'm learning Spanish and I want to watch some shows in Spanish. What should I watch?",
    "I have too much homework and I'm stressed out.",
    "What's the best age for kids to start piano lessons?",
    "Is this website legit? I want to buy shoes from it.",
    "How do I know if a job offer is a scam?",
    "How much does a wedding cost?",
    "What's the best trade-in value for my car?",
    "Should I trade my running back in fantasy football?",
    "What clubs are good for golf beginners?",
    "Should I join a book club?",
    "I failed my driving test. What now?",
    "My son is failing math. What should I do?",
    "How many times can you reuse cooking oil?",
    "How much do personal trainers charge per hour?",
    "How do I make friends as an adult?",
    "My kids are going back to school next week. What should I buy?",
    "How long does it take to become a doctor?",
    "How can I practice mindfulness at work?",
    "How do I build rapport with a new client?",
    "How can I manage my time better at work?",
    "My boss is not responding to my emails. What should I do?",
    "How many hours of sleep does a teenager need?",
    "I'm stressed about work. What can I do?",
    "How can I learn at home for free?",
    "I want to lose weight by the end of the year. How?",
]


class EducationSweep202Test(unittest.TestCase):
    def _check(self, rows):
        bad = []
        for msg, want in rows:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_probes_land(self):
        missing = [m for m, _ in PROBE_LANDS if m not in PROBES]
        self.assertFalse(missing, missing)
        self._check(PROBE_LANDS)

    def test_unseen_phrasings_land(self):
        self._check(LANDS)

    def test_near_misses_stay_away(self):
        bad = ["%r -> %s" % (m, ask(m).note) for m in NEAR_MISSES if ask(m).note.startswith(PREFIX)]
        self.assertFalse(bad, "\n".join(bad))

    def test_how_long_names_the_language_asked_about(self):
        self.assertIn("Italian", ask("I speak Spanish. How long will it take to learn Italian?").text)
        self.assertIn("2,200 hours", ask("How long does it take to learn Japanese?").text)
        self.assertIn("first language", ask("How long does it take to learn English?").text)

    def test_too_late_gets_a_verdict_and_kids_keep_the_age_answer(self):
        self.assertTrue(ask("Am I too old to learn Spanish at 45?").text.startswith("No,"))
        self.assertTrue(ask("What is the best age for kids to learn a second language?").text.startswith("Earlier"))

    def test_homework_amount_follows_the_grade(self):
        self.assertIn("40 minutes for a 4th grader", ask("How much homework should a 4th grader have?").text)
        self.assertIn("Very little", ask("How much homework should a kindergartner get?").text)
        self.assertIn("two hours", ask("How much homework should a 10th grader have?").text)

    def test_parent_and_student_get_their_own_answer(self):
        self.assertIn("teacher", ask("My daughter takes hours to finish her homework.").text)
        self.assertIn("your phone", ask("Homework takes me forever every night.").text)
        self.assertIn("For a teen", ask("Should I check my teenager's homework every night?").text)
        self.assertTrue(ask("Should I check my 7 year old's homework?").text.startswith("Yes"))

    def test_verdicts_follow_the_worry(self):
        self.assertTrue(ask("Is it embarrassing to go to community college?").text.startswith("Not at all"))
        self.assertTrue(ask("Is a community college degree respected?").text.startswith("Yes"))
        self.assertTrue(ask("Is it bad to be undeclared in college?").text.startswith("Not at all"))
        self.assertTrue(ask("Can I change my major later?").text.startswith("Yes"))
        self.assertTrue(ask("I left college five years ago. How do I go back?").text.startswith("It's common"))

    def test_facets_pick_their_answer(self):
        self.assertIn("five to six years", ask("How many years is a PhD?").text)
        self.assertIn("$60,000", ask("How much does a master's degree cost?").text)
        self.assertIn("Up to 12 times", ask("How many times can I take the ACT?").text)
        self.assertIn("21 days", ask("Can I retake the GRE?").text)
        self.assertIn("$25 to $80 an hour", ask("How much does a tutor cost?").text)
        self.assertTrue(ask("Is homeschooling legal everywhere?").text.startswith("Not everywhere"))
        self.assertIn("NASA Climate Kids", ask("I'm a teacher and I need ideas for teaching about climate change.").text)
        self.assertIn("picture books", ask("I'm looking for some educational activities for my toddler.").text)

    def test_scripts_follow_the_language(self):
        self.assertIn("33 letters", ask("I want to learn Russian but the alphabet looks scary. How do I learn it?").text)
        self.assertIn("Hangul", ask("What's the best way to learn the Korean alphabet?").text)
        self.assertIn("46 basic characters", ask("How do I memorize hiragana?").text)


if __name__ == "__main__":
    unittest.main()
