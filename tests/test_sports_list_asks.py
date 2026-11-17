import unittest

from pybot import Bot


class SportsListAsksTest(unittest.TestCase):
    """'Which sports are featured in X?' asks for the event's sports list, like 'what sports are in X?'."""

    def test_featured_asks_get_the_list(self):
        for msg, note in [("Which sports are featured at the Summer Olympics?", "olympics.sports_list"),
                          ("Which sports feature in the Olympic Games these days?", "olympics.sports_list"),
                          ("What events are featured at the Winter Olympics?", "winter_olympics.sports_list"),
                          ("Which sports will be at the next Summer Olympics?", "olympics.sports_list"),
                          ("What sports can I watch during the Winter Olympics?", "winter_olympics.sports_list"),
                          ("What are the Olympic sports these days?", "olympics.sports_list")]:
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=1).respond(msg).note, note)

    def test_featured_without_an_event_is_not_a_list_ask(self):
        self.assertNotEqual(Bot(seed=1).respond("What sports are featured on TV tonight?").note,
                            "olympics.sports_list")


if __name__ == "__main__":
    unittest.main()
