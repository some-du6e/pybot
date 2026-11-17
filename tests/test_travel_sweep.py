"""Travel sweep (task #201): booking flights and stays, points and miles, passports, visas and
insurance, phones and money abroad, safety and health on the road, carry-on rules, group trips,
camping and parks, pets, jet lag and packing.

Each message lands on the entry or cell that answers it. PROBE_LANDS come from
tests/probes_travel.py, LANDS are phrasings written after the entries, and NEAR_MISSES are messages
from other areas that share a trigger word (a video game's points, a leaking roof, a stolen bike,
drawer folding, a shelter adoption, a package that is late)."""

import unittest

from pybot import Bot

from pybot.knowledge.travel import trip_kinds

try:
    from .probes_travel import PROBES
except ImportError:  # run as a top-level module
    from probes_travel import PROBES

# What this sweep added: knowledge ids under pybot/knowledge/travel/{booking,documents,abroad,packing}.py.
PREFIX = ('travel.booking.', 'travel.docs.', 'travel.insurance.', 'travel.phone.', 'travel.money.',
          'travel.safety.', 'travel.health.', 'travel.flying.', 'travel.group.', 'travel.camping.',
          'travel.parks.', 'travel.cost.', 'travel.packing.', 'travel.pets.')


def ask(msg):
    return Bot(seed=1).respond(msg)


KIND_IDS = frozenset([r["id"] for r in trip_kinds.LISTS] + [e["id"] for e in trip_kinds.ENTRIES])


def mine(note):
    return (note or "").startswith(PREFIX) or note in KIND_IDS


