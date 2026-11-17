"""Live gate for team, award and contest asks (understanding/live_sports.py, live/events.py): who a
team plays next, how a team did, who won an award or a TV contest and who is in a final are live,
with the need for their own domain; picks ("What should I play next?") and asks about the user's
own people, pets and plants ("How are the kids doing?") are not."""

import unittest

from pybot import Bot
from pybot.core import registry, router
from pybot.core.bot import warm
from pybot.modules.trends import trend_kind
from pybot.understanding.live import is_live
from pybot.understanding.normalize import make_turn


def _live_module():
    warm()
    return [m for m in registry.modules() if m.name == "live"][0]


def need_id(msg):
    n = _live_module().need(make_turn(msg))
    return n.id if n else None


class TeamAsksTest(unittest.TestCase):
    LIVE = [
        ("Who do the Lakers play next?", "events.sports"),
        ("When do the Chiefs play next?", "events.sports"),
        ("I love the Packers. When do they play next?", "events.sports"),
        ("Who are the Celtics playing next week?", "events.sports"),
        ("What team do the Bengals face next?", "events.sports"),
        ("How did the Yankees do last night?", "events.scores"),
        ("How are the Dodgers doing this season?", "events.scores"),
        ("How did the Wildcats do in their game?", "events.scores"),
        ("How are the Twins doing this year?", "events.scores"),
        ("how are the red sox doing", "events.scores"),
        ("How did the Bobcats do last night?", "events.scores"),
        ("How're the Mariners doin'?", "events.scores"),
        ("How did the Vikings do against the Bears?", "events.scores"),
    ]
    NOT_LIVE = [
        "What game should I play next?",
        "I just beat Elden Ring. What should I play next?",
        "I like exploration games. What would you play next?",
        "What should I play next on Switch?",
        "What board game should we play next?",
        "Which song should I learn to play next on guitar?",
        "When can I play next after an ankle sprain?",
        "How are the kids doing at school these days?",
        "How are the twins doing?",
        "How did the tomatoes do this season?",
        "How are the new puppies doing?",
        "How did the kids do in their soccer game?",
        "How are the students doing in the new class?",
        "How are the chickens doing in this cold weather?",
        # how something was done, not how a team fared
        "How did the Romans do math?",
        "How did the Vikings do it?",
        "How did the Egyptians do mummification?",
    ]

    def test_live_with_their_need(self):
        for msg, need in self.LIVE:
            self.assertTrue(is_live(make_turn(msg)), msg)
            self.assertEqual(need_id(msg), need, msg)

    def test_routed_to_the_live_module(self):
        live = _live_module()
        for msg, _ in self.LIVE:
            self.assertIn(live, router.modules_for(make_turn(msg)), msg)

    def test_picks_and_own_people_are_not_live(self):
        for msg in self.NOT_LIVE:
            self.assertFalse(is_live(make_turn(msg)), msg)
            reply = Bot(seed=0).respond(msg)
            self.assertNotEqual(reply.module, "live", msg)
            self.assertNotIn("live scores", reply.text, msg)


class AwardsContestsFinalsTest(unittest.TestCase):
    LIVE = [
        ("Who won the Oscar for best actor this year?", "events.awards"),
        ("I'm interested in the Emmys. Who won best drama this year?", "events.awards"),
        ("Who's nominated for best picture this year?", "events.awards"),
        ("Who won the Nobel Peace Prize this year?", "events.awards"),
        ("Who won The Voice this season?", "events.tv_contest"),
        ("Who got voted off Dancing with the Stars last night?", "events.tv_contest"),
        ("Who won Eurovision this year?", "events.tv_contest"),
        ("Who's playing in the Super Bowl this year?", "events.matchup"),
        ("I'm a fan of the NBA. Who's playing in the finals this year?", "events.matchup"),
        ("Who made it to the Stanley Cup final this year?", "events.matchup"),
        ("Who will be in the World Series?", "events.matchup"),
        ("Who won the Lakers game last night?", "events.scores"),
        ("When is their new album coming out?", "events.release"),
        ("I'm a big fan of Taylor Swift. When is her next album coming out?", "events.release"),
    ]
    NOT_LIVE = [
        "Who played in the first Super Bowl?",
        "Who played in the 1986 World Series?",
        "I'm interested in the Oscars. How are winners chosen?",
        "My son made the finals of his chess tournament. Any tips?",
    ]

    def test_live_with_their_need(self):
        live = _live_module()
        for msg, need in self.LIVE:
            self.assertTrue(is_live(make_turn(msg)), msg)
            self.assertEqual(need_id(msg), need, msg)
            self.assertIn(live, router.modules_for(make_turn(msg)), msg)

    def test_history_and_advice_are_not_live(self):
        for msg in self.NOT_LIVE:
            self.assertFalse(is_live(make_turn(msg)), msg)

    def test_no_sports_or_concert_reply_for_awards_and_finals(self):
        for msg in ("Who won best picture at the Oscars this year?", "Who won Survivor last night?"):
            self.assertNotIn("live scores", Bot(seed=0).respond(msg).text, msg)
        self.assertNotIn("tour dates", Bot(seed=0).respond("Who's playing in the World Series this year?").text)


class SportsVariantsTest(unittest.TestCase):
    """Wordings of the pool's sports asks with an extra word in the middle, or a score next to a
    schedule word, keep their need."""

    LIVE = [
        ("I'm a big fan of the local basketball team. Do you know when their next home game is?", "events.sports"),
        ("When is their next away game?", "events.sports"),
        ("I'm a big fan of baseball. Who's leading the league this year?", "events.scores"),
        ("Which team is in first place in the NFC?", "events.scores"),
        ("Who's top of the Premier League?", "events.scores"),
        ("I'm a cricket fan. What's the score of the match today?", "events.scores"),
        ("I'm interested in boxing. When is the next big fight?", "events.fight_schedule"),
        ("When is the next UFC event?", "events.fight_schedule"),
        ("I'm looking for a sports bar to watch the game tonight. Any suggestions?", "places.bar"),
        ("I'm thinking of going skiing this weekend. How much snow is on the slopes?", "weather.ski"),
        ("What are the conditions on the slopes this weekend?", "weather.ski"),
    ]
    NOT_LIVE = [
        "How much snow is there in Antarctica?",
        "My next fight with my brother is coming. Any advice?",
        # the user's own game or fight, with an advice ask
        "How do I prepare for my next fight?",
        "How do I calm my nerves before my next game?",
        "What should I eat before my next match?",
        "How can we win our next big game?",
    ]

    def test_own_next_game_schedule_is_live(self):
        self.assertEqual(need_id("When is my next game?"), "events.sports")
        self.assertEqual(need_id("When is my next bus?"), "transit.next")

    def test_live_with_their_need(self):
        live = _live_module()
        for msg, need in self.LIVE:
            self.assertEqual(need_id(msg), need, msg)
            self.assertIn(live, router.modules_for(make_turn(msg)), msg)

    def test_not_live(self):
        for msg in self.NOT_LIVE:
            self.assertFalse(is_live(make_turn(msg)), msg)


class HowAreTheyDoingTrendTest(unittest.TestCase):
    def test_wellbeing_is_not_a_trend_ask(self):
        for msg in ("How are the kids doing at school these days?", "How are your kids doing these days?",
                    "How are people doing these days?"):
            self.assertIsNone(trend_kind(make_turn(msg)), msg)

    def test_what_kids_are_doing_still_is(self):
        self.assertEqual(trend_kind(make_turn("What are kids doing for fun these days?")), "list")


if __name__ == "__main__":
    unittest.main()
