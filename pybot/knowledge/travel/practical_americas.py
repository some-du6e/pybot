"""Practical travel cells for the Americas: {place id: {aspect: text}}, merged into the places in
places_americas.py by modules/travel_destinations.py. Cities inherit their country's cells through
`parent` (cancun -> mexico). Each cell answers its ask in the first sentence."""

CELLS = {
    "mexico": {
        "tipping": "In Mexico, tip 10 to 15% at restaurants (check the bill doesn't already say propina incluida), "
                   "20 to 50 pesos per bag for porters, and something for tour guides; taxi drivers don't expect a "
                   "tip. Pay tips in pesos when you can.",
        "plugs": "Mexico uses the same Type A and B plugs and 127-volt power as the US and Canada, so you won't need "
                 "an adapter coming from the States. Some older outlets take only two-prong plugs.",
        "water": "Don't drink the tap water in Mexico: use bottled or filtered water, even to brush your teeth, "
                 "though ice and drinks at hotels and restaurants are made with purified water.",
        "language": "Spanish is the language of Mexico, and English is common in resort areas like Cancún and Los "
                    "Cabos, but a few words go far: hola, por favor, gracias, ¿cuánto cuesta? (how much is it?) "
                    "and la cuenta, por favor (the bill, please).",
        "driving": "Mexico drives on the right, and your US licence is valid, but Mexican car insurance is required "
                   "by law, since US policies don't count. Use the toll roads (cuotas), avoid driving at night, and "
                   "watch for topes, the big speed bumps.",
        "monsoon": "Hurricane season in Mexico runs from June to November, with the highest risk in September and "
                   "October on both the Caribbean coast (Cancún, Tulum) and the Pacific. Most trips go fine, but "
                   "buy travel insurance and watch the forecasts; inland, the rainy season brings afternoon "
                   "showers.",
        "budget": "Mexico is great value: plan on about $50 to $100 a day per person mid-range, more in Cancún, "
                  "Tulum and Los Cabos. Street tacos cost a dollar or two, and ADO buses are cheap and comfortable.",
        "meals": "Mexicans eat a big lunch (la comida) around 2 to 4 pm and a lighter dinner (la cena) around 8 to "
                 "9 pm, so restaurants stay busy late.",
        "etiquette": "In Mexico, greet people with buenos días or buenas tardes before asking anything, use usted "
                     "with older people, and expect a relaxed approach to time. In older buildings, put toilet "
                     "paper in the bin rather than flushing it.",
        "timezone": "Mexico City is on UTC-6 all year, since Mexico dropped daylight saving in 2022: the same as "
                    "Chicago in winter and an hour behind it in summer. Cancún and the Riviera Maya stay on UTC-5, "
                    "matching New York in winter.",
    },
    "costa_rica": {
        "tipping": "In Costa Rica, a 10% service charge is included in restaurant bills by law, so extra tipping is "
                   "optional; tip guides about $5 to $10 per person for a tour and hotel porters a dollar or two "
                   "per bag.",
        "plugs": "Costa Rica uses US-style Type A and B plugs at 120 volts, so American devices work without an "
                 "adapter.",
        "water": "Tap water is safe to drink in most of Costa Rica, including San José and the main tourist areas, "
                 "but stick to bottled or filtered water in remote rural areas and parts of the Caribbean coast.",
        "language": "Spanish is the language, and English is widely spoken in tourist areas. You'll hear pura vida "
                    "everywhere, as hello, goodbye, thanks and all good.",
        "driving": "Costa Rica drives on the right, and a US licence is valid for your stay as a tourist. A 4x4 "
                   "helps on rough roads to Monteverde and the Osa Peninsula, Waze works well, and it's best not "
                   "to drive after dark.",
        "monsoon": "Costa Rica's rainy green season runs from May to November, with sunny mornings and afternoon "
                   "downpours; September and October are the wettest on the Pacific side, while the Caribbean "
                   "coast is drier then. December to April is the dry season.",
        "budget": "Costa Rica is pricier than most of Central America: plan on about $80 to $150 a day per person "
                  "mid-range. Eat at local sodas, where a casado plate costs $8 to $12, and use shuttles or buses "
                  "instead of a rental car.",
        "money": "Costa Rica uses the colón (CRC), but US dollars are widely accepted in tourist areas, and cards "
                 "work in hotels and most restaurants; carry small bills in colones for sodas, buses and markets.",
        "timezone": "Costa Rica is on UTC-6 all year, with no daylight saving time: the same as Chicago in winter "
                    "and an hour behind it in summer, so 1 or 2 hours behind New York.",
    },
    "peru": {
        "tipping": "In Peru, tip about 10% at restaurants if service isn't included, and plan to tip your guides, "
                   "cooks and porters at the end of an Inca Trail trek.",
        "plugs": "Peru uses 220-volt power, and sockets usually take both US flat pins and European round pins. US "
                 "devices plug in, but check that they handle 220 V.",
        "water": "Don't drink the tap water in Peru: stick to bottled or filtered water, and brush your teeth with "
                 "it too.",
        "language": "Spanish is the main language, with Quechua spoken in the Andes around Cusco. Learn hola, "
                    "gracias and ¿cuánto cuesta? (how much is it?); English is common only in tourist areas.",
        "monsoon": "Peru's Andes have a rainy season from about November to March, wettest in January and February, "
                   "and the Inca Trail closes for maintenance every February. May to September is the dry season "
                   "and the best time for Machu Picchu.",
        "budget": "Peru is good value: plan on about $50 to $90 a day per person mid-range, plus the train and "
                  "entry tickets for Machu Picchu, which can add $150 or more.",
        "money": "Peru uses the sol (PEN). Cards work in hotels and nicer restaurants in Lima and Cusco, but carry "
                 "cash in soles for markets, taxis and small towns, with a few clean US dollars as a backup.",
        "timezone": "Peru is on UTC-5 all year, with no daylight saving time: the same as New York in winter and "
                    "an hour behind it in the US summer.",
    },
    "canada": {
        "tipping": "Tipping in Canada works like in the US: 15 to 20% at restaurants, a dollar or two per drink at "
                   "bars, and about 10 to 15% for taxis.",
        "plugs": "Canada uses the same Type A and B plugs and 120-volt power as the US, so American devices work "
                 "without an adapter.",
        "water": "Yes, tap water is safe to drink across Canada.",
        "language": "English is spoken across most of Canada, and French in Quebec, where signs are in French; "
                    "bonjour and merci are appreciated in Montreal and Quebec City, though most people there speak "
                    "English too.",
        "driving": "Canada drives on the right, and US licences are valid. Distances and speed limits are in "
                   "kilometres, and in winter, snow tires are required in Quebec and on many BC mountain highways.",
        "aurora": "Canada is one of the best places to see the northern lights, especially around Yellowknife, "
                  "Whitehorse and Churchill, from late August to April on dark, clear nights. With strong activity "
                  "they also appear over Banff, Jasper and northern Ontario.",
        "foliage": "Canada's fall colours peak from late September to mid-October, in Quebec's Laurentians and "
                   "Mont-Tremblant, Ontario's Algonquin Park and Nova Scotia's Cabot Trail.",
        "budget": "Canada costs about CA$150 to $250 a day per person mid-range, more in Vancouver, Toronto and "
                  "Banff in summer.",
        "money": "Canada uses the Canadian dollar (CAD), nicknamed the loonie, and cards and tap payments work "
                 "almost everywhere; US dollars are sometimes accepted near the border, but at poor rates.",
        "timezone": "Canada spans six time zones, from Newfoundland (UTC-3:30) to the Pacific: Toronto, Montreal "
                    "and Ottawa share New York's Eastern Time, Calgary and Banff are on Mountain Time, and "
                    "Vancouver matches Los Angeles.",
    },
    "alaska": {
        "aurora": "Fairbanks is one of the best places on earth to see the northern lights, from late August "
                  "to mid-April on dark, clear nights; Anchorage sees them less often because of city lights and "
                  "cloud.",
        "timezone": "Most of Alaska is on Alaska Time (UTC-9, or UTC-8 in summer): 1 hour behind Los Angeles and 4 "
                    "hours behind New York all year.",
    },
    "washington_dc": {
        "blossoms": "Washington, DC's cherry blossoms around the Tidal Basin usually peak in late March or early "
                    "April, and the National Cherry Blossom Festival runs for about four weeks from mid-March. Go "
                    "at sunrise on a weekday to beat the crowds.",
        "timezone": "Washington, DC is on Eastern Time (UTC-5, or UTC-4 in summer), the same as New York: 3 hours "
                    "ahead of California and usually 5 hours behind London.",
    },
    "caribbean": {
        "tipping": "In the Caribbean, many resorts and restaurants add a 10 to 15% service charge; if not, tip 15 to "
                   "20% as in the US. All-inclusive staff appreciate a few dollars too.",
        "plugs": "Most Caribbean islands, including the Bahamas, Jamaica, Puerto Rico, the Dominican Republic, Aruba "
                 "and Barbados, use US-style plugs at about 110 to 120 volts, but some former British islands, like "
                 "St Lucia, use UK three-pin plugs.",
        "water": "Tap water is safe on islands like Aruba, Barbados, the Cayman Islands and Puerto Rico, and at most "
                 "big resorts, but stick to bottled water in the Dominican Republic and on smaller islands.",
        "driving": "It depends on the island: Jamaica, the Bahamas, Barbados, St Lucia, the Cayman Islands and the "
                   "Virgin Islands drive on the left, while Puerto Rico, the Dominican Republic and Aruba drive on "
                   "the right.",
        "monsoon": "Atlantic hurricane season runs from June 1 to November 30 and peaks from mid-August to October, "
                   "so many travellers avoid September. Aruba, Bonaire and Curaçao sit south of the hurricane belt, "
                   "and travel insurance is worth it in season.",
        "money": "Most Caribbean islands accept US dollars, and Puerto Rico, the US Virgin Islands and Turks and "
                 "Caicos use them officially; others have their own currency, like the Jamaican dollar or the "
                 "Dominican peso, and cards work at resorts.",
        "timezone": "Most Caribbean islands, including Puerto Rico, Aruba, Barbados and the Dominican Republic, "
                    "are on Atlantic Time (UTC-4) all year, an hour ahead of New York in winter and the same in "
                    "summer; Jamaica stays on UTC-5, and the Bahamas follow New York's clock.",
    },
    "nyc": {
        "etiquette": "New York etiquette is about keeping things moving: walk briskly and step aside if you stop, "
                     "let people off the subway before you board, don't block the doors or take extra seats, and "
                     "have your order ready at delis and coffee counters. Tip 18 to 22% at restaurants.",
        "timezone": "New York is on Eastern Time (UTC-5, or UTC-4 in summer): 3 hours ahead of California, 1 hour "
                    "ahead of Chicago, and usually 5 hours behind London.",
    },
    "hawaii": {
        "etiquette": "In Hawaii, respect the land and the culture: don't take lava rocks or sand, stay on marked "
                     "trails, keep your distance from sea turtles and monk seals, and use reef-safe sunscreen. "
                     "Drive with aloha (let people merge, skip the horn), and take your shoes off when you enter a "
                     "home.",
        "timezone": "Hawaii is on Hawaii-Aleutian Standard Time (UTC-10) all year, with no daylight saving time: 2 "
                    "hours behind Los Angeles and 5 behind New York in winter, and 3 and 6 hours behind in summer.",
    },
    "miami": {
        "timezone": "Miami is on Eastern Time (UTC-5, or UTC-4 in summer), the same as New York: 3 hours ahead of "
                    "California and usually 5 hours behind London.",
    },
    "disney_world": {
        "timezone": "Orlando and Disney World are on Eastern Time (UTC-5, or UTC-4 in summer), the same as New "
                    "York and 3 hours ahead of California.",
    },
    "chicago": {
        "timezone": "Chicago is on Central Time (UTC-6, or UTC-5 in summer): 1 hour behind New York and 2 hours "
                    "ahead of Los Angeles.",
    },
    "new_orleans": {
        "timezone": "New Orleans is on Central Time (UTC-6, or UTC-5 in summer): 1 hour behind New York and 2 "
                    "hours ahead of Los Angeles.",
    },
    "los_angeles": {
        "timezone": "Los Angeles is on Pacific Time (UTC-8, or UTC-7 in summer): 3 hours behind New York, 2 behind "
                    "Chicago, and usually 8 hours behind London.",
    },
    "san_francisco": {
        "timezone": "San Francisco is on Pacific Time (UTC-8, or UTC-7 in summer): 3 hours behind New York, 2 "
                    "behind Chicago, and usually 8 hours behind London.",
    },
    "las_vegas": {
        "timezone": "Las Vegas is on Pacific Time (UTC-8, or UTC-7 in summer), the same as Los Angeles: 3 hours "
                    "behind New York.",
    },
    "yosemite": {
        "timezone": "Yosemite is on Pacific Time (UTC-8, or UTC-7 in summer), the same as the rest of California: "
                    "3 hours behind New York.",
    },
    "yellowstone": {
        "timezone": "Yellowstone is on Mountain Time (UTC-7, or UTC-6 in summer): 2 hours behind New York and 1 "
                    "hour ahead of California.",
    },
    "grand_canyon": {
        "timezone": "Arizona stays on Mountain Standard Time (UTC-7) all year, so the Grand Canyon matches Los "
                    "Angeles in summer and is an hour ahead of it in winter, and 2 or 3 hours behind New York; the "
                    "Navajo Nation does use daylight saving.",
    },
    "cancun": {
        "timezone": "Cancún and the Riviera Maya are on UTC-5 all year, with no daylight saving time: the same as "
                    "New York in winter and an hour behind it in summer.",
    },
}
