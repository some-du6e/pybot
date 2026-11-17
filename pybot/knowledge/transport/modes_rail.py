"""Trains and intercity travel: trains in general, high-speed rail, sleeper trains, intercity buses."""

from .modes_city import _RIDE_TIME

_FASTEST_TRAIN = (
    "The fastest trains in regular service are in China: the Shanghai Maglev has run at up to 431 km/h (268 mph), and "
    "Fuxing bullet trains cruise at 350 km/h (217 mph), the fastest wheel-on-rail service. The outright record is "
    "603 km/h (375 mph), set by Japan's L0 maglev in a 2015 test run.")
_LONGEST_TRAIN = (
    "The longest train journey is the Trans-Siberian Railway from Moscow to Vladivostok: 9,289 km (5,772 miles) across "
    "eight time zones, about six days without stopping off. In North America, VIA Rail's Canadian from Toronto to "
    "Vancouver takes about four days.")
_BIGGEST_HSR = (
    "China has the world's largest high-speed rail network, over 45,000 km (28,000 miles), more than the rest of the "
    "world combined. The biggest station by platforms is New York's Grand Central Terminal, with 44 platforms and 67 "
    "tracks.")
_TRAIN_MOTION = (
    "Sit facing forward near the middle of the car, where it sways least, and look out of the window at the horizon "
    "rather than at a screen or book. Fresh air, a light snack and a motion sickness tablet taken about an hour before "
    "the trip help too.")

