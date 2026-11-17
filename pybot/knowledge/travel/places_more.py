"""More cells for places whose region tables lack them: {place id: {aspect: text}}, merged into the
places tables by modules/travel_destinations.py. Beaches for the coastal places, and packing for the
places people pack for most (national parks, Alaska, the Caribbean, rainy northern Europe). Each cell
answers its ask in the first sentence."""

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
    },
    "caribbean": {
        "beaches": "Famous Caribbean beaches include Grace Bay in Turks and Caicos, Eagle Beach in Aruba, Seven "
                   "Mile Beach in Negril, Jamaica, and on Grand Cayman, the Pink Sands of Harbour Island in the "
                   "Bahamas, and Bávaro in Punta Cana.",
        "packing": "For the Caribbean, pack swimsuits, a cover-up, light breathable clothes, sandals, reef-safe "
                   "sunscreen, a hat and sunglasses, insect repellent, and something a little dressier for resort "
                   "dinners.",
    },
    "spain": {
        "beaches": "Spain's best beaches include Menorca's Cala Macarella and Mallorca's coves, La Concha in San "
                   "Sebastián, Playa de las Catedrales in Galicia, the Costa Brava's coves near Tossa de Mar and "
                   "Cadaqués, and the long, wild beaches of the Costa de la Luz around Tarifa.",
        "packing": "For Spain, pack light, breathable clothes and sun protection in summer, when Seville and "
                   "Madrid top 35°C, comfortable walking shoes, swimwear, a smart-casual outfit for evenings, and "
                   "a light layer for cooler nights.",
    },
    "portugal": {
        "beaches": "Portugal's best beaches are in the Algarve, like Praia da Marinha, Benagil with its sea cave "
                   "and Praia da Falésia; the west coast has surf beaches like Nazaré and Ericeira, and Comporta "
                   "has long, empty sands south of Lisbon.",
        "packing": "For Portugal, pack shoes with good grip for Lisbon's steep, slippery cobblestones, layers for "
                   "cool evenings and Atlantic breezes, swimwear for the Algarve, and a rain jacket from November "
                   "to March.",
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
    },
    "australia": {
        "beaches": "Australia's famous beaches include Bondi and Manly in Sydney, Whitehaven Beach in the "
                   "Whitsundays, Byron Bay, the Gold Coast's Surfers Paradise, Noosa and Cable Beach in Broome. "
                   "Always swim between the red and yellow flags.",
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
    },
    "dubai": {
        "beaches": "Dubai's best beaches are JBR Beach by the Marina, Kite Beach with views of the Burj Al Arab, "
                   "La Mer, and Al Mamzar Beach Park; public beaches are free, while hotel beach clubs sell day "
                   "passes.",
    },
    "south_africa": {
        "beaches": "South Africa's best beaches include Cape Town's Clifton and Camps Bay (beautiful but chilly "
                   "water), Boulders Beach with its penguins, and the warmer Indian Ocean beaches of Durban and "
                   "Plettenberg Bay.",
    },
    "vietnam": {
        "beaches": "Vietnam's best beaches include My Khe in Da Nang, An Bang near Hoi An, Nha Trang, Sao Beach on "
                   "Phu Quoc and the quiet coves of Quy Nhon; central beaches are best from about March to August.",
        "packing": "For Vietnam, pack light, breathable clothes, a rain jacket, comfortable sandals and walking "
                   "shoes, something covering shoulders and knees for temples, insect repellent and sunscreen, "
                   "plus a warm layer for Hanoi and Sapa from December to February.",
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
    },
    "canada": {
        "packing": "For Canada, pack for the season: summer needs layers, a rain jacket and hiking shoes, while "
                   "winter needs an insulated parka, thermal layers, a hat, gloves and waterproof boots, since "
                   "Montreal and the Rockies can drop below -20°C.",
    },
    "ireland": {
        "packing": "For Ireland, pack a waterproof jacket with a hood, layers, comfortable waterproof shoes and a "
                   "warm sweater even in summer, since the weather changes several times a day.",
    },
    "uk": {
        "packing": "For the UK, pack layers and a waterproof jacket, since rain is possible any day, comfortable "
                   "walking shoes, and a warmer coat from October to April.",
    },
    "scotland": {
        "packing": "For Scotland, pack waterproofs, warm layers even in summer, sturdy waterproof boots for the "
                   "Highlands, and insect repellent for the midges from June to August.",
    },
    "new_zealand": {
        "packing": "For New Zealand, pack layers, a good rain jacket, sturdy hiking boots, sun protection (the UV "
                   "is strong), and a warm layer for the mountains even in summer. Clean your boots before you "
                   "fly, since biosecurity checks are strict.",
    },
    "switzerland": {
        "packing": "For Switzerland, pack layers and a warm jacket for the mountains even in summer (it's freezing "
                   "at the Jungfraujoch), sturdy walking shoes, sunglasses and sunscreen for the strong alpine "
                   "sun.",
    },
}
