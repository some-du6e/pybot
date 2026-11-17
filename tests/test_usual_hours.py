import unittest

from pybot import Bot
from pybot.understanding.live import general, here_and_now, is_live, live_shape
from pybot.understanding.normalize import make_turn
from pybot.usual import hours

POINTER = "Hours vary by location"


class GeneralAsksTest(unittest.TestCase):
    """General opening-hours asks get the usual pattern for the day asked, not the live pointer."""

    CASES = [
        ("Is the Louvre open on Mondays?", "louvre", "every day except Tuesday"),
        ("Is the post office usually open on Saturdays?", "post_office", "Saturdays"),
        ("I need to mail a package. Is the post office open on Sundays?", "post_office", "closed on Sundays"),
        ("Are banks usually open on Saturdays?", "bank", "Saturdays"),
        ("I have to run errands. Are banks open on weekends?", "bank", "Saturday mornings"),
        ("I need to go to the bank. Are they open on Saturdays?", "bank", "Saturdays"),
        ("Do banks close on Columbus Day?", "bank", "Columbus Day, a federal holiday"),
        ("Are UK banks open on bank holidays?", "bank", "bank holidays"),
        ("Are most museums closed on Mondays?", "museum", "close on Mondays"),
        ("We're visiting Paris. Are museums closed on Tuesdays?", "museum", "Louvre"),
        ("What time do stores usually open on Sundays?", "stores", "Sundays"),
        ("Are shops open on Sundays in Germany?", "stores", "In Germany"),
        ("What time do stores usually close in Italy?", "stores", "In Italy"),
        ("I'm visiting London. What time do shops usually open?", "stores", "UK shops"),
        ("Are stores open on Thanksgiving?", "stores", "Thanksgiving"),
        ("Are grocery stores open on Christmas Day?", "grocery", "Christmas Day"),
        ("Are supermarkets open on Easter Sunday in England?", "grocery", "Easter Sunday"),
        ("Is the DMV usually open on Saturdays?", "dmv", "Saturdays"),
        ("Is the library open on Sundays?", "library", "Sundays"),
        ("Are most restaurants closed on Mondays?", "restaurant", "Mondays"),
        ("Is the stock market open on Saturdays?", "stock_market", "closed on weekends"),
        ("Is the stock market open on Good Friday?", "stock_market", "Good Friday"),
        ("Does the mail come on Saturdays?", "mail", "Monday to Saturday"),
        ("Is mail delivered on Veterans Day?", "mail", "no regular mail delivery on Veterans Day"),
        ("Are pharmacies usually open on Sundays?", "pharmacy", "Sundays"),
        ("Is Chick-fil-A open on Sundays?", "chick_fil_a", "closed every Sunday"),
        ("Is Costco open on Memorial Day?", "costco", "No, Costco is closed on Memorial Day"),
        ("Is Target open on New Year's Day?", "target", "Yes, Target is open"),
        ("How late are malls usually open?", "mall", "9 pm"),
        ("What time do bars usually close in New York?", "bar", "2 am"),
        ("What time does the post office close?", "post_office", "5 pm"),
        ("Do post offices close for lunch?", "post_office", "lunch"),
        ("Is the Met open on Wednesdays?", "met", "closed on Wednesdays"),
        ("Is the Vatican open on Sundays?", "vatican", "closed on Sundays"),
        ("What are the opening hours of the British Museum?", "british_museum", "every day"),
        ("Is urgent care open on Sundays?", "urgent_care", "every day"),
        ("Are doctors' offices open on weekends?", "doctor", "weekends"),
        ("How late are barbershops open?", "salon", "6 to 8 pm"),
    ]

    def test_general_asks_get_the_usual_pattern(self):
        for msg, place, phrase in self.CASES:
            c = Bot(0).respond(msg)
            self.assertEqual((c.module, c.note), ("usual_hours", place), msg)
            self.assertIn(phrase, c.text, msg)
            self.assertNotIn(POINTER, c.text, msg)
            self.assertLessEqual(len(c.text), 450, msg)

    def test_yes_no_lead_only_answers_a_yes_no_ask(self):
        self.assertTrue(Bot(0).respond("Is the post office open on Saturdays?").text.startswith("Yes,"))
        self.assertFalse(Bot(0).respond("What time do stores open on Sundays?").text.startswith("Yes"))

    def test_a_country_without_a_row_gets_nothing_here(self):
        for msg in ("Are banks open on Saturdays in Japan?", "What time do restaurants open in Spain?"):
            self.assertNotEqual(Bot(0).respond(msg).module, "usual_hours", msg)