MODES = [
    {"id": "train",
     "food": "You can eat and drink on most trains: bring your own food, or use the cafe or dining car on long-distance "
             "routes. Keep it neat and not too smelly, take your trash with you, and check the alcohol rules, since some "
             "commuter lines ban open alcohol while intercity trains usually allow it.",
     "arrive": "For most trains, getting to the station 15 to 20 minutes early is plenty to find your platform and car; "
               "allow 30 to 45 minutes at big stations or with lots of luggage. Eurostar is the exception: its "
               "airport-style checks close 30 minutes before departure, so arrive 60 to 90 minutes early.",
     "missed": "If you missed it because an earlier train was late, most operators let you take the next one at no extra "
               "cost. Otherwise, a cheap advance ticket tied to one train usually means buying a new ticket, while flexible "
               "tickets are valid on later trains, so ask the station staff first; they can often help.",
     "incentives": "Most rail operators offer discounts: in the US, Amtrak gives about 50% off for kids 2 to 12, 15% for "
                   "students, and 10% for seniors 65 and older and the military; in the UK, railcards for ages 16 to 30, "
                   "seniors, families and two people traveling together take a third off most fares. Booking early saves "
                   "the most.",
     "accessibility": "Most trains are wheelchair accessible, with accessible seating and restrooms and ramps or lifts at "
                      "the door, and operators like Amtrak and the UK's railways offer free help boarding and getting off "
                      "if you book it ahead. Mention it when you buy your ticket, and arrive a little early so staff can "
                      "meet you.",
     "productive": _RIDE_TIME,
     "keywords": ["train", "trains", "railway", "railways", "railroad", "railroads", "rail", "amtrak", "eurostar"],
     "names": [r"(the|a|an|by|on|this|that|next|last|first|my|our|your|any|which|what)"
               r" ((?!(bullet|sleeper|night|overnight|high|maglev|toy|model) )\w+ )?trains?",
               r"(regional|intercity|commuter|express|local|passenger|electric|amtrak|scenic|direct|long distance"
               r"|cross country) trains?",
               r"trains?(?= (station|stations|ticket|tickets|ride|rides|trip|trips|journey|journeys|travel|line|lines|pass|passes"
               r"|route|routes|car|cars|carriage|carriages|conductor|schedule|schedules|platform|platforms|seat|seats|service"
               r"|services|system|network|track|tracks|operator|operators|company|companies|crash|accident|accidents|window"
               r"|food|toilet|bathroom|wifi|wi fi|safety|etiquette|tips|advice))",
               r"trains(?! (for|to|with|at|hard|daily|every|me|us|him|her|them|dogs|horses|people|staff|employees|athletes))",
               r"railways?", r"railroads?", r"by rail", r"rail (travel|pass|passes|journey|journeys|trip|trips|ticket|tickets"
               r"|network|service|services|card|cards)", r"amtrak", r"eurostar", r"via rail"],
     "not": [r"potty train", r"(model|toy|gravy|wedding|dress|gown) trains?", r"train of thought", r"underground railroad"],
     "safety": "Yes, trains are one of the safest ways to travel, many times safer per mile than driving. Keep valuables "
               "on you and your bags in sight, stand behind the line on the platform, and on late or overnight trains "
               "choose a busy car or one near the conductor.",
     "benefits": "Trains take you city center to city center with no traffic or airport security, you can work, read or "
                 "stretch your legs on board, and seats are roomier than on a plane. They emit far less CO2 than driving "
                 "or flying, and for trips under about four hours they're often as fast door to door as a flight.",
     "downsides": "Trains can be pricey if you book late, and fixed routes and timetables mean you may still need a taxi "
                  "or bus at the other end. Delays and strikes happen, and in countries like the US long-distance service "
                  "is slow and infrequent outside the Northeast.",
     "cost": "Train fares depend a lot on timing: long-distance tickets booked weeks ahead for off-peak trains can cost "
             "half or less of a walk-up fare. Railcards and discounts for young people, seniors and families, rail passes "
             "for many trips and monthly passes for commuting cut costs further.",
     "first_time": "Buy your ticket online, in the operator's app or at the station machine (long-distance trains are "
                   "cheapest booked ahead), and get to the station 15 to 20 minutes early. Find your platform on the "
                   "departures board, check your car and seat number if it's reserved, and put big bags on the racks at "
                   "the ends of the car.",
     "tips": "Book long-distance trips early for the cheapest fares, pick a window seat facing forward, and bring snacks, "
             "water, a charger and headphones. Keep your ticket handy for the conductor, and set an alarm or follow the "
             "stops on your phone so you don't miss yours.",
     "tickets": "For long-distance trains, book online or in the operator's app as early as you can, since fares rise as "
                "seats sell and many routes open months ahead. Commuter and regional trains rarely need booking: buy at "
                "the machine or in the app, or tap a contactless card where accepted, and travel off-peak for lower "
                "fares.",
     "etiquette": "Sit in your reserved seat if you have one, keep bags on the rack rather than the seat beside you, and "
                  "stay quiet in quiet cars (no calls or speakerphone). Use headphones, take calls in the space between "
                  "cars, let people off before you board, and keep your feet off the seats.",
     "kids": "Kids travel cheaply by train: Amtrak gives children 2 to 12 half off, many European operators let under-4s "
             "to under-6s ride free, and family fares are common. Pack snacks, small toys or downloaded shows, and book a "
             "table seat so they have room to play.",
     "pets": "Many trains take pets: Amtrak allows small dogs and cats up to 20 lb (with the carrier) on most routes for "
             "a fee, UK trains carry up to two dogs per passenger free, and in much of Europe small pets in carriers "
             "ride free while bigger dogs need a leash and sometimes a ticket. Service animals ride everywhere.",
     "luggage": "Trains are generous with luggage: there's usually no weigh-in, just racks overhead and at the ends of "
                "each car, and Amtrak allows two carry-on bags and two personal items free. Many trains carry bikes too, "
                "but some routes need a bike reservation, so book it with your ticket.",
     "eco": "Trains are one of the lowest-carbon ways to travel: per passenger they emit roughly 70 to 90 percent less CO2 "
            "than driving alone or flying the same distance, and electric trains on clean power do even better. Swapping "
            "a short flight for a train is one of the biggest cuts you can make to a trip's footprint.",
     "motion_sickness": _TRAIN_MOTION,
     "speed": "Regular intercity trains run at about 125 to 200 km/h (80 to 125 mph), while high-speed trains like the "
              "TGV, the Shinkansen and China's Fuxing cruise at 300 to 350 km/h (186 to 217 mph). Commuter and local "
              "trains are slower because they stop so often.",
     "packing": "For a long train trip, pack snacks and a refillable water bottle, a charger or power bank, headphones, "
                "a book or downloaded shows, a light layer for the air conditioning, and wet wipes. Keep valuables and "
                "medicines in a small bag at your seat.",
     "history": "Richard Trevithick built the first working steam railway locomotive in Wales in 1804, and England's "
                "Stockton and Darlington Railway became the first public steam railway in 1825, with George "
                "Stephenson's engines. Electric trains followed in the 1880s, and Japan's first bullet train ran in 1964.",
     "records": {
         "fastest": _FASTEST_TRAIN,
         "longest": _LONGEST_TRAIN,
         "busiest": "Tokyo's Shinjuku Station is the world's busiest train station, with about 3.5 million passengers a "
                    "day. India's railways carry over 6 billion passengers a year, among the most of any network.",
         "biggest": _BIGGEST_HSR,
         "oldest": "The world's first public steam railway was England's Stockton and Darlington, opened in 1825, and the "
                   "Liverpool and Manchester Railway (1830) was the first intercity line. George Stephenson's Rocket, "
                   "built in 1829, set the pattern for steam locomotives."}},

    {"id": "high_speed",
     "downsides": "High-speed tickets can be expensive if you book late, the network only links major cities, and seats "
                  "usually need a reservation on busy routes. Some lines, like Eurostar, add airport-style security that "
                  "eats into the time savings.",
     "pets": "It depends on the line: Eurostar only carries guide and assistance dogs, while France's TGV, Germany's ICE "
             "and Italy's high-speed trains take small pets in carriers and bigger dogs on a leash, sometimes with a "
             "ticket. Japan's Shinkansen allows small pets in a carrier for a small fee.",
     "arrive": "Be on the platform about 10 to 15 minutes before a Shinkansen or TGV leaves, since high-speed trains depart "
               "on time and stop only briefly; allow longer at big stations. Eurostar has airport-style checks that close "
               "30 minutes before departure, so arrive 60 to 90 minutes early.",
     "tickets": "Book high-speed trains as early as you can: in Europe, advance fares open about three to six months out "
                "and can cost a fraction of the walk-up price, and most lines require a seat reservation. In Japan you can "
                "buy Shinkansen tickets on the day, but reserve a seat at busy times like holidays.",
     "keywords": ["high", "bullet", "shinkansen", "tgv", "acela", "maglev", "eurostar", "hsr", "fuxing", "ice", "ave"],
     "names": [r"high speed (train|trains|rail|railway|railways|line|lines)", r"bullet trains?", r"shinkansen", r"tgvs?",
               r"acela", r"maglevs?", r"ice (train|trains)", r"ave (train|trains)", r"hsr", r"fuxing"],
     "safety": "High-speed rail has an outstanding safety record: Japan's Shinkansen has carried over 10 billion "
               "passengers since 1964 without a single passenger death from a derailment or collision. Dedicated tracks "
               "with no road crossings and automatic braking systems are why.",
     "benefits": "For trips of about 300 to 800 km (200 to 500 miles), high-speed trains often beat flying door to door: "
                 "stations are in city centers, there's no security line, and you can board minutes before departure. "
                 "Seats are roomier, phones work the whole way, and the CO2 per passenger is a small fraction of a "
                 "flight's.",
     "first_time": "Reserve a seat ahead on busy routes, be on the platform about 10 minutes early (high-speed trains "
                   "leave on time and stop only briefly), and find your car number on the ticket and the platform "
                   "markings. Big suitcases go in the end-of-car racks, and some lines, like Japan's Tokaido Shinkansen, "
                   "need a booking for oversized bags.",
     "cost": "High-speed tickets are cheapest booked early: European operators sell advance fares from about 20 to 40 "
             "euros, and budget lines like Ouigo, Avlo and Iryo go lower. Japan's Shinkansen is pricier, about 14,000 yen "
             "one way from Tokyo to Kyoto, and fares there don't drop much with early booking.",
     "speed": "High-speed trains usually cruise at 250 to 350 km/h (155 to 217 mph): Japan's Shinkansen reaches 320 km/h, "
              "France's TGV and Spain's AVE about 300 to 320 km/h, and China's Fuxing 350 km/h, the fastest regular "
              "wheel-on-rail service.",
     "eco": "High-speed rail is far greener than flying: a trip like London to Paris on the Eurostar emits around 90 "
            "percent less CO2 per passenger than the flight, and electric trains get cleaner as the grid does.",
     "how_it_works": "A maglev train has no wheels touching the track: powerful magnets lift it about a centimeter above "
                     "the guideway and pull it forward, so there's almost no friction. That's how Shanghai's maglev and "
                     "Japan's test trains reach 430 to 600 km/h.",
     "history": "Japan opened the first high-speed railway, the Tokaido Shinkansen between Tokyo and Osaka, in 1964, just "
                "before the Tokyo Olympics. France followed with the TGV in 1981, and China now has the world's largest "
                "network, over 45,000 km.",
     "records": {"fastest": _FASTEST_TRAIN, "biggest": _BIGGEST_HSR, "longest": _BIGGEST_HSR}},

    {"id": "sleeper",
     "downsides": "Sleeper trains can be pricey for a private cabin, beds are narrow, and shared couchettes mean strangers, "
                  "snoring and less sleep than in a hotel. Departures are limited to a route or two a night, and delays can "
                  "mean a late arrival.",
     "etiquette": "In a shared couchette, keep the lights and talking low once people start to sleep, store your bags "
                  "under the bunks or in the racks, and agree on the window and the light with your neighbors. Lower-bunk "
                  "passengers usually let others sit on their bunk until bedtime.",
     "pets": "Some sleeper trains take pets: ÖBB's Nightjet allows dogs in booked whole compartments, and Amtrak takes small "
             "pets on some routes, but many other night trains only carry service animals. Check the operator and book "
             "the pet's place with your ticket.",
     "food": "Most sleeper trains have a dining or cafe car, or an attendant selling drinks and snacks, and many sleeper "
             "fares include a simple breakfast. Bring your own snacks and water too, since the cafe may close late at "
             "night.",
     "packing": "Pack a small overnight bag you can keep in your berth, with the big luggage on the rack: earplugs and an "
                "eye mask, a light layer since cabins run warm or cold, slippers or flip-flops, toiletries, water and "
                "snacks, and a phone charger or power bank. Sleep with your valuables beside you.",
     "arrive": "Arrive about 20 to 30 minutes before a sleeper train leaves: boarding often opens 30 minutes early, and it's "
               "easier to settle into your berth before the train fills up.",
     "tickets": "Book sleeper trains early, since berths and private cabins sell out, often weeks ahead in summer; most "
                "open for booking about three to six months in advance. You choose a seat, a bunk in a shared couchette, "
                "or a private sleeper cabin.",
     "keywords": ["sleeper", "night", "overnight", "couchette", "couchettes", "nightjet", "sleeping"],
     "names": [r"sleeper (train|trains|car|cars|cabin|cabins|berth|berths|compartment|compartments|service|services)",
               r"(night|overnight) (train|trains)", r"couchettes?", r"nightjet", r"caledonian sleeper", r"night riviera",
               r"sleeping (car|cars|berth|berths|compartment|compartments)"],
     "carried": False,
     "first_time": "On a sleeper train you book a seat, a bunk in a shared couchette (usually four or six berths), or a "
                   "private compartment with a proper bed. Bedding is provided in berths, so bring earplugs, an eye mask, "
                   "slippers, water and a snack, keep valuables in your bunk with you, and lock the door at night.",
     "safety": "Sleeper trains are safe, especially in a private compartment you can lock from the inside. In a shared "
               "couchette, keep your passport, phone and wallet in your bunk with you, and some operators, like ÖBB's "
               "Nightjet, offer women-only compartments.",
     "cost": "A seat is the cheapest way to go overnight, a couchette bunk costs a bit more, and a private sleeper cabin "
             "can cost as much as a hotel room, but you save a night's accommodation and wake up in the city center. "
             "Booking a few months ahead gets the best prices.",
     "benefits": "A sleeper train saves you a hotel night and a day of travel: you board in the evening, sleep, and "
                 "arrive in the city center in the morning. You skip airport security and liquid rules, get more space "
                 "than on a plane, and the CO2 footprint is a fraction of flying.",
     "sleep": "To sleep well on a sleeper train, book a lower berth or a private cabin, bring earplugs, an eye mask and a "
              "light layer, and skip heavy food and alcohol before bed. Keep water and your phone within reach so you "
              "don't have to climb down in the night.",
     "kids": "Kids usually love sleeper trains. Book a private family compartment so you can lock the door and stay "
             "together, bring pajamas, a favorite toy and snacks, and check the child fares, since young children often "
             "ride free if they share a berth.",
     "records": {"longest": _LONGEST_TRAIN}},

    {"id": "coach",
     "downsides": "Intercity buses are slower than trains, get stuck in traffic, and seats are tighter, so overnight rides "
                  "can be tiring. Stations and curbside stops are sometimes on the edge of town, and restrooms are basic.",
     "etiquette": "Keep your bag under your seat or in the rack rather than on the seat next to you, use headphones, keep "
                  "calls short and quiet, and recline slowly, especially at night. Skip smelly food, and be back on time "
                  "at rest stops, since drivers may leave without you.",
     "pets": "Most intercity buses, including Greyhound and FlixBus in the US, don't allow pets, only service animals, "
             "though some operators in Europe take small pets in carriers. Check before you book, or take a train or "
             "drive with a pet.",
     "kids": "Kids usually ride intercity buses at a discount, and young children may need to travel with an adult (often "
             "under 15 or 16, depending on the company). Bring snacks, headphones and downloaded shows, and sit near the "
             "front if they get motion sick.",
     "food": "Snacks and drinks are fine on most intercity buses, but skip hot or smelly food, and alcohol is usually "
             "banned. Bring water and snacks, since rest stops can be a couple of hours apart.",
     "arrive": "Arrive 15 to 30 minutes before an intercity bus leaves, so you can find the stop and load your bag into the "
               "hold; drivers usually leave on time and won't wait. Stops can be curbside rather than at a station, so "
               "check the exact spot on your ticket.",
     "missed": "Most intercity bus companies treat a missed bus as a no-show, so you'll usually need a new ticket. Some, "
               "like FlixBus, let you change your trip online up to shortly before departure for a small fee, so if "
               "you're running late, change it before the bus leaves.",
     "tickets": "Book intercity bus tickets online or in the operator's app; prices rise as seats fill, so a week or more "
                "ahead is cheapest. You'll get an e-ticket with a QR code to show the driver on your phone, so you "
                "usually don't need to print anything.",
     "productive": _RIDE_TIME,
     "keywords": ["coach", "coaches", "intercity", "greyhound", "flixbus", "megabus", "distance", "overnight", "national"],
     "names": [r"coach(es)? (bus|buses|trip|trips|journey|journeys|ride|rides|travel|ticket|tickets|station|stations|tour|tours"
               r"|holiday|holidays|company|companies|service|services)",
               r"by coach", r"(on|take|taking|took|book|booking|catch|catching) (a|the) coach(?! (for|to|who|of|class))",
               r"(intercity|long distance|cross country|overnight|night) (bus|buses|coach|coaches)",
               r"greyhound (bus|buses|ticket|tickets|trip|trips|station|ride|rides)", r"flixbus", r"megabus",
               r"national express"],
     "not": [r"coach class", r"(soccer|football|basketball|baseball|team|life|career|fitness|swim|tennis|running|voice) coach"],
     "benefits": "Intercity buses are usually the cheapest way between cities, with operators like FlixBus, Megabus, "
                 "Greyhound and National Express selling early tickets for a few dollars or euros. They stop in or near "
                 "city centers, often have Wi-Fi and power outlets, and include a big bag in the hold.",
     "first_time": "Book online or in the company's app for the lowest fares, get there 15 to 30 minutes early to load "
                   "your bag into the hold, and keep valuables, snacks, water and a charger with you. Check whether the "
                   "stop is a station or a curbside pickup, and bring a neck pillow and headphones for a long ride.",
     "safety": "Intercity buses are very safe, far safer per mile than driving. Choose a well-known operator, keep your "
               "passport, wallet and phone on you rather than in the overhead rack, put a name tag on your checked bag, "
               "and on overnight trips keep your small bag on your lap or between your feet.",
     "cost": "Intercity bus tickets are usually the cheapest option: booked a week or more ahead, they often cost under "
             "$20 or 20 euros even for trips of several hours, while last-minute and holiday fares can be two or three "
             "times that. Prices rise as seats fill, so book early and travel midweek.",
     "luggage": "Most intercity buses include one large bag in the hold and a small carry-on at your seat, with extra or "
                "oversized items like bikes and skis for a fee, so check your operator's allowance before you go. Keep "
                "valuables, medicines and chargers in your carry-on.",
     "motion_sickness": "Sit near the front facing forward, where the ride is smoothest, and look out at the road ahead "
                        "rather than at your phone. Open the air vent, skip a heavy meal before the ride, and take a motion "
                        "sickness tablet like Dramamine about an hour before you leave."},
]
