"""Everyday communication and culture asks (pybot/knowledge/school/communication_everyday.py)."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=0).respond(msg).note


class CommunicationEveryday(unittest.TestCase):
    def test_asks_land_on_their_entry(self):
        for msg, want in [
            ("How much eye contact should I make in a sales meeting so it doesn't feel creepy?",
             "school.communication.eye_contact_amount"),
            ("I struggle with making eye contact when I talk to new people. How long should I hold it?",
             "school.communication.eye_contact_amount"),
            ("Is it rude to look your boss in the eye in Korea? How does eye contact work in Korean culture?",
             "school.communication.eye_contact_cultures"),
            ("Does good posture matter on a video call with clients?", "school.communication.video_body_language"),
            ("My coworker says my Slack messages sound passive aggressive. How do I fix that?",
             "school.communication.friendlier_emails"),
            ("I talk too fast when I give presentations. Any advice?", "school.communication.speak_clearly"),
            ("How do I work well with people from different cultures without offending anyone?",
             "school.culture.respect_differences"),
            ("We just moved to Spain and the kids have culture shock. How can we help them adjust?",
             "school.culture.culture_shock_cope"),
            ("How does dictation software understand my accent?", "school.language.speech_recognition_how"),
            ("I keep forgetting what happened in the book I'm reading. How do I keep track of the characters?",
             "school.language.remember_plot"),
            ("What pizza toppings are authentic in Naples?", "school.culture.italian_pizza"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses_go_elsewhere(self):
        mine = ("school.communication.eye_contact_amount", "school.communication.eye_contact_cultures",
                "school.communication.video_body_language", "school.communication.speak_clearly",
                "school.language.speech_recognition_how", "school.culture.italian_pizza",
                "school.language.remember_plot")
        for msg in [
            "Why won't my cat make eye contact with me?",
            "How do I switch on voice typing on my phone?",
            "My toddler mumbles instead of talking. Is that normal?",
            "How can I lose my accent when I speak English?",
            "What's the best dough recipe for authentic pizza?",
            "I keep losing track of the plot in this TV series. Who is the main villain again?",
        ]:
            with self.subTest(msg=msg):
                self.assertNotIn(note(msg), mine)


if __name__ == "__main__":
    unittest.main()
