"""Practical travel asks (task #218): tipping, plugs, tap water, language, driving, dress codes,
budgets, meal times and seasonal sights get the place's own answer-first cell; an aspect the
place has no cell for stands down instead of serving a neighbor cell. All messages are invented."""

import unittest

from pybot import Bot
from pybot.knowledge.travel import (places_africa_oceania, places_americas, places_asia, places_europe,
                                    places_more, planning, practical_africa_oceania, practical_americas,
                                    practical_asia, practical_europe, trip_styles)
from pybot.modules import travel_destinations as td

MOD = "travel_destinations"

# (message, note, text the reply must contain)
PRACTICAL = [
    # tipping
    ("We're heading to Tokyo in May. Do people tip at restaurants there?", "tokyo.tipping", "Don't tip"),
    ("Is tipping customary in Italy?", "italy.tipping", "coperto"),
    ("How much should I tip waiters in Spain?", "spain.tipping", "round up"),
    ("Do you tip taxi drivers in Germany?", "germany.tipping", "taxi"),
    ("My husband and I are going to Ireland. Should we leave a tip at pubs?", "ireland.tipping", "pub"),
    ("I'm visiting Cancun next month. How much do people usually tip?", "cancun.tipping", "10 to 15%"),
    ("Going on safari in Tanzania. How much should we tip our guide?", "safari.tipping", "per day"),
    ("Is a service charge included in restaurant bills in Costa Rica?", "costa_rica.tipping", "10%"),
    ("What's the tipping culture like in Egypt?", "egypt.tipping", "baksheesh"),
    ("Are tips expected in Australia?", "australia.tipping", "isn't expected"),
    ("Is it rude not to tip in Canada?", "canada.tipping", "15 to 20%"),
    ("My wife and I are going to London. How much should we tip?", "london.tipping", "12.5%"),
    # plugs and voltage
    ("What kind of power adapter do I need for Italy?", "italy.plugs", "Type L"),
    ("I'm flying to London next week. Will my American chargers work?", "london.plugs", "Type G"),
    ("Do I need a voltage converter for Japan?", "japan.plugs", "100 volts"),
    ("What type of plug do they use in Australia?", "australia.plugs", "Type I"),
    ("We're going to Mexico. Do we need an adapter for our phones?", "mexico.plugs", "won't need"),
    ("What are the electrical outlets like in Switzerland?", "switzerland.plugs", "Type J"),
    ("Heading to Iceland soon. Will my hair straightener work there?", "iceland.plugs", "230 volts"),
    ("Do I need a plug adapter in South Africa?", "south_africa.plugs", "Type M"),
    # tap water
    ("Can I drink the tap water in Paris?", "paris.water", "carafe"),
    ("Is the water safe to drink in India?", "india.water", "bottled"),
    ("We're visiting Bangkok soon. Is it okay to drink tap water?", "thailand.water", "bottled"),
    ("Should I buy bottled water in Iceland?", "iceland.water", "purest"),
    ("Is tap water drinkable in Greece?", "greece.water", "islands"),
    ("Can you drink the water in Costa Rica?", "costa_rica.water", "most of Costa Rica"),
    ("Is it safe to drink the tap water in Marrakech?", "morocco.water", "bottled"),
    ("I'm planning a trip to Kyoto. Is the tap water drinkable?", "kyoto.water", "safe to drink"),
    # language
    ("I'm going to Lisbon in June. Do people speak English there?", "portugal.language", "obrigado"),
    ("What are some useful phrases to learn before visiting Greece?", "greece.language", "efcharist"),
    ("Will English be enough in Germany?", "germany.language", "danke"),
    ("How do you say thank you in Thailand?", "thailand.language", "khob khun"),
    ("What languages are spoken in Switzerland?", "switzerland.language", "four national languages"),
    ("My family is visiting Montreal. Do we need to speak French?", "canada.language", "Quebec"),
    ("I'm planning a trip to Seoul. Is the language barrier a problem?", "korea.language", "Papago"),
    ("Do people in Amsterdam speak English?", "amsterdam.language", "excellent English"),
    ("What language is spoken in Egypt?", "egypt.language", "Arabic"),
    ("I'm going to Barcelona. Do people speak Spanish or Catalan?", "spain.language", "Catalan"),
    # driving
    ("Do they drive on the left in Japan?", "japan.driving", "left"),
    ("Can I use my U.S. driver's license in Spain?", "spain.driving", "International Driving Permit"),
    ("Is it hard to drive in Iceland in winter?", "iceland.driving", "road.is"),
    ("I'm renting a car in Scotland. Which side of the road do they drive on?", "scotland.driving", "left"),
    ("Do I need an international driving permit for Greece?", "greece.driving", "International Driving Permit"),
    ("What are the driving rules in Germany?", "germany.driving", "autobahn"),
    ("Is it safe to drive in South Africa?", "south_africa.driving", "doors locked"),
    ("Which side of the road do they drive on in the Bahamas?", "caribbean.driving", "left"),
    ("Which side of the road do they drive on in Ireland?", "ireland.driving", "left"),
    # dress codes at religious sites
    ("I'm visiting Rome next week. Is there a dress code for the Vatican?", "rome.dress", "shoulders and knees"),
    ("Do I need to cover my shoulders in temples in Thailand?", "thailand.dress", "Grand Palace"),
    ("What's the dress code for mosques in Istanbul?", "istanbul.dress", "scarf"),
    ("Can I wear shorts in Dubai?", "dubai.dress", "shoulders and knees"),
    ("What should women wear when visiting temples in India?", "india.dress", "Golden Temple"),
    ("Are there dress rules at churches in Spain?", "spain.dress", "Sagrada"),
    ("Do women need to cover their hair in Morocco?", "morocco.dress", "cover their hair"),
    ("What should I wear to visit temples in Bali?", "bali.dress", "sarong"),
    # budgets
    ("How expensive is Switzerland?", "switzerland.budget", "CHF"),
    ("How much money should I bring for a week in Portugal?", "portugal.budget", "€70"),
    ("I want to visit Peru on a budget. How much will it cost?", "peru.budget", "$50"),
    ("What does a week in Croatia cost?", "croatia.budget", "€80"),
    ("How expensive is Greece?", "greece.budget", "€80"),
    # meal times
    ("When do people eat dinner in Italy?", "italy.meals", "8 pm"),
    ("What time is lunch in Spain?", "spain.meals", "2 to 3:30"),
    ("Do people eat dinner late in Greece?", "greece.meals", "9 pm"),
    ("What are typical meal times in France?", "france.meals", "7:30"),
    ("What time do restaurants open for dinner in Madrid?", "madrid.meals", "9 to 11 pm"),
    # seasonal sights
    ("When can I see cherry blossoms in Seoul?", "korea.blossoms", "Yeouido"),
    ("Can you see the northern lights in Canada?", "canada.aurora", "Yellowknife"),
    ("I'm going to Iceland in winter. Can I see the northern lights?", "iceland.aurora", "September"),
    ("When is monsoon season in Vietnam?", "vietnam.monsoon", "central Vietnam"),
    ("I'm going to Phuket in September. Is that the rainy season?", "thailand.monsoon", "September"),
    ("When is the best time to see the fall foliage in Japan?", "japan.foliage", "Kyoto"),
    ("Can I see the aurora in Alaska in March?", "alaska.aurora", "Fairbanks"),
    ("When do the cherry blossoms bloom in Washington DC?", "washington_dc.blossoms", "Tidal Basin"),
    ("When is hurricane season in the Caribbean?", "caribbean.monsoon", "June 1"),
    ("I'm going to Japan in April. Will the cherry blossoms be out?", "japan.blossoms", "late March"),
    # islands and etiquette
    ("Which Italian islands are worth visiting?", "italy.islands", "Sicily"),
    ("We're going to Croatia. Which islands should we visit?", "croatia.islands", "Hvar"),
    ("Any etiquette tips for visiting Germany?", "germany.etiquette", "punctual"),
    ("I'm traveling to India. What customs should I know about?", "india.etiquette", "namaste"),
    # trip styles: off the beaten path and family trips (pybot/knowledge/travel/trip_styles.py)
    ("What are some off-the-beaten-path destinations in Italy?", "italy.hidden", "Puglia"),
    ("I'm visiting Barcelona. Where do locals hang out?", "barcelona.hidden", "Gràcia"),
    ("I'm planning a trip to Greece. Any quiet islands you'd recommend?", "greece.hidden", "Milos"),
    ("Going to Tokyo in the fall. What are some less touristy neighborhoods?", "tokyo.hidden", "Yanaka"),
    ("I'm planning a trip to Paris with my kids. What are some family-friendly activities?", "paris.kids",
     "Luxembourg"),
    ("What are some fun things to do with kids in London?", "london.kids", "Natural History"),
    ("We're taking the kids to Hawaii. What should we do there?", "hawaii.kids", "Hanauma Bay"),
    ("I'm planning a trip to Japan with my kids. Any tips?", "japan.kids", "DisneySea"),
    ("I'm planning a honeymoon in Italy. What are some romantic places to visit?", "italy.romantic", "Positano"),
    ("We're going to Paris for our anniversary. What should we do?", "paris.romantic", "Seine"),
    ("We're going to Greece for our honeymoon. Any tips?", "greece.romantic", "Oia"),
    ("I'm planning a trip to Japan. Are there any good theme parks?", "japan.theme_parks", "DisneySea"),
    ("I'm visiting Los Angeles with my kids. Which theme parks are best?", "los_angeles.theme_parks", "Anaheim"),
    ("I'm planning a trip to Spain with my family. Are there any amusement parks?", "spain.theme_parks",
     "PortAventura"),
    # beaches and packing for places whose region tables had none (places_more.py)
    ("I'm planning a trip to Mexico. What are the best beaches?", "mexico.beaches", "Tulum"),
    ("I'm going to Cancun next month. Which beaches are good for swimming?", "cancun.beaches", "Playa Langosta"),
    ("Heading to Portugal in June. Where are the nicest beaches?", "portugal.beaches", "Algarve"),
    ("We're visiting Sydney in January. Which beaches should we go to?", "australia.beaches", "Bondi"),
    ("I'm planning a trip to Alaska. What should I pack?", "alaska.packing", "rain jacket"),
    ("We're going to Disney World in July. What should we pack?", "disney_world.packing", "poncho"),
    ("I'm going to Yellowstone in September. What should I bring?", "yellowstone.packing", "bear spray"),
    ("I'm visiting Ireland in the spring. What clothes should I pack?", "ireland.packing", "waterproof"),
    # flight times from the US and city transit systems (places_more.py)
    ("I'm planning a trip to Peru from the US. What's the typical flight duration?", "peru.flight_time", "Lima"),
    # "from New York" is a route: modules/routes.py answers it with the city pair
    ("I'm planning a trip to Ireland. How long is the flight from the US?", "ireland.flight_time", "Dublin"),
    ("Thinking about South Korea from the US. How long does it take to fly there?", "korea.flight_time", "Seoul"),
    ("I'm going to visit Chicago soon. What is the main train system in Chicago?", "chicago.transit", "'L'"),
    ("I'm planning a trip to Rome. What's the main metro system called?", "rome.transit", "Termini"),
    ("I'm visiting Washington DC. What's the name of the subway system?", "washington_dc.transit", "Metrorail"),
    ("I'm planning a trip to Singapore. How many MRT lines are there?", "singapore.transit", "six lines"),
    # where to shop, and what currency to bring
    ("I'm planning a trip to Paris. Where's the best place to go shopping?", "paris.shopping", "Galeries Lafayette"),
    ("I'm going to Tokyo next month. Where should I go shopping?", "tokyo.shopping", "Ginza"),
    ("I'm visiting Istanbul. Any tips for shopping at the Grand Bazaar?", "istanbul.shopping", "haggle"),
    ("I'm planning a trip to Mexico. Where can I go shopping for crafts?", "mexico.crafts", "Talavera"),
    ("I'm planning a trip to Switzerland. What currency do they use?", "switzerland.money", "Swiss franc"),
    ("I'm going to Peru. Should I bring cash or will cards work?", "peru.money", "sol"),
    ("What currency is used in the Czech Republic?", "prague.money", "koruna"),
    # time zones: one place against the US, or two places compared (January and July)
    ("What time zone is Japan in?", "japan.timezone", "UTC+9"),
    ("I'm flying to Tokyo next week. How many hours ahead is Japan?", "japan.timezone", "14 hours ahead"),
    ("I'm traveling to Italy. What's the time difference with the US?", "italy.timezone", "6 hours ahead"),
    # a state or a city the tables lack pairs with the place (time_zones.ZONES)
    ("Is Hawaii behind California?", "hawaii.timezone_pair", "Hawaii (Hawaii Time) is 2 hours behind California"),
    ("I need to call a client in New York and I'm in Seattle. What's the time difference?", "nyc.timezone_pair",
     "3 hours ahead of Seattle"),
    ("What's the time difference between Tokyo and Paris?", "tokyo.timezone_pair", "8 hours ahead of Paris"),
    ("What's the time difference between London and New York?", "london.timezone_pair", "5 hours ahead"),
    ("What's the time difference between Sydney and Los Angeles?", "australia.timezone_pair", "19 hours ahead"),
    ("What's the time difference between India and New York?", "india.timezone_pair", "10.5 hours"),
    ("How far ahead is Bali from London?", "bali.timezone_pair", "8 hours ahead of London"),
    ("I'm moving to Spain next year. What's the time difference with New York?", "spain.timezone_pair", "6 pm"),
    ("We're moving to Spain next year. What plugs do they use there?", "spain.plugs", "Type C"),
    # vacation rentals and B&Bs are where-to-stay asks
    ("I'm going to Paris next month and want to rent an apartment. Any tips?", "paris.stay", "Marais"),
    ("I'm planning a trip to Bali and want to stay in a villa. Any suggestions?", "bali.stay", "Ubud"),
    ("I'm visiting Australia next month. Is there any etiquette I should know about?", "australia.etiquette",
     "first names"),
    ("First time in New York City next week. Any etiquette I should know?", "nyc.etiquette", "let people off"),
    ("We're spending a week in Reykjavik. Any etiquette for the hot springs and pools?", "iceland.etiquette",
     "shower"),
]

