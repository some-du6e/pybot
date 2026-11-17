"""Live and local asks beyond the first tables: places to go and play, local services, pets,
childcare, outages, closings and strikes, and more weather. Messages here are invented, in the
many ways people ask; none come from the eval sets."""

import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.bot import warm
from pybot.understanding.live import is_live
from pybot.understanding.normalize import make_turn


def _module():
    warm()
    return [m for m in registry.modules() if m.name == "live"][0]


def need_id(msg):
    n = _module().need(make_turn(msg))
    return n.id if n else None


class LocalNeedsTest(unittest.TestCase):
    CASES = [
        # weather
        ("What's the high today?", "weather.temperature"),
        ("What's tomorrow's low going to be?", "weather.temperature"),
        ("Will it be warm enough for the beach on Saturday?", "weather.temperature"),
        ("Is it supposed to get colder this week?", "weather.temperature"),
        ("Should I bring an umbrella to work?", "weather.rain"),
        ("Is there a heat wave coming?", "weather.heat"),
        ("Any heat advisories for today?", "weather.heat"),
        ("How much snow are we supposed to get?", "weather.snow"),
        ("What time does it get dark tonight?", "weather.sun"),
        ("Is there going to be a frost tonight? My tomatoes are still out.", "weather.frost"),
        ("Is it going to be humid today?", "weather.humidity"),
        ("What's the humidity like today?", "weather.humidity"),
        ("Will the sky be clear tonight? I want to take my telescope out.", "weather.sky"),
        ("Is it going to be cloudy tonight for the meteor shower?", "weather.sky"),
        ("Can I see the northern lights tonight?", "weather.aurora"),
        # getting around
        ("Is there a train strike today?", "transit.strike"),
        ("Are the bus drivers on strike tomorrow?", "transit.strike"),
        ("How long will it take me to drive to the airport right now?", "transit.travel_time"),
        ("Is the bridge open?", "transit.roads"),
        ("Is the tunnel closed tonight?", "transit.roads"),
        ("Where's the nearest EV charging station?", "places.ev_charging"),
        ("Is there a Tesla supercharger near me?", "places.ev_charging"),
        # fun and nights out
        ("Are there any escape rooms near me?", "places.escape_room"),
        ("Where's a good bowling alley near me?", "places.bowling"),
        ("Is there a trampoline park nearby? My kids have energy to burn.", "places.fun"),
        ("Any good mini golf courses around here?", "places.fun"),
        ("Where can I go ice skating in my area?", "places.fun"),
        ("Is there a karaoke bar near me?", "places.karaoke"),
        ("Any jazz bars around here?", "places.live_music"),
        ("Where can I hear live music tonight in my town?", "places.live_music"),
        ("Any good bars near me?", "places.nightlife"),
        ("Are there any breweries in my area?", "places.nightlife"),
        ("Are there any good pubs around here for watching the football?", "places.bar_game"),
        ("Are there any good comedy shows in town tonight?", "events.comedy"),
        ("Is there any stand-up comedy happening this weekend?", "events.comedy"),
        ("Are there any open mic nights near me?", "events.open_mic"),
        ("Is there a trivia night at any bars nearby?", "events.trivia"),
        ("Are there any pub quizzes in my neighborhood?", "events.trivia"),
        ("Are there any networking events this week?", "events.networking"),
        ("Are there any free museum days this month?", "events.museum"),
        ("What exhibits are on at the museum this weekend?", "events.museum"),
        ("Is there a zoo near me?", "events.zoo"),
        ("Is there a farmers market this Saturday?", "events.markets"),
        # sport
        ("Are there any tennis courts nearby?", "places.courts"),
        ("Where can I play pickleball near me?", "places.courts"),
        ("Where can I play pickup basketball near me?", "places.pickup"),
        ("Where's the closest swimming pool?", "places.pool"),
        ("Is there a public pool in my town with lap swim?", "places.pool"),
        ("Is there a golf course nearby?", "places.golf"),
        ("Are there any driving ranges close by?", "places.golf"),
        ("Are there any adult soccer leagues in my area?", "places.leagues"),
        ("I'd like to join a rec volleyball league. Any in my city?", "places.leagues"),
        ("Are there any 5K races this weekend?", "events.races"),
        ("Are there any half marathons in my area?", "events.races"),
        # pets
        ("Where is the nearest dog park?", "places.dog_park"),
        ("Are there any dog-friendly cafes in my area?", "places.pet_friendly"),
        ("Are there any puppy training classes near me?", "places.pet_training"),
        ("Do you know a good dog groomer near me?", "places.pet_care"),
        ("I'm going away for a week. Are there any good kennels in my area?", "places.pet_care"),
        ("Is there an emergency vet open now?", "places.vet_emergency"),
        ("Where's the closest 24-hour animal hospital?", "places.vet_emergency"),
        ("Are there any animal shelters near me?", "places.shelter"),
        # family and community
        ("Where can I find a good daycare near me?", "places.childcare"),
        ("Are there any babysitters in my neighborhood?", "places.childcare"),
        ("Are there any summer camps in my area for a 10 year old?", "places.camps"),
        ("Where's the nearest library?", "places.library"),
        ("Is there a story time for toddlers near me?", "places.library"),
        ("Where can I find a community garden near me?", "places.community_garden"),
        # errands and services
        ("Where can I get my phone screen fixed near me?", "places.repair_tech"),
        ("Is there a laptop repair shop nearby?", "places.repair_tech"),
        ("Is there a good tailor near me? My suit needs taking in.", "places.repair_other"),
        ("Where can I get a passport photo taken nearby?", "places.passport_photo"),
        ("Where's the nearest DMV?", "places.dmv"),
        ("Where's the closest post office?", "places.post_office"),
        ("Is there an ATM close by?", "places.atm"),
        ("Are there any good thrift stores near me?", "places.secondhand"),
        ("Any garage sales in my neighborhood this weekend?", "places.secondhand"),
        ("What hotels are available near the airport tonight?", "places.hotels"),
        ("Where can I get brunch around here?", "places.food"),
        ("What's the price of eggs right now?", "shop.grocery_prices"),
        # work and health
        ("Are there any job openings near me?", "places.jobs"),
        ("Who's hiring in my town?", "places.jobs"),
        ("Are there any coworking spaces in my area?", "places.coworking"),
        ("Where's the nearest urgent care?", "places.urgent_care"),
        # outages and closings
        ("Is there a power outage in my area?", "outage.power"),
        ("Is the power out right now?", "outage.power"),
        ("Is YouTube down right now?", "outage.service"),
        ("Is there an outage with Verizon today?", "outage.service"),
        ("Is the internet down in my neighborhood?", "outage.service"),
        ("Is school closed tomorrow because of the snow?", "outage.school"),
        ("Will tomorrow be a snow day?", "outage.school"),
        ("Are there any school delays this morning?", "outage.school"),
        ("I'm worried about the snow tomorrow. Will schools be closed?", "outage.school"),
        ("The power just went out. When will it come back on?", "outage.power"),
        ("Our lights keep going out tonight. Is there an outage nearby?", "outage.power"),
        # the dataset's shape: some context, then the ask
        ("I'm planning a road trip tomorrow. How are the roads looking?", "transit.roads"),
        ("I'm new to the city and I want to explore. What's the best way to get around downtown?", "transit.around_town"),
        ("I want to take my kids somewhere fun this weekend. Any ideas near me?", "events.general"),
        ("I'm thinking about getting a puppy. Are there any dog shelters in my area?", "places.shelter"),
        ("I'm planning to see a movie tonight. What's playing at the theater?", "events.movies"),
        ("I'm a big tennis fan. When is the next big tournament on TV?", "events.tv_game"),
        ("My phone screen cracked. Where can I get it fixed today?", "places.repair_tech"),
        ("My laptop just died. Is there anywhere near me that can fix it?", "places.repair_tech"),
    ]

    def test_live_asks_get_their_need(self):
        for msg, want in self.CASES:
            self.assertTrue(is_live(make_turn(msg)), msg)
            self.assertEqual(need_id(msg), want, msg)

    def test_live_reply_wins(self):
        for msg, want in self.CASES:
            c = Bot(0).respond(msg)
            self.assertEqual((c.module, c.note), ("live", want), msg)


