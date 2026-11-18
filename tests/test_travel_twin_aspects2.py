"""Travel round-2 aspect entries (knowledge/travel/twin_aspects2.py) and the small trigger fixes that came
with them: early check-in phrasings, 'interesting' for kids at historic sites, the rental company's
insurance, and water for a hike. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def route(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class TravelTwinAspects2Test(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("What should I do if the airline loses my bags on a connecting flight?",
             "knowledge:travel.luggage.lost"),
            ("Should I pay for seat selection on a five-hour flight?", "knowledge:travel.flight.pay_for_seat"),
            ("We're flying to London with a 4 year old. How do we keep him entertained on the plane?",
             "knowledge:travel.flight.kids_entertained"),
            ("What are the carry on essentials for a long haul flight?", "knowledge:travel.flight.carry_on_essentials"),
            ("How much should we tip the housekeeping staff at our hotel?", "knowledge:travel.hotel.tip_housekeeping"),
            ("We're going to Chicago in July. How early should I book a hotel?", "knowledge:travel.hotel.how_far_ahead"),
            ("I only have one day in a new city for work. How do I make the most of it?",
             "knowledge:travel.city.one_day"),
            ("Can I do a homestay with a Japanese family over the summer?", "knowledge:travel.japan.homestay"),
            ("Should I reserve Eiffel Tower tickets ahead or just line up?",
             "knowledge:travel.paris.eiffel_tickets"),
            ("How hard is it to hike down to the river at the Grand Canyon and back?",
             "knowledge:travel.grand_canyon.rim_to_river"),
            ("How much is the entrance fee for the Grand Canyon?", "knowledge:travel.grand_canyon.entry"),
            ("Any tips to keep the car from getting sandy after a beach day?", "knowledge:travel.beach.keep_sand_out"),
            ("We're camping in grizzly country next month. What do we do if we meet a bear?",
             "knowledge:travel.hiking.bear_encounter"),
            ("If I cancel my Vrbo two weeks out, will I get a refund?", "knowledge:travel.rental.cancel_refund"),
            ("Can I take my iPhone underwater at the beach without a case?",
             "knowledge:travel.snorkel.phone_underwater"),
            ("Should we take trains or planes between Rome, Florence and Venice?",
             "knowledge:travel.europe.train_or_fly"),
            ("Can we get into our room early if our flight lands at 8am?", "knowledge:travel.hotel.early_checkin"),
            ("How do I make a castle visit interesting for my kids?", "knowledge:travel.kids.historic_sights"),
            ("Is the rental counter's collision coverage worth it if my own car policy covers rentals?",
             "knowledge:travel.car_rental.own_insurance"),
            ("Should I buy the rental company's insurance when I rent a car in Florida?",
             "transport_modes:car_rental.insurance"),
            ("How many liters of water do I need for a 10 mile hike?", "sports:hiking.hydration"),
        ]:
            self.assertEqual(route(msg), want, msg)

    def test_near_misses_keep_their_entries(self):
        for msg, avoid in [
            ("Are there bears in Yosemite?", "knowledge:travel.hiking.bear_encounter"),
            ("Why do the Chicago Bears play at Soldier Field?", "knowledge:travel.hiking.bear_encounter"),
            ("How tall is the Eiffel Tower?", "knowledge:travel.paris.eiffel_tickets"),
            ("Does my apartment rental company require renters insurance?",
             "knowledge:travel.car_rental.own_insurance"),
            ("How big can my carry on be?", "knowledge:travel.flight.carry_on_essentials"),
            ("Can I cancel my flight and get a refund?", "knowledge:travel.rental.cancel_refund"),
            ("How do I build a sand castle at the beach?", "knowledge:travel.beach.keep_sand_out"),
            ("Should I hire a housekeeper for my home?", "knowledge:travel.hotel.tip_housekeeping"),
        ]:
            self.assertNotEqual(route(msg), avoid, msg)


if __name__ == "__main__":
    unittest.main()
