"""Travel and transportation terms: trip styles, bookings and documents, airports and flying,
lodging, getting around, cars and commuting."""

TERMS = [
    # trips and travel styles
    {"term": "backpacking",
     "def": "Backpacking is traveling cheaply and independently with everything you need in a backpack, staying in "
            "hostels or camping and moving between places by bus or train. It also means multi-day hiking while "
            "carrying your gear."},
    {"term": "ecotourism", "aka": ["eco tourism", "sustainable tourism", "responsible tourism"],
     "def": "Ecotourism is travel to natural areas that conserves the environment and supports local people, like "
            "wildlife lodges in Costa Rica that fund rainforest protection. Choosing small, locally owned guides and "
            "staying on trails are good habits."},
    {"term": "staycation",
     "def": "A staycation is a vacation spent at home or close to it, exploring local parks, museums, restaurants and "
            "day trips instead of traveling far. It saves money and the hassle of flights."},
    {"term": "road trip",
     "def": "A road trip is a journey by car, usually covering long distances with stops along the way, like driving "
            "Route 66 or the Pacific Coast Highway. Plan rough daily distances and leave room for detours."},
    {"term": "cruise",
     "sense": ["ship", "ships", "travel", "vacation", "holiday", "trip", "caribbean", "sea", "ocean", "port", "ports",
               "cabin", "book", "line"],
     "def": "A cruise is a vacation on a large passenger ship that stops at several ports, with meals, entertainment "
            "and your cabin included. Caribbean, Mediterranean and Alaska cruises are among the most popular."},
    {"term": "all inclusive", "aka": ["all-inclusive", "all inclusive resort", "all inclusive vacation"],
     "def": "An all-inclusive vacation bundles your room, meals, drinks and many activities into one upfront price, "
            "common at beach resorts in Mexico and the Caribbean. It's easy and predictable but can keep you inside "
            "the resort."},
    {"term": "package holiday", "aka": ["package tour", "vacation package", "travel package"],
     "def": "A package holiday bundles flights, accommodation and often transfers or tours into one booking, usually "
            "cheaper and simpler than booking each part separately, and with more consumer protection in many "
            "countries."},
    {"term": "solo travel", "aka": ["traveling alone", "travelling alone", "solo trip"],
     "def": "Solo travel means traveling on your own, which gives you total freedom over your plans and makes it easy "
            "to meet people. Hostels, walking tours and cooking classes are great ways to connect."},
    {"term": "cultural immersion",
     "def": "Cultural immersion means experiencing a place the way locals do: staying with a host family or in a "
            "neighborhood guesthouse, eating at local spots, learning some of the language and joining everyday "
            "activities like markets or festivals."},
    {"term": "glamping",
     "def": "Glamping is glamorous camping: staying outdoors in comfort, in furnished tents, yurts, treehouses or "
            "cabins with real beds and often electricity and bathrooms."},
    {"term": "digital nomad", "aka": ["digital nomads"], "no_plural": True,
     "def": "A digital nomad is someone who works remotely online while traveling and living in different places, "
            "often in cities with good internet and coworking spaces like Lisbon, Bali or Mexico City."},
    {"term": "volunteer travel", "aka": ["voluntourism"],
     "def": "Volunteer travel, or voluntourism, combines a trip with volunteer work, like conservation, building or "
            "teaching. Choose programs run with local communities and avoid short-term orphanage visits."},
    {"term": "travel itinerary", "aka": ["itinerary"],
     "def": "An itinerary is a plan of your trip: where you'll be each day, with transport, bookings and activities. "
            "Leaving some free time keeps it from feeling rushed."},
    {"term": "off season", "aka": ["shoulder season", "off-season", "low season"],
     "def": "Off-season (and the shoulder season just before or after the peak) is when fewer tourists visit a place. "
            "Prices for flights and hotels drop and crowds thin, though some attractions may have shorter hours."},
    {"term": "peak season", "aka": ["high season"],
     "def": "Peak season is the busiest time to visit a destination, often summer holidays or festival periods, when "
            "flights and hotels cost most and attractions are crowded. Book early if you travel then."},
    {"term": "travel insurance",
     "def": "Travel insurance covers unexpected costs on a trip, like medical emergencies abroad, cancelled flights, "
            "lost luggage or having to cut a trip short. Check that it covers your activities and any existing "
            "conditions."},
    # documents and money
    {"term": "passport",
     "def": "A passport is an official government document that proves your identity and nationality and lets you "
            "travel abroad. Many countries require it to be valid for at least six months after you arrive, so check "
            "the expiry date early."},
    {"term": "visa", "sense": ["travel", "country", "passport", "trip", "abroad", "entry", "apply", "tourist", "work",
                               "study", "embassy", "visit", "visiting"],
     "def": "A visa is official permission to enter, stay in or work in a foreign country, often a stamp or digital "
            "approval linked to your passport. Requirements depend on your nationality, so check the destination's "
            "official government site."},
    {"term": "esta",
     "def": "An ESTA is the online travel authorization visitors from Visa Waiver Program countries need before flying "
            "to the US for tourism or business stays of up to 90 days. Apply on the official government website at "
            "least 72 hours before you go."},
    {"term": "etias",
     "def": "ETIAS is an upcoming online travel authorization for visa-free visitors to most European countries in the "
            "Schengen Area, a quick check done before you travel, similar to the US ESTA."},
    {"term": "schengen area", "aka": ["schengen", "schengen zone"],
     "def": "The Schengen Area is a group of 29 European countries, including France, Germany, Italy and Spain, with no "
            "passport checks at their shared borders. Many visitors can stay up to 90 days in any 180-day period."},
    {"term": "exchange rate", "aka": ["currency exchange rate"],
     "def": "An exchange rate is how much one currency is worth in another, like how many euros you get for a dollar. "
            "Card payments in the local currency usually beat airport exchange booths."},
    {"term": "currency exchange", "aka": ["foreign exchange", "money exchange"],
     "def": "Currency exchange means swapping one country's money for another's. Withdrawing from a local bank ATM or "
            "paying by card without foreign fees usually gets a better rate than exchange counters."},
    {"term": "duty free", "aka": ["duty-free", "duty free shop"],
     "def": "Duty-free shops, usually in airports, sell goods like perfume, alcohol and chocolate without some local "
            "taxes, to people traveling internationally. Check your allowance at your destination."},
    {"term": "customs", "sense": ["airport", "travel", "border", "declare", "passport", "country", "flight",
                                  "luggage", "bring"],
     "def": "Customs is the checkpoint, usually after landing, where officials check what you're bringing into a "
            "country and collect taxes on some goods. You must declare items like large amounts of cash, food and "
            "plants."},
    {"term": "tourist trap", "aka": ["tourist traps"], "no_plural": True,
     "def": "A tourist trap is a place that overcharges visitors for food, souvenirs or attractions that aren't great, "
            "usually right next to famous sights. Walking a few streets away often finds better, cheaper spots."},
    # airports and flying
    {"term": "layover", "aka": ["stopover", "connecting flight"],
     "def": "A layover is a stop at an airport between flights on the way to your destination. Under about 2 hours "
            "can be tight for international connections; long layovers can be a chance to explore the city."},
    {"term": "red eye flight", "aka": ["red eye", "red-eye", "redeye"],
     "def": "A red-eye is an overnight flight that leaves late at night and lands early the next morning, named for the "
            "tired eyes it causes. They're often cheaper and save a hotel night."},
    {"term": "carry on", "aka": ["carry-on", "carry on bag", "carry on luggage", "hand luggage", "cabin bag"],
     "def": "A carry-on is the bag you take into the airplane cabin, usually up to about 55 × 40 × 23 cm and 7 to 10 kg "
            "depending on the airline. Liquids generally go in a clear bag in containers of 100 ml or less."},
    {"term": "checked baggage", "aka": ["checked bag", "checked luggage", "hold luggage"],
     "def": "Checked baggage is luggage you hand over at check-in to travel in the plane's hold, collected at baggage "
            "claim on arrival. Most airlines limit it to 23 kg (50 lb) per bag."},
    {"term": "boarding pass",
     "def": "A boarding pass is the document, paper or on your phone, that lets you through airport security and onto "
            "your flight, showing your seat, gate and boarding time."},
    {"term": "tsa precheck", "aka": ["precheck", "tsa pre"],
     "def": "TSA PreCheck is a US program that lets approved travelers use faster security lanes, keeping shoes, belts "
            "and light jackets on and laptops in bags. It costs about $78 for five years after a background check."},
    {"term": "global entry",
     "def": "Global Entry is a US program for pre-approved travelers that speeds up customs and passport control when "
            "returning to the US from abroad, and includes TSA PreCheck."},
    {"term": "tailwind", "aka": ["tail wind"],
     "def": "A tailwind is wind blowing in the same direction a plane is flying, pushing it along so it arrives sooner. "
            "Eastbound flights across the US and Atlantic often get one from the jet stream."},
    {"term": "frequent flyer program", "aka": ["frequent flyer", "air miles", "airline miles"],
     "def": "A frequent flyer program is an airline's loyalty scheme where you earn miles or points for flights and "
            "card spending, which you can trade for free flights, upgrades and lounge access."},
    {"term": "airport lounge",
     "def": "An airport lounge is a quiet waiting area with comfortable seats, free food, drinks and Wi-Fi, open to "
            "premium passengers, members or holders of certain credit cards. Day passes cost around $30 to $60."},
    # lodging
    {"term": "hostel",
     "def": "A hostel is budget accommodation where you rent a bed in a shared dorm room, or sometimes a cheap private "
            "room, with shared bathrooms, kitchens and common areas. They're great for meeting other travelers."},
    {"term": "airbnb",
     "def": "Airbnb is a website and app where people rent out their homes, apartments or rooms to travelers. It's "
            "handy for groups and longer stays with a kitchen; check reviews and the total price with fees."},
    {"term": "bed and breakfast", "aka": ["b&b", "b and b"],
     "def": "A bed and breakfast is a small guesthouse, often in someone's home, offering a room for the night and "
            "breakfast in the morning, usually with a more personal feel than a hotel."},
    {"term": "boutique hotel",
     "def": "A boutique hotel is a small, stylish hotel, often with fewer than 100 rooms, unique design and "
            "personalized service, instead of a big chain's uniform style."},
    {"term": "ryokan",
     "def": "A ryokan is a traditional Japanese inn with tatami-mat rooms, futon beds, communal baths (often hot spring "
            "onsen) and an elaborate multi-course dinner. It's one of the best ways to experience Japanese culture."},
    {"term": "onsen",
     "def": "An onsen is a Japanese hot spring bath, naturally heated by volcanic activity. Wash thoroughly before "
            "getting in, bathe without a swimsuit, and keep your small towel out of the water."},
    {"term": "resort fee", "aka": ["resort fees"],
     "def": "A resort fee is a mandatory daily charge some hotels add on top of the room rate, supposedly for amenities "
            "like Wi-Fi and the pool. Check the total price before booking."},
    # getting around
    {"term": "public transportation", "aka": ["public transport", "public transit", "mass transit", "transit"],
     "def": "Public transportation is shared transport open to everyone for a fare, like buses, trains, subways, trams "
            "and ferries. It's usually cheaper and greener than driving, and transit apps or Google Maps show routes "
            "and live times."},
    {"term": "subway", "aka": ["metro", "underground", "tube"],
     "sense": ["train", "trains", "city", "station", "stations", "ride", "line", "lines", "public", "transit",
               "transport", "transportation", "commute", "ticket", "map", "underground", "nyc", "london", "paris"],
     "def": "A subway (or metro, underground or tube) is an underground railway system in a city, with frequent trains "
            "on fixed lines. Buying a transit pass or using a contactless card is usually the cheapest way to ride."},
    {"term": "new york city subway", "aka": ["nyc subway", "new york subway"],
     "def": "The New York City Subway is the city's underground and elevated rail system, run by the MTA, with 472 "
            "stations and trains running 24 hours a day. You pay by tapping a contactless card or phone with OMNY at "
            "the turnstile."},
    {"term": "light rail", "aka": ["tram", "streetcar", "trolley"],
     "def": "Light rail, or a tram or streetcar, is a passenger rail line that runs on tracks along city streets or "
            "its own lanes, with lighter, smaller trains than a subway and frequent stops."},
    {"term": "commuter rail", "aka": ["commuter train"],
     "def": "Commuter rail is a train service that links a city center with its suburbs and nearby towns, running "
            "mostly at rush hours for people traveling to work."},
    {"term": "high speed rail", "aka": ["high-speed rail", "bullet train", "shinkansen"],
     "def": "High-speed rail is a train system running at 250 km/h (155 mph) or more on dedicated tracks. Japan's "
            "Shinkansen bullet trains, France's TGV and China's network are famous examples."},
    {"term": "park and ride", "aka": ["park-and-ride", "park & ride", "park n ride"],
     "def": "Park and ride is a commuting option where you drive to a parking lot on the edge of a city, usually cheap "
            "or free, then take a bus, train or tram the rest of the way. It saves you city traffic and expensive "
            "downtown parking."},
    {"term": "carpool", "aka": ["carpooling", "car pool", "car pooling", "ride share", "ridesharing"],
     "sense": ["work", "commute", "commuting", "drive", "driving", "car", "share", "school", "kids", "gas", "lane",
               "coworkers"],
     "def": "Carpooling means sharing a car ride with others going the same way, like coworkers or school parents "
            "taking turns driving. It cuts fuel and parking costs and lets you use faster carpool (HOV) lanes."},
    {"term": "rideshare", "aka": ["ride hailing", "rideshare app", "ride sharing app"],
     "def": "Ridesharing (ride-hailing) means booking a car ride through an app like Uber or Lyft, where a nearby "
            "driver picks you up. The app shows the price up front and handles payment."},
    {"term": "hov lane", "aka": ["carpool lane", "high occupancy vehicle lane"],
     "def": "An HOV (high-occupancy vehicle) lane is a highway lane reserved for cars carrying at least two or three "
            "people, plus buses, often moving much faster at rush hour."},
    {"term": "bike sharing", "aka": ["bike share", "bike-share", "citi bike", "bikeshare"],
     "def": "Bike sharing lets you rent a bike from a street docking station or app for short trips and drop it off "
            "at another, like Citi Bike in New York or Santander Cycles in London."},
    {"term": "e bike", "aka": ["ebike", "e-bike", "electric bike", "electric bicycle"],
     "def": "An e-bike is a bicycle with a battery-powered motor that helps you pedal, usually up to about 25 to 32 "
            "km/h (15 to 20 mph). It makes hills and longer commutes easy without arriving sweaty."},
    {"term": "e scooter", "aka": ["electric scooter", "e-scooter", "escooter"],
     "def": "An e-scooter is an electric kick scooter you stand on, often rented by app in cities for short trips. Ride "
            "in bike lanes where allowed and wear a helmet."},
    {"term": "rush hour", "aka": ["peak hours"],
     "def": "Rush hour is the busiest time for traffic and public transport, when most people commute, usually about "
            "7 to 9 a.m. and 4 to 7 p.m. on weekdays. Shifting your trip even 30 minutes can save a lot of time."},
    {"term": "commute", "aka": ["commuting"],
     "sense": ["work", "office", "daily", "drive", "driving", "train", "bus", "traffic", "home", "job", "time"],
     "def": "A commute is your regular trip between home and work or school. Average one-way commutes are around 25 to "
            "30 minutes in the US, and many people use the time for podcasts, audiobooks or reading on transit."},
    {"term": "congestion charge", "aka": ["congestion pricing", "congestion charging"],
     "def": "A congestion charge is a fee for driving into a busy city center at certain times, used in London, "
            "Stockholm and New York to cut traffic and pollution and fund public transport."},
    {"term": "toll road", "aka": ["toll", "tolls", "turnpike"],
     "def": "A toll road is a highway, bridge or tunnel where you pay a fee to use it, often collected electronically "
            "with a transponder like E-ZPass or by license plate camera."},
    # cars
    {"term": "electric vehicle", "aka": ["ev", "electric car", "electric cars", "evs", "bev"],
     "def": "An electric vehicle (EV) runs entirely on a rechargeable battery and electric motor instead of gasoline. "
            "Most new EVs go about 300 to 500 km (200 to 300 miles) per charge, cost less to run and charge at home "
            "or at public chargers."},
    {"term": "hybrid car", "aka": ["hybrid", "hybrid vehicle", "hybrids"],
     "sense": ["car", "cars", "vehicle", "engine", "gas", "electric", "battery", "drive", "driving", "fuel", "toyota",
               "prius", "buy", "mileage"],
     "def": "A hybrid car combines a gasoline engine with an electric motor and battery that recharges as you brake, so "
            "it uses less fuel, especially in city driving. The Toyota Prius is the best-known; plug-in hybrids can "
            "also charge from an outlet."},
    {"term": "plug in hybrid", "aka": ["plug-in hybrid", "phev"],
     "def": "A plug-in hybrid (PHEV) has a bigger battery than a regular hybrid that you charge from an outlet, giving "
            "around 40 to 80 km of electric-only driving before the gas engine takes over."},
    {"term": "cruise control", "aka": ["adaptive cruise control"],
     "def": "Cruise control keeps your car at a set speed without your foot on the pedal, handy on highways. Adaptive "
            "cruise control also slows down and speeds up to keep a safe gap behind the car ahead."},
    {"term": "horsepower", "aka": ["horse power"],
     "def": "Horsepower is a measure of an engine's power. A typical family car has about 150 to 200 horsepower; more "
            "means faster acceleration."},
    {"term": "mpg", "aka": ["miles per gallon", "fuel economy", "gas mileage", "fuel efficiency"],
     "def": "MPG (miles per gallon) measures how far a car travels on one gallon of fuel. Higher is better: many "
            "compact cars get 30 to 40 mpg and hybrids 50 or more; elsewhere it's often given as liters per 100 km."},
    {"term": "car lease", "aka": ["leasing a car", "lease"],
     "sense": ["car", "cars", "vehicle", "buy", "buying", "monthly", "dealer", "dealership", "lease"],
     "def": "Leasing a car means paying monthly to use a new car for a set period, usually two to four years, with a "
            "mileage limit, then handing it back. Payments are often lower than buying, but you don't own it."},
    {"term": "test drive",
     "def": "A test drive is a trial drive of a car before you buy it. Drive it on roads you know, including the "
            "highway, and check comfort, visibility, noise and how it brakes."},
    {"term": "roundabout", "aka": ["traffic circle", "rotary"],
     "def": "A roundabout is a circular intersection where traffic flows one way around a central island, yielding to "
            "cars already in the circle. It keeps traffic moving and causes fewer serious crashes than stoplights."},
    {"term": "blind spot", "aka": ["blind spots"], "no_plural": True,
     "def": "A blind spot is an area around a car the driver can't see in the mirrors, usually just behind and to the "
            "side. Glance over your shoulder before changing lanes; many new cars have blind-spot warning lights."},
    {"term": "defensive driving",
     "def": "Defensive driving means driving to prevent crashes by anticipating other drivers' mistakes: keeping a "
            "three-second gap, scanning ahead, checking mirrors and avoiding distractions like your phone."},
]