class LocalNearMissTest(unittest.TestCase):
    """How-to, concept, climate and trip asks, and the user's own events, are not live."""

    NOT_LIVE = [
        "What time zone is Tokyo in?",
        "How does weather forecasting work?",
        "What is humidity?",
        "What is the humidity like in Singapore?",
        "What causes the northern lights?",
        "What's the best time of year to see the northern lights in Iceland?",
        "Is it supposed to be this hard to learn guitar?",
        "Can I freeze cooked rice today?",
        "How do I prepare for a power outage?",
        "What causes power outages?",
        "Why does my wifi keep dropping?",
        "How do I check if my internet is down?",
        "Is it normal to feel nervous before my 5k tomorrow?",
        "I'm running my first marathon this weekend. Any tips?",
        "I'm hosting a trivia night tomorrow, any question ideas?",
        "Any tips for my first open mic night tomorrow?",
        "Which museum should I visit today in Paris?",
        "What's the most famous museum in the world?",
        "How do I train for a 5K?",
        "How do I improve my bowling score?",
        "What's the best way to clean a swimming pool?",
        "How often should I take my dog to the groomer?",
        "How do I find a good babysitter?",
        "What should I look for in a daycare?",
        "How do I write a good resume for a job?",
        "What's a coworking space?",
        "How long does it take to drive from LA to San Francisco?",
        "What's the difference between a pub and a bar?",
        "What are the rules of pickleball?",
        "I'm going to a comedy show tonight. What should I wear?",
        "We're going to the zoo tomorrow. What animals should we look for?",
        "I'm taking my kids to the aquarium this weekend. Any tips?",
        "How do I keep my plants safe from frost?",
        "Why is it so humid today?",
        "How do I stay cool during a heat wave?",
        "What should I do during a power outage?",
        "Why is it getting dark so early?",
        "Why are school closures bad for kids?",
        "I'm going camping this weekend. What should I bring?",
        "What is the high jump?",
        "Why does the power go out during storms?",
        "What's the best way to get around Paris?",
        "I'm going to Rome next month. What's the best way of getting around?",
        "Why does my wifi keep cutting out?",
    ]

    def test_not_live(self):
        for msg in self.NOT_LIVE:
            self.assertFalse(is_live(make_turn(msg)), msg)
            self.assertNotEqual(Bot(0).respond(msg).module, "live", msg)

    def test_bars_for_the_game_keep_the_sports_bar_tip(self):
        self.assertEqual(need_id("Do you know any good sports bars near me?"), "places.bar")
        self.assertEqual(need_id("Any bars near me showing the game tonight?"), "places.bar_game")

    def test_hours_asks_stay_with_opening_hours(self):
        self.assertEqual(need_id("What time does the bowling alley near me open?"), "shop.hours")
        self.assertEqual(need_id("Is the library near me open on Sunday?"), "shop.hours")


class LiveTablesTest(unittest.TestCase):
    """Every table in pybot/live/: short, undated answers, clean patterns, unique ids."""

    def _needs(self):
        return [n for mod in registry.data_modules("pybot.live") for n in getattr(mod, "NEEDS", ())]

    def test_answers_are_short_and_undated(self):
        for n in self._needs():
            if n["id"].startswith("shop.offer_"):
                continue  # store_policy.py has its own limits
            for a in n["answers"]:
                self.assertLessEqual(len(a), 330, n["id"])
                self.assertGreaterEqual(len(a), 120, n["id"])
                for word in ("2024", "2025", "2026", "2027", "this year"):
                    self.assertNotIn(word, a, n["id"])

    def test_no_pattern_ends_in_a_space(self):
        for n in self._needs():
            groups = [n["any"], n.get("not", ())] + list(n.get("also", ()))
            for p in (p for g in groups for p in g):
                self.assertFalse(p.endswith(" "), (n["id"], p))

    def test_ids_are_unique(self):
        ids = [n["id"] for n in self._needs()]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
