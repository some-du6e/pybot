"""Transportation sweep (task #147): car upkeep and trouble, driving and parking, buying and fuel,
flight days, getting around, carpools, walking and cycling, city transit, train and bus times,
and kinds of vehicles and services.

Each message lands on the entry, list row or cell that answers it. PROBE_LANDS come from
tests/probes_transport.py, LANDS are phrasings written after the entries, and NEAR_MISSES are
messages from other areas or other senses of the same words (a phone battery that keeps dying, a
protein shake, merging PDF files, a concert that was cancelled, blood vessels)."""

import unittest

from pybot import Bot

try:
    from .probes_transport import PROBES
except ImportError:  # run as a top-level module
    from probes_transport import PROBES

# What this sweep added: knowledge ids by prefix, list rows, and transport_modes, place and routes cells.
PREFIX = ('transport.car_care.', 'transport.car_trouble.', 'transport.driving.', 'transport.car_buying.', 'transport.fuel.', 'transport.flight_day.', 'transport.riding.', 'transport.history.', 'transport.around.', 'transport.walking.', 'transport.cycling.', 'transport.carpool.')
LIST_IDS = ('transport.ev_types', 'transport.engine_types', 'transport.transmission_types', 'transport.ship_types', 'transport.bus_types', 'transport.road_types', 'transport.fuel_grades', 'transport.tire_types', 'transport.scooter_types', 'transport.taxi_kinds', 'transport.bike_lane_types', 'transport.famous_trains', 'transport.biggest_airlines', 'transport.motorcycle_brands', 'transport.family_suvs')
CITY = ('washington_dc', 'chicago', 'mexico_city', 'miami', 'las_vegas', 'new_orleans', 'osaka', 'singapore', 'dubai', 'madrid', 'prague', 'istanbul', 'florence')
CELLS = ('carpool.how_it_works', 'sleeper.packing', 'e_scooter.gear', 'cruise.cabin', 'hybrid.benefits', 'rail_time', 'bus_time') + tuple("%s.%s" % (c, k) for c in CITY for k in ("transport", "transit", "car"))


def ask(msg):
    return Bot(seed=1).respond(msg)


def mine(note):
    note = note or ""
    return note.startswith(PREFIX) or note in LIST_IDS or note in CELLS