class LiveAsksKeepThePointerTest(unittest.TestCase):
    """Here-and-now asks, and places the tables don't know, keep the live pointer."""

    LIVE = [
        "Is the post office open today?",
        "Is the bank still open?",
        "What time does Target close tonight?",
        "Is the library open right now?",
        "Is the mall open this Sunday?",
        "Are banks open tomorrow?",
        "Is the DMV open next Monday?",
        "Is the pharmacy near me open now?",
        "Is the farmers market open yet?",
        "What time does the hardware store on Main Street close today?",
        "Is the sushi place still open?",
        "What time is sunset today?",
        "What time does the sun rise tomorrow?",
        "What channel is the game on tonight?",
        "Is the Lakers game on TV tonight?",
        "What musicals are playing on Broadway right now?",
        "What shows are on in the West End this weekend?",
        "Is my flight to Boston delayed?",
        "When is the next bus downtown?",
        "Is there traffic on the bridge right now?",
        "Will it rain this afternoon?",
        "Do I need an umbrella today?",
        "Are there any concerts near me this weekend?",
        "How much are tickets for the game on Saturday?",
        "Is the stock market up today?",
        "What's the price of bitcoin right now?",
        "Are the roads icy this morning?",
        "How long is the wait at the DMV right now?",
        "Who won the Yankees game last night?",
        "Is the new Taylor Swift album out yet?",
    ]

    def test_live_asks_keep_the_pointer(self):
        for msg in self.LIVE:
            self.assertTrue(is_live(make_turn(msg)), msg)
            c = Bot(0).respond(msg)
            self.assertEqual(c.module, "live", msg)
            self.assertGreaterEqual(c.score, 0.85, msg)


class NearMissTest(unittest.TestCase):
    NOT_HOURS = [
        "How do I open a bank account?",
        "I want to open a restaurant. Any tips?",
        "My bank is closed on Saturdays. How can I deposit a check?",
        "Can I open a package that isn't mine?",
        "Is the restaurant open air?",
        "Do restaurants deliver on Sundays?",
        "Are the tennis courts open on Sundays?",
        "Is the job still open?",
        "Is the museum worth visiting?",
        "What should I wear to an open house?",
        "Does the bank charge a fee for wire transfers?",
        "Is the library a good place to study?",
    ]

    def test_not_an_hours_ask(self):
        for msg in self.NOT_HOURS:
            self.assertNotEqual(Bot(0).respond(msg).module, "usual_hours", msg)

    def test_a_general_ask_with_no_answer_keeps_the_pointer_as_a_backstop(self):
        # Not live, but nothing else answers: the pointer still beats the ask-for-details reply.
        c = Bot(0).respond("Are the tennis courts open on Sundays?")
        self.assertEqual(c.module, "live")
        self.assertLess(c.score, 0.3)


class CueTest(unittest.TestCase):
    def test_general_cues(self):
        for s in ("are banks usually open on saturdays", "what is the longest running show on broadway",
                  "what time does the sun set in the winter", "is the museum open on mondays",
                  "what channel is the super bowl usually on", "are most stores open on holidays",
                  "what is the best movie of all time", "has it ever snowed in miami"):
            self.assertTrue(general(s), s)

    def test_here_and_now_cues_win(self):
        for s in ("are banks usually open on saturdays near me", "is the museum still open on mondays",
                  "what time does the sun set this winter", "is the store open on sundays right now",
                  "is the local post office usually open on saturdays"):
            self.assertFalse(general(s), s)

    def test_here_and_now_is_about_time_not_place(self):
        self.assertTrue(here_and_now("is the bank open today"))
        self.assertTrue(here_and_now("is the bank still open"))
        self.assertFalse(here_and_now("is the bank near me open on saturdays"))

    def test_live_shape_covers_general_asks(self):
        t = make_turn("Is the post office open on Sundays?")
        self.assertFalse(is_live(t))
        self.assertTrue(live_shape(t))


class TableTest(unittest.TestCase):
    def test_rows_have_hours_and_check(self):
        for p in hours.PLACES:
            self.assertIn("us", p, p["id"])
            for region, row in p.items():
                if isinstance(row, dict):
                    self.assertIn("hours", row, (p["id"], region))
                    self.assertIn("check", row if region == "us" else p["us"], (p["id"], region))

    def test_named_places_have_text_and_check(self):
        for p in hours.NAMED:
            self.assertTrue(p["text"] and p["check"], p["id"])
            self.assertLessEqual(len(p["text"]) + len(p["check"]), 400, p["id"])

    def test_ids_are_unique(self):
        ids = [p["id"] for p in hours.PLACES + hours.NAMED]
        self.assertEqual(len(ids), len(set(ids)))

    def test_no_dated_words(self):
        for p in hours.PLACES + hours.NAMED:
            for v in [p.get("text", ""), p.get("check", "")] + [t for r in p.values() if isinstance(r, dict)
                                                                for t in r.values()]:
                for word in ("2024", "2025", "2026", "this year"):
                    self.assertNotIn(word, v, p["id"])


if __name__ == "__main__":
    unittest.main()