# From tests/probes_travel.py: the sweep's entries plus cells and rows that already answered.
PROBE_LANDS = [
    ("I'm planning a trip to Seoul. What food should I try?", 'korea.food'),
    ("I'm planning a trip to Bangkok. How expensive is it?", 'thailand.budget'),
    ("I'm staying in Rome for a week. What are some good day trips?", 'rome.daytrips'),
    ("I'm planning a trip to Greece. Which islands should I visit?", 'greece.islands'),
    ("I'm visiting Tokyo. Are there any good day trips from the city?", 'tokyo.daytrips'),
    ("I'm planning a trip to Hawaii. Which island should I visit first?", 'hawaii.islands'),
    ("I'm planning a trip to Japan. Is it expensive to travel there?", 'japan.budget'),
    ("I'm planning a honeymoon. How much does an average honeymoon cost?", 'travel.cost.honeymoon'),
    ("I'm booking a flight for the holidays. When is the cheapest time to buy tickets?",
     'transport.air_tickets.when_to_book'),
    ('How do airlines decide ticket prices?', 'travel.booking.fare_pricing'),
    ("I'm planning a trip and I'm not sure whether to book a hotel or an Airbnb. Which is better?", 'stay.hotel_airbnb'),
    ("I've never stayed in a hostel before. What should I expect?", 'travel.booking.hostels'),
    ("I'm trying to earn more airline miles. What's the best way to collect points?", 'transport.air_tickets.miles'),
    ("I'm booking a hotel. Is it cheaper to book directly or through a booking site?", 'travel.booking.direct_or_site'),
    ('How do I check if my flight is delayed?', 'travel.booking.flight_status'),
    ("I'm looking for a vacation rental. How do I avoid getting scammed?", 'travel.booking.rental_scams'),
    ("I'm thinking about using my credit card points for a trip. Should I use them for flights or hotels?", 'travel.booking.redeem_points'),
    ("I'm staying at a nice hotel for my birthday. How can I get a room upgrade?", 'travel.booking.room_upgrade'),
    ("I'm traveling to Europe this summer. Do I need a visa?", 'travel.docs.europe_visa'),
    ("I'm planning a trip overseas. How long does it take to get a passport?", 'travel.docs.passport_time'),
    ('My passport expires in four months. Can I still travel internationally?', 'travel.docs.passport_validity'),
    ("I'm planning a trip to the UK. Do I need an ETA to enter?", 'travel.docs.uk_eta'),
    ("I'm traveling to Brazil next year. What documents do I need?", 'travel.docs.entry_documents'),
    ('I lost my passport while on vacation. What should I do?', 'travel.docs.lost_passport'),
    ("I'm booking an expensive trip. Is trip cancellation insurance worth it?", 'travel.insurance.cancellation'),
    ("I'm traveling abroad for a month. Will my health insurance cover me there?", 'travel.insurance.health_abroad'),
    ("I'm comparing travel insurance plans. How much does travel insurance usually cost?", 'travel.insurance.cost'),
    ("I'm going skiing in the Alps. Do I need special travel insurance?", 'travel.insurance.activities'),
    ("I'm traveling abroad. How can I use my phone without huge roaming charges?", 'travel.phone.esim_or_sim'),
    ("I'm going to Europe for two weeks. Should I get a local SIM card or an eSIM?", 'travel.phone.esim_or_sim'),
    ("I'm traveling to Japan. Should I bring cash or use my cards?", 'japan.money'),
    ("I'm going abroad next week. Do I need to tell my bank I'm traveling?", 'travel.money.tell_bank'),
    ("I'm going to Mexico. Can I pay in US dollars there?", 'travel.money.pay_in_dollars'),
    ("I'm traveling to Thailand. Will my phone charger work there?", 'thailand.plugs'),
    ("I'm going to Japan. Should I tip at restaurants?", 'japan.tipping'),
    ("I'm planning a trip to Thailand. What should I know about visiting temples?", 'thailand.etiquette'),
    ("I'm planning a trip to Barcelona. How can I avoid pickpockets?", 'barcelona.safety'),
    ("I'm a woman traveling alone for the first time. How can I stay safe?", 'travel.safety.women_alone'),
    ("I'm going abroad. What should I do if I get sick on vacation?", 'travel.health.sick_abroad'),
    ("I'm staying in a hotel. How can I keep my valuables safe?", 'travel.booking.hotel_valuables'),
    ("I'm planning a trip to Mexico. Is it safe to drink the tap water?", 'mexico.water'),
    ("I'm visiting a big city for the first time. How do I avoid looking like a tourist?", 'travel.safety.blend_in'),
    ("I'm worried about getting robbed while traveling. Any tips?", 'travel.safety.theft'),
    ("I'm planning a trip with a group of friends. How do we split the costs fairly?", 'travel.group.split_costs'),
    ("I'm planning a trip with my elderly parents. Any tips?", 'travel.group.older_parents'),
    ("I'm going on a trip with friends. How do we plan an itinerary everyone likes?", 'travel.group.plan_together'),
    ("I'm going on a Caribbean cruise. Do I need a passport?", 'cruise.documents'),
    ("I'm thinking about buying a national parks pass. Is it worth it?", 'travel.parks.annual_pass'),
    ("I'm going camping in bear country. How do I store food safely?", 'travel.camping.bear_country'),
    ("I'm planning a vacation. Can I bring my dog on a plane?", 'plane.pets'),
    ("I'm looking for pet-friendly hotels. How do I find them?", 'pets.friendly_hotels'),
    ("I'm traveling with my dog to Europe. What paperwork do I need?", 'travel.pets.documents'),
    ('How long does it take to get over jet lag?', 'sleep.travel:keyed'),
    ("I'm worried about blood clots on a long flight. What can I do?", 'travel.health.blood_clots'),
    ("I'm flying to Asia next week. Is jet lag worse flying east or west?", 'travel.health.jet_lag_direction'),
    ("I'm flying with a carry-on only. What size bag is allowed?", 'plane.luggage'),
    ("I'm going on a trip. Can I bring my razor in my carry-on?", 'travel.flying.sharp_items'),
    ("I'm flying soon. Can I take a power bank on the plane?", 'power.bank_on_plane'),
    ("I'm going on a business trip. How do I pack a suit without wrinkling it?", 'travel.packing.wrinkles'),
    ("I'm going on a trip soon. Is it better to roll or fold clothes?", 'travel.packing.roll_or_fold'),
    ("I'm traveling with prescription medication. Can I bring it on the plane?", 'travel.flying.medication'),
]

