"""How rides, parks and concerts work (pybot/knowledge/entertainment/ride_facts.py, concert_facts.py,
scene_facts.py, the venues cells), asked
in words of my own, and near misses that must keep their own answers: trains on tracks, presentation slides,
the physics of lightning, a city tour, a medical residency, a bike ride while pregnant, a can opener."""

import unittest

from pybot import Bot

# (message, a word the reply must contain)
HITS = [
    ("We're heading to Six Flags on Saturday. How do roller coasters stay on the tracks when they go upside down?",
     "upstop wheels"),
    ("First trip to Disney World next month! How does Lightning Lane actually work?", "return times"),
    ("Going to Universal Orlando in June. How do the express passes work there?", "shorter queue"),
    ("We're spending the day at a water park. How do water slides work?", "friction"),
    ("Taking my kids to a water park. How does the wave pool make the waves?", "deep end"),
    ("I'm a little nervous about our theme park trip. How often do they inspect the rides?", "every day"),
    ("I love roller coasters. How do they design and build a new roller coaster?", "Intamin"),
    ("We were at an amusement park and they shut the rides because of the wind. Why do they do that?",
     "wind limit"),
    ("My son loves fast coasters. What is a launched coaster?", "linear motors"),
    ("Going to the county fair tonight. How do bumper cars work?", "ceiling"),
    ("We're going to Disney World. Can we bring our dog?", "service dogs"),
    ("I'm pregnant and we're going to a theme park. Which rides can I go on?", "carousels"),
    ("Planning a day at Universal. What kind of food do they have there?", "Butterbeer"),
    ("We have tickets for a concert on Friday. Why do concerts never start on time?", "doors open"),
    ("The concert I went to had amazing visuals. How does the stage lighting work?", "lighting console"),
    ("I noticed singers wear earpieces at concerts. How do in-ear monitors work?", "monitor engineer"),
    ("I'm going to a music festival. How do the festival wristbands work?", "RFID"),
    ("I love going to gigs. What does a roadie actually do?", "riggers"),
    ("My favorite band never comes to my city. How do bands decide which cities to tour?", "booking agent"),
    ("I'm a big pop fan. Do singers lip sync at concerts?", "backing tracks"),
    ("I got VIP tickets for my favorite band. What happens at a meet and greet?", "autograph"),
    ("I'm seeing my favorite band next month. How can I meet the band?", "VIP meet-and-greet"),
    ("I'm a huge fan of concerts. What's the difference between an arena and a stadium show?", "indoor"),
    ("Why do fans hold up their phones at concerts during slow songs?", "flashlights"),
    ("How do artists choose their opening acts for a tour?", "headliner"),
    ("I'm going to see a show in Vegas. What is a residency?", "Las Vegas"),
    ("I'm going to a concert next week. What songs will they play?", "setlist.fm"),
    ("I'm going to a concert downtown. What's the best way to get home after?", "rideshare"),
    ("I'm going to a concert. How long does it take to set up a concert stage?", "hours"),
    ("How much does it cost to build a roller coaster?", "million"),
    # Venue cells (pybot/knowledge/venues/parks.py, live_music.py) for asks that reached the park tip.
    ("We're spending Saturday at Volcano Bay. Are there lockers for our stuff?", "$10 to $30"),
    ("Is there a height requirement for the big slides at the water park?", "42 to 48 inches"),
    ("We're going to a water park tomorrow but it might rain. What happens then?", "lightning"),
    ("How long should we plan to spend at a water park?", "5 to 7 hours"),
    ("What are the scariest slides at a water park?", "trapdoor"),
    ("I'm heading to a music festival. Can I leave and come back in?", "re-entry"),
    ("At a music festival, how do I choose which acts to see when sets clash?", "set times"),
    ("Can I take photos at a music festival?", "detachable lenses"),
    ("I'm going to a music festival with friends. How do we find each other if we get separated?", "meeting point"),
    ("What are good souvenirs to buy at a theme park?", "trading pins"),
    ("Do concert venues have lockers for bags?", "clear-bag policy"),
    # Theater roles, board game tournaments, game stories, food festivals, superhero films, kids' music
    # classes (entertainment/scene_facts.py, music/kids_classes.py).
    ("My son just joined the drama club. What does a theater director actually do?", "blocking"),
    ("I'm volunteering backstage at a community theater. What does a stage manager do?", "cue"),
    ("What kinds of jobs are there behind the scenes at a theater?", "stagehands"),
    ("Do people really compete in board game tournaments?", "world championships"),
    ("Are there competitive Scrabble tournaments near me?", "NASPA"),
    ("I love RPGs. What makes a great video game story?", "choices"),
    ("What are some famous food festivals in the US?", "Lobster"),
    ("What's the highest grossing superhero movie of all time?", "Endgame"),
    ("My daughter is 6 and loves singing. What music classes are good for kids?", "Kindermusik"),
    ("I'm going to a gig on Friday and I'm curious about the speaker system they use.", "line-array"),
]

# (message, a word the reply must not contain)
MISSES = [
    ("How do trains stay on the tracks?", "upstop wheels"),
    ("I'm trying to stay on track with my diet. Any tips?", "upstop wheels"),
    ("How do I make my presentation slides look better?", "fiberglass"),
    ("What causes lightning?", "Lightning Lane"),
    ("How do I plan a tour of Italy?", "booking agent"),
    ("Who voiced the genie in Aladdin?", "Lightning Lane"),
    ("How do I fix lip sync issues on my TV?", "backing tracks"),
    ("Is the lecture live or pre-recorded?", "backing tracks"),
    ("What's a good bottle opener?", "headliner"),
    ("I want to become a doctor. What is a residency?", "Las Vegas"),
    ("Can I bring my dog to the beach?", "service dogs"),
    ("I'm pregnant. Is it safe to ride a bike?", "carousels"),
    ("How often should I get my car inspected?", "water-filled dummies"),
    ("How do I build up to longer bike rides?", "Intamin"),
    ("Where should I park at the airport?", "encore"),
    ("Our band is playing our first gig. How do we set up the stage?", "riggers"),
    ("I'm going to a concert. Can I bring my earbuds?", "monitor engineer"),
    ("How do I hold up during a long festival weekend?", "flashlights"),
    ("What is an artist residency for painters?", "Las Vegas"),
    ("How do stage crews move the scenery between scenes in a musical?", "riggers"),
    ("When was the first roller coaster built?", "Intamin"),
    ("I keep losing my glasses at home. Any advice?", "splash pool"),
    ("Should I leave work early to beat the traffic?", "fireworks"),
    ("Why do bands leave the stage and come back for an encore?", "re-entry"),
    ("What's the best direction to face my desk?", "blocking"),
    ("How do I become a music producer?", "Broadway"),
    ("How do I get acting jobs in theater?", "stagehands"),
    ("Are there esports tournaments for Fortnite?", "NASPA"),
    ("What are some good games with great stories?", "cutscenes"),
    ("I'm planning a food truck at a food festival. How do I get a booth?", "Lobster"),
    ("Who is the most popular superhero character?", "Endgame"),
    ("I'm looking for music lessons for myself as an adult.", "Kindermusik"),
]


class RideConcertFactsTest(unittest.TestCase):
    def test_hits(self):
        for msg, word in HITS:
            with self.subTest(msg=msg):
                self.assertIn(word, Bot(seed=0).respond(msg).text)

    def test_misses(self):
        for msg, word in MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(word, Bot(seed=0).respond(msg).text)


if __name__ == "__main__":
    unittest.main()
