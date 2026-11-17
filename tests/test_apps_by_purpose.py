"""Apps by purpose (pybot/knowledge/technology/apps*.py): invented "is there a good app for X?" asks
from every area reach the entry for their purpose, and near misses (app trouble, making media,
look-alike words such as a BBQ smoker, a power plant or a TV remote) stay out."""

import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.types import Context
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _apps_only():
    """A knowledge module that sees only the technology entries, so routing is checked without
    depending on what other modules answer."""
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [e for e in real() if str(e.get("id", "")).startswith("technology.")]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_TECH = _apps_only()


def route(msg):
    found = _TECH.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("Which podcast app do you recommend for Android?", "podcasts"),
    ("What's the best app to listen to podcasts on my commute?", "podcasts"),
    ("Which streaming service should I get for movies?", "video_streaming"),
    ("Can you recommend an app for watching TV series?", "video_streaming"),
    ("Is there a news app that is not biased?", "news"),
    ("What websites do you recommend for keeping up with the news?", "news"),
    ("Is there an app for streaming local radio stations?", "radio"),
    ("Is there an app that can recognize a song from humming?", "song_id"),
    ("What's a good metronome app for practicing piano?", "tuner"),
    ("Can you suggest a free tuner app for my ukulele?", "tuner"),
    ("Where can I get photos printed from my phone? Any good apps?", "photo_prints"),
    ("What's a good website for making a photo book?", "photo_prints"),
    ("What app should I use to learn digital art?", "drawing"),
    ("What's the best website to play chess online?", "chess"),
    ("Which app is best for running a fantasy football league with friends?", "fantasy_sports"),
    ("What's a good app to keep track of my cat's vet visits?", "pets"),
    ("Are there apps that teach puppy tricks?", "pets"),
    ("Is there an app to help find my lost dog?", "pets"),
    ("What app do you recommend for tracking my newborn's feedings?", "baby_tracker"),
    ("Is there an app that helps log breastfeeding and diapers?", "baby_tracker"),
    ("We're expecting our first child. Which pregnancy app is the best?", "pregnancy"),
    ("What's the best website for finding a reliable nanny?", "babysitters"),
    ("Is there a shared calendar app for our family?", "family_organizer"),
    ("Is there an app to share my location with my family?", "location_sharing"),
    ("Can you recommend an app for splitting chores with my roommates?", "chores"),
    ("Is there an app where I can plan my kitchen remodel?", "home_design"),
    ("Which app lets me try paint colors on my bedroom walls?", "home_design"),
    ("What app can tell me what kind of tree this is?", "plants"),
    ("Is there an app that reminds me to water my houseplants?", "plants"),
    ("Any good apps for planning a vegetable garden?", "plants"),
    ("We just got engaged! What's the best app for wedding planning?", "wedding"),
    ("Which app is best for tracking ovulation?", "period_tracker"),
    ("What's the best app for tracking my menstrual cycle while trying to get pregnant?", "period_tracker"),
    ("My dad keeps forgetting his pills. Is there an app for that?", "medication"),
    ("Are there any good therapy apps?", "mental_health"),
    ("Can an app really help me stop vaping?", "quit_smoking"),
    ("What's a good app for 16:8 fasting?", "fasting"),
    ("Is there an app that tracks how much water I drink?", "water_reminders"),
    ("Can you recommend an app with rain sounds for sleeping?", "sleep_sounds"),
    ("What app can help me build better habits?", "habit_tracker"),
    ("Is there a good gratitude journal app?", "journaling"),
    ("Which app is good for making flashcards?", "study"),
    ("Are there any websites that help kids with math homework?", "homework"),
    ("How can I learn touch typing? Any free websites?", "typing"),
    ("Is there an app that blocks distracting websites while I work?", "focus"),
    ("What's the best tool for tracking billable hours?", "time_tracking"),
    ("Is there an app that identifies birds by their song?", "birds"),
    ("What app can I use to find constellations?", "stargazing"),
    ("Any good apps for finding campgrounds?", "trails_camping"),
    ("What's the best app for hiking with offline maps?", "trails_camping"),
    ("Is there an app to pay for street parking?", "parking"),
    ("What app shows real-time bus arrivals?", "public_transit"),
    ("Which ride sharing app is cheapest?", "rides"),
    ("Can you recommend a translator app that works offline?", "translation"),
    ("Which food delivery app has the lowest fees?", "food_delivery"),
    ("Where can I sell my old furniture online? Any good apps?", "secondhand"),
    ("Is there an app that helps me organize my closet?", "outfits"),
    ("Are there any apps that teach beginners how to cook?", "recipes"),
    ("What are some good apps for training my dog?", "pets"),
    ("Which app is best for booking cinema tickets?", "movie_tickets"),
    ("Is there an app that helps me find new artists I might like?", "music_discovery"),
    ("What's a good app to practice singing in tune?", "singing"),
    ("Which karaoke app is best for a party with friends?", "singing"),
    ("Are meal kit subscriptions worth it? Which companies are good?", "meal_kits"),
    ("What's a good website for hiring a plumber?", "home_services"),
    ("We're moving to Denver. What are the best websites for apartment hunting?", "home_search"),
    ("My ex and I share custody. Is there an app to help us communicate?", "co_parenting"),
    ("Are there any websites for meeting new people with similar hobbies?", "making_friends"),
    ("Is there a car sharing app that rents by the hour?", "car_sharing"),
    ("Which app is best for tracking tornado warnings?", "weather_alerts"),
    ("Can you recommend a good fishing app for finding spots?", "fishing"),
    ("Is there an app that gives golf course distances?", "golf"),
    ("What app should I use to organize our kids' basketball league?", "team_management"),
    ("What's a good website for finding a pediatrician?", "doctor_finder"),
]

