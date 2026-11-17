import unittest

from pybot import Bot
from pybot.core import registry, router
from pybot.core.bot import warm
from pybot.live import events, places, shopping, transit, weather
from pybot.understanding.live import is_live
from pybot.understanding.normalize import make_turn


def _module():
    warm()
    return [m for m in registry.modules() if m.name == "live"][0]


def need_id(msg):
    n = _module().need(make_turn(msg))
    return n.id if n else None


class NeedsTest(unittest.TestCase):
    """Live asks get the need that says where to check."""

    CASES = [
        ("How's the weather looking for the weekend?", "weather.general"),
        ("What will the weather be like on Saturday?", "weather.general"),
        ("Do I need an umbrella today?", "weather.rain"),
        ("Will it rain during my picnic tomorrow?", "weather.rain"),
        ("Are we getting any snow on Sunday?", "weather.snow"),
        ("Is there a thunderstorm warning for tonight?", "weather.storm"),
        ("We want to take the kayak out tomorrow. Will it be windy?", "weather.wind_boating"),
        ("How cold is it going to get tonight?", "weather.temperature"),
        ("Should I wear a coat today?", "weather.wear"),
        ("What's the UV index today?", "weather.uv"),
        ("Is the pollen count high today?", "weather.pollen"),
        ("How's the air quality right now?", "weather.air"),
        ("What time is sunset today?", "weather.sun"),
        ("What time does the next train to Chicago leave?", "transit.next"),
        ("When is the last metro tonight?", "transit.next"),
        ("Are there any delays on the subway this morning?", "transit.delays"),
        ("Is my flight to Denver delayed?", "transit.flight_status"),
        ("How much does a tram ticket cost?", "transit.fare"),
        ("Is there a lot of traffic on the freeway right now?", "transit.traffic"),
        ("What's the quickest way to get downtown from the station?", "transit.route"),
        ("How much are flights to Rome next month?", "transit.flights"),
        ("How much is a taxi to the airport?", "transit.ride_price"),
        ("Where can I park near the stadium downtown?", "transit.parking"),
        ("Where's the cheapest gas near me?", "transit.gas"),
        ("Are there any bike paths in my town?", "transit.bike"),
        ("Does my city have any vanpool programs?", "transit.carpool"),
        ("What's going on in town this weekend?", "events.general"),
        ("Who's playing near me this weekend? I love live music.", "events.concerts"),
        ("Are there any online concerts coming up?", "events.virtual"),
        ("What films are showing at the cinema tonight?", "events.movies"),
        ("What shows are on Broadway right now?", "events.theater"),
        ("When do the Rangers play next? Is there a game this weekend?", "events.sports"),
        ("Is the title fight on regular TV?", "events.tv_fight"),
        ("What channel is the match on this weekend?", "events.tv_game"),
        ("Is Oppenheimer on Netflix yet?", "events.streaming"),
        ("When is my son's school concert this term? Any details?", "events.school"),
        ("Are there any dog adoption days coming up?", "events.adoption"),
        ("Is there a flea market in town this weekend?", "events.markets"),
        ("Are there any water parks near me?", "events.amusement"),
        ("Any deals on TVs this week?", "shop.sales"),
        ("Is the post office open today?", "shop.hours"),
        ("What time does Target close tonight?", "shop.hours"),
        ("Do you have these boots in a size 9?", "shop.stock"),
        ("I bought a lamp online. What's the store's return policy?", "shop.returns"),
        ("Do you ship internationally?", "shop.shipping"),
        ("Are there still tickets left for the playoff game?", "shop.tickets"),
        ("How much are tickets to the science museum?", "shop.admission"),
        ("Do you accept Apple Pay?", "shop.offer_payment"),
        ("Do you offer free samples?", "shop.offer"),
        ("What's the exchange rate from dollars to yen today?", "money.exchange"),
        ("What's Tesla's stock price today?", "money.stocks"),
        ("Is bitcoin up today?", "money.crypto"),
        ("What's the latest news?", "news.general"),
        ("Any good sushi places near me?", "places.food"),
        ("Is there a pub nearby that shows soccer?", "places.bar_game"),
        ("Are there any dog parks in my neighborhood?", "places.dog_park"),
        ("Is there a swimming pool near my house?", "places.pool"),
        ("Any running clubs in my area?", "places.groups"),
        ("Where can I volunteer near me on weekends?", "places.volunteer"),
        ("Can you recommend a pediatrician in my area?", "places.doctor"),
        ("Is there a good dog groomer nearby?", "places.pet_care"),
        ("Where's the closest hardware store?", "places.general"),
        ("When is trash pickup in my neighborhood?", "places.recycling"),
        ("Can you recommend an electrician in my area?", "places.trades"),
        ("Are there any youth soccer leagues in our area?", "places.school_teams"),
        ("Who won the Celtics game last night?", "events.scores"),
        ("How did the Packers do yesterday?", "events.scores"),
        ("When does the new season of The Bear come out?", "events.release"),
        ("Is the new Kendrick Lamar album out yet?", "events.release"),
        ("Who is headlining the festival this weekend?", "events.lineup"),
        ("What's on TV tonight?", "events.tv_listings"),
        ("Where is my package? It was due yesterday.", "shop.order"),
        ("How long is the wait for rides at Disneyland today?", "places.busy_park"),
        ("How busy is the post office right now?", "places.busy"),
        # "Can you book me a hotel/flight..." goes to modules/trip_booking.py (offers help, asks for dates)
        ("Can you make a reservation for a hotel room in Denver on Friday?", "book.hotel"),
        ("Could you reserve a table for four tonight?", "book.restaurant"),
        ("Could you make a booking for a flight to Austin?", "book.flight"),
        ("Can you schedule a haircut appointment for me?", "book.appointment"),
        ("Can you order me some flowers?", "book.general"),
        ("Is the bank still open?", "shop.hours"),
        ("What are the visiting hours at the nursing home?", "shop.hours"),
        ("Where can I watch the Rangers game tonight?", "events.tv_game"),
        ("Are there any pottery studios in my city that take walk-ins?", "places.classes"),
        ("My daughter wants to learn ballet. Are there any studios nearby?", "places.classes"),
        ("Where can I get a flu shot near me?", "places.vaccine"),
        ("How long is the wait at the urgent care right now?", "places.er_wait"),
        ("We're heading to the coast tomorrow. How's the surf looking?", "weather.surf"),
        ("What is the water temperature at the beach today?", "weather.water"),
        ("How much snow do the ski resorts have right now?", "weather.ski"),
        ("Where can I find a fishing report for the lake?", "weather.fishing"),
        ("Are the roads icy this morning?", "transit.roads"),
        ("Is there a parade in town today?", "events.parade"),
        ("Are there any career fairs coming up in my city?", "events.job_fairs"),
        ("My son wants to play hockey. Are there any tryouts coming up?", "events.signups"),
        ("Is my favorite singer touring this year?", "events.concerts"),
        ("I want to see a play this weekend. What's showing at the local theater?", "events.theater"),
        ("Is the community pool open yet?", "shop.hours"),
        ("We're having a picnic on Saturday. Will the weather be nice?", "weather.general"),
    ]

    def test_live_asks_get_their_need(self):
        for msg, want in self.CASES:
            self.assertTrue(is_live(make_turn(msg)), msg)
            self.assertEqual(need_id(msg), want, msg)

    def test_live_reply_wins(self):
        for msg, want in self.CASES:
            c = Bot(0).respond(msg)
            self.assertEqual((c.module, c.note), ("live", want), msg)

    def test_the_router_runs_the_module(self):
        for msg, _ in self.CASES:
            names = [m.name for m in router.modules_for(make_turn(msg))]
            self.assertIn("live", names, msg)