# Kinds of trip (knowledge/travel/trip_kinds.py and two widened rows), from the probes' last section.
KIND_LANDS = [
    ("I'm looking for a luxury vacation. Do you have any suggestions?", 'travel.luxury_trips'),
    ("I'm looking for a volunteer vacation. Any ideas?", 'travel.volunteer_trips'),
    ("I'm looking for a sailing vacation. Any suggestions?", 'travel.sailing_trips'),
    ("I'm looking for a vacation where I can see wildlife. Any suggestions?", 'travel.wildlife_trips'),
    ("I'm looking for a hot springs getaway. Any recommendations?", 'leisure.hot_springs'),
    ("I'm looking for a fun vacation for my teenagers. Any ideas?", 'travel.teen_trips'),
    ("I'm looking for a staycation idea. What can I do?", 'travel.staycations.ideas'),
    ("I'm looking for a last-minute vacation. Where should I go?", 'travel.last_minute_trips.where'),
    ("I'm looking for a train vacation. Any suggestions?", 'transport.trains'),
    ("I'm looking for a desert getaway. Any recommendations?", 'travel.desert_trips'),
    ("I'm looking for a lake vacation this summer. Any ideas?", 'travel.lake_trips'),
    ("I'm looking for a retreat to focus on my writing. Any suggestions?", 'travel.creative_retreats'),
    ("I'm looking for a vacation with great nightlife. Any ideas?", 'travel.nightlife_trips'),
    ("I'm looking for a fishing trip destination. Any recommendations?", 'travel.fishing_trips'),
    ("I'm looking for an art-focused vacation. Any ideas?", 'travel.art_trips'),
    ("I'm looking for a vacation in South America. Where should I go?", 'travel.south_america_trips.where'),
    ("I'm looking for a vacation in Asia. Any recommendations?", 'travel.asia_trips'),
    ("I'm looking for a birthday trip idea. Any suggestions?", 'travel.birthday_trips'),
    ("I'm looking for a solo vacation. Any recommendations?", 'travel.solo_destinations'),
    ("I'm looking for a stargazing vacation. Any ideas?", 'travel.stargazing_trips'),
    ("I'm looking for a vacation that's good for seniors. Any suggestions?", 'travel.senior_trips'),
    ("I'm looking for a wheelchair accessible vacation. Any ideas?", 'travel.accessible_trips'),
    ("I'm planning a trip to Central America. Which countries should I visit?", 'travel.central_america_trips'),
    ("Where can I see the Milky Way?", 'travel.stargazing_trips.where'),
    ("Where are the best hot springs in Colorado?", 'leisure.hot_springs.where'),
    ("I'm looking for a fun summer road trip. Any ideas?", 'travel.road_trips'),
]

# Planning cells (knowledge/travel/planning.py) and asks the destinations module now reads right:
# "where can I go on a day trip" is a day-trip ask, and "What's a good souvenir?" asks for a pick.
PLANNING_LANDS = [
    ("I'm planning a trip to Thailand. Can you suggest an itinerary for two weeks?", 'thailand.duration'),
    ("I'm planning a trip to Portugal. How many days do I need?", 'portugal.duration'),
    ("I'm planning a trip to Venice. How many days should I spend there?", 'venice.duration'),
    ("I'm going to Barcelona next month. Is three days enough?", 'barcelona.duration'),
    ("I'm planning a trip to Barcelona. What are some good day trips?", 'barcelona.daytrips'),
    ("I'm staying in Madrid for a week. Where can I go on a day trip?", 'madrid.daytrips'),
    ("I'm staying in London. Where can I go for a day trip by train?", 'london.daytrips'),
    ("I'm planning a trip to Hawaii. How much does it cost?", 'hawaii.budget'),
    ("I'm thinking about a week in Hawaii. How much does a trip like that cost?", 'hawaii.budget'),
    ("I'm planning a family trip to Disney World. How much should we budget?", 'disney_world.budget'),
    ("I'm planning a trip to Las Vegas. Is it expensive?", 'las_vegas.budget'),
    ("I'm planning a trip to Egypt. How long should I stay?", 'egypt.duration'),
    ("I'm planning a trip to Peru. Can you help me plan my itinerary?", 'peru.duration'),
    ("I'm planning a trip to Iceland. What day trips can I take from Reykjavik?", 'iceland.daytrips'),
    ("I'm planning a trip to Greece. How many islands can I see in ten days?", 'greece.duration'),
    ("I'm planning a trip to Dubai. How much money should I bring?", 'dubai.budget'),
    ("I'm planning a trip to New Zealand. Is two weeks enough?", 'new_zealand.duration'),
    ("I'm planning a trip to Chicago. What's a good day trip?", 'chicago.daytrips'),
    ("I'm going to Japan. What's a good souvenir?", 'japan.souvenirs'),
    ("I'm planning a trip to Mexico. What's a good beach?", 'mexico.beaches'),
    ("I'm planning a trip to Italy. What is a good time to visit?", 'italy.best_time'),
    ("I'm going to Kyoto. What is a ryokan?", 'glossary.def:ryokan'),
    # time differences with a state, a coast or a city the tables lack (time_zones.ZONES)
    ("I'm in Texas and my sister lives in London. What's the time difference?", 'london.timezone_pair'),
    ("What's the time difference between California and Florida?", 'zones.timezone_pair'),
    ("What's the time difference between Seattle and Tokyo?", 'tokyo.timezone_pair'),
]