# (message, an entry it must not reach; "" means no technology.apps entry at all)
MISSES = [
    ("My podcast app keeps crashing when I download episodes.", ""),
    ("What equipment do I need to start a podcast? Any apps for recording?", "technology.apps.podcasts"),
    ("Is there an app to control my TV with my phone?", "technology.apps.video_streaming"),
    ("Is there an app that shows the weather radar?", "technology.apps.video_streaming"),
    ("Is there an app to order flowers for my mom's birthday?", "technology.apps.plants"),
    ("Can you recommend a good baby name app?", "technology.apps.baby_tracker"),
    ("Is there an app that helps me practice Spanish vocabulary?", "technology.apps.study"),
    ("What's the best app for tracking my runs?", "technology.apps.trails_camping"),
    ("My dog is always pulling on the leash. How do I train him?", "technology.apps.pets"),
    ("Can you suggest an app for my smoker grill?", "technology.apps.quit_smoking"),
    ("Is there an app that shows the air quality from wildfire smoke?", "technology.apps.quit_smoking"),
    ("What's the best app for keeping track of my spending habits?", "technology.apps.habit_tracker"),
    ("What's a good app for scanning documents?", "technology.apps.photo_prints"),
    ("My printer won't print photos properly.", "technology.apps.photo_prints"),
    ("Which app is best for ordering groceries?", "technology.apps.food_delivery"),
    ("I want to become a DoorDash driver. Is it worth it?", "technology.apps.food_delivery"),
    ("What's the best website for selling my car?", "technology.apps.secondhand"),
    ("Which streaming service has the best live sports?", "technology.apps.video_streaming"),
    ("I need noise cancelling headphones for sleeping. Any recommendations?", "technology.apps.sleep_sounds"),
    ("Can you recommend an app to help me study for my driving test?", "technology.apps.study"),
    ("What app should I use to block my kids from certain websites?", "technology.apps.focus"),
    ("I want to become a nanny. Which websites list jobs?", "technology.apps.babysitters"),
    ("What's the best app for learning to parallel park?", "technology.apps.parking"),
    ("Our family is planning a trip to Disney World. Any apps that help?", "technology.apps.family_organizer"),
    ("Is there an app to help me design a logo for my business?", "technology.apps.home_design"),
    ("Is there a good app for a home workout plan?", "technology.apps.home_design"),
    ("I just got some good news at work! Is there an app to plan a party?", "technology.apps.news"),
    ("What's the best way to drink more water?", "technology.apps.water_reminders"),
    ("Is it safe to use a period tracking app?", "technology.apps.period_tracker"),
    ("What are some good fantasy books to read?", "technology.apps.fantasy_sports"),
    ("Is there an app to learn the stars of famous movies?", "technology.apps.stargazing"),
    ("What are the best apps for learning to play guitar?", "technology.apps.tuner"),
    ("What are the best apps for learning to play guitar?", "technology.apps.music_discovery"),
    ("Is there an app to sell my old concert tickets?", "technology.apps.movie_tickets"),
    ("Is there an app that can record my singing?", "technology.apps.singing"),
    ("How do I fix a leaky faucet myself? Any good videos or apps?", "technology.apps.home_services"),
    ("Is there an app to help me decorate my new apartment?", "technology.apps.home_search"),
    ("Is there an app where I can see a doctor online?", "technology.apps.doctor_finder"),
    ("What's a good app for my fish tank's water quality?", "technology.apps.fishing"),
    ("Where can I play mini golf with my kids? Any apps?", "technology.apps.golf"),
    ("What's a good app for managing my remote team's projects?", "technology.apps.team_management"),
    ("Is there an app that lets me watch my son's soccer games live?", "technology.apps.team_management"),
    ("I'm looking for a good dating app to meet people.", "technology.apps.making_friends"),
    ("Is there an app for carpooling to work?", "technology.apps.car_sharing"),
    ("What's a good app for taking photos of lightning storms?", "technology.apps.weather_alerts"),
]