# An aspect the place has no cell for, and no neighbor cell that mentions it: not ours.
STAND_DOWN = [
    "Can I see the northern lights in Italy?",
    "When is cherry blossom season in Mexico?",
    "What plugs do they use in Hawaii?",
    "Is the tap water safe at the Grand Canyon?",
    "How much should I tip in Las Vegas?",
    "What time do people eat dinner in Iceland?",
    "When is typhoon season in Iceland?",
    "What's the dress code at churches in Chicago?",
    "What language do they speak in Hawaii?",
    "Do I need a power adapter for Disney World?",
    "Is it safe to drink the water in Yosemite?",
    "When do the leaves change color in Thailand?",
    "Can I see the northern lights from Greece?",
    "What phrases should I learn for New Orleans?",
    "Is there a dress code for temples in Australia?",
    "When is hurricane season in Paris?",
    "Which side of the road do they drive on in Hawaii?",
    "When is cherry blossom season in Peru?",
    "What time do restaurants serve dinner in Yellowstone?",
    "What causes the northern lights in Iceland?",
    "I'm planning a trip to Japan from London. How long is the flight?",
]

# Near misses: these words do not make a practical ask, so the practical cell must not answer.
NOT_PRACTICAL = [
    ("Any tips for visiting Rome?", "rome.tipping"),
    ("I'm going to Greece in May. Is the water warm enough to swim?", "greece.water"),
    ("Is the water clean at the beaches in Bali?", "bali.water"),
    ("Are there any good outlet malls near Paris?", "paris.plugs"),
    ("What should I pack for France?", "france.dress"),
    ("What should I pack for Spain in summer?", "spain.dress"),
    ("I'm traveling to Thailand. What dishes should I try?", "thailand.meals"),
    ("I'm flying to Paris. How many hours ahead should I get to the airport?", "paris.timezone"),
    ("I'm planning a trip to Japan with my family. What are some popular tourist attractions?", "japan.kids"),
    ("We're taking the kids to Hawaii and they love the beach. Which ones are best?", "hawaii.kids"),
]

