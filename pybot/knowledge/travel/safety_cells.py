"""Safety cells: {place id: {"safety": text}}, merged into the places tables by
modules/travel_destinations.py. They answer "Is Spain safe for tourists?", "Any safety tips for
Istanbul?" or "I'm going to Egypt, is it safe?" with a verdict first, then the place's real risks
(the pickpocket hot spots, the named scams, the sea or the wildlife) and one or two habits that
avoid them. Cities inherit their country's cell unless they have their own."""

CELLS = {
    "france": {
        "safety": "France is generally safe for visitors. The main problem is pickpockets in Paris on the metro, "
                  "around the Eiffel Tower, Sacré-Cœur and the Louvre, and on the Riviera's beaches and trains. "
                  "Ignore petition-signers and the 'found a gold ring' trick, and keep your phone off café tables.",
    },
    "uk": {
        "safety": "The UK is safe for visitors. In London, watch for pickpockets on the Tube and on Oxford Street, "
                  "and keep your phone in a pocket near the curb, since thieves on bikes snatch them. Look right "
                  "before crossing, as traffic drives on the left, and use licensed black cabs or app-booked "
                  "rides at night.",
    },
    "scotland": {
        "safety": "Scotland is very safe, with little crime beyond pickpockets in busy Edinburgh during the "
                  "August festivals. The real risk is the weather in the Highlands: check the mountain forecast, "
                  "take layers and a map, tell someone your route, and bring midge repellent in summer.",
    },
    "ireland": {
        "safety": "Ireland is one of Europe's safest countries for travelers. Keep an eye on bags in busy Dublin "
                  "spots like Temple Bar and O'Connell Street at night, and take care on the cliff paths and "
                  "narrow country roads, where traffic drives on the left.",
    },
    "italy": {
        "safety": "Italy is safe for tourists; the main risk is pickpockets in crowds, especially at Rome's Termini "
                  "station, on the metro and buses, at the Trevi Fountain and Colosseum, in Florence and Venice, "
                  "and bag snatchers on scooters in Naples. Skip the 'free' friendship bracelets and roses, and "
                  "carry your bag across your front.",
    },
    "spain": {
        "safety": "Spain is safe for visitors, with violent crime rare. Pickpockets are the big issue in Barcelona "
                  "(Las Ramblas, the metro, the beach) and in Madrid around Sol and the Rastro market, so keep bags "
                  "zipped and in front, and never leave a phone on a table or towel.",
    },
    "portugal": {
        "safety": "Portugal is one of the safest countries in Europe. Watch for pickpockets on Lisbon's Tram 28 and "
                  "in the Baixa, where men offering hashish are selling fakes, and respect the Atlantic: swim only "
                  "at beaches with lifeguards and flags, as the currents are strong.",
    },
    "amsterdam": {
        "safety": "Amsterdam is safe, and the biggest danger is the bikes: stay off the red bike lanes and look both "
                  "ways before crossing. Pickpockets work around Centraal Station, Dam Square and the trams, and "
                  "street dealers sell fakes, so ignore them, and keep an eye on your drink in busy bars.",
    },
    "germany": {
        "safety": "Germany is very safe for visitors. Watch your bags at big train stations and Christmas markets, "
                  "stay out of the red bike lanes, and in Berlin take normal care at night around Kottbusser Tor "
                  "and Görlitzer Park. Public transport is safe at all hours.",
    },
    "switzerland": {
        "safety": "Switzerland is one of the safest countries in the world, with very little crime beyond the odd "
                  "pickpocket at Zurich and Geneva stations. The real risks are in the mountains: check the "
                  "weather, stick to marked trails, and take avalanche warnings seriously in winter.",
    },
    "prague": {
        "safety": "Prague is very safe, though pickpockets work the Charles Bridge, the Old Town Square, the metro "
                  "and the number 22 tram. Use Bolt, Uber or a booked taxi instead of street cabs, change money at "
                  "a bank ATM rather than street exchange booths, and decline the card machine's offer to charge "
                  "you in your home currency.",
    },
    "croatia": {
        "safety": "Croatia is very safe, with little crime beyond the odd pickpocket in Dubrovnik and Split in "
                  "summer. The main risks are the sun and the sea: wear water shoes against sea urchins on rocky "
                  "beaches, drink plenty of water, and take care on winding coastal roads.",
    },
    "greece": {
        "safety": "Greece is very safe for travelers. In Athens, watch for pickpockets on the metro, especially "
                  "the line to Piraeus, and in Monastiraki. On the islands, the real dangers are ATV and scooter "
                  "crashes and the summer heat, so wear a helmet and see the big sites early.",
    },
    "istanbul": {
        "safety": "Istanbul is generally safe for tourists. Watch for pickpockets on trams and in the Grand Bazaar, "
                  "and know the classic scams: the shoe-shiner who 'drops' his brush, and friendly strangers who "
                  "suggest a bar near Taksim, where the bill turns out huge. Use BiTaksi or Uber for cabs.",
    },
    "bali": {
        "safety": "Bali is safe for visitors; the real risks are scooter crashes, so only ride if you're "
                  "experienced and wear a helmet, and Bali belly, so drink bottled water. Swim between the flags, "
                  "as rip currents are strong, and keep sunglasses and phones away from the monkeys at Uluwatu "
                  "and Ubud.",
    },
    "china": {
        "safety": "China is very safe from violent crime, and cities are well policed. Watch for the tea-house "
                  "scam, where friendly 'students' lead you to an overpriced tea tasting, use DiDi or official "
                  "taxis, and take care crossing streets, since scooters ignore the lights.",
    },
    "india": {
        "safety": "India is generally safe for travelers who take precautions. Watch for touts and scams at "
                  "stations and big sights, use prepaid taxis, Uber or Ola, and drink only bottled or filtered "
                  "water. Women should dress modestly, avoid walking alone at night, and choose well-reviewed "
                  "places to stay.",
    },
    "vietnam": {
        "safety": "Vietnam is safe for visitors, with little violent crime. The main risks are bag and phone "
                  "snatching by thieves on motorbikes in Ho Chi Minh City, so hold your phone away from the road, "
                  "and taxi overcharging, so use Grab. Cross streets slowly and steadily so the traffic can flow "
                  "around you.",
    },
    "korea": {
        "safety": "South Korea is one of the safest countries to visit: crime is low, Seoul is safe at night, and "
                  "lost phones and wallets are often handed in. The main thing to watch is traffic, as scooters "
                  "use the sidewalks, so stay alert when crossing.",
    },
    "singapore": {
        "safety": "Singapore is one of the safest cities in the world, even late at night. Laws are strict, so "
                  "don't litter, smoke outside marked areas, or bring chewing gum or e-cigarettes, and never "
                  "carry drugs, as penalties are severe.",
    },
    "dubai": {
        "safety": "Dubai is very safe, with low crime, and women traveling alone are generally comfortable. Laws "
                  "are strict: no drinking or drunkenness in public, no public displays of affection, dress "
                  "modestly in malls and old Dubai, and don't bring any drugs, even some prescription ones, "
                  "without checking first. Beat the summer heat by staying indoors at midday.",
    },
    "maldives": {
        "safety": "The Maldives is very safe, especially on resort islands. The main risks are the sea, so check "
                  "currents before snorkeling and swim with a buddy, and the sun. On local islands, dress modestly, "
                  "use bikini beaches, and remember alcohol is only served at resorts and liveaboards.",
    },
    "hawaii": {
        "safety": "Hawaii is safe for visitors, and the ocean is the real danger: swim at lifeguarded beaches, "
                  "check the flags for rip currents and big shore break, and never turn your back on the waves. "
                  "Don't leave valuables in rental cars at beaches and trailheads, and avoid hiking streams when "
                  "rain is forecast, as flash floods come fast.",
    },
    "las_vegas": {
        "safety": "Las Vegas is safe on the Strip and around Fremont Street, which are busy and well patrolled day "
                  "and night. Watch your drink and your wallet in crowds, ignore people handing out club cards or "
                  "asking for photos for money, and drink plenty of water in the summer heat.",
    },
    "disney_world": {
        "safety": "Disney World is very safe, with security at every entrance. The real risks are the Florida heat "
                  "and sun, so drink water and wear sunscreen, and getting separated, so take a photo of your kids "
                  "each morning and agree on a meeting spot. Rides pause during lightning storms.",
    },
    "san_francisco": {
        "safety": "San Francisco is safe for visitors in the main areas, but car break-ins are very common, so "
                  "never leave anything visible in a parked car, even for a minute. Watch for pickpockets on cable "
                  "cars and at Fisherman's Wharf, and avoid the Tenderloin, near Union Square, at night.",
    },
    "los_angeles": {
        "safety": "Los Angeles is safe in the areas visitors go, like Santa Monica, Hollywood, Beverly Hills and "
                  "the beach towns. Never leave bags visible in your car, keep to busy streets around Hollywood "
                  "Boulevard and downtown's Skid Row at night, and use rideshare after dark.",
    },
    "washington_dc": {
        "safety": "Washington, D.C. is safe around the National Mall, the museums and neighborhoods like "
                  "Georgetown, Dupont Circle and Capitol Hill. Use normal city sense at night, keep your phone in "
                  "hand rather than on display on the Metro, and stay alert in quieter areas after dark.",
    },
    "chicago": {
        "safety": "Chicago's tourist areas, like the Loop, the Magnificent Mile, River North, the lakefront and "
                  "Lincoln Park, are safe and busy. Most violent crime is in neighborhoods visitors rarely go to. "
                  "Watch your phone on the L trains, and stick to lit, busy streets late at night.",
    },
    "new_orleans": {
        "safety": "New Orleans is fine in the busy parts of the French Quarter, the Garden District and Frenchmen "
                  "Street, but don't wander quiet side streets alone late at night. Take a rideshare after dark, "
                  "keep an eye on your drink on Bourbon Street, and visit the old cemeteries on a guided tour.",
    },
    "yellowstone": {
        "safety": "Yellowstone is safe if you respect the wildlife and the thermal areas. Stay at least 100 yards "
                  "from bears and wolves and 25 yards from bison and elk, which injure more visitors than bears do, "
                  "and keep to the boardwalks, since the hot springs can scald. Carry bear spray on hikes.",
    },
    "yosemite": {
        "safety": "Yosemite is safe for visitors who follow the park rules: store all food in bear lockers, stay "
                  "behind railings near waterfalls, and keep out of rivers in spring, when currents are deadly. "
                  "Start big hikes like Half Dome early and carry plenty of water.",
    },
    "alaska": {
        "safety": "Alaska is safe for travelers; the risks come from nature. Carry bear spray and make noise on "
                  "trails, give moose a wide berth, dress in layers, and tell someone your plans before remote "
                  "hikes or drives, since cell service often drops out.",
    },
    "miami": {
        "safety": "Miami is safe in the areas visitors stay, like South Beach, Brickell, Wynwood and Coconut Grove. "
                  "Don't leave valuables in the car or unattended on the beach, swim near lifeguards to avoid rip "
                  "currents, and watch your drink in South Beach clubs. Hurricane season runs June to November.",
    },
    "caribbean": {
        "safety": "Most of the Caribbean is safe for visitors, especially resort areas and cruise ports, though "
                  "some islands, like Jamaica, have high crime away from the tourist zones. Use licensed taxis, "
                  "don't walk deserted beaches at night, and check your government's advisory for the island.",
    },
    "costa_rica": {
        "safety": "Costa Rica is one of the safest countries in Central America. The main crime is petty theft, "
                  "so never leave bags in a car or on the beach, and the main danger is rip currents on Pacific "
                  "beaches, so swim near lifeguards. Drive in daylight, as roads can be rough.",
    },
    "canada": {
        "safety": "Canada is very safe for visitors, and its cities are clean and easy to get around. The main "
                  "risks are outdoors: keep your distance from bears and elk in the national parks, carry bear "
                  "spray in the Rockies, and fit winter tires for driving in snow.",
    },
    "south_africa": {
        "safety": "South Africa is safe for millions of visitors a year, but crime is high, so take care. Use Uber "
                  "or a driver rather than walking after dark, keep phones and jewellery out of sight, never leave "
                  "anything in the car, and stay in well-reviewed areas like the V&A Waterfront in Cape Town or "
                  "Rosebank and Sandton in Johannesburg.",
    },
    "egypt": {
        "safety": "The main tourist areas of Egypt, like Cairo, Giza, Luxor, Aswan and the Red Sea resorts, are "
                  "generally safe and well guarded. The bigger nuisance is touts and scams at the pyramids, so book "
                  "camel or horse rides through a guide and agree on prices first, and check your government's "
                  "advice on border areas like North Sinai.",
    },
    "morocco": {
        "safety": "Morocco is generally safe for tourists, and violent crime is rare. Expect persistent touts and "
                  "fake guides in the Marrakech and Fes medinas: say a firm 'la, shukran' (no, thank you), agree on "
                  "taxi fares first, and hire a licensed guide for the medina. Women may get unwanted attention, "
                  "and modest clothing helps.",
    },
    "new_zealand": {
        "safety": "New Zealand is one of the safest countries to visit. Crime is low, though car break-ins happen "
                  "at trailheads and scenic stops, so take valuables with you. Mountain weather changes fast, so "
                  "check the forecast and tell someone your plans before a big hike, and remember they drive on "
                  "the left.",
    },
}
