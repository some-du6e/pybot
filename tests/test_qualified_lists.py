"""Lists of a kind with a qualifier (pybot/knowledge/entertainment/qualified.py), film series watch order
(watch_order.py) and esports cells (pybot/knowledge/sports/events.py): invented asks and near misses."""

import unittest

from pybot import Bot

# (message, entry or cell the reply must come from, a word the reply must contain)
CASES = [
    ("Got any ideas for board games that grown-ups would enjoy?", "ent.qualified.board_games", "Wingspan"),
    ("We want a cooperative board game where we all play together. Any recommendations?", "ent.qualified.board_games",
     "Pandemic"),
    ("What's a quick board game we can play in 20 minutes?", "ent.qualified.board_games", "Sushi Go"),
    ("My little cousins are 5 and 6. Which board games are good for kids that age?", "ent.qualified.board_games",
     "Outfoxed"),
    ("I want a deep strategy board game for serious gamers. Suggestions?", "ent.qualified.board_games", "Brass"),
    ("Any good open world games for the PS5?", "ent.qualified.video_game_genres", "Elden Ring"),
    ("I like shooters. What are some popular FPS games?", "ent.qualified.video_game_genres", "Valorant"),
    ("Which indie games are worth playing?", "ent.qualified.video_game_genres", "Hades"),
    ("Can you suggest some good video games with a great story?", "ent.qualified.video_game_kinds", "Red Dead"),
    ("What are good racing games on Xbox?", "ent.qualified.video_game_kinds", "Forza"),
    ("Recommend some scary video games to play with the lights off.", "ent.qualified.video_game_kinds",
     "Resident Evil"),
    ("I'm after a TV series with short episodes for my lunch break. Ideas?", "ent.qualified.tv", "Abbott"),
    ("What are some great mini-series I can finish in a weekend?", "ent.qualified.tv", "Chernobyl"),
    ("Any good British TV shows to binge?", "ent.qualified.tv", "Fleabag"),
    ("Recommend a few good superhero movies.", "ent.qualified.films", "Dark Knight"),
    ("I love whodunits. Any good mystery movies?", "ent.qualified.films", "Knives Out"),
    ("What are some good animated films that adults will like too?", "ent.qualified.films", "Spirited Away"),
    ("Which movie franchises are the biggest?", "ent.qualified.films", "Marvel"),
    ("Name some big EDM festivals.", "ent.qualified.music_festivals", "Tomorrowland"),
    ("What are the best rock festivals?", "ent.qualified.music_festivals", "Download"),
    ("Which theme parks in Europe are worth visiting?", "ent.qualified.theme_parks", "Europa-Park"),
    ("Any good theme parks in Florida besides Disney?", "ent.qualified.theme_parks", "Universal"),
    ("What are some fun card games for two people?", "ent.qualified.card_games", "Cribbage"),
    ("What are some classic Broadway musicals?", "ent.qualified.musicals", "West Side Story"),
    ("Could you suggest a few podcasts about business and startups?", "ent.qualified.podcasts", "How I Built This"),
    ("My 8 year old loves podcasts. Any good ones for kids?", "ent.qualified.podcasts", "Wow in the World"),
    ("Which news podcasts are worth listening to every morning?", "ent.qualified.podcasts", "The Daily"),
    ("Any spooky podcasts for October?", "ent.qualified.podcasts", "Lore"),
    ("What are the best anime films?", "ent.qualified.anime", "Spirited Away"),
    ("I've never watched anime. What are some good ones for beginners?", "ent.qualified.anime", "Death Note"),
    ("Can you recommend a sports anime?", "ent.qualified.anime", "Haikyu"),
    ("Which streaming service is the cheapest?", "ent.qualified.streaming", "ad-supported"),
    ("Are there any free streaming services that are legal?", "ent.qualified.streaming", "Tubi"),
    ("Which streaming service is best for live sports?", "ent.qualified.streaming", "Peacock"),
    ("What are some good dating reality shows?", "ent.qualified.reality_tv", "Love Island"),
    ("Any fun outdoor games for a backyard party?", "ent.qualified.party_games", "cornhole"),
    ("We're having a virtual party on Zoom. Any good party games?", "ent.qualified.party_games", "Jackbox"),
    ("Who are some good cooking YouTubers?", "ent.qualified.youtube", "Babish"),
    ("What are some great natural history museums?", "ent.qualified.museums", "Field Museum"),
    ("Who are the most famous playwrights?", "ent.qualified.playwrights", "Shakespeare"),
    ("What are some good late night talk shows?", "ent.qualified.talk_shows", "Fallon"),
    ("What are some good free-to-play video games?", "ent.qualified.video_game_kinds", "Fortnite"),
    ("We just signed up for Disney Plus. What should we watch first?", "ent.qualified.service_picks", "Pixar"),
    ("What are the best shows on Hulu?", "ent.qualified.service_picks", "The Bear"),
    ("Any good series to binge on Apple TV?", "ent.qualified.service_picks", "Severance"),
    ("What are some good Netflix originals?", "ent.qualified.service_picks", "Stranger Things"),
    ("What are some classic Disney songs for a sing-along?", "ent.qualified.disney_songs", "Under the Sea"),
    ("In what order should I watch the Star Wars films?", "ent.watch_order.series", "A New Hope"),
    ("Never seen the Lord of the Rings. Which one do I start with?", "ent.watch_order.series", "Fellowship"),
    ("What's the correct order for the Fast and Furious movies?", "ent.watch_order.series", "Tokyo Drift"),
]

SPORTS = [
    ("What are the biggest esports tournaments?", "esports.events", "Worlds"),
    ("Where can I watch esports live?", "esports.watch", "Twitch"),
    ("How do people become pro gamers?", "esports.go_pro", "ranked"),
    ("Who is the greatest esports player of all time?", "esports.goat", "Faker"),
]

# These ask something else about the kind, or name a qualifier another entry owns.
NOT_QUALIFIED = [
    "Are strategy games good for your brain?",
    "How do I get better at open world games?",
    "What are some popular board games?",
    "What are some popular board games for beginners?",
    "What's a good two-player board game?",
    "What are some good family board games?",
    "What's a good horror movie on Netflix?",
    "What are some good movies set in Paris?",
    "What are some good movies like Inception?",
    "Can you recommend some festivals for us this summer?",
    "What's the history of board games?",
    "I'm thinking about starting a podcast. What equipment do I need?",
    "What are some popular true crime podcasts?",
    "How do I start a YouTube channel about cooking?",
    "Is reality TV fake?",
    "What are some fun party games for kids?",
    "I'm looking for a new music streaming service. What are my options?",
    "Is Stranger Things on Netflix?",
    "How much is Netflix a month?",
    "Should I get Hulu or Netflix?",
]


class QualifiedListsTest(unittest.TestCase):
    def test_cases(self):
        for msg, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), ("knowledge", want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_esports_cells(self):
        for msg, want, word in SPORTS:
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), ("sports", want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NOT_QUALIFIED:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith("ent.qualified."), msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
