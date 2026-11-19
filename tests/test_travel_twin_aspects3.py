"""Travel asks round 3 (task #296, knowledge/travel/twin_aspects3.py): practical asks around the
everyday travel topics land on their own entry, and near misses stay with their own topic."""

import unittest

from pybot import Bot

LANDS = [
    ("We fly to Lisbon on Friday. How long before an international flight do we need to be at the airport?",
     "travel.airport.arrive_how_early"),
    ("How early should I get to the airport for a domestic flight?", "travel.airport.arrive_how_early"),
    ("Is it rude to recline my seat on a red-eye flight?", "travel.flight.recline_seat"),
    ("I have a six hour layover in Frankfurt. Is a lounge pass worth paying for?", "travel.airport.lounge_worth_it"),
    ("Am I allowed to bring Parmesan cheese back to the US from Italy?", "travel.customs.food_home"),
    ("We bought some cured ham in Spain. Can we take it home through customs?", "travel.customs.food_home"),
    ("How many bottles of sake can I bring back from Japan?", "travel.customs.alcohol_home"),
    ("Is a helicopter ride over Kauai worth the money?", "travel.helicopter_tour.worth_it"),
    ("We'll be in Tokyo in August. Can we climb Mt Fuji then?", "travel.japan.mount_fuji"),
    ("Is seven days enough to drive around Iceland on the ring road?", "travel.iceland.ring_road"),
    ("Can we do Kruger as a self-drive safari or do we need a guide?", "travel.safari.self_drive"),
    ("We want to see elephants in Chiang Mai. How do we find an ethical sanctuary?",
     "travel.asia.elephants_ethical"),
    ("My friend booked us a glamping trip. What does glamping mean exactly?", "travel.glamping.what_is"),
    ("Any rules I should know before going to a thermal bath in Budapest?", "health.hot_springs.first_visit"),
    ("Are vacation packages cheaper than booking the flight and hotel separately?",
     "travel.booking.package_vs_separate"),
    ("There are ten of us going to Nashville. Is a rental house cheaper than hotel rooms?",
     "travel.group.rental_vs_hotel"),
    ("Do I need to pack my own shampoo, or do hotels provide it?", "travel.hotel.toiletries_provided"),
    ("What size backpack do I need for a month backpacking in Asia?", "travel.packing.backpack_liters"),
    ("How do you get travel pictures without tourists in the background?", "travel.photo.without_crowds"),
    ("I'm going to Peru solo. How do I get photos of myself without asking strangers all the time?",
     "travel.photo.photos_of_yourself_solo"),
    ("What SPF should I use on a tropical beach holiday?", "travel.beach.sunscreen"),
    ("How do I know if a seafood restaurant at the beach is fresh?", "travel.coast.fresh_seafood"),
    ("Which Florida beaches have calm water for toddlers?", "travel.florida.family_beaches"),
    ("Our daughter is four. Which Disney World park should we do first?", "travel.disney.park_for_young_kids"),
    ("We're driving cross country with two kids this summer. How do we keep them from getting bored?",
     "travel.road_trip.kids_entertained"),
    ("Should we take Amtrak or fly from Washington DC to New York?", "travel.us.train_or_fly"),
    ("Which Japanese snacks should I bring back as gifts? They need to survive the flight.",
     "travel.japan.snack_gifts"),
    ("How do I find historic sites near me that are open on weekends?", "travel.history.find_sites_nearby"),
]

NEAR_MISSES = [
    "How early should I book my flight to Hawaii?",
    "Can I put food back into the fridge after it sat out?",
    "Can I take leftover food back to the hotel?",
    "What wine goes well with salmon?",
    "Which park is best for a picnic in Orlando?",
    "What's the best sunscreen for daily use?",
    "How many liters of water should I drink a day?",
    "Should I recline my seat on a train?",
    "How much does an elephant weigh?",
    "Is a 40 liter tank big enough for two goldfish?",
    "I love Fuji apples. Are they healthy?",
    "How do I get a fresh fish smell out of my kitchen?",
    "Is it safe to take a helicopter tour in Hawaii?",
    "What should I pack for a camping trip with my kids?",
]


class TravelTwinAspects3(unittest.TestCase):
    def test_lands(self):
        for text, entry in LANDS:
            c = Bot(seed=0).respond(text)
            self.assertEqual(c.note, entry, text)

    def test_near_misses(self):
        mine = {e for _, e in LANDS}
        for text in NEAR_MISSES:
            c = Bot(seed=0).respond(text)
            self.assertNotIn(c.note, mine, text)


if __name__ == "__main__":
    unittest.main()