# From tests/probes_transport.py.
PROBE_LANDS = [
    ("I'm trying to take better care of my car. How often should I rotate the tires?", 'transport.car_care.tire_rotation'),
    ("I'm looking for information about oil changes. How often should I get one?", 'transport.car_care.oil_change'),
    ("I'm wondering when I should replace my brake pads.", 'transport.car_care.brake_pads'),
    ("I'm worried my car battery is getting old. How long do car batteries usually last?", 'transport.car_care.battery_life'),
    ("I'm looking for information about windshield wipers. How often should I replace them?", 'transport.car_care.wipers'),
    ("I'm trying to save money on car maintenance. Do I really need to change the air filter?", 'transport.car_care.air_filter'),
    ("I'm looking for a car maintenance schedule. How often should my car be serviced?", 'transport.car_care.service_schedule'),
    ("I'm wondering if my tires are worn out. How do I know when I need new ones?", 'transport.car_care.new_tires'),
    ("I'm getting my car ready for winter. What should I check?", 'transport.car_care.winter_prep'),
    ("I'm wondering what antifreeze actually does in a car.", 'transport.car_care.coolant'),
    ("I'm having trouble with my car battery. It keeps dying. What could be causing it?", 'transport.car_trouble.battery_keeps_dying'),
    ("I'm on the side of the road with a flat tire. How do I change it?", 'transport.car_trouble.flat_tire'),
    ("I'm hearing a squeaking noise every time I brake. Is that dangerous?", 'transport.car_trouble.brake_noise'),
    ("I'm driving and the check engine light just came on. What should I do?", 'transport.car_trouble.check_engine_light'),
    ("I'm hearing a grinding noise when I turn the steering wheel. What could it be?", 'transport.car_trouble.noise_when_turning'),
    ("I'm stuck with a dead battery. How do I jump-start my car?", 'transport.car_trouble.jump_start'),
    ("I'm worried because my car overheated on the highway. What should I do?", 'transport.car_trouble.overheating'),
    ("I'm seeing a puddle of fluid under my car. How can I tell what's leaking?", 'transport.car_trouble.fluid_leak'),
    ("I'm noticing my steering wheel shakes at high speeds. What causes that?", 'transport.car_trouble.shaking'),
    ("I'm having trouble starting my car in the morning. The lights come on but the engine won't turn over. What's wrong?", 'transport.car_trouble.wont_start'),
    ("I'm wondering what to do if my car breaks down on the highway.", 'transport.car_trouble.breakdown'),
    ("I'm smelling something burning when I drive. Should I be worried?", 'transport.car_trouble.burning_smell'),
    ("I'm stuck in the snow and my wheels keep spinning. How do I get out?", 'transport.car_trouble.stuck_snow'),
    ("I'm having trouble with my car pulling to one side. What could cause that?", 'transport.car_trouble.pulling'),
    ("I'm buying my first used car. What should I check before I buy it?", 'transport.car_buying.used_car_check'),
    ("I'm going to a car dealership this weekend. How do I negotiate a better price?", 'transport.car_buying.negotiate'),
    ("I'm 22 and planning a road trip. Can I rent a car if I'm under 25?", 'transport.car_buying.rent_under_25'),
    ("I'm buying a car and the dealer is offering an extended warranty. Is it worth it?", 'transport.car_buying.extended_warranty'),
    ("I'm a college student looking for my first car. How much should I spend?", 'transport.car_buying.budget'),
    ("I'm looking at used cars. How many miles is too many?", 'transport.car_buying.used_mileage'),
    ("I'm selling my old car. How do I get the best price for it?", 'transport.car_buying.sell'),
    ("I'm looking for information about car loans. What should I know before I get one?", 'transport.car_buying.loan'),
    ("I'm learning to drive. Any tips for my first time on the highway?", 'transport.driving.highway_first_time'),
    ("I'm taking my driving test next week and I'm nervous. Any advice?", 'transport.driving.test'),
    ("I'm a new driver. Who has the right of way at a four-way stop?", 'transport.driving.four_way_stop'),
    ("I'm visiting the US. Is it legal to turn right on a red light?", 'transport.driving.right_on_red'),
    ("I'm nervous about merging onto the highway. How do I do it safely?", 'transport.driving.merging'),
    ("I'm wondering what to do when an ambulance comes up behind me.", 'transport.driving.emergency_vehicle'),
    ("I'm not comfortable driving at night. How can I stay safe?", 'transport.driving.night'),
    ("I'm learning the rules of the road. What does a yellow traffic light mean?", 'transport.driving.yellow_light'),
    ("I'm 15 and want to start driving. How old do you have to be to get a license?", 'transport.driving.driving_age'),
    ("I'm teaching my daughter to drive. How many hours should she practice before the test?", 'transport.driving.practice_hours'),
    ("I'm looking for information about speed limits on highways.", 'transport.driving.speed_limits'),
    ("I'm spending too much on gas. How can I save?", 'transport.fuel.save_gas'),
    ("I'm wondering whether using the AC uses more gas than opening the windows.", 'transport.fuel.ac_vs_windows'),
    ("I'm trying to improve my gas mileage. What's the most fuel-efficient speed?", 'transport.fuel.efficient_speed'),
    ("I'm wondering if premium gas is worth it for my car.", 'transport.fuel.premium'),
    ("I'm a new driver. Any tips for parking in a tight spot?", 'transport.driving.tight_spot'),
    ("I'm going downtown for a concert. How can I find cheap parking?", 'transport.driving.city_parking'),
    ("I'm always forgetting where I parked. Any tricks?", 'transport.driving.find_parked_car'),
    ("I'm learning to drive. How do I back into a parking space?", 'transport.driving.back_in'),
    ("I'm worried about a parking ticket I got in a rental car. What happens now?", 'transport.driving.rental_ticket'),
    ("I'm learning to park on hills. Which way should I turn my wheels?", 'transport.driving.hill_parking'),
    ("I'm new to the city. Should I stand on the left or right on the escalator?", 'transport.riding.escalator'),
    ("I'm getting an electric scooter. Do I need to wear a helmet?", 'e_scooter.gear'),
    ("I'm new to cycling on the road. How do I signal a turn?", 'transport.cycling.hand_signals'),
    ("I'm riding my bike a lot. How often should it be serviced?", 'transport.cycling.service_interval'),
    ("I'm looking for information about bike helmets. How do I know if one fits?", 'transport.cycling.helmet_fit'),
    ("I'm planning a trip to an island. Can I bring my car on the ferry?", 'transport.riding.car_on_ferry'),
    ("I'm booking a cruise. Is a balcony cabin worth the extra money?", 'cruise.cabin'),
    ("I'm packing for a flight. Can I bring liquids through security?", 'transport.flight_day.liquids'),
    ("I'm at the airport and my flight just got cancelled. What should I do?", 'transport.flight_day.cancelled'),
    ("I'm worried about missing my connecting flight. What happens if I do?", 'transport.flight_day.missed_connection'),
    ("I'm booking a flight with a layover. How much time do I need between flights?", 'transport.flight_day.layover_length'),
    ("I'm looking for information about TSA PreCheck. Is it worth it?", 'transport.flight_day.precheck'),
    ("I'm flying soon. How do I choose a good seat on the plane?", 'transport.flight_day.seat'),
    ("I'm curious why some people get motion sickness and others don't.", 'transport.riding.motion_sickness_why'),
    ("I'm wondering if ginger really helps with motion sickness.", 'transport.riding.ginger'),
    ("I'm interested in old cars. What was the Model T?", 'transport.history.model_t'),
    ("I'm learning about inventions. Who invented the traffic light?", 'transport.history.traffic_light'),
    ("I'm looking for information about car seats for my baby.", 'transport.driving.car_seats'),
    ("I'm looking for information about toll roads.", 'transport.driving.tolls'),
    ("I'm looking for information about vanpools. How do they work?", 'carpool.how_it_works'),
    ("I'm looking for a cheap way to get to the airport.", 'transport.around.airport_transfer'),
    ("I'm wondering if it's safe for my kids to walk to school.", 'transport.walking.kids_to_school'),
    ("I'm planning to walk to work. How long does it take to walk a mile?", 'transport.walking.mile_time'),
    ("I'm thinking of commuting by bike. How do I avoid arriving sweaty?", 'transport.cycling.sweat'),
    ("I'm interested in bike sharing. How much does it cost?", 'transport.cycling.bike_share_cost'),
    ("I'm interested in learning about light rail. How is it different from a subway?", 'transport.around.light_rail'),
    ("I'm thinking of buying an SUV. What are the pros and cons?", 'transport.car_buying.suv_pros_cons'),
    ("I'm looking for a family car. What should I consider?", 'transport.car_buying.family_car'),
    ("I'm taking an overnight train. What should I pack?", 'sleeper.packing'),
    ("I'm looking for information about airline baggage fees.", 'transport.flight_day.bag_fees'),
    ("I'm planning a road trip. What should I pack in the car?", 'transport.driving.road_trip_packing'),
    ("I'm wondering why traffic jams happen even when there's no accident.", 'transport.driving.traffic_jams_why'),
    ("I'm interested in learning about how traffic lights work.", 'transport.driving.traffic_lights_how'),
    ("I'm dealing with aggressive drivers on my commute. How should I handle road rage?", 'transport.driving.road_rage'),
    ("I'm trying to get from the airport to my hotel. What are my options?", 'transport.around.airport_transfer'),
    ("I'm looking for information about park and ride lots.", 'transport.around.park_and_ride'),
    ("I'm interested in electric buses. Are they better than diesel ones?", 'transport.around.electric_buses'),
    ("I'm considering buying a hybrid. What are the main advantages over a regular car?", 'hybrid.benefits'),
    ("I'm looking for a reliable used car. Which brands are most dependable?", 'transport.car_buying.reliable'),
    ("I'm flying out tomorrow and plan to drive to the airport. Is airport parking expensive?", 'transport.driving.airport_parking'),
    ("I'm visiting Washington DC soon. What is the subway system called there?", 'washington_dc.transit'),
    ("I'm visiting Chicago soon. What is the main train system?", 'chicago.transit'),
    ("I'm planning a road trip to the mountains. Do I need to prepare my car?", 'transport.car_care.road_trip_check'),
    ("I'm planning a road trip and wondering how often I should stop to rest.", 'transport.driving.road_trip_breaks'),
    ("I'm thinking of buying an electric car. Where can I charge it?", 'transport.fuel.find_chargers'),
    ("I'm looking for a scenic drive for a weekend trip. Any recommendations?", 'transport.driving.scenic_drives'),
    ("I'm trying to get to the airport. What's the quickest way?", 'transport.around.airport_transfer'),
    ("I'm thinking of getting a car, but I don't know much about car maintenance.", 'transport.car_care.service_schedule'),
    ("I'm interested in learning about high-speed rail projects. Are there any in the US?", 'transport.around.us_high_speed_rail'),
    ("I'm looking for ways to reduce my carbon footprint when I travel. Any ideas?", 'transport.around.travel_footprint'),
    ("I'm looking for a parking spot downtown. Do you have any tips?", 'transport.driving.city_parking'),
    ("I'm looking for information about traffic laws. What's the speed limit on highways?", 'transport.driving.speed_limits'),
    ("I'm planning to take a cruise. What are the most popular cruise destinations?", 'transport.riding.cruise_destinations'),
    ("I'm interested in sailing. How do sailboats move against the wind?", 'transport.riding.sailing_upwind'),
    ("I'm looking for information about electric car charging stations. How do I find one?", 'transport.fuel.find_chargers'),
    ("I'm going to Madrid next month. How do I get around?", 'madrid.transport'),
    ("I'm planning a trip to Singapore. Is public transport good there?", 'singapore.transport'),
    ("I'm going to Prague. How does public transport work?", 'prague.transport'),
    ("I'm heading to Dubai. What's the best way to get around?", 'dubai.transport'),
    ("I'm going to Las Vegas. Do I need a car?", 'las_vegas.car'),
    ("I'm going to Istanbul. How do I get around the city?", 'istanbul.transport'),
    ("I'm visiting Miami. Is there a train from the airport?", 'miami.transport'),
    ("I'm going to New Orleans. How do I get around?", 'new_orleans.transport'),
    ("I'm visiting Florence. Should I rent a car?", 'florence.car'),
    ("I'm taking the train from New York to Washington DC. How long does it take?", 'rail_time'),
    ('How long is the train ride from London to Paris?', 'rail_time'),
    ("I'm planning to take the train from Rome to Florence. How long will it take?", 'rail_time'),
    ('How long does the bullet train from Tokyo to Kyoto take?', 'rail_time'),
    ("I'm taking the bus from New York to Boston. How long is the ride?", 'bus_time'),
    ('How long is the train from Chicago to Denver?', 'rail_time'),
    ("I'm taking a train from Madrid to Barcelona. How long is the trip?", 'rail_time'),
    ("I'm interested in electric vehicles. What are the main types?", 'transport.ev_types'),
    ("I'm learning about cars. What are the different types of car engines?", 'transport.engine_types'),
    ("I'm interested in cars. What are the different types of transmissions?", 'transport.transmission_types'),
    ("I'm learning about ships. What are the main types of ships?", 'transport.ship_types'),
    ("I'm interested in buses. What are the different types of buses?", 'transport.bus_types'),
    ("I'm learning about roads. What are the different types of roads?", 'transport.road_types'),
    ("I'm looking for information about different types of fuel. What kinds of gas are there?", 'transport.fuel_grades'),
    ("I'm interested in tires. What are the main types of tires?", 'transport.tire_types'),
    ("I'm interested in scooters. What are the different types of scooters?", 'transport.scooter_types'),
    ("I'm looking for information about taxis. What kinds of taxi services are there?", 'transport.taxi_kinds'),
    ("I'm learning about bikes. What are the different types of bike lanes?", 'transport.bike_lane_types'),
    ("I'm curious about airlines. What are the biggest airlines in the world?", 'transport.biggest_airlines'),
    ("I'm looking for a new car. What are some good family SUVs?", 'transport.family_suvs'),
    ("I'm interested in motorcycles. What are the most popular motorcycle brands?", 'transport.motorcycle_brands'),
    ("I'm interested in trains. What are some famous trains in the world?", 'transport.famous_trains'),
    ("I'm interested in airports. What are the biggest airports in the US?", 'transport.flight_day.biggest_us_airports'),
]