# A neighbor cell answers only when it really covers the ask.
FALLBACKS = [
    ("Should I rent a car in Switzerland?", "switzerland.car", "vignette"),
    ("I'm going to Venice next month. Do I need a car?", "venice.car", "no roads"),
    ("I'm heading to Iceland. Should I rent a car?", "iceland.car", "Ring Road"),
    ("Can tourists rent a car in China?", "china.car", "can't drive"),
    ("Is it easy to drive in Los Angeles?", "los_angeles.driving", "rent a car"),
    ("What should I wear in Dubai?", "dubai.packing", "shoulders and knees"),
    ("I'm visiting Peru. What local crafts should I buy?", "peru.crafts", "alpaca"),
    ("I'm going to Dubai in March. Any etiquette I should know?", "dubai.etiquette", "dress modestly"),
]

CELL_FILES = (practical_europe, practical_asia, practical_americas, practical_africa_oceania, trip_styles, places_more,
              planning)
PLACE_FILES = (places_europe, places_asia, places_americas, places_africa_oceania)


class TravelPracticalTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_practical_asks_get_their_own_cell(self):
        for msg, note, needle in PRACTICAL:
            with self.subTest(msg=msg):
                c = self.ask(msg)
                self.assertEqual((c.module, c.note), (MOD, note))
                self.assertIn(needle, c.text)

    def test_missing_aspects_stand_down(self):
        for msg in STAND_DOWN:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).module, MOD)

    def test_near_misses_do_not_get_practical_cells(self):
        for msg, wrong in NOT_PRACTICAL:
            with self.subTest(msg=msg):
                c = self.ask(msg)
                self.assertNotEqual((c.module, c.note), (MOD, wrong))

    def test_fallback_neighbors_answer_the_ask(self):
        for msg, note, needle in FALLBACKS:
            with self.subTest(msg=msg):
                c = self.ask(msg)
                self.assertEqual((c.module, c.note), (MOD, note))
                self.assertIn(needle, c.text)

    def test_practical_tables_are_clean(self):
        aspects = {name for name, _ in td.ASPECTS} | {"overview"}
        places = {p["id"]: p for mod in PLACE_FILES for p in mod.PLACES}
        self.assertEqual(set(CELL_FILES), set(td.CELL_FILES))
        seen = set()
        for mod in CELL_FILES:
            for pid, cells in mod.CELLS.items():
                self.assertIn(pid, places)
                for aspect, text in cells.items():
                    self.assertIn(aspect, aspects, pid)
                    self.assertNotIn(aspect, places[pid], "%s.%s is already in the places table" % (pid, aspect))
                    self.assertNotIn((pid, aspect), seen, "%s.%s is in two cell files" % (pid, aspect))
                    seen.add((pid, aspect))
                    self.assertLessEqual(len(text), 300, "%s.%s" % (pid, aspect))

    def test_fallback_neighbors_are_aspects(self):
        aspects = {name for name, _ in td.ASPECTS}
        for aspect, pairs in td.FALLBACK.items():
            self.assertIn(aspect, aspects)
            for other, _ in pairs:
                self.assertIn(other, aspects)


if __name__ == "__main__":
    unittest.main()