class NearMissTest(unittest.TestCase):
    """Not live: general knowledge, climate, tips with a date in them, trends, statements."""

    NOT_LIVE = [
        "How do storms form?",
        "How do weather forecasts work?",
        "What is an exchange rate?",
        "What's the best month to visit Lisbon?",
        "What's the weather like in Paris in May?",
        "What is the weather like in Norway in winter?",
        "Why does it rain more in the mountains?",
        "It's going to be freezing tomorrow. What should I wear?",
        "It's a lovely sunny day today. Any ideas for the afternoon?",
        "It's pouring with rain today. Any ideas to keep the kids busy?",
        "I'm cooking for my in-laws tonight. Any tips for a roast?",
        "Any tips for my sales presentation tomorrow?",
        "I'm going snowboarding this weekend, any tips?",
        "I'm nervous about my soccer game tomorrow. Any advice?",
        "I'm having trouble with what I read. Do you have any tips for focusing?",
        "My dog's upcoming surgery has me worried. What should I expect?",
        "What's a popular show right now?",
        "What are the most famous music festivals?",
        "How does the stock market work?",
        "How do airlines decide ticket prices?",
        "Why do concert ticket prices change so much?",
        "How do I get a refund for a cancelled flight?",
        "How do I open a bank account?",
        "How do I keep my dog calm during storms?",
        "Who won the Battle of Gettysburg?",
        "Who won the World Cup in 2014?",
        "Who won the first Nobel Peace Prize?",
        "What's the score of a perfect game in bowling?",
        "When did the first Star Wars movie come out?",
        "What is a good credit score?",
        "Will the weather be nice in Lisbon in October?",
        "What is the weather usually like in Seattle?",
        "Is it safe to surf in the winter?",
        # General asks: a habitual, seasonal or record cue and no here-and-now cue.
        "Is the post office open on Saturdays?",
        "Are banks usually open on Mondays?",
        "What time does the sun set in the winter?",
        "What's the longest running show on Broadway?",
        "What channel is the Super Bowl usually on?",
        "Is the stock market open on weekends?",
        "Are flights usually cheaper on Tuesdays?",
    ]

    def test_not_live(self):
        for msg in self.NOT_LIVE:
            self.assertFalse(is_live(make_turn(msg)), msg)
            self.assertIsNone(need_id(msg), msg)

    def test_live_without_a_need_stays_silent(self):
        # Live, but no table says where to check: the fallback's ask-for-details reply answers.
        msg = "What's the crime rate in my area?"
        self.assertTrue(is_live(make_turn(msg)))
        self.assertNotEqual(Bot(0).respond(msg).module, "live")

    def test_list_asks_with_a_local_cue_in_the_context_go_to_examples(self):
        # The famous ones are a list ask, even with a date in the message.
        msg = "I want to see some live music this summer. Do you know any famous festivals?"
        self.assertNotEqual(Bot(0).respond(msg).module, "live")


class TableTest(unittest.TestCase):
    def test_answers_are_short_and_dated_words_free(self):
        for mod in (events, places, shopping, transit, weather):
            for n in mod.NEEDS:
                for a in n["answers"]:
                    self.assertLessEqual(len(a), 330, n["id"])
                    self.assertGreaterEqual(len(a), 120, n["id"])
                    for word in ("2023", "2024", "2025", "2026", "this year"):
                        self.assertNotIn(word, a, n["id"])

    def test_no_pattern_ends_in_a_space(self):
        # Patterns are followed by a word-end lookahead, so a trailing space never matches.
        for mod in (events, places, shopping, transit, weather):
            for n in mod.NEEDS:
                groups = [n["any"], n.get("not", ())] + list(n.get("also", ()))
                for p in (p for g in groups for p in g):
                    self.assertFalse(p.endswith(" "), (n["id"], p))

    def test_ids_are_unique(self):
        ids = [n["id"] for mod in (events, places, shopping, transit, weather) for n in mod.NEEDS]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