# Written after the entries, not in the probe file.
LANDS = [
    ('How often do tires need to be rotated?', 'transport.car_care.tire_rotation'),
    ('When do brake pads need replacing?', 'transport.car_care.brake_pads'),
    ("My car's battery keeps going dead overnight. Why?", 'transport.car_trouble.battery_keeps_dying'),
    ('What does it mean when the check engine light is on?', 'transport.car_trouble.check_engine_light'),
    ('What should I do if my engine overheats?', 'transport.car_trouble.overheating'),
    ('My car is leaking green fluid. What is it?', 'transport.car_trouble.fluid_leak'),
    ('Why does my car shake when I brake?', 'transport.car_trouble.shaking'),
    ('My car just clicks when I try to start it.', 'transport.car_trouble.wont_start'),
    ('How do you merge onto a busy freeway?', 'transport.driving.merging'),
    ('Can you turn right on red in California?', 'transport.driving.right_on_red'),
    ('What should I do when I hear a siren behind me?', 'transport.driving.emergency_vehicle'),
    ('How can I get better gas mileage?', 'transport.fuel.save_gas'),
    ('Is it better to use AC or open windows on the highway?', 'transport.fuel.ac_vs_windows'),
    ('Does my car need premium fuel?', 'transport.fuel.premium'),
    ('How do I sell my car for the most money?', 'transport.car_buying.sell'),
    ('How much car can I afford on my salary?', 'transport.car_buying.budget'),
    ('Is it smart to buy an extended warranty for a used car?', 'transport.car_buying.extended_warranty'),
    ('How long should a layover be for an international flight?', 'transport.flight_day.layover_length'),
    ('Is Global Entry worth it?', 'transport.flight_day.precheck'),
    ("Where's the best place to sit on a plane?", 'transport.flight_day.seat'),
    ('How much do airlines charge for checked bags?', 'transport.flight_day.bag_fees'),
    ("Why do I get carsick but my sister doesn't?", 'transport.riding.motion_sickness_why'),
    ('Which side of the escalator should I stand on?', 'transport.riding.escalator'),
    ('How do vanpools work?', 'carpool.how_it_works'),
    ('How long does it take to walk 2 miles?', 'transport.walking.mile_time'),
    ('How much does Citi Bike cost?', 'transport.cycling.bike_share_cost'),
    ("What's the cheapest way to get from the airport to downtown?", 'transport.around.airport_transfer'),
    ('What happens if my flight is canceled?', 'transport.flight_day.cancelled'),
    ('How do I keep from sweating on my bike commute?', 'transport.cycling.sweat'),
    ("What's the right way to park on a steep hill?", 'transport.driving.hill_parking'),
    ('I just got a car seat for my newborn. Which way should it face?', 'transport.driving.car_seats'),
    ('How do E-ZPass and toll roads work?', 'transport.driving.tolls'),
    ('My windshield wipers are streaking. Should I replace them?', 'transport.car_care.wipers'),
    ('What happens if I get a speeding ticket in a rental car?', 'transport.driving.rental_ticket'),
    ('How should I deal with someone tailgating me?', 'transport.driving.road_rage'),
    ('What are the different types of electric cars?', 'transport.ev_types'),
    ('What kinds of tires are there for cars?', 'transport.tire_types'),
    ('How long does the train take from Boston to New York?', 'rail_time'),
    ('How long is the bus ride from Chicago to Milwaukee?', 'bus_time'),
    ('What is the subway in Mexico City called?', 'mexico_city.transit'),
    ('What are some of the most famous trains?', 'transport.famous_trains'),
    ('How long does it take to get from Paris to Brussels by train?', 'rail_time'),
    ("I'm going to Prague next week. How do the trams and metro work?", 'prague.transport'),
    ("I'm visiting Washington DC with my kids. How do we get around?", 'washington_dc.transport'),
    ('What kinds of transmissions do cars have?', 'transport.transmission_types'),
    ('What are the main kinds of buses?', 'transport.bus_types'),
    ("I'm interested in boats and ships. What types of ships are there?", 'transport.ship_types'),
    ("I'm a nervous driver. How can I feel more confident?", 'transport.driving.anxiety'),
    ('I get nervous and my hands shake when driving. Any tips?', 'transport.driving.anxiety'),
    ('How many hours of driving per day is safe on a road trip?', 'transport.driving.daily_hours'),
    ("I'm planning a cross-country road trip. How many miles a day should I drive?", 'transport.driving.daily_hours'),
    ('How do I signal a lane change in my car?', 'transport.driving.lane_change'),
    ('What age can kids ride in the front seat?', 'transport.driving.front_seat'),
    ('My son is 10. Can he sit in the front seat?', 'transport.driving.front_seat'),
    ("I'm learning to drive. How do I change lanes safely?", 'transport.driving.lane_change'),
    ('What should I do if a police officer pulls me over?', 'transport.driving.pulled_over'),
    ('How do I get to the airport from downtown Boston?', 'transport.around.airport_transfer'),
    ("I'm visiting Chicago. What's the best way to get to the airport?", 'transport.around.airport_transfer'),
    ('Is it safe for my 9-year-old to walk to school alone?', 'transport.walking.kids_to_school'),
    ('I need to replace my car battery. How long do they usually last?', 'transport.car_care.battery_life'),
    ('How often should I get an oil change if I drive an old car?', 'transport.car_care.oil_change'),
    ('Can I put regular gas in a car that says premium recommended?', 'transport.fuel.premium'),
    ('My check engine light is flashing. What do I do?', 'transport.car_trouble.check_engine_light'),
    ('Is it worth getting an SUV for snow?', 'transport.car_buying.suv_pros_cons'),
    ('I want to buy a used car from a private seller. What should I check?', 'transport.car_buying.used_car_check'),
    ("I'm thinking of trading in my car at the dealership. Is it a good idea?", 'transport.car_buying.sell'),
    ('How do I get the best deal on a new car?', 'transport.car_buying.negotiate'),
    ("I'm flying tomorrow and my connecting flight is tight. What if I miss it?", 'transport.flight_day.missed_connection'),
    ("I'm booking a cruise to Alaska. Is a balcony worth it?", 'cruise.cabin'),
    ("I'm taking the ferry to Martha's Vineyard. Can I bring my car?", 'transport.riding.car_on_ferry'),
    ("I'm planning a road trip in California. Any scenic drives you'd recommend?", 'transport.driving.scenic_drives'),
    ("I'm traveling to Japan. How can I travel in an eco-friendly way?", 'transport.around.travel_footprint'),
    ("I'm going to Chicago. How do I get from O'Hare to downtown?", 'chicago.transport'),
]