# Time differences where a side is a state, a coast, a zone or a city the tables lack (task #331), with the
# words the reply must contain. Arizona skips daylight saving; Sydney's runs October to April.
TIME_PAIRS = [
    ("I'm in California and my meeting is in New York. What's the time difference?",
     "California (Pacific Time) is 3 hours behind New York (Eastern Time)."),
    ("What's the time difference between Texas and New York?", "Texas (Central Time) is 1 hour behind New York"),
    ("My brother lives in Arizona and I'm in Chicago. What's the time difference?",
     "1 hour behind Chicago (Central Time) in January and 2 hours in July"),
    ("How many hours ahead is the East Coast of the West Coast?", "it's 3 pm on the East Coast"),
    ("What's the time difference between Denver and London?", "Denver is 7 hours behind London."),
    ("What's the time difference between Boston and Paris?", "Boston is 6 hours behind Paris."),
    ("What's the time difference between Toronto and Vancouver?", "Toronto (Eastern Time) is 3 hours ahead of Vancouver"),
    ("I'm in Florida. What's the time difference with Hawaii?", "5 hours ahead of Hawaii (Hawaii Time) in January"),
    ("What's the time difference between Seattle and Sydney?", "19 hours behind Sydney in January and 17 hours in July"),
    ("What's the time difference between Colorado and California?", "Colorado (Mountain Time) is 1 hour ahead"),
    ("Is Arizona on the same time as California in the summer?", "on the same time as California in July"),
    ("What's the time difference between Atlanta and Dallas?", "Atlanta (Eastern Time) is 1 hour ahead of Dallas"),
    ("I live in Ohio and my friend is in Tokyo. What's the time difference?", "Ohio is 14 hours behind Tokyo in January"),
    ("What's the time difference between Puerto Rico and New York?", "1 hour ahead of New York in January"),
    ("What's the time difference between Central Time and Eastern Time?", "Central Time is 1 hour behind Eastern Time."),
    ("What's the time difference between Mountain Time and Pacific Time?", "Mountain Time is 1 hour ahead of Pacific Time."),
    ("My mom is in Michigan and I'm in California. What's the time difference?", "Michigan (Eastern Time) is 3 hours ahead"),
    ("What's the time difference between Houston and Mexico City?", "1 hour ahead of Mexico City in July"),
    ("What's the time difference between Calgary and Toronto?", "Calgary (Mountain Time) is 2 hours behind Toronto"),
    ("How many hours behind London is Texas?", "London is 6 hours ahead of Texas."),
]

# Places the tables lack, or a known place with no cell for the ask (modules/travel_unknown_place.py).
UNKNOWN_LANDS = [
    ("I'm planning a trip to Vienna. What are some popular attractions?", 'unknown_place.attractions'),
    ("I'm going to Budapest next month. What's the best way to get around?", 'unknown_place.transport'),
    ("I'm planning a trip to Berlin. Which neighborhood should I stay in?", 'unknown_place.stay'),
    ("I'm planning a trip to Hong Kong. What dishes should I try?", 'unknown_place.food'),
    ("I'm going to Seattle in October. What are the best things to do?", 'unknown_place.attractions'),
    ("I'm planning a trip to Cuba. What should I know before I go?", 'unknown_place.overview'),
    ("I'm spending a week in Seville. What souvenirs should I buy?", 'unknown_place.souvenirs'),
    ("I'm visiting Austin next week. Where should we eat?", 'unknown_place.food'),
]
NOT_UNKNOWN = [
    "I'm going to Target. What should I buy?",
    "I'm going to visit Grandma next week. Any tips for the drive?",
    "I'm moving to Denver for a job. Which neighborhood should I live in?",
    "I'm going to Harvard in the fall. Any tips?",
    "I'm going to a wedding in Napa. What should I wear?",
    "I'm planning a trip to Paris. What are some popular attractions?",
    "I'm planning a trip to Vienna. What's the weather like in May?",
    "I'm planning a trip to Vienna. How much does it cost?",
]

