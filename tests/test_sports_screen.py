"""Films, documentaries and series about one sport (pybot/knowledge/sports/screen.py): a named
sport plus a screen word gets that sport's titles, and the sport alone or a screen word in
another sense (a series of games, running time, filming a match) stays away."""

import unittest

from pybot import Bot

CASES = [
    ("My son is obsessed with hockey. Any good hockey films for a family night?", "hockey"),
    ("What are the best baseball movies ever made?", "baseball"),
    ("Can you suggest a golf movie that's actually funny?", "golf"),
    ("I just started running marathons. Is there an inspiring movie about runners?", "running"),
    ("Are there any good surfing documentaries?", "surfing"),
    ("I've been getting into Formula 1 lately. What should I watch about F1?", None),
    ("We love NASCAR. Is there a good racing film we could watch tonight?", "racing"),
    ("What's a great boxing movie besides Rocky?", "boxing"),
    ("I'm a huge WWE fan. Any good wrestling documentaries?", "wrestling"),
    ("What karate movies would a ten year old enjoy?", "martial_arts"),
    ("I'm watching the Winter Olympics and want a good movie about figure skating.", "olympics"),
    ("Is there a good documentary about rock climbing?", "climbing"),
    ("Any recommendations for a show about chess?", "chess"),
    ("I love the Kentucky Derby. What are some horse racing movies?", "horse_racing"),
    ("Is there a good cricket film I could watch?", "cricket"),
    ("Which tennis documentaries are worth watching?", "tennis"),
    ("My dad loves the Tour de France. Can you recommend a cycling documentary?", "cycling"),
    ("What are some good movies about soccer for kids?", "soccer"),
    ("Do you know any good NBA documentaries?", "basketball"),
    ("I'm into skateboarding. What skate films should I see?", "skateboarding"),
    ("I'm a huge sports fan. Can you recommend a good movie?", "general"),
    ("My daughter loves ballet. Are there any good dance movies for her?", "dance"),
    ("Is there a film about the world record in the Olympic 100 meters?", "olympics"),
    ("We play beach volleyball every weekend. Is there a volleyball movie?", "volleyball"),
]

NEAR_MISSES = [
    "I'm interested in the World Series. Who has won it the most times?",
    "How long is the running time of the movie Rocky?",
    "Who played the coach in Remember the Titans?",
    "What's the best camera to film my daughter's soccer games?",
    "My heart is racing after a scary movie. Is that normal?",
    "I'm planning a movie marathon this weekend. What snacks should I get?",
    "I'm learning tennis. Can you suggest a series of drills for my backhand?",
    "I'm a big fan of the NFL. Where can I watch the games without cable?",
    "What's a good basketball video game for the Switch?",
    "I like to surf the web while I watch movies. How can I speed up my internet?",
    "I'm interested in running. How do I start?",
    "Who is the best soccer player of all time?",
    "I coach high school football. How should we use game film?",
    "What's a good song for our first dance at the wedding? We met at a movie.",
    "I'm a big sports fan. Where is a good sports bar to watch the game?",
]


def reply(msg):
    return Bot(seed=0).respond(msg)


class SportsScreenTest(unittest.TestCase):
    def test_named_sport_gets_its_titles(self):
        for msg, sport in CASES:
            if sport is None:
                continue
            c = reply(msg)
            self.assertEqual(c.note, "sports.screen." + sport, msg + " -> " + str(c.note) + ": " + c.text[:80])

    def test_documentary_ask_leads_with_documentaries(self):
        self.assertIn("Endless Summer", reply("Are there any good surfing documentaries?").text.split(".")[0])
        self.assertTrue(reply("Do you know any good NBA documentaries?").text.startswith("Yes! The Last Dance"))
        films = reply("What are the best baseball movies ever made?").text
        self.assertTrue(films.startswith("Great baseball movies include"), films[:80])

    def test_near_misses_stay_away(self):
        for msg in NEAR_MISSES:
            c = reply(msg)
            self.assertFalse((c.note or "").startswith("sports.screen."), msg + " -> " + str(c.note))


if __name__ == "__main__":
    unittest.main()
