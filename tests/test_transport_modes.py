import unittest

from pybot import Bot

MOD = "transport_modes"


class TransportModesTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def says(self, msg, note, *needles):
        c = self.ask(msg)
        self.assertEqual(c.module, MOD, msg)
        self.assertEqual(c.note, note, msg)
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_ours(self, msg):
        c = self.ask(msg)
        self.assertNotEqual(c.module, MOD, "%s -> %s" % (msg, c.note))

    def test_safety(self):
        self.says("Is it safe to ride an electric scooter to work?", "e_scooter.safety", "helmet")
        self.says("Are motorbikes really that dangerous?", "motorcycle.safety", "20 times")
        self.says("My daughter wants to take the night bus home. Are buses safe at night?", "bus.safety", "driver")
        self.says("We're catching a ferry to the islands. How safe are ferries?", "ferry.safety", "life jackets")
        self.says("Should I be worried about safety on a plane?", "plane.safety", "safest")
        self.says("Any safety tips for riding the metro by myself?", "subway.safety", "conductor")

    def test_yes_opener_only_for_yes_no_asks(self):
        self.assertTrue(self.says("Is train travel safe for a solo traveler?", "train.safety").text.startswith("Yes"))
        self.assertFalse(self.says("What are some train safety tips?", "train.safety").text.startswith("Yes"))

    def test_first_time_and_tickets(self):
        self.says("Tomorrow is my first time riding the subway. What should I know?", "subway.first_time", "direction")
        self.says("Never taken a city bus before, how does it work?", "bus.first_time", "stop button")
        self.says("How do I pay for the metro when I visit a new city?", "subway.tickets", "contactless")
        self.says("Do I need to book sleeper train tickets far in advance?", "sleeper.tickets", "sell out")
        self.says("I'm renting a car for the first time next month. What do I need?", "car_rental.first_time", "credit card")

    def test_cost_and_worth(self):
        self.says("Is Uber expensive compared to just driving myself?", "rideshare.cost", "surge")
        self.says("Is an electric bike worth the money for a 6 mile commute?", "e_bike.worth", "commuters")
        self.says("What does it really cost to own a car each year?", "car.cost", "12,000")
        self.says("How much does a good e-scooter cost to buy?", "e_scooter.cost", "$300")

    def test_situational_aspects(self):
        self.says("Can I bring my cat on a train?", "train.pets", "carrier")
        self.says("Flying with my puppy next month, any advice?", "plane.pets", "under the seat")
        self.says("Do babies need a car seat in a cab?", "taxi.kids", "car seat")
        self.says("I'm taking the ferry and I always get seasick. Any tips?", "ferry.motion_sickness", "horizon")
        self.says("How do I stop feeling queasy on long bus rides?", "bus.motion_sickness", "front")
        self.says("Can I put my bike on the bus?", "bus.luggage", "bike rack")
        self.says("Can I bring my e-scooter on the tube?", "subway.luggage", "e-scooters")

    def test_etiquette_and_tipping(self):
        self.says("Is it rude to take a phone call on the train?", "train.etiquette", "quiet")
        self.says("Is it okay to recline my seat on a plane?", "plane.etiquette", "recline")
        self.says("How much should I tip a cab driver?", "taxi.tipping", "15 to 20%")
        self.says("Do you tip Lyft drivers?", "rideshare.tipping", "app")

    def test_eco_rules_and_gear(self):
        self.says("How bad is flying for the environment?", "plane.eco", "CO2")
        self.says("Are e-bikes eco friendly?", "e_bike.eco", "CO2")
        self.says("Do I need a license to ride an e-bike?", "e_bike.rules", "Class 1")
        self.says("Are electric scooters allowed on the sidewalk?", "e_scooter.rules", "sidewalks")
        self.says("What gear should I buy before riding a motorcycle?", "motorcycle.gear", "helmet")
        self.says("What's the best way to stop my bike getting stolen?", "bicycle.security", "U-lock")
        self.says("Any advice for cycling to work in the rain?", "bicycle.weather", "fenders")

    def test_records_and_history(self):
        self.says("Which train is the fastest in the world?", "train.records", "Maglev")
        self.says("What's the oldest metro system?", "subway.records", "1863")
        self.says("What is the biggest passenger plane ever built?", "plane.records", "A380")
        self.says("Who invented the airplane?", "plane.history", "Wright")
        self.says("How fast does a bullet train go?", "high_speed.speed", "km/h")

    def test_ev_and_battery(self):
        self.says("What are the downsides of owning an electric car?", "ev.downsides", "charging")
        self.says("How long does it take to charge an EV?", "ev.charging", "Level 2")
        self.says("How long does an e-bike battery last?", "e_bike.battery", "years")
        self.says("Do electric cars need much maintenance?", "ev.maintenance", "oil changes")

    def test_incentives_access_and_alternatives(self):
        self.says("Does my employer have to offer any carpool incentives?", "carpool.incentives", "parking")
        self.says("Are there discounts for seniors on the bus?", "bus.incentives", "seniors")
        self.says("My mom uses a wheelchair. Can she take the train?", "train.accessibility", "ramps")
        self.says("What are good alternatives to flying for short trips?", "plane.alternatives", "train")

    def test_mode_choice(self):
        # The mode being moved away from is not the one asked about.
        self.says("I'm thinking of taking the bus instead of driving. Is it safer?", "bus.safety")
        self.says("I usually drive, but I want to start taking the train. Is it safe?", "train.safety")
        # A bike carried onto a train is luggage on the train.
        self.says("Can I take my bike on the train?", "train.luggage", "bike")

    def test_near_misses(self):
        self.not_ours("I'm training for a marathon. Any tips for my long runs?")
        self.not_ours("How do I potty train my puppy?")
        self.not_ours("What's the safest car seat for a newborn?")
        self.not_ours("How do I become a bus driver?")
        self.not_ours("What is an inclined plane?")
        self.not_ours("Is the footlong at Subway worth it?")
        self.not_ours("What happens in the water cycle?")
        self.not_ours("Is it safe to fly while pregnant?")
        self.not_ours("Is cycling good exercise for weight loss?")
        self.not_ours("When is the next bus to downtown?")
        self.not_ours("How much is the train fare to Boston?")
        self.not_ours("Which bus goes to the airport?")
        self.not_ours("I'm a soccer coach. Any tips for my team?")
        self.not_ours("What are some good apps for learning to code?")
        self.not_ours("My shopping trolley wheel is broken. Any tips?")

    def test_onboard_and_timing(self):
        self.says("Am I allowed to eat on the metro?", "subway.food", "Singapore")
        self.says("Can I take snacks through airport security for my flight?", "plane.food", "100 ml")
        self.says("Is it rude to eat a sandwich on the train?", "train.food", "smelly")
        self.says("My ears always hurt when the plane lands. Any tips?", "plane.ears", "swallow")
        self.says("How early do I need to be at the station for my train?", "train.arrive", "15 to 20 minutes")
        self.says("What time should I get to the ferry terminal with my car?", "ferry.arrive", "check in")
        self.says("What do I do if I miss my train connection?", "train.missed", "next one")
        self.says("I missed my stop on the subway. Do I have to pay again?", "subway.missed", "gates")
        self.says("Does the bus take cash or do I need a card?", "bus.tickets", "exact change")
        self.says("Any ideas to pass the time on a long flight?", "plane.productive", "download")

    def test_cruises_and_rvs(self):
        self.says("Booked my very first cruise! Any advice?", "cruise.first_time", "midship")
        self.says("Do cruise ships make you seasick?", "cruise.motion_sickness", "stabilizers")
        self.says("How do gratuities work on a cruise?", "cruise.tipping", "per day")
        self.says("Does my 4 year old need a passport for a Caribbean cruise?", "cruise.documents", "birth certificate")
        self.says("Are cruises fun for toddlers?", "cruise.kids", "kids' clubs")
        self.says("Can we bring our dog on a cruise ship?", "cruise.pets", "Queen Mary 2")
        self.says("Do I need a special license to drive a camper van?", "rv.rules", "license")
        self.says("Is it hard to drive a motorhome?", "rv.first_time", "practice")
        self.not_ours("Is cruise control safe to use in the rain?")
        self.not_ours("What's your favorite Tom Cruise movie?")

    def test_more_cells(self):
        self.says("What are the drawbacks of sleeper trains?", "sleeper.downsides", "narrow")
        self.says("Are pets allowed on FlixBus?", "coach.pets", "service animals")
        self.says("What's the etiquette for parking a shared e-scooter?", "e_scooter.etiquette", "sidewalk")
        self.says("What ID do I need to fly domestically?", "plane.documents", "REAL ID")

    def test_verdict_asks(self):
        self.says("Should I buy an e-bike to get to work?", "e_bike.worth", "commuters")
        self.says("Do you think I should start taking the bus?", "bus.pros_cons", "Pros:")
        self.says("What do you think of electric scooters for getting around town?", "e_scooter.pros_cons", "Cons:")
        self.says("Would you recommend car sharing for someone who rarely drives?", "car_sharing.pros_cons", "Pros:")
        # Which-kind asks are lists, not verdicts or gear.
        self.not_ours("What kind of bike should I get for commuting?")
        self.not_ours("I'm thinking of getting a motorcycle. Which one should I get?")

    def test_trip_asks_belong_to_the_destination(self):
        # "Any tips?" with a destination is about the trip, not about flying or trains.
        self.not_ours("I'm flying to Rome next month. Any tips?")
        self.not_ours("We're taking the train to Chicago for a wedding. Anything we should know?")
        self.not_ours("I'm flying out to see my sister in Denver. Any advice?")
        # A first-time or situational ask still is ours.
        self.says("I'm flying for the first time next week. Any tips?", "plane.first_time", "first flight")
        self.says("I'm flying to Lisbon with my baby. Any advice?", "plane.kids", "lap")
        self.says("Starting to take the bus to work next week. Any tips?", "bus.tips", "pass")

    def test_records_need_a_world_scope(self):
        self.says("What's the fastest plane ever built?", "plane.records", "Concorde")
        self.not_ours("What's the oldest subway in the US?")
        self.not_ours("Which is the busiest airport in Europe?")

    def test_specific_ask_without_a_cell_stays_silent(self):
        # Carpool safety is answered by the topic fallback; no generic carpool tips instead.
        self.not_ours("Any safety tips for carpooling with strangers?")

    def test_comparison_scores_low(self):
        c = self.ask("Is a Zipcar cheaper than owning a car?")
        if c.module == MOD:
            self.assertLess(c.score, 0.6)


if __name__ == "__main__":
    unittest.main()