class AppsByPurposeTest(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(route(msg)[0], "technology.apps." + want)

    def test_near_misses_stay_out(self):
        for msg, banned in MISSES:
            with self.subTest(msg=msg):
                note = route(msg)[0]
                if banned:
                    self.assertNotEqual(note, banned)
                else:
                    self.assertFalse(note.startswith("technology.apps."), note)

    def test_existence_asks_open_with_yes(self):
        self.assertTrue(route("Is there an app that names plants from a photo?")[1].startswith("Yes, "))
        self.assertTrue(route("Are there any apps for finding parking downtown?")[1].startswith("Yes, "))
        self.assertFalse(route("What are some popular podcast apps?")[1].startswith("Yes"))

    def test_answer_follows_the_purpose(self):
        self.assertIn("Petfinder and Adopt-a-Pet", route("Any good websites for adopting a rescue dog?")[1])
        self.assertIn("Dogo", route("What app should I use to potty train my puppy?")[1])
        # training lessons are for dogs: a cat owner gets the general picks
        self.assertIn("11pets", route("Is there an app for training my cat?")[1])
        self.assertIn("Recreation.gov", route("What's a good app for booking a campsite?")[1])
        self.assertIn("ColorSnap", route("Is there an app that lets me see paint colors on my walls?")[1])
        self.assertIn("ThredUp, Poshmark", route("Which apps are best for buying secondhand clothes?")[1])
        self.assertIn("Poshmark, Depop and Vinted", route("What app should I use to sell my old clothes?")[1])
        self.assertIn("Kitchen Stories", route("What's a good app for learning to cook?")[1])
        self.assertTrue(route("I'm pregnant! What's a good pregnancy app?")[1].startswith("Congratulations!"))

    def test_replies_are_short(self):
        for msg, _ in HITS:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(route(msg)[1]), 450)


class AppsInTheFullBotTest(unittest.TestCase):
    """Asks that other modules used to answer with the wrong thing (podcast titles for a podcast
    app, fitness apps for dog training, meditation apps for a baby tracker)."""

    def test_wrong_topic_fixed(self):
        cases = [
            ("I'm looking for a new podcast app. Any recommendations?", "technology.apps.podcasts"),
            ("What are some popular apps for streaming movies and TV shows?", "technology.apps.video_streaming"),
            ("What are some good apps for training my dog?", "technology.apps.pets"),
            ("Can you recommend a baby tracker app for feeding and sleep?", "technology.apps.baby_tracker"),
            ("What are some good habit tracker apps?", "technology.apps.habit_tracker"),
            ("What's the best app for public transportation?", "technology.apps.public_transit"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=0).respond(msg).note, want)


if __name__ == "__main__":
    unittest.main()
