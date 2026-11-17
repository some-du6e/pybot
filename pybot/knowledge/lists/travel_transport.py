"""Travel and transportation: kinds of trips, resorts, vehicles, insurance and getting around."""

_EV = ["electric car*", "electric vehicle*", "ev", "evs", "tesla*", "electric suv*"]

LISTS = [
    # ---- travel
    {"id": "travel.solo_destinations",
     "any": ["destination*", "place*", "countr*", "cities", "city", "spot*", "where to go", "vacation*", "trip*",
             "getaway*", "holiday*"],
     "also": [["solo", "alone", "by myself", "on my own", "single travel*"]],
     "answers": ["Great destinations for solo travelers are Japan (very safe, with excellent trains), "
                 "Portugal, Iceland, New Zealand, Thailand, Ireland and Costa Rica. They combine safety, easy "
                 "transport and lots of fellow travelers, so it's easy to join tours or meet people in "
                 "hostels."]},
    {"id": "travel.all_inclusive",
     "any": ["all inclusive*", "all inclusive resort*", "resort*"],
     "also": [["all inclusive*", "resort*"]],
     "not": ["ski*", "spa*", "wellness"],
     "answers": ["Popular all-inclusive brands are Sandals and Beaches (Caribbean, adults-only and family "
                 "versions), Club Med (worldwide, great kids' clubs and activities), Excellence and Secrets "
                 "resorts in Mexico and the Dominican Republic, and Hyatt Ziva and Zilara. Cancun, Punta Cana "
                 "and Jamaica are the classic all-inclusive spots."]},
    {"id": "travel.beach_destinations",
     "any": ["beach destination*", "beach vacation*", "beach holiday*", "beaches", "beach town*", "beach spot*",
             "islands", "tropical destination*", "island getaway*", "island vacation*", "island holiday*",
             "island destination*", "island hopping", "tropical island*", "tropical getaway*", "tropical vacation*"],
     "not": ["pack*", "wear", "clothes", "read*"],
     "answers": ["Famous beach destinations include Hawaii (Maui and Kauai), Cancun and Tulum in Mexico, the "
                 "Maldives, Bali, the Greek islands, the Amalfi Coast, Phuket in Thailand, and Caribbean "
                 "islands like Aruba, Turks and Caicos and the Bahamas."]},
    {"id": "travel.adventure",
     "any": ["adventure spot*", "adventure destination*", "adventure trip*", "adventure travel*",
             "adventurous destination*", "places for adventure", "adventure vacation*", "adventure holiday*"],
     "answers": ["Top adventure destinations are New Zealand (bungee jumping and hiking), Costa Rica "
                 "(zip-lining, rafting and volcanoes), Iceland (glaciers and ice caves), Patagonia, Nepal for "
                 "trekking, Moab in Utah for canyons and mountain biking, and Interlaken in Switzerland for "
                 "paragliding."]},
    {"id": "travel.off_beaten_path",
     "any": ["off the beaten path", "hidden gem*", "underrated destination*", "less touristy", "lesser known",
             "undiscovered"],
     "answers": ["Wonderful places off the beaten path include the Azores in Portugal, Slovenia's Lake Bled and "
                 "Julian Alps, Georgia (the country), the Faroe Islands, Albania's coast, Oaxaca in Mexico, "
                 "Luang Prabang in Laos and Colombia's coffee region. They're beautiful and far less crowded "
                 "than the classics."]},
    {"id": "travel.vacation_types",
     "any": ["type* of vacation*", "kind* of vacation*", "types of trips", "kinds of trips", "vacation type*",
             "type of holiday", "types of holiday*", "kinds of holiday*", "type of trip", "vacation idea*",
             "trip idea*", "getaway idea*", "travel idea*", "vacation*", "getaway*"],
     "not": ["solo", "alone", "beach*", "ski*", "family", "kids", "pack*", "budget", "cheap", "spot*",
             "destination*", "home", "rental*", "photo*", "camera*", "insurance", "work", "mountain*", "retreat*",
             "wellness", "train*", "cruise*", "resort*", "all inclusive"],
     "weight": -0.02,
     "answers": ["Popular kinds of vacation are beach holidays, city breaks, road trips, cruises, "
                 "all-inclusive resorts, national park and hiking trips, ski trips, and cultural trips to "
                 "places like Rome, Kyoto or Paris. Mixing a few city days with a few relaxing ones works "
                 "well for most people."]},
    {"id": "travel.family_vacations",
     "any": ["vacation*", "trip*", "destination*", "getaway*", "holiday destination*", "places to go", "spot*"],
     "also": [["family", "families", "kids", "children", "toddler*"]],
     "not": ["pack*", "road trip*", "game*", "car"],
     "answers": ["Great family vacation ideas are Walt Disney World or Disneyland, national parks like "
                 "Yellowstone and the Grand Canyon, beach towns like San Diego or Outer Banks, all-inclusive "
                 "resorts with kids' clubs, a cruise, a lake cabin, and cities with great museums like "
                 "Washington, D.C. or London."]},
    {"id": "travel.budget_destinations",
     "any": ["destination*", "place*", "countr*", "vacation*", "trip*", "getaway*", "spot*"],
     "also": [["cheap", "budget", "affordable", "inexpensive", "low cost", "on a budget"]],
     "not": ["flight*", "hotel*", "car"],
     "answers": ["Great budget destinations are Vietnam, Thailand, Mexico, Portugal, Colombia, Indonesia "
                 "(Bali), Hungary (Budapest), Greece outside peak season and Morocco. Traveling in shoulder "
                 "season and staying in guesthouses or hostels stretches your money furthest."]},
    {"id": "travel.mountain_retreats",
     "any": ["mountain retreat*", "mountain getaway*", "mountain town*", "mountain destination*",
             "mountain vacation*", "mountain resort*", "cabin getaway*", "mountain holiday*", "mountain cabin*"],
     "answers": ["Lovely mountain retreats include Banff and Lake Louise in Canada, Aspen and Telluride in "
                 "Colorado, Lake Tahoe, the Great Smoky Mountains around Gatlinburg, Zermatt or Grindelwald in "
                 "the Swiss Alps, the Dolomites in Italy and Queenstown in New Zealand. A cabin with a "
                 "fireplace near good hiking trails is the classic choice."]},
    {"id": "travel.wellness_retreats",
     "any": ["wellness retreat*", "yoga retreat*", "spa retreat*", "wellness resort*", "health retreat*",
             "meditation retreat*", "spa resort*", "wellness trip*", "wellness vacation*", "retreat*"],
     "not": ["mountain*", "company", "corporate", "team"],
     "answers": ["Popular wellness retreats include Canyon Ranch and Miraval in Arizona, Kamalaya in Thailand, "
                 "Ananda in the Himalayas in India, SHA Wellness Clinic in Spain, and yoga retreats in Ubud, "
                 "Bali and Tulum, Mexico. Pick one that matches your goal: yoga, fitness, healthy food or pure "
                 "rest."]},
    {"id": "travel.cruises",
     "any": ["cruise line*", "cruise*"],
     "answers": ["Popular cruise lines are Royal Caribbean (huge ships with lots of activities), Carnival (fun "
                 "and affordable), Norwegian (relaxed, flexible dining), Disney Cruise Line (great for "
                 "families), Princess and Celebrity (more refined), and Viking for river and adults-only ocean "
                 "cruises. The Caribbean and Alaska are the most popular routes."]},
    {"id": "travel.national_parks",
     "any": ["national park*"],
     "answers": ["The most popular US national parks are Great Smoky Mountains, Grand Canyon, Zion, "
                 "Yellowstone, Yosemite, Rocky Mountain, Acadia, Olympic and Glacier. Yellowstone and Yosemite "
                 "are iconic, while Zion and Acadia are great for shorter trips."]},
    {"id": "travel.ski_resorts",
     "any": ["ski resort*", "ski destination*", "places to ski", "ski area*", "ski trip*", "snowboard*",
             "skiing"],
     "also": [["resort*", "destination*", "place*", "where", "trip*", "mountain*", "area*", "spot*"]],
     "not": ["pack*", "wear", "bring", "clothes", "clothing", "outfit*", "essential*", "layer*", "gear"],
     "answers": ["Famous ski resorts include Whistler Blackcomb in Canada, Vail, Aspen and Park City in the US, "
                 "Zermatt and St. Moritz in Switzerland, Chamonix in France, and Niseko in Japan for its deep "
                 "powder snow. Smaller local hills are cheaper and great for learning."]},
    {"id": "travel.road_trips",
     "any": ["road trip*", "scenic drive*", "drives", "driving route*"],
     "not": ["song*", "music", "playlist*", "snack*", "game*", "pack*", "essential*", "new york to los angeles",
             "cross country"],
     "answers": ["Famous road trips include Route 66 from Chicago to Santa Monica, California's Pacific Coast "
                 "Highway, the Blue Ridge Parkway, the Overseas Highway to Key West, Utah's national parks loop, "
                 "Australia's Great Ocean Road and Iceland's Ring Road."]},
    {"id": "travel.road_trip_games",
     "any": ["game*", "activit*", "things to do"],
     "also": [["road trip*", "car ride*", "long drive*", "in the car"]],
     "answers": ["Fun road trip games are I Spy, the license plate game, 20 Questions, the alphabet game "
                 "(find A to Z on signs), Would You Rather, car karaoke and audiobook or podcast marathons. For "
                 "kids, travel bingo cards and a 'next stop' guessing game keep things lively."]},
    {"id": "travel.road_trip_snacks",
     "any": ["snack*", "food*"],
     "also": [["road trip*", "car ride*", "long drive*", "travel*", "plane", "flight*"]],
     "answers": ["Good travel snacks are trail mix, nuts, beef jerky, cheese sticks, granola bars, apples and "
                 "clementines, grapes, pretzels, crackers and peanut butter sandwiches. Pack plenty of water, "
                 "and avoid anything greasy or messy to eat in a moving car."]},
    {"id": "travel.apps",
     "any": ["travel app*", "app*", "website*", "sites", "tools"],
     "also": [["travel*", "trip*", "vacation*", "flight*", "booking", "abroad"]],
     "not": ["pack*", "insurance", "language*", "photo*"],
     "answers": ["Handy travel apps are Google Maps (download offline maps), Google Translate, Skyscanner and "
                 "Hopper for cheap flights, Booking.com and Airbnb for stays, TripIt to organize your plans, "
                 "Rome2Rio for getting between places, and XE for exchange rates."]},
    {"id": "travel.wonders",
     "any": ["wonders of the world", "seven wonders", "7 wonders", "new seven wonders", "new 7 wonders", "wonders"],
     "not": ["ancient", "natural wonder*", "hit wonder*"],  # one-hit wonders are music.one_hit_wonders
     "answers": ["The New Seven Wonders of the World are the Great Wall of China, Petra in Jordan, Christ the "
                 "Redeemer in Brazil, Machu Picchu in Peru, Chichen Itza in Mexico, the Colosseum in Rome and "
                 "the Taj Mahal in India. The Great Pyramid of Giza is the only ancient wonder still "
                 "standing."]},
    {"id": "travel.ancient_wonders",
     "any": ["wonders of the ancient world", "ancient wonder*", "seven wonders", "7 wonders", "wonders"],
     "also": [["ancient"]],
     "answers": ["The Seven Wonders of the Ancient World were the Great Pyramid of Giza, the Hanging Gardens of "
                 "Babylon, the Statue of Zeus at Olympia, the Temple of Artemis at Ephesus, the Mausoleum at "
                 "Halicarnassus, the Colossus of Rhodes and the Lighthouse of Alexandria. Only the Great "
                 "Pyramid still stands."]},
    {"id": "travel.natural_wonders",
     "any": ["natural wonder*", "natural landmark*"],
     "answers": ["Famous natural wonders include the Grand Canyon, the Great Barrier Reef, Mount Everest, "
                 "Victoria Falls, the Northern Lights, Paricutin volcano, the harbor of Rio de Janeiro, Ha Long "
                 "Bay and the Amazon rainforest."]},
    {"id": "travel.accommodation",
     "any": ["accommodation*", "lodging*", "place to stay", "places to stay", "where to stay", "types of stay*",
             "stays"],
     "not": ["japan*", "tokyo", "kyoto", "new york", "nyc", "paris", "london", "rome"],
     "answers": ["Common types of accommodation are hotels, vacation rentals like Airbnb or Vrbo, hostels "
                 "(cheap, social and great for solo travelers), bed-and-breakfasts, guesthouses, resorts, "
                 "campsites and glamping, and motels for road trips. Rentals with a kitchen save money for "
                 "families and longer stays."]},
    {"id": "travel.japan_stays",
     "any": ["accommodation*", "lodging*", "place to stay", "places to stay", "where to stay", "hotel*",
             "option*", "stays"],
     "also": [["japan*", "tokyo", "kyoto", "osaka"]],
     "answers": ["In Japan you can stay in Western-style hotels, budget business hotels (like Toyoko Inn or APA), "
                 "a traditional ryokan with tatami rooms, futons and often a hot spring bath, capsule hotels, "
                 "guesthouses and hostels, or vacation rentals. One night in a ryokan is a highlight of any "
                 "trip."]},
    {"id": "travel.essentials",
     "any": ["travel essential*", "packing list*", "things to pack", "things i should pack", "what to pack",
             "items to pack", "essentials", "things to bring", "must haves", "must have items"],
     "also": [["travel*", "trip*", "vacation*", "flight*", "pack*", "carry on", "luggage", "abroad"]],
     "not": ["beach*", "camp*", "hik*", "ski*", "festival*", "baby", "hospital*"],
     "answers": ["Travel essentials are your passport or ID, phone and charger with a universal adapter, a "
                 "small first aid kit and any medicines, a reusable water bottle, comfortable walking shoes, "
                 "layers you can mix and match, toiletries in travel sizes, and copies of bookings on your "
                 "phone. Packing cubes keep it all organized."]},
    {"id": "travel.beach_packing",
     "any": ["essential*", "things to pack", "things to bring", "what to pack", "items", "packing list*", "pack",
             "bring"],
     "also": [["beach*"]],
     "answers": ["Beach essentials are sunscreen (SPF 30 or higher), a swimsuit, a beach towel, sunglasses and a "
                 "hat, a cover-up, flip-flops, a big water bottle, snacks, a waterproof phone pouch and an "
                 "umbrella or beach tent for shade. Aloe vera is worth packing for any sunburn."]},
    {"id": "travel.camping_gear",
     "any": ["camping gear", "camping essential*", "camping equipment", "camping supplies", "camping item*",
             "things to bring", "essentials", "gear", "equipment", "things to pack", "what to pack"],
     "also": [["camp*"]],
     "answers": ["Camping essentials are a tent, a sleeping bag rated for the temperature, a sleeping pad, a "
                 "headlamp, a camp stove with fuel, a cooler, water bottles or a filter, a first aid kit, "
                 "layers and rain gear, a knife or multitool, and matches or a lighter. Practice pitching the "
                 "tent at home first."]},
    {"id": "travel.hiking_gear",
     "any": ["hiking gear", "hiking essential*", "hiking equipment", "gear", "essentials", "things to bring",
             "equipment", "what to bring"],
     "also": [["hik*", "trek*", "trail*"]],
     "answers": ["The hiking essentials are sturdy shoes or boots, plenty of water, snacks, a map or offline map "
                 "app, layers including a rain jacket, sun protection, a small first aid kit, a headlamp and a "
                 "fully charged phone. Tell someone your route before you go."]},
    {"id": "travel.trails",
     "any": ["hiking trail*", "hikes", "trails", "hiking spot*", "places to hike", "hiking destination*"],
     "not": ["near*", "local*", "gear", "essential*"],
     "answers": ["Famous hikes around the world are the Inca Trail to Machu Picchu, the Appalachian Trail, the "
                 "Tour du Mont Blanc, Torres del Paine's W Trek in Patagonia, Everest Base Camp, Angels Landing "
                 "in Zion and New Zealand's Tongariro Alpine Crossing."]},
    {"id": "travel.european_cities",
     "any": ["cities", "city", "places", "destination*", "countries"],
     "also": [["europe", "european"]],
     "answers": ["Popular European cities to visit are Paris, Rome, Barcelona, London, Amsterdam, Prague, "
                 "Vienna, Lisbon and Florence. Prague, Lisbon and Budapest are especially good value, and "
                 "trains make it easy to combine two or three in one trip."]},
    # ---- transportation
    {"id": "transport.aircraft",
     "any": ["aircraft", "airplane*", "plane", "planes", "aeroplane*", "jets", "airliner*"],
     "not": ["ticket*", "seat*", "snack*", "carry on", "luggage", "flight*", "fear", "pack*"],
     "answers": ["The main types of aircraft are commercial airliners (narrow-bodies like the Boeing 737 and "
                 "Airbus A320, wide-bodies like the Boeing 787 and Airbus A350), private and business jets, "
                 "small propeller planes like the Cessna 172, military jets, cargo planes, helicopters, gliders "
                 "and seaplanes."]},
    {"id": "transport.bicycles",
     "any": ["bicycle*", "bike", "bikes", "types of bike*", "kinds of bike*", "cycling bike*"],
     "not": ["motor*", "dirt bike*", "race*", "racing", "lane*", "route*", "trail*", "rack*", "lock*", "helmet*",
             "exercise bike*", "stationary bike*", "spin bike*"],
     "answers": ["The main types of bicycles are road bikes (fast and light, for pavement), mountain bikes "
                 "(sturdy with suspension for trails), hybrid bikes (comfortable all-rounders, great for "
                 "commuting), gravel bikes, cruisers, folding bikes, BMX bikes and electric bikes. A hybrid is "
                 "the best all-round choice for most people."],
     "pick": "For most people a hybrid is the best first bike: comfortable, upright and happy on roads and light trails."},
    {"id": "transport.car_insurance",
     "any": ["insurance*", "coverage", "policy", "policies"],
     "also": [["car", "cars", "auto", "vehicle*", "motor", "driver*", "driving"]],
     "answers": ["The main types of car insurance are liability (pays for damage and injuries you cause to "
                 "others, required in most places), collision (repairs your car after a crash), comprehensive "
                 "(theft, fire, hail, vandalism or hitting an animal), uninsured motorist cover, and personal "
                 "injury protection. 'Full coverage' usually means liability plus collision and "
                 "comprehensive."],
     "pick": "Liability is the legal minimum in most places, and for a newer or financed car, full coverage is worth it."},
    {"id": "transport.insurance_types",
     "any": ["insurance*", "types of insurance", "kinds of insurance", "insurance policies"],
     "not": ["car", "cars", "auto", "vehicle*", "motor", "health insurance", "life insurance", "pet insurance",
             "travel insurance", "home insurance", "renters"],
     "weight": -0.02,
     "answers": ["The main types of insurance are health, auto, home or renters, life, disability and travel "
                 "insurance, plus pet insurance and umbrella liability policies. Health, auto (required to "
                 "drive) and renters or home insurance are the ones most people need first."]},
    {"id": "transport.health_insurance",
     "any": ["health insurance", "health plan*", "medical insurance", "insurance plan*"],
     "not": ["pet*", "dog*", "cat*", "car", "auto"],
     "answers": ["The main types of health insurance plans in the US are HMOs (lower cost, you need referrals "
                 "and must stay in network), PPOs (more flexible, can see out-of-network doctors), EPOs, POS "
                 "plans, and high-deductible plans that pair with a tax-free Health Savings Account (HSA)."]},
    {"id": "transport.life_insurance",
     "any": ["life insurance"],
     "answers": ["The main types of life insurance are term life (cheap coverage for a set period like 20 or 30 "
                 "years), whole life (lifelong coverage that builds cash value), universal life (flexible "
                 "premiums) and variable life (cash value invested in funds). Term life is enough for most "
                 "families."]},
    {"id": "transport.taxi_alternatives",
     "any": ["taxi*", "cab", "cabs", "alternative* to taxi*", "taxi service*"],
     "answers": ["Alternatives to taxis are ride-hailing apps like Uber and Lyft (or Bolt and Grab abroad), "
                 "buses, trains and subways, bike or e-scooter shares, car-sharing services like Zipcar, airport "
                 "shuttles, and walking for short trips. Ride-hailing apps show the price upfront, which helps "
                 "avoid surprises."]},
    {"id": "transport.accessible_rides",
     "any": ["taxi*", "cab", "cabs", "ride*", "transport*", "option*", "service*", "van*"],
     "also": [["wheelchair*", "accessible", "disabilit*", "disabled", "mobility"]],
     "answers": ["For wheelchair-accessible rides, try Uber WAV (Wheelchair Accessible Vehicle) or Lyft's Access "
                 "mode where available, local accessible taxi companies (search 'wheelchair accessible taxi' "
                 "and your city), paratransit services from your local transit agency, and non-emergency "
                 "medical transport for appointments. Booking a day ahead is wise."]},
    {"id": "transport.rental_cars",
     "any": ["rental car*", "rent a car", "car rental*", "for rent", "to rent", "cars available", "rental*"],
     "also": [["car", "cars", "vehicle*", "suv*", "van*"]],
     "answers": ["Rental companies usually offer economy and compact cars (cheapest and easy to park), midsize "
                 "and full-size sedans, SUVs, minivans for families, convertibles, luxury cars, pickup trucks "
                 "and electric or hybrid models. For a busy city, a compact car is the easiest to park."]},
    {"id": "transport.public_transport",
     "any": ["public transport*", "public transit", "transit option*", "mass transit", "transportation option*",
             "ways to get around", "getting around", "transit"],
     "answers": ["Public transportation options usually include buses, subways or metros, light rail and trams, "
                 "commuter trains, ferries in waterside cities, and bike-share or e-scooter systems for the "
                 "last stretch. An app like Google Maps, Citymapper or Transit shows routes and live arrival "
                 "times."]},
    {"id": "transport.commuting",
     "any": ["way* to get to work", "way* to commute", "commut*", "getting to work", "get to work"],
     "not": ["benefit*", "carpool*", "walk*"],
     "answers": ["Common ways to commute are driving, carpooling, buses, trains or subways, cycling or e-bikes, "
                 "walking, and working from home part of the week. Cycling or walking builds in exercise, "
                 "while transit lets you read or relax on the way."]},
    {"id": "transport.ev_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*", "perks"],
     "also": [_EV],
     "answers": ["Electric cars are cheaper to run (charging costs much less than gas), need less maintenance "
                 "(no oil changes, fewer moving parts, less brake wear), produce no tailpipe emissions, and are "
                 "quiet with quick acceleration. Charging at home overnight is convenient, and many places "
                 "offer tax credits or rebates."]},
    {"id": "transport.electric_cars",
     "any": ["electric car*", "electric vehicle*", "evs", "ev", "electric suv*"],
     "not": ["benefit*", "advantage*", "pros", "charg*"],
     "answers": ["Popular electric cars include the Tesla Model 3 and Model Y, Hyundai Ioniq 5, Kia EV6, Ford "
                 "Mustang Mach-E, Chevrolet Bolt and Equinox EV, Volkswagen ID.4 and BMW i4. The Model Y and "
                 "Ioniq 5 are favorites for range and space."]},
    {"id": "transport.carpool_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*", "perks"],
     "also": [["carpool*", "car pool*", "hov lane*", "ride shar*", "rideshar*", "sharing a ride"]],
     "answers": ["Carpool (HOV) lanes usually move faster at rush hour, so you save time, and sharing the ride "
                 "splits gas, tolls and parking. Fewer cars on the road also means less traffic and pollution, "
                 "and many employers and cities offer carpoolers perks like discounted parking."]},
    {"id": "transport.public_transit_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*"],
     "also": [["public transport*", "public transit", "bus", "buses", "train*", "subway*", "metro"]],
     "not": ["training"],
     "answers": ["Taking public transit saves money on gas, parking and car upkeep, lets you read or rest "
                 "instead of driving, cuts traffic and pollution, and is statistically much safer than driving. "
                 "Walking to and from stops adds some daily exercise too."]},
    {"id": "transport.car_types",
     "any": ["car type*", "types of car*", "kinds of car*", "body style*", "car style*", "type of car",
             "kind of car", "cars"],
     "not": ["rent*", "rental*", "electric", "insurance", "toy*", "brand*", "used car*"],
     "answers": ["Common car types are sedans, hatchbacks, SUVs and crossovers, pickup trucks, minivans, "
                 "coupes, convertibles, station wagons and sports cars, each available as gas, hybrid or fully "
                 "electric. Compact crossovers have become the most popular choice for families."]},
    {"id": "transport.car_brands",
     "any": ["car brand*", "car maker*", "carmaker*", "automaker*", "car manufacturer*", "car compan*",
             "brands of car*", "reliable car*"],
     "answers": ["Popular car brands are Toyota, Honda, Ford, Chevrolet, Hyundai, Kia, Volkswagen, Subaru, BMW, "
                 "Mercedes-Benz and Tesla. Toyota, Honda and Lexus regularly top reliability rankings, while "
                 "Hyundai and Kia offer long warranties."]},
    {"id": "transport.motorcycles",
     "any": ["motorcycle*", "motorbike*", "motor bike*"],
     "answers": ["The main types of motorcycles are cruisers (like Harley-Davidsons), sport bikes, standard or "
                 "naked bikes, touring bikes, adventure and dual-sport bikes, dirt bikes and scooters. A "
                 "standard bike or a small cruiser in the 300 to 650cc range makes a good first motorcycle."],
     "pick": "For a first motorcycle, a light standard bike in the 300 to 500cc range is the safest, most forgiving choice."},
    {"id": "transport.trains",
     "any": ["high speed train*", "bullet train*", "train journey*", "rail journey*", "train route*",
             "train ride*", "train trip*", "scenic train*", "railway*", "train travel", "railroad*",
             "train vacation*", "rail vacation*", "rail trip*", "train holiday*", "rail holiday*", "train getaway*"],
     "answers": ["Famous train journeys include the Glacier Express and Bernina Express in Switzerland, the "
                 "Rocky Mountaineer in Canada, the California Zephyr across the US, Scotland's West Highland "
                 "Line, Norway's Flam Railway, Japan's Shinkansen bullet trains and the Trans-Siberian "
                 "Railway."]},
    {"id": "transport.rideshare_apps",
     "any": ["ride share app*", "rideshare app*", "ride sharing app*", "ride hailing app*", "ride app*",
             "ride sharing service*", "rideshare service*", "ride sharing", "rideshare"],
     "not": ["benefit*", "advantage*", "safety"],
     "answers": ["The main ride-hailing apps are Uber and Lyft in the US, Bolt and FreeNow in Europe, Grab in "
                 "Southeast Asia, Didi in China and Latin America, and Ola in India. Many cities also have "
                 "car-sharing services like Zipcar for short rentals by the hour."]},
    {"id": "transport.car_maintenance",
     "any": ["maintenance task*", "car maintenance", "maintenance", "thing* to check", "checks"],
     "also": [["car", "cars", "vehicle*", "auto"]],
     "answers": ["Basic car maintenance means changing the oil every 5,000 to 10,000 miles (check your manual), "
                 "checking tire pressure monthly and rotating tires, topping up washer fluid and coolant, "
                 "replacing wiper blades yearly, checking brakes and lights, and replacing the air filter. "
                 "Keeping tires inflated also saves fuel."]},
    {"id": "transport.car_problems",
     "any": ["car problem*", "problems", "issues", "car trouble", "things that go wrong", "repairs"],
     "also": [["car", "cars", "vehicle*", "engine"]],
     "not": ["insurance", "rental*", "sick*", "motion"],
     "answers": ["Common car problems are a dead battery, flat or worn tires, warning lights like the check-engine "
                 "light, squeaky or grinding brakes, overheating, oil leaks, a failing alternator or starter, and "
                 "worn wiper blades. Regular oil changes and tire checks prevent many of them."]},
    {"id": "transport.hybrid_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*", "perks"],
     "also": [["hybrid*", "prius"]],
     "not": ["work", "job*", "school", "class*", "learning"],
     "answers": ["Hybrid cars use much less fuel, especially in stop-and-go city driving, produce fewer emissions, "
                 "and never need plugging in, while plug-in hybrids can do short trips on electricity alone. "
                 "Regenerative braking also means less brake wear, so they're a good middle step before going "
                 "fully electric."]},
    {"id": "transport.car_safety_features",
     "any": ["safety feature*", "safety tech*", "safety system*", "features"],
     "also": [["car", "cars", "vehicle*", "suv*", "truck*"]],
     "answers": ["Important car safety features are automatic emergency braking, blind-spot monitoring, lane-keeping "
                 "assist, a backup camera, rear cross-traffic alert, adaptive cruise control, plenty of airbags and "
                 "stability control. Check a model's crash ratings from the IIHS or NHTSA before you buy."]},
    {"id": "transport.family_cars",
     "any": ["car", "cars", "vehicle*", "suv*", "minivan*"],  # not "car*": card, caring, cartoons, career
     "also": [["family", "families", "kids", "children", "baby", "car seat*"]],
     "not": ["insurance", "rental*", "seat* for", "games", "game*", "snack*", "trip*", "sick*"],
     "answers": ["Popular family cars are minivans like the Honda Odyssey, Toyota Sienna and Kia Carnival, and "
                 "SUVs like the Toyota Highlander, Honda CR-V and Pilot, Kia Telluride, Hyundai Palisade and Subaru "
                 "Outback. Minivans' sliding doors make car seats and parking lots much easier."]},
    {"id": "transport.fuel_efficient_cars",
     "any": ["car*", "vehicle*", "suv*", "models"],
     "also": [["fuel efficient", "fuel economy", "good gas mileage", "gas mileage", "mpg", "economical", "save gas",
               "efficient"]],
     "not": ["insurance", "rental*"],
     "answers": ["Popular fuel-efficient cars are the Toyota Prius, Toyota Corolla and Camry Hybrid, Honda Civic and "
                 "Accord Hybrid, Hyundai Elantra Hybrid, Kia Niro and the Toyota RAV4 Hybrid if you want an SUV. "
                 "Hybrids save the most in city driving."]},
    {"id": "transport.car_accessories",
     "any": ["accessor*", "gadget*", "car gear", "things for my car", "car essentials", "essentials"],
     "also": [["car", "cars", "vehicle*", "truck*"]],
     "not": ["emergency", "road trip*", "winter"],
     "answers": ["Useful car accessories are a phone mount, a dash cam, a portable jump starter, a tire inflator, "
                 "seat-back organizers, all-weather floor mats, a sunshade and a trunk organizer. A dash cam and "
                 "jump starter are the two that most often save the day."]},
    {"id": "transport.emergency_kit",
     "any": ["emergency kit*", "essentials", "things to keep", "items", "kit", "supplies"],
     "also": [["car", "vehicle*", "road trip*", "trunk", "winter driving", "breakdown"]],
     "not": ["accessor*", "snack*", "game*"],
     "answers": ["A good car emergency kit has jumper cables or a jump starter, a flashlight, a first aid kit, "
                 "water and snacks, a blanket, a phone charger, a tire gauge and inflator, reflective triangles, "
                 "gloves and a multi-tool. In winter add an ice scraper, a small shovel and cat litter for "
                 "traction."]},
    {"id": "transport.bike_accessories",
     "any": ["accessor*", "gear", "essentials", "equipment", "things i need", "items"],
     "also": [["bike", "bikes", "bicycle*", "cycling", "cyclist*", "biking"]],
     "not": ["motor*"],
     "answers": ["Essential bike gear is a well-fitted helmet, front and rear lights, a strong lock, a pump and a "
                 "spare tube or patch kit, a water bottle and cage, and padded shorts for longer rides. A bell, "
                 "fenders and a rack or pannier bag make commuting much easier."]},
    {"id": "transport.airlines",
     "any": ["airline*", "carrier*"],
     "not": ["budget", "cheap", "low cost", "food", "pet*", "dog*", "cat*", "luggage", "bag*"],
     "answers": ["Highly rated airlines include Singapore Airlines, Qatar Airways, Emirates, ANA and Japan "
                 "Airlines, Cathay Pacific, Turkish Airlines and Air New Zealand. In the US, Delta and Alaska "
                 "Airlines regularly score best for on-time flights and service."]},
    {"id": "transport.budget_airlines",
     "any": ["airline*", "carrier*", "flight*"],
     "also": [["budget", "cheap", "low cost", "low fare*", "discount"]],
     "answers": ["Popular budget airlines are Southwest, Spirit, Frontier, JetBlue and Allegiant in the US, "
                 "Ryanair, easyJet and Wizz Air in Europe, and AirAsia in Asia. Fares are low, but bags, seats and "
                 "snacks cost extra, so compare the total price."]},
    {"id": "transport.navigation_apps",
     "any": ["app*", "tool*"],
     "also": [["traffic", "navigation", "directions", "gps", "parking", "driving", "commute", "transit", "map*"]],
     "not": ["travel*", "trip*", "vacation*", "budget*"],
     "answers": ["Useful driving and transit apps are Google Maps (directions and transit), Waze (live traffic and "
                 "police or hazard alerts), Apple Maps, Citymapper and Transit for buses and trains, and "
                 "SpotHero or ParkMobile for finding and paying for parking. GasBuddy finds the cheapest fuel "
                 "nearby."]},
    {"id": "transport.boats",
     "any": ["boat*", "watercraft"],
     "not": ["ride*", "tour*", "cruise*", "sick*"],
     "answers": ["Common types of boats are sailboats, motorboats and speedboats, fishing boats, pontoon boats "
                 "(great for families on lakes), yachts, kayaks and canoes, jet skis, and ferries and cargo ships "
                 "for transport. A pontoon or small motorboat is the easiest to rent for a day."]},
    {"id": "transport.scooters",
     "any": ["scooter*", "e scooter*", "electric scooter*"],
     "not": ["kid*", "child*"],
     "answers": ["Popular electric scooters are the Segway Ninebot Max (great range), Xiaomi Mi Electric Scooter, "
                 "Unagi and Apollo models, and for short city hops, shared scooters from Lime or Bird. Look for at "
                 "least 25 miles of range, good brakes and a helmet."]},
    {"id": "transport.busiest_airports",
     "any": ["airport*"],
     "also": [["busiest", "biggest", "largest", "best", "famous", "major"]],
     "answers": ["The world's busiest airports include Hartsfield-Jackson Atlanta, Dubai International, Dallas/Fort "
                 "Worth, London Heathrow, Tokyo Haneda, Denver, Istanbul, Los Angeles and Chicago O'Hare. Singapore "
                 "Changi is famous as one of the best, with its indoor waterfall."]},
]
