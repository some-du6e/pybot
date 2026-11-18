"""Community asks with a place cue get a general answer, not the live pointer (task #847).

How-it-works and what-kinds asks about local things ("How do local parades get organized?") are
general; a here-and-now cue or a search near the user keeps an ask live. Every message is invented
for the test."""

import unittest

from pybot import Bot
from pybot.core.bot import warm
from pybot.understanding.live import is_live, live_shape
from pybot.understanding.normalize import make_turn


def reply(msg):
    return Bot(seed=0).respond(msg)


class LiveScopeTest(unittest.TestCase):
    def test_how_it_works_asks_are_general(self):
        for msg in ("How do local farmers markets get started?",
                    "What types of programs do local rec centers run?",
                    "How can we organize a talent show in our town?",
                    "Who usually runs the local food pantry?"):
            t = make_turn(msg)
            self.assertFalse(is_live(t), msg)
            self.assertTrue(live_shape(t), msg)   # the pointer is still a backstop

    def test_listings_stay_live(self):
        for msg in ("Are there any community events near me this Saturday?",
                    "What kinds of food trucks are nearby right now?",
                    "How do I find out about local concerts this weekend?"):
            self.assertTrue(is_live(make_turn(msg)), msg)


class CommunityAnswersTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        warm()

    def test_entries_answer_their_asks(self):
        cases = {
            "We'd love to host a block party on our cul-de-sac. How do we get started?": "community.events.block_party",
            "What sort of events do small towns usually hold during the year?": "community.events.kinds",
            "Why do towns bother putting on community festivals?": "community.events.why_they_matter",
            "Any tips on spreading the word about our neighborhood craft fair?": "community.events.promote",
            "Can anyone speak at a city council meeting, and what goes on there?": "community.government.town_meeting",
            "How long do mayors serve, and how do they get elected?": "community.government.local_elections",
            "What do recreation centers offer for families?": "community.services.community_center",
            "What are the downsides of living in the countryside?": "community.types.rural_pros_cons",
            "Our block wants to set up a neighborhood watch. Where do we begin?": "community.neighbors.watch_group",
        }
        for msg, entry in cases.items():
            self.assertEqual(reply(msg).note, entry, msg)

    def test_local_parade_ask_is_not_the_listing_pointer(self):
        c = reply("Who usually plans the local summer parade, and how does it get organized?")
        self.assertEqual(c.note, "community.events.parade_organizing")

    def test_near_misses_keep_their_own_answers(self):
        for msg in ("What should I wear to a block party?",
                    "Where can I watch the parade downtown today?",
                    "How do I promote my bakery on Instagram?"):
            self.assertFalse((reply(msg).note or "").startswith("community."), msg)


if __name__ == "__main__":
    unittest.main()