# Written after the entries: other ways people ask the same things.
LANDS = [
    ("I'm planning a trip to Lisbon. Can you help me find a flight?", 'travel.booking.find_flight'),
    ("Can you help me find a cheap flight to Denver?", 'travel.booking.find_flight'),
    ("I need to find flights to New York City for next month.", 'travel.booking.find_flight'),
    ("What airlines fly to Hawaii from the East Coast?", 'travel.booking.which_airlines'),
    ("Which airlines have direct flights to London?", 'travel.booking.which_airlines'),
    ("I'm going to Mexico in March. When should I book my flight?", 'transport.air_tickets.when_to_book'),
    ("How far in advance should I buy plane tickets for Christmas?", 'transport.air_tickets.when_to_book'),
    ("Why do flight prices keep changing every time I look?", 'travel.booking.fare_pricing'),
    ("My flight might be delayed. How can I check?", 'travel.booking.flight_status'),
    ("Is it better to book a hotel through Expedia or directly with the hotel?", 'travel.booking.direct_or_site'),
    ("How do I get a free upgrade at a hotel?", 'travel.booking.room_upgrade'),
    ("Can I get upgraded to business class for free?", 'travel.booking.flight_upgrade'),
    ("Are hostels safe for solo travelers?", 'travel.booking.hostels'),
    ("What's the best way to earn frequent flyer miles?", 'transport.air_tickets.miles'),
    ("How do I earn more travel points with my credit card?", 'travel.booking.earn_points'),
    ("Should I use my miles for a flight or save them?", 'travel.booking.redeem_points'),
    ("How do I know if an Airbnb listing is a scam?", 'travel.booking.rental_scams'),
    ("How long does it take to renew a passport?", 'travel.docs.passport_time'),
    ("What should I do if my passport is stolen abroad?", 'travel.docs.lost_passport'),
    ("Do Americans need a visa to visit Italy?", 'travel.docs.europe_visa'),
    ("Do I need a visa to visit London?", 'travel.docs.uk_eta'),
    ("Does Medicare cover me if I get sick in Mexico?", 'travel.insurance.health_abroad'),
    ("Do I need an international data plan when I visit Japan?", 'travel.phone.esim_or_sim'),
    ("Do restaurants in Cancun take US dollars?", 'travel.money.pay_in_dollars'),
    ("How can I avoid getting pickpocketed in Paris?", 'travel.safety.pickpockets'),
    ("Can I bring my insulin on the plane?", 'travel.flying.medication'),
    ("Can I take scissors in my carry-on?", 'travel.flying.sharp_items'),
    ("How do I keep from getting sick when traveling to India?", 'travel.health.stay_healthy'),
    ("We're a group of six renting a beach house. How do we split the costs?", 'travel.group.split_costs'),
    ("How do I keep my food safe from bears when camping?", 'travel.camping.bear_country'),
    ("How much does a typical honeymoon cost?", 'travel.cost.honeymoon'),
    ("We're moving to Japan with our cat. What are the requirements?", 'travel.pets.documents'),
    ("I'm going to Kyoto. Any tips for visiting temples?", 'kyoto.etiquette'),
    ("I'm going on a business trip. How do I pack a suit without wrinkling it?", 'travel.packing.wrinkles'),
    ("I'm going on a trip soon. How do I keep my clothes from wrinkling in my suitcase?", 'travel.packing.wrinkles'),
    ("I'm going to a wedding out of town. How do I pack a dress?", 'travel.packing.wrinkles'),
    ("I'm going on a week-long trip. How many outfits should I pack?", 'travel.packing.how_many_outfits'),
    ("I'm flying next week. How do I pack my toiletries so they don't leak?", 'travel.packing.toiletries_leak'),
    ("I'm going on a trip. How do I pack shoes in a suitcase?", 'travel.packing.shoes'),
    ("I'm going on a trip soon and I'm not sure what to bring in my personal item.",
     'travel.packing.carry_on_essentials'),
    ("I'm going on a trip soon. What should I pack in my carry-on in case my luggage gets lost?",
     'travel.packing.carry_on_essentials'),
    ("I'm going on a trip soon. Are packing cubes worth it?", 'travel.packing.cubes'),
    ("I'm going on a trip soon. Should I check a bag or just bring a carry-on?", 'travel.packing.carry_on_or_check'),
    ("I'm going on a trip with my baby. What should I pack?", 'travel.packing.baby'),
    ("I'm going camping this weekend. What clothes should I pack?", 'travel.packing.camping_clothes'),
    ("I'm going on a trip soon. How do I pack jewelry so it doesn't tangle?", 'travel.packing.jewelry'),
    ("I'm going on a trip soon and need a new suitcase. Any recommendations?", 'travel.packing.luggage_picks'),
    ("I'm planning a trip to Canada. What documents do I need?", 'travel.docs.land_border'),
    ("I'm going on a trip soon and I'm worried about getting sick on the plane.", 'travel.health.plane_germs'),
    ("I'm planning a vacation and want to find cheap flights. Any tips?", 'travel.booking.find_flight'),
    ("I'm planning a trip to Peru. Do I need any vaccines?", 'travel.health.vaccines'),
    ("I'm planning a trip to Mexico. Are there any travel alerts?", 'travel.safety.advisories'),
    ("I'm planning a trip to Buenos Aires. Is it safe for tourists?", 'travel.safety.advisories'),
    ("I'm planning a trip to Japan and want to use my phone there. What's the best option?",
     'travel.phone.esim_or_sim'),
    ("Can I make calls with my phone in Europe?", 'travel.phone.esim_or_sim'),
    ("Can I use my phone on the plane?", 'travel.flying.devices_on_board'),
    ("Is there wifi on planes these days?", 'travel.flying.devices_on_board'),
    ("I'm pregnant. Is it safe to travel?", 'travel.health.pregnancy'),
    ("I'm 30 weeks pregnant. Can I still fly?", 'travel.health.pregnancy'),
    ("I'm planning a trip and looking for cheap flights. What's the best travel website?", 'travel.booking.best_sites'),
    ("What are the best websites for booking hotels?", 'travel.booking.best_sites'),
    ("I'm planning a trip to Italy. Should I book my hotel directly or through a site like Expedia?",
     'travel.booking.direct_or_site'),
]

