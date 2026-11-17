"""Practical trip aspects (task #563, knowledge/travel/trip_aspects.py): cancelling a stay, rental
cleaning fees, layover verdicts, eating alone, meeting locals, wildlife distances, kids at sights and
theme parks, handmade souvenirs, duty-free, foliage timing, silent retreats, tours or a 4x4,
all-inclusive tips, Oyster or contactless, and photos and video after the trip.

LANDS are messages written for these entries; NEAR_MISSES share a trigger word with them but ask
something else."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


LANDS = [
    ("We booked an Airbnb in Lisbon but need to change plans. Will we get our money back if we cancel?",
     "travel.hotel.cancel_free"),
    ("Is there usually a fee to cancel a hotel room a few days before?", "travel.hotel.cancel_free"),
    ("The beach house we want has a $250 cleaning fee on top of the nightly rate. Is that a lot?",
     "travel.rental.cleaning_fee"),
    ("Is a 2 hour layover in Frankfurt enough if I have to go through passport control?",
     "travel.flight.layover_verdict"),
    ("I only have a 35 minute layover in Denver. Will I make my connection?", "travel.flight.layover_verdict"),
    ("Is it weird to eat alone in Paris? I'm going solo next month.", "travel.solo.eating_alone"),
    ("I'm backpacking through Vietnam for six weeks. How do I meet other travelers?", "travel.solo.meet_people"),
    ("How close can you get to bison in Yellowstone?", "travel.wildlife.distance"),
    ("We're kayaking in Maui. Is it okay to touch the sea turtles if they swim up?", "travel.wildlife.distance"),
    ("Our family is visiting a castle in Scotland and my 6 year old gets bored fast. How do I keep him engaged?",
     "travel.kids.historic_sights"),
    ("My daughter is 4 and nervous about rides. What should we try first at an amusement park?",
     "travel.kids.gentle_rides"),
    ("I'm traveling to Turkey and want to buy a carpet. How do I know if it's a real hand knotted one?",
     "travel.souvenir.handmade"),
    ("Is it actually cheaper to buy perfume at duty free on the way home?", "travel.shopping.duty_free"),
    ("When is peak fall foliage in New England?", "travel.foliage.peak_time"),
    ("I signed up for a 10 day vipassana course. What should I expect as a beginner?", "travel.retreat.silent"),
    ("We're spending a week on the Ring Road in Iceland. Do we need a 4x4 or is a normal car fine?",
     "travel.tour_or_drive"),
    ("Should I bring cash to tip at an all inclusive resort in Punta Cana?", "travel.resort.all_inclusive_tips"),
    ("Do I need an Oyster card in London or can I just tap my phone?", "travel.london.oyster_or_contactless"),
    ("We got back from Greece with too many photos. Which ones should I share on Facebook?",
     "travel.photo.pick_to_post"),
    ("How do I edit my vacation clips into a fun reel?", "travel.video.edit_trip"),
    ("Why do my underwater pictures from the reef look so green?", "travel.photo.underwater_color"),
    ("I'm 21 and renting a car in Florida next month. Is there an underage fee?", "transport.car_buying.rent_under_25"),
    ("Four of us are renting a villa in Tuscany. How do we split shared costs fairly?", "travel.group.split_costs"),
    # batch 2, knowledge/travel/trip_logistics.py
    ("Our flight lands at 8am but check-in isn't until 3pm. Can we drop our bags at the hotel?",
     "travel.hotel.early_checkin"),
    ("The airline lost my suitcase on the way to Rome. What do I do now?", "travel.luggage.lost"),
    ("Can I pick up a rental car in Seattle and drop it off in San Francisco?", "travel.car.one_way"),
    ("Is it better to fly into JFK or Newark if we're staying in Midtown?", "travel.airport.nyc_which"),
    ("What's the cheapest way from Heathrow to central London?", "travel.airport.to_city"),
    ("Is the Paris museum pass worth it for four days?", "travel.passes.city_pass"),
    ("What are the rules for bathing at an onsen?", "travel.japan.onsen"),
    ("I bought a chef knife in Kyoto. Can I bring it home on the plane?", "travel.souvenir.knife_home"),
    ("We're hiking near Cusco next month. How do we avoid altitude sickness?", "travel.health.altitude"),
    ("How expensive is a safari in Kenya?", "travel.safari.cost"),
    ("Is it a good idea to take a 5 year old on safari?", "travel.safari.kids"),
    ("Any tips for visiting the Louvre without the crowds?", "travel.paris.louvre"),
    ("Is it okay to take pictures of locals at markets in Morocco?", "travel.photo.people_etiquette"),
    ("I'm three weeks into a solo backpacking trip and feeling lonely. Any advice?", "travel.solo.lonely"),
    ("Is skydiving safe for a first timer on vacation?", "travel.adventure.safety"),
    ("Are drinks included at an all inclusive or do they cost extra?", "travel.resort.all_inclusive_extras"),
    ("Is the North Rim worth the longer drive?", "travel.grand_canyon.rims"),
    ("Are there jellyfish in Greece in August? We want to swim a lot.", "travel.sea.jellyfish"),
    ("I'm snorkeling in Mexico next week. Any advice?", "travel.snorkeling"),
]

NEAR_MISSES = [
    "I need to cancel my dinner reservation tonight. Is that rude?",
    "My car is 23 years old. Should I rent one for my road trip instead?",
    "I'm 22 and my car insurance just went up. Why is it so expensive?",
    "How do I keep my kids interested in history homework?",
    "Is it worth taking a guided tour of the Vatican, or should we explore on our own?",
    "Why is the ocean blue?",
    "My pet turtle keeps trying to get close to the glass. Is that normal?",
    "I'm going to a retreat for my first anniversary. Any ideas?",
    "How do I edit my resume after a trip abroad?",
    "Can you recommend a good recipe for oysters?",
    "My Safari browser keeps crashing on my iPhone. How do I fix it?",
    "I feel lonely since I moved to a new city. How do I make friends?",
    "Why does water boil at a lower temperature at high altitude?",
    "My knife is dull. How do I sharpen it at home?",
]


class TripAspectsTest(unittest.TestCase):
    def test_lands(self):
        for msg, want in LANDS:
            with self.subTest(msg=msg):
                self.assertEqual(ask(msg).note, want)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = ask(msg).note or ""
                self.assertFalse(note.startswith(("travel.hotel.", "travel.rental.", "travel.kids.", "travel.retreat.",
                                                  "travel.tour_or_drive", "travel.wildlife.", "travel.video.",
                                                  "travel.photo.", "travel.london.", "transport.car_buying.rent",
                                                  "travel.safari.", "travel.solo.", "travel.health.altitude",
                                                  "travel.souvenir.knife")),
                                 note)

    def test_snoring_is_not_snorkeling(self):
        self.assertNotEqual(ask("We're going snorkeling in Belize. Is the water calm in March?").note, "sleep.snoring")

    def test_layover_reads_the_time(self):
        self.assertIn("40 minutes", ask("I have a 40 minute layover in Atlanta. Is that enough?").text)
        self.assertIn("Three hours leaves plenty", ask("Is a three hour layover enough to make my connection?").text)


if __name__ == "__main__":
    unittest.main()
