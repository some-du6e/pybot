"""More cells for places whose region tables lack them: {place id: {aspect: text}}, merged into the
places tables by modules/travel_destinations.py: beaches for the coastal places, packing for the places
people pack for most (national parks, Alaska, the Caribbean, rainy northern Europe), flight times from
the US, and city transit systems. Each cell answers its ask in the first sentence."""

CELLS = {
    "mexico": {
        "beaches": "Mexico's best beaches are on the Riviera Maya, like Tulum's beach below the ruins, Playa del "
                   "Carmen and Playa Norte on Isla Mujeres, plus Holbox island; on the Pacific, try Puerto "
                   "Vallarta, Sayulita and Medano Beach in Los Cabos, where many other beaches are too rough to "
                   "swim.",
    },
    "cancun": {
        "beaches": "Cancún's calmest swimming beaches face north, like Playa Langosta, Playa Tortugas and Playa "
                   "Caracol, while Playa Delfines has the views but rougher surf. Isla Mujeres' Playa Norte is a "
                   "short ferry away, and sargassum seaweed can arrive from about April to September.",
    },
    "thailand": {
        "beaches": "Thailand's best beaches include Railay and Phra Nang near Krabi, Maya Bay on Koh Phi Phi Leh, "
                   "Kata and Kata Noi on Phuket, Sunrise Beach on Koh Lipe, Chaweng and Lamai on Koh Samui, and "
                   "quieter Koh Kood and Koh Lanta.",
        "transit": "Bangkok's rail transit is the BTS Skytrain (Sukhumvit and Silom lines) and the underground MRT "
                   "(Blue and Purple lines), plus the Airport Rail Link; all are air-conditioned and skip the "
                   "traffic, though tickets are separate.",
    },
    "caribbean": {
        "beaches": "Famous Caribbean beaches include Grace Bay in Turks and Caicos, Eagle Beach in Aruba, Seven "
                   "Mile Beach in Negril, Jamaica, and on Grand Cayman, the Pink Sands of Harbour Island in the "
                   "Bahamas, and Bávaro in Punta Cana.",
        "packing": "For the Caribbean, pack swimsuits, a cover-up, light breathable clothes, sandals, reef-safe "
                   "sunscreen, a hat and sunglasses, insect repellent, and something a little dressier for resort "
                   "dinners.",
        "flight_time": "Caribbean flights are short from the US: about 1 hour from Miami to Nassau, 2 to 3 hours "
                       "from Florida to most islands, and around 3.5 to 4.5 hours from New York to Punta Cana, "
                       "Jamaica or Aruba.",
    },
    "spain": {
        "beaches": "Spain's best beaches include Menorca's Cala Macarella and Mallorca's coves, La Concha in San "
                   "Sebastián, Playa de las Catedrales in Galicia, the Costa Brava's coves near Tossa de Mar and "
                   "Cadaqués, and the long, wild beaches of the Costa de la Luz around Tarifa.",
        "packing": "For Spain, pack light, breathable clothes and sun protection in summer, when Seville and "
                   "Madrid top 35°C, comfortable walking shoes, swimwear, a smart-casual outfit for evenings, and "
                   "a light layer for cooler nights.",
        "flight_time": "Nonstop flights from the US East Coast to Madrid or Barcelona take about 7 to 8 hours, and "
                       "from the West Coast about 11 to 12 hours; the flight home is an hour or so longer against "
                       "the jet stream.",
    },
    "portugal": {
        "beaches": "Portugal's best beaches are in the Algarve, like Praia da Marinha, Benagil with its sea cave "
                   "and Praia da Falésia; the west coast has surf beaches like Nazaré and Ericeira, and Comporta "
                   "has long, empty sands south of Lisbon.",
        "packing": "For Portugal, pack shoes with good grip for Lisbon's steep, slippery cobblestones, layers for "
                   "cool evenings and Atlantic breezes, swimwear for the Algarve, and a rain jacket from November "
                   "to March.",
        "flight_time": "Nonstop flights from the US East Coast to Lisbon take about 6.5 to 7 hours, one of the "
                       "quickest hops to Europe; from the West Coast, plan on about 11 hours nonstop in summer or "
                       "13 to 16 hours with a connection.",
        "transit": "Lisbon's Metro has four color-coded lines and about 56 stations, with the Red Line reaching "
                   "the airport; use a Viva Viagem card or a contactless card. Porto has a light-rail metro too.",
    },
    "italy": {
        "beaches": "Italy's best beaches include Sardinia's Costa Smeralda and La Pelosa, Sicily's San Vito Lo "
                   "Capo and Scala dei Turchi, Puglia's Polignano a Mare and the Salento coast, the Amalfi Coast's "
                   "little pebble coves, and the island of Elba.",
    },
    "france": {
        "beaches": "France's best beaches are on the Côte d'Azur, like Nice, Antibes and Pampelonne near "
                   "Saint-Tropez, plus Palombaggia on Corsica, the surf beaches of Biarritz, and the chalk cliffs "
                   "above Étretat's pebble beach in Normandy.",
    },
    "croatia": {
        "beaches": "Croatia's best beaches include Zlatni Rat on Brač, Stiniva cove on Vis, Banje Beach facing "
                   "Dubrovnik's walls, Sakarun on Dugi Otok and the sandy beaches of Lopar on Rab; most are "
                   "pebbly, so pack water shoes.",
        "flight_time": "In summer, United flies nonstop from Newark to Dubrovnik in about 8.5 hours; the rest of "
                       "the year, connect through a European hub for about 12 to 15 hours in total.",
    },
    "australia": {
        "beaches": "Australia's famous beaches include Bondi and Manly in Sydney, Whitehaven Beach in the "
                   "Whitsundays, Byron Bay, the Gold Coast's Surfers Paradise, Noosa and Cable Beach in Broome. "
                   "Always swim between the red and yellow flags.",
        "transit": "Sydney's rail network is Sydney Trains plus the driverless Sydney Metro, which now runs under "
                   "the city centre, while Melbourne has the world's largest tram network. In Sydney, just tap a "
                   "contactless card on the Opal readers.",
    },
    "miami": {
        "beaches": "Miami's beaches include South Beach for people-watching and Art Deco views, quieter Mid-Beach "
                   "and North Beach, Crandon Park and Bill Baggs on Key Biscayne for families, and Haulover; the "
                   "Florida Keys add Bahia Honda.",
    },
    "costa_rica": {
        "beaches": "Costa Rica's best beaches include the national park beaches at Manuel Antonio, Tamarindo and "
                   "Nosara for surfing, Playa Conchal's shell sand in Guanacaste, Santa Teresa on the Nicoya "
                   "Peninsula, and Punta Uva on the Caribbean side.",
        "packing": "For Costa Rica, pack quick-dry clothes, a rain jacket, waterproof shoes or hiking sandals, a "
                   "warm layer for the Monteverde cloud forest, insect repellent, reef-safe sunscreen and "
                   "binoculars for wildlife.",
        "flight_time": "Flights to Costa Rica are short: about 2.5 to 3 hours nonstop from Miami, Houston or "
                       "Atlanta, and 5 to 6 hours from New York or Los Angeles, into San José or Liberia for the "
                       "Guanacaste beaches.",
    },
    "dubai": {
        "beaches": "Dubai's best beaches are JBR Beach by the Marina, Kite Beach with views of the Burj Al Arab, "
                   "La Mer, and Al Mamzar Beach Park; public beaches are free, while hotel beach clubs sell day "
                   "passes.",
        "flight_time": "Nonstop flights from New York to Dubai take about 12.5 to 13 hours, and from the West "
                       "Coast about 15.5 to 16 hours; Emirates also flies nonstop from many other US cities.",
        "transit": "The Dubai Metro has two driverless lines, Red and Green; the Red Line links the airport, "
                   "Downtown and the Burj Khalifa with Dubai Marina. Pay with a Nol card, and Gold Class cars cost "
                   "extra.",
    },
    "south_africa": {
        "beaches": "South Africa's best beaches include Cape Town's Clifton and Camps Bay (beautiful but chilly "
                   "water), Boulders Beach with its penguins, and the warmer Indian Ocean beaches of Durban and "
                   "Plettenberg Bay.",
        "flight_time": "Nonstop flights to Johannesburg take about 15 to 16 hours from New York or Atlanta, and "
                       "Newark to Cape Town takes about 14.5 hours; the flights home are about the same.",
    },
    "vietnam": {
        "beaches": "Vietnam's best beaches include My Khe in Da Nang, An Bang near Hoi An, Nha Trang, Sao Beach on "
                   "Phu Quoc and the quiet coves of Quy Nhon; central beaches are best from about March to August.",
        "packing": "For Vietnam, pack light, breathable clothes, a rain jacket, comfortable sandals and walking "
                   "shoes, something covering shoulders and knees for temples, insect repellent and sunscreen, "
                   "plus a warm layer for Hanoi and Sapa from December to February.",
        "flight_time": "Getting to Vietnam from the US takes about 16 hours nonstop from San Francisco to Ho Chi "
                       "Minh City, or 20 to 24 hours with a connection in Tokyo, Seoul, Taipei or Hong Kong.",
    },
    "los_angeles": {
        "beaches": "LA's best beaches include Santa Monica for the pier, Venice for the boardwalk, Manhattan and "
                   "Hermosa for volleyball, and Malibu's Zuma and El Matador for scenery. The Pacific stays cool, "
                   "so surfers wear wetsuits.",
    },
    "alaska": {
        "packing": "For Alaska, pack layers even in summer: a waterproof rain jacket, a fleece or down layer, long "
                   "pants, a hat and gloves for the glaciers, broken-in waterproof boots, binoculars for wildlife "
                   "and an eye mask for the long summer daylight.",
        "flight_time": "Flights to Anchorage take about 3.5 hours from Seattle, 5.5 to 6 hours from Los Angeles "
                       "and about 7.5 to 8 hours from New York or Atlanta on summer nonstops; Fairbanks and Juneau "
                       "are usually a connection away.",
    },
    "yellowstone": {
        "packing": "For Yellowstone, pack layers for big temperature swings (summer mornings can be near "
                   "freezing), a rain jacket, sturdy hiking shoes, bear spray, binoculars, a refillable water "
                   "bottle and sun protection.",
    },
    "yosemite": {
        "packing": "For Yosemite, pack sturdy hiking shoes, layers (valley days are warm but mornings and high "
                   "trails are cold), a rain jacket in spring, a headlamp, plenty of water and sun protection; in "
                   "winter, carry tire chains, which can be required.",
    },
    "disney_world": {
        "packing": "For Disney World, pack comfortable, broken-in shoes (you'll walk 10 miles or more a day), a "
                   "refillable water bottle, sunscreen, a poncho for Florida's afternoon storms, a portable phone "
                   "charger for the Disney app, and a small backpack.",
    },
    "las_vegas": {
        "packing": "For Las Vegas, pack light clothes for the desert heat, a layer for the chilly air-conditioned "
                   "casinos, comfortable shoes for walking the Strip (it's longer than it looks), something "
                   "dressier for shows and clubs, and sunscreen.",
    },
    "peru": {
        "packing": "For Peru, pack layers for big swings at altitude (Cusco is cold at night), a warm fleece, a "
                   "rain jacket, broken-in hiking boots, sun protection, insect repellent for the Amazon, and your "
                   "passport, which you need to enter Machu Picchu.",
        "flight_time": "Nonstop flights to Lima take about 5.5 hours from Miami, 6.5 from Houston, 7.5 to 8 from "
                       "New York and 8.5 from Los Angeles; Cusco, for Machu Picchu, is another 1.5-hour flight "
                       "from Lima.",
    },
    "canada": {
        "packing": "For Canada, pack for the season: summer needs layers, a rain jacket and hiking shoes, while "
                   "winter needs an insulated parka, thermal layers, a hat, gloves and waterproof boots, since "
                   "Montreal and the Rockies can drop below -20°C.",
        "flight_time": "Flights to Canada are short: about 1 to 2 hours from nearby US cities to Toronto or "
                       "Montreal, and about 2.5 hours from Los Angeles or San Francisco to Vancouver; coast to "
                       "coast takes about 5 to 6 hours.",
        "transit": "Toronto's subway, run by the TTC, has three lines, with Line 1 Yonge-University the busiest; "
                   "Montreal's Métro runs four lines on quiet rubber tires, and Vancouver has the driverless "
                   "SkyTrain.",
    },
    "ireland": {
        "packing": "For Ireland, pack a waterproof jacket with a hood, layers, comfortable waterproof shoes and a "
                   "warm sweater even in summer, since the weather changes several times a day.",
        "flight_time": "Nonstop flights from the US East Coast to Dublin take about 6 to 7 hours (Boston is the "
                       "shortest, at around 6), from Chicago about 7.5 hours and from the West Coast about 10 "
                       "hours. On the way home you clear US immigration in Dublin.",
    },
    "uk": {
        "packing": "For the UK, pack layers and a waterproof jacket, since rain is possible any day, comfortable "
                   "walking shoes, and a warmer coat from October to April.",
    },
    "scotland": {
        "packing": "For Scotland, pack waterproofs, warm layers even in summer, sturdy waterproof boots for the "
                   "Highlands, and insect repellent for the midges from June to August.",
        "flight_time": "Nonstop flights from the US East Coast to Edinburgh or Glasgow take about 6.5 to 7 hours; "
                       "from elsewhere in the US, connect through London, Dublin or Amsterdam for about 10 to 14 "
                       "hours in total.",
    },
    "new_zealand": {
        "packing": "For New Zealand, pack layers, a good rain jacket, sturdy hiking boots, sun protection (the UV "
                   "is strong), and a warm layer for the mountains even in summer. Clean your boots before you "
                   "fly, since biosecurity checks are strict.",
        "flight_time": "Nonstop flights from Los Angeles or San Francisco to Auckland take about 12.5 to 13.5 "
                       "hours, from Houston or Dallas about 15 to 16 hours, and from New York about 17.5 hours; "
                       "you cross the date line, so you lose a day on the way there.",
    },
    "switzerland": {
        "packing": "For Switzerland, pack layers and a warm jacket for the mountains even in summer (it's freezing "
                   "at the Jungfraujoch), sturdy walking shoes, sunglasses and sunscreen for the strong alpine "
                   "sun.",
        "flight_time": "Nonstop flights from the US East Coast to Zurich or Geneva take about 7.5 to 8.5 hours, "
                       "and from the West Coast about 11 hours; flying home takes an hour or so longer.",
    },
    "germany": {
        "flight_time": "Nonstop flights from the US East Coast to Frankfurt or Munich take about 7.5 to 8.5 hours, "
                       "and from the West Coast about 10.5 to 11.5 hours; flying home takes an hour or so longer.",
        "transit": "German cities run the U-Bahn (underground) and the S-Bahn (suburban trains): Berlin's U-Bahn "
                   "has 9 lines and 175 stations, and Munich's has 8. One ticket covers U-Bahn, S-Bahn, trams and "
                   "buses within its zones.",
    },
    "amsterdam": {
        "flight_time": "Nonstop flights from the US East Coast to Amsterdam take about 7 to 7.5 hours, and from "
                       "the West Coast about 10 to 11 hours; the flight home is an hour or so longer.",
        "transit": "Amsterdam's metro has five lines, including the North-South line under the centre, but trams "
                   "are the main way around; tap in and out with a contactless card or OV-chipkaart.",
    },
    "istanbul": {
        "flight_time": "Nonstop flights from New York to Istanbul take about 10 hours, and from the West Coast "
                       "about 13 hours; the flight home is an hour or two longer.",
        "transit": "Istanbul's rail network mixes metro lines, trams and the Marmaray line, which runs in a tunnel "
                   "under the Bosphorus between Europe and Asia; one Istanbulkart pays for metro, trams, buses and "
                   "ferries.",
    },
    "china": {
        "flight_time": "Nonstop flights from the US West Coast to Shanghai or Beijing take about 12 to 13.5 hours, "
                       "and from New York about 14 to 15 hours; nonstops are scarcer than they were, so many trips "
                       "connect for 16 to 20 hours in total.",
        "transit": "Shanghai Metro and the Beijing Subway are the world's two longest metro systems, each with "
                   "about 800 km of track and roughly 500 stations; signs are in English, and you pay with a "
                   "transit card or an Alipay QR code.",
    },
    "korea": {
        "flight_time": "Nonstop flights from Los Angeles or San Francisco to Seoul take about 12.5 to 13.5 hours, "
                       "and from New York or Atlanta about 14.5 to 15 hours; the flight home is an hour or two "
                       "shorter.",
        "transit": "Seoul's subway, the Seoul Metropolitan Subway, is one of the world's largest, with lines 1 to "
                   "9 plus regional lines, signs and announcements in English, and a T-money card for every ride; "
                   "Busan has its own metro.",
    },
    "singapore": {
        "flight_time": "Singapore Airlines flies nonstop from Newark to Singapore in about 18.5 hours, one of the "
                       "world's longest flights, and from Los Angeles or San Francisco in about 16.5 to 17.5 "
                       "hours.",
        "transit": "Singapore's subway is the MRT, with six lines run by SMRT and SBS Transit, plus LRT feeder "
                   "lines; it's clean, air-conditioned and signed in English, you just tap a contactless card, and "
                   "Changi Airport has its own station.",
    },
    "egypt": {
        "flight_time": "EgyptAir flies nonstop from New York to Cairo in about 10.5 to 11 hours; from elsewhere in "
                       "the US, plan on 14 to 18 hours with a connection in Europe or the Gulf.",
    },
    "morocco": {
        "flight_time": "Royal Air Maroc flies nonstop from New York to Casablanca in about 7 hours, and from Miami "
                       "and Washington, DC in about 8; Marrakech is a short connection from there.",
    },
    "maldives": {
        "flight_time": "There are no nonstop flights from the US to the Maldives: connect through Dubai, Doha, Abu "
                       "Dhabi or Istanbul for about 20 to 24 hours of travel, then take a seaplane or speedboat to "
                       "your resort.",
    },
    "rome": {
        "transit": "Rome's subway is the Metropolitana di Roma, with three lines, A, B and C; Termini station is "
                   "where lines A and B meet, and the network is small because ancient ruins lie under the city. "
                   "Tap a contactless card at the gates.",
    },
    "barcelona": {
        "transit": "Barcelona's Metro has 12 lines run by TMB and FGC, with about 180 stations; Plaça de Catalunya "
                   "and Passeig de Gràcia are the main hubs, and the L9 Sud line reaches the airport.",
    },
    "madrid": {
        "transit": "Madrid's Metro is one of Europe's biggest, with 12 lines plus a short branch and about 300 "
                   "stations; Sol is the central hub, and Line 8 runs to the airport.",
    },
    "mexico_city": {
        "transit": "Mexico City's Metro has 12 lines and about 195 stations, and a ride costs just a few pesos "
                   "with a rechargeable Mobility Integrated Card; it's packed at rush hour, when some cars are "
                   "reserved for women and children.",
    },
    "washington_dc": {
        "transit": "Washington, DC's subway is Metrorail, called the Metro and run by WMATA: 6 color-coded lines "
                   "and 98 stations, reaching Reagan and Dulles airports. Tap a SmarTrip card or your phone at the "
                   "faregates.",
    },
    "chicago": {
        "transit": "Chicago's train system is the 'L', run by the CTA: 8 color-coded lines and about 145 stations, "
                   "many on the elevated tracks around the Loop. The Blue Line runs 24 hours to O'Hare, and you "
                   "pay with a Ventra or contactless card.",
    },
    "san_francisco": {
        "transit": "San Francisco has two rail systems: BART, the regional subway linking SFO, Oakland and the "
                   "East Bay, and Muni Metro light rail within the city, plus the historic cable cars. A Clipper "
                   "card or your phone works on all of them.",
    },
    "prague": {
        "transit": "Prague's Metro has three lines, A (green), B (yellow) and C (red), which meet at Můstek, "
                   "Muzeum and Florenc; tickets also cover trams and buses, so validate yours before you ride.",
    },
    "greece": {
        "transit": "Athens has three metro lines, with Line 3 (blue) running to the airport and Syntagma and "
                   "Monastiraki as the main hubs; tap a contactless card or an ATH.ENA ticket at the gates.",
    },
    "india": {
        "transit": "India's biggest metro is the Delhi Metro, with about a dozen lines and over 250 stations, "
                   "reaching the airport and Gurgaon; Mumbai, Bangalore and Kolkata have metros too, and "
                   "Kolkata's, opened in 1984, is the oldest.",
    },
    "osaka": {
        "transit": "Osaka's subway is Osaka Metro, with 8 lines; the Midosuji Line links Shin-Osaka, Umeda and "
                   "Namba, and one ICOCA or Suica card works on it and on JR lines.",
    },
    "kyoto": {
        "transit": "Kyoto has just two subway lines, Karasuma (north to south) and Tozai (east to west), so most "
                   "visitors mix them with buses and JR trains; any IC card, like ICOCA or Suica, works.",
    },
}