# Other areas and other senses of the same words: none may land on this sweep's entries.
NEAR_MISSES = [
    "I'm playing a video game where you collect points. Any tips?",
    "How do I earn more points on my credit card for groceries?",
    "What's the cheapest time to buy a TV?",
    "Ticket prices for the concert keep going up. Why?",
    "How can I check if my package is delayed?",
    "I need to upgrade my phone. Any tips?",
    "How do I avoid scams when buying a used car?",
    "Where can I find pet-friendly apartments?",
    "Where should I keep my valuables at the beach?",
    "How long does it take to get a driver's license?",
    "My driver's license expires next month. Can I still drive?",
    "Can I use my Visa card in Europe?",
    "What's the ETA on my order?",
    "What documents do I need to rent an apartment?",
    "Is car insurance expensive?",
    "Does my health insurance cover physical therapy?",
    "I'm going skiing for the first time. Any tips?",
    "How do I tell my bank about a fraudulent charge?",
    "How many dollars is 100 euros?",
    "How do I blend in at a new school?",
    "My bike was stolen. What should I do?",
    "How do I stop my dog from stealing food?",
    "What should I do if I get sick at work?",
    "How can I stay healthy this winter?",
    "My feet swell when I stand all day at work.",
    "Can I take my medication with grapefruit juice?",
    "What's the best razor for sensitive skin?",
    "How do roommates split the costs of utilities?",
    "How do I plan a party everyone will like?",
    "How can I help my elderly parents at home?",
    "Are there bears in Yellowstone?",
    "What do bears eat?",
    "Is the Disney annual pass worth it?",
    "How much does a wedding cost?",
    "I keep having dreams about flying. What do they mean?",
    "How do I fold t-shirts so my drawers fit more?",
    "How do I get rid of wrinkles around my eyes?",
    "My roof is leaking. What should I do?",
    "What clothes should I buy for my baby?",
    "How do I organize my shoes in my closet?",
    "How do I clean my jewelry?",
    "What are the rules for adopting a dog from a shelter?",
    "My dog needs a rabies shot. How often?",
    "I want to visit temples in Kyoto. Which ones are best?",
    "I'm planning a trip to Europe and I want to spend less than 2000 dollars. Where should I go?",
    "I'm planning a trip to Disneyland. Should I get a day pass?",
    "I'm planning a trip with my dog. What are the rules for dogs on the beach?",
    "I'm planning a trip to Japan. Can I pay for everything with a credit card?",
    "I'm flying to Paris next week. Any tips?",
    "I'm pregnant and trying to plan a babymoon. Where should we go?",
    "I'm trying to get pregnant. Should I travel less?",
    "What's the best way to store my luggage in a small apartment?",
    "My dog needs his shots before our trip. Which ones?",
    "Do I need a flu shot this year?",
    "I always get motion sick on planes. What helps?",
    "I'm afraid of flying. Can I use my phone during takeoff to distract myself?",
    "I'm going on a trip and want to stay fit. How can I work out while traveling?",
    # after a delay or cancellation the ask is what to do next, not the flight's status
    "My flight was cancelled. How do I find out my options?",
    "My flight is delayed and I'm going to miss my connection. How can I rebook?",
    # kinds of trip: facts about regions and landscapes, parties, gifts, gear
    "What's the largest desert in the world?",
    "What are the biggest countries in Asia?",
    "What languages are spoken in South America?",
    "How many countries are in Central America?",
    "What is Scandinavian design?",
    "What are some good Asian dishes I can cook?",
    "I'm planning a birthday party for my son. Any ideas?",
    "What are some fun party games for adults?",
    "How do I get my teen to do chores?",
    "Is volunteering good for my resume?",
    "I want to learn to sail. Where can I take lessons?",
    "What's the best fishing rod for beginners?",
    "What's the best telescope for stargazing?",
    "Where can seniors live affordably?",
    "I'm looking for a luxury watch. Any suggestions?",
    "I'm looking for a last-minute gift. Any ideas?",
    "How do I make my lake house feel cozy?",
    "What animals live in the desert?",
    "What are hot springs?",
    "What are some fun summer activities for kids?",
]


