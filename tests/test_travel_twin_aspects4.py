"""Travel asks round 4 (task #296, knowledge/travel/twin_aspects4.py, plus wider triggers on the
customs, room-change, zip line and lost-passport entries): each ask lands on its own entry, and
near misses stay with their own topic."""

import unittest

from pybot import Bot

LANDS = [
    ("I booked a yoga retreat in Bali for my birthday. What is a typical day like?", "travel.retreat.what_to_expect"),
    ("Taking my 5 year old to the children's museum on Saturday. How do I keep her interested?",
     "travel.kids.science_museum"),
    ("Is there an age limit for zip lining? My son is 8.", "travel.adventure.zip_line_limits"),
    ("I'm terrified of heights but want an adventure on our honeymoon. What could we do?",
     "travel.adventure.afraid_of_heights"),
    ("I'm not a strong swimmer. Can I still go on a snorkeling tour in Cozumel?", "travel.snorkel.non_swimmer"),
    ("We found a lake house on Vrbo. What red flags should we look for?", "travel.rental.check_before_booking"),
    ("We just checked into our Airbnb and it's nothing like the photos. What now?", "travel.rental.not_as_described"),
    ("The rental counter offered me a prepaid fuel option. Should I take it?", "travel.car_rental.prepay_fuel"),
    ("Should I take photos of the car when I pick up a rental from Hertz?", "travel.car_rental.inspect_car"),
    ("I only have a debit card. Can I still rent a car at the airport?", "travel.car_rental.debit_card"),
    ("Our room faces a noisy street. Can I ask the hotel for a different room?", "travel.hotel.change_room"),
    ("Our Las Vegas hotel charges a resort fee every night. What is it for?", "travel.hotel.resort_fee"),
    ("How do I find a private guide for a day in Rome?", "travel.tours.find_guide"),
    ("How much do people tip on those free walking tours in Prague?", "travel.tours.free_walking_tip"),
    ("I'm worried I overplan every vacation. How much free time should I leave?", "travel.planning.leave_free_time"),
    ("What's an easy way to keep track of what we spend on a backpacking trip?", "travel.money.track_spending"),
    ("How do I avoid food poisoning from street food when I travel?", "travel.health.street_food"),
    ("What medicines should I bring on a two week trip to Mexico?", "travel.health.first_aid_kit"),
    ("Since we got back from Greece I've felt so down. Is that normal?", "travel.feelings.post_trip_blues"),
    ("Someone stole my passport in Paris. What do I do?", "travel.docs.lost_passport"),
    ("The touts in Marrakech are so pushy. How do I deal with them?", "travel.vendors.say_no"),
    ("Is it worth learning a few phrases of the local language before my trip?", "travel.language.few_phrases"),
    ("Can I bring French cheese back to the U.S.?", "travel.customs.food_home"),
    ("How much Japanese whisky can I bring home?", "travel.customs.alcohol_home"),
]

NEAR_MISSES = [
    "My company is planning a team retreat. What activities should we do?",
    "We're taking our teens to the art museum. Any tips?",
    "How do I fix the zip on my backpack?",
    "My dog is afraid of the stairs. How do I help him?",
    "How do I get my kids to swim without floaties?",
    "What should I look for when buying a house?",
    "The dress I ordered doesn't look like the photos. Can I return it?",
    "How do I fill up a gas tank at a self-serve station?",
    "I scratched my rental car. What happens now?",
    "Should I get a debit card or a credit card for my teenager?",
    "What's a fair fee for a wedding photographer?",
    "How do I become a tour guide?",
    "What should I pack in a first aid kit for my dog?",
    "I just got back from my trip and have so much laundry. How do I tackle it?",
    "How do I pick vendors for my wedding?",
    "I just got back from Italy and miss the food. What dish should I cook first?",
    "I'm planning a trip to Disney World with my kids. Which parks should we visit?",
]


class TravelTwinAspects4(unittest.TestCase):
    def test_lands(self):
        for text, entry in LANDS:
            c = Bot(seed=0).respond(text)
            self.assertEqual(c.note, entry, text)

    def test_near_misses(self):
        mine = {e for _, e in LANDS} | {"travel.disney.park_for_young_kids"}
        for text in NEAR_MISSES:
            c = Bot(seed=0).respond(text)
            self.assertNotIn(c.note, mine, text)


if __name__ == "__main__":
    unittest.main()