# Other areas, and other senses of the same words.
NEAR_MISSES = [
    'My phone battery keeps dying. What can I do?',
    'My laptop overheats when I play games. Is that bad?',
    "My hands shake when I'm nervous. How do I stop it?",
    'I want to make a protein shake after my workout. Any recipes?',
    'How do I change the oil in my deep fryer?',
    'My kitchen sink is leaking. What should I do?',
    "There's a burning smell coming from my outlet. Is that dangerous?",
    'My house smells like gas. What should I do?',
    'How do I merge two PDF files?',
    'Our companies are merging. How do I deal with the change?',
    'How do I jump-start my career?',
    'What is the speed limit for an e-bike?',
    'My dog pulls on the leash. How do I stop it?',
    'Is antifreeze poisonous to dogs?',
    'How often should I change my furnace air filter?',
    'How do I fix a flat tire on my bike?',
    'My bike brakes are squeaking. How do I fix them?',
    'How do I signal to my team that I need help?',
    'Is it safe to walk alone at night in my neighborhood?',
    "What's the best way to get around Rome?",
    "I'm getting around on crutches after surgery. Any tips?",
    'Can I bring my dog to the airport?',
    'What should I do with my ticket for a concert that was cancelled?',
    "What's the best seat at a concert?",
    'How do I back up my iPhone?',
    'I want to get back into running. Any tips?',
    'How do I get rid of the smell in my car?',
    'Is it worth getting a warranty on my new laptop?',
    'How do I negotiate my salary?',
    "Can I rent an apartment if I'm under 25?",
    'How do I save money on my gas bill this winter?',
    "What's the best seat on a train?",
    'Should I bring sunscreen on my beach trip?',
    'My stomach feels queasy after eating. Should I try ginger?',
    'How do I fix a squeaky door?',
    'My washing machine shakes a lot. How do I fix it?',
    'My dog shakes when we drive in the car. Why?',
    'How many hours should a teenager sleep?',
    'How do I find my car keys?',
    'I lost my car keys. What should I do?',
    'How do I find the car I want to buy?',
    "What's the death toll of the Titanic?",
    "What's the best car seat cover?",
    'How do I keep my kids entertained on a road trip?',
    'What should I pack for a trip to Paris?',
    'What snacks should I bring on a road trip?',
    "I'm stuck in traffic. Why is traffic so bad today?",
    'How much does car maintenance cost per year?',
    "My Tesla's battery keeps dying. Why?",
    'Can I bring my bike on the ferry?',
    "What's the best balcony plant?",
    'Should I trade in my old phone?',
    "I'm selling my house. Any tips?",
    "What's a good game for a family car ride?",
    'My hotel cancelled my reservation. What can I do?',
    'Can I bring food through airport security?',
    'Can I bring my laptop through security?',
    'Why do dogs get car sick?',
    'Which is better, window or aisle seat on a train?',
    "I'm sweating a lot when I sleep. Why?",
    'How much does a bike cost?',
    'Is bike sharing safe?',
    'My shoes are too tight. How can I stretch them?',
    'How do I merge cells in Excel?',
    'Is the AC in my apartment using a lot of electricity?',
    'I keep forgetting where I parked my bike.',
    'Is it legal to use my phone while driving?',
    'My car insurance went up after a speeding ticket. Why?',
    'What are the types of blood vessels?',
    'What types of fuel should I eat before a marathon?',
    'What are the different types of engines in planes?',
    'What kinds of roads are best for cycling?',
    'What kinds of tires should I get for my bike?',
    'What are the different bus routes in my city?',
    'What is the most famous train station in the world?',
    'What are the most popular airlines for cheap flights to Europe?',
    'What kinds of search engines are there?',
    'What types of scooters are best for kids?',
    'What are the different types of relationships?',
]


class TransportSweepTest(unittest.TestCase):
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

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if mine(c.note):
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_probes_rarely_get_the_generic_reply(self):
        # Before the sweep 19 of the first 147 probes got the ask-for-details reply and 23 a wrong-topic
        # tip (a smoothie for a shaking steering wheel, Wi-Fi for a bike hand signal); now 2 of 301 do.
        generic = []
        for m in PROBES:
            c = ask(m)
            if c.module == "fallback" and not c.note:
                generic.append(m)
        self.assertLessEqual(len(generic), 4, generic)


if __name__ == '__main__':
    unittest.main()