class TravelSweepTest(unittest.TestCase):
    def _check(self, rows):
        bad = []
        for msg, want in rows:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_probes_land(self):
        missing = [m for m, _ in PROBE_LANDS if m not in PROBES]
        self.assertFalse(missing, missing)
        self._check(PROBE_LANDS)

    def test_unseen_phrasings_land(self):
        self._check(LANDS)

    def test_planning_cells_land(self):
        self._check(PLANNING_LANDS)

    def test_unknown_places_get_a_general_answer_that_names_them(self):
        self._check(UNKNOWN_LANDS)
        self.assertIn("Vienna", ask(UNKNOWN_LANDS[0][0]).text)
        bad = [m for m in NOT_UNKNOWN if ask(m).module == "travel_unknown_place"]
        self.assertFalse(bad, bad)

    def test_time_pairs_with_states_and_zones(self):
        bad = []
        for msg, needle in TIME_PAIRS:
            c = ask(msg)
            if not c.note.endswith("timezone_pair") or needle not in c.text:
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:120]))
        self.assertFalse(bad, "\n".join(bad))

    def test_time_difference_names_both_zones(self):
        text = ask("I have a meeting with someone in New York, but I'm in California. What's the time difference?").text
        self.assertTrue(text.startswith("New York (Eastern Time) is 3 hours ahead of California (Pacific Time)."), text)

    def test_trip_kinds_land(self):
        missing = [m for m, _ in KIND_LANDS[:22] if m not in PROBES]
        self.assertFalse(missing, missing)
        self._check(KIND_LANDS)

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if mine(c.note):
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_flight_answers_name_the_destination(self):
        self.assertIn("flight to Lisbon.", ask("I'm planning a trip to Lisbon. Can you help me find a flight?").text)
        self.assertIn("flight to New York City.", ask("I need to find flights to New York City for next month.").text)
        self.assertIn("find a flight.", ask("Can you help me find a cheap flight?").text)

    def test_probes_rarely_get_a_generic_reply(self):
        # Before the sweep 25 of the 132 probes got a generic reply (the ask-for-details line or the
        # area default) and 17 a wrong-topic one; places the tables lack are task #72's.
        generic = [m for m in PROBES if ask(m).note in ("", "travel.general")]
        self.assertLessEqual(len(generic), 14, generic)


if __name__ == '__main__':
    unittest.main()
