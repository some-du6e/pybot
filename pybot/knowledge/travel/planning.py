"""Trip planning cells (task #201): how many days and a first itinerary ("How many days do I need in
Portugal?", "Can you suggest an itinerary for two weeks in Thailand?"), day trips from the big cities,
and what a trip costs for places whose tables had no budget cell. Merged by place id like the
practical_*.py files (CELLS = {place id: {aspect: text}}, at most 300 characters, one file per key).

A missing cell falls back to the parent place, so popular cities get their own duration cells: without
one, "How many days in Venice?" would get Italy's two-week plan."""

CELLS = {
    # ---- Europe ----
    "italy": {
        "duration": "Ten days to two weeks is ideal for a first trip to Italy: three or four days in Rome, two or "
                    "three in Florence with a day in Tuscany, two in Venice, and with more time the Amalfi Coast "
                    "or Cinque Terre. Fast trains link the big cities in one to three hours.",
    },
    "venice": {
        "duration": "Two or three days is enough for Venice: one for St. Mark's Square, the basilica and the Doge's "
                    "Palace, one wandering Cannaregio and Dorsoduro with a vaporetto ride down the Grand Canal, "
                    "and half a day for Murano and Burano. Stay overnight to see it after the day crowds leave.",
        "daytrips": "From Venice, hop to the glass-blowing island of Murano and colorful Burano, or take the train "
                    "to Verona (about an hour and ten minutes) or Padua for Giotto's chapel; the Prosecco hills "
                    "and the Dolomites are best by car.",
    },
    "florence": {
        "duration": "Two or three days covers Florence: one for the Duomo, the Uffizi and the Ponte Vecchio, one for "
                    "Michelangelo's David, the Pitti Palace and sunset at Piazzale Michelangelo, and a day trip to "
                    "Siena, San Gimignano or Chianti. Book the Uffizi and the Accademia ahead.",
        "daytrips": "From Florence, take day trips to Siena and the towers of San Gimignano, the Chianti wine "
                    "country, Pisa and walled Lucca (about an hour by train), or the villages of Cinque Terre in "
                    "a long day.",
    },
    "spain": {
        "duration": "Plan ten days to two weeks for a first trip to Spain: three or four days in Madrid with a day "
                    "in Toledo, three or four in Barcelona, and three or four in Andalusia for Seville, Granada's "
                    "Alhambra and Córdoba. High-speed trains link Madrid with both in about two and a half hours.",
    },
    "barcelona": {
        "duration": "Three or four days is ideal for Barcelona: a day for the Sagrada Família and Park Güell, a day "
                    "in the Gothic Quarter and El Born, a day on Montjuïc or the beach, and a fourth for a day trip "
                    "to Montserrat or Girona. Book the Sagrada Família ahead.",
        "daytrips": "Easy day trips from Barcelona are the mountain monastery of Montserrat (about an hour), "
                    "medieval Girona, the beach town of Sitges, Dalí's museum in Figueres and the Roman ruins of "
                    "Tarragona, all reachable by train.",
    },
    "madrid": {
        "duration": "Two or three days suits Madrid: the Prado, the Reina Sofía and Retiro Park, the Royal Palace "
                    "and Plaza Mayor, tapas in La Latina, and a day trip to Toledo or Segovia. Madrid eats late, so "
                    "dinner after nine is normal.",
        "daytrips": "From Madrid, take day trips to Toledo (about 30 minutes by high-speed train), Segovia for its "
                    "Roman aqueduct and castle, the royal monastery of El Escorial, the medieval walls of Ávila or "
                    "the palace gardens of Aranjuez.",
    },
    "france": {
        "duration": "A week to ten days suits a first trip to France: four or five days in Paris with a day at "
                    "Versailles, then two or three in Provence, on the Riviera around Nice or among the Loire "
                    "Valley's châteaux. With two weeks, add Normandy and Mont-Saint-Michel or the Alps.",
    },
    "greece": {
        "duration": "Plan ten days to two weeks for Greece: two days in Athens for the Acropolis and Plaka, then two "
                    "or three islands, such as Santorini, Naxos, Paros or Mykonos, three nights each, or Crete on "
                    "its own. Ferries take time, so don't try more than three islands in a week.",
        "daytrips": "From Athens, take day trips to the Temple of Poseidon at Sounion for sunset, ancient Delphi, "
                    "the island of Aegina by ferry, or Mycenae and the theater of Epidaurus; the cliff-top "
                    "monasteries of Meteora need a long day or a night.",
    },
    "portugal": {
        "duration": "A week to ten days works well for Portugal: three or four days in Lisbon with a day in "
                    "Sintra, two or three in Porto and the Douro Valley, and three or four on the Algarve's "
                    "beaches. Trains link Lisbon and Porto in about three hours.",
        "daytrips": "From Lisbon, the classic day trip is Sintra's palaces (about 40 minutes by train), plus the "
                    "beach town of Cascais, the walled village of Óbidos, Évora's Roman temple and the giant "
                    "winter waves at Nazaré.",
    },
    "uk": {
        "duration": "A week to ten days covers the UK's highlights: four days in London, a day trip to Bath, Oxford "
                    "or Stonehenge, two or three days in Edinburgh, and with more time the Scottish Highlands, York "
                    "or the Lake District. Trains reach Edinburgh from London in about four and a half hours.",
    },
    "ireland": {
        "duration": "A week to ten days suits a first trip to Ireland: two days in Dublin, then a loop west through "
                    "Galway and the Cliffs of Moher, the Ring of Kerry or the Dingle Peninsula, and back via "
                    "Kilkenny. A rental car is easiest for the countryside; they drive on the left.",
        "daytrips": "From Dublin, take day trips to Glendalough in the Wicklow Mountains, the ancient tomb of "
                    "Newgrange, the seaside villages of Howth and Dalkey, Belfast and the Giant's Causeway, or the "
                    "Cliffs of Moher and Galway on a long tour.",
    },
    "scotland": {
        "duration": "Plan a week for Scotland: two or three days in Edinburgh, then the Highlands by way of Glencoe "
                    "and Loch Ness to the Isle of Skye for three or four days, ending in Glasgow or Speyside's "
                    "whisky country. Ten days lets you add Islay or the Outer Hebrides.",
        "daytrips": "From Edinburgh, take day trips to Stirling Castle, St Andrews, the Kelpies and the Falkirk "
                    "Wheel, Rosslyn Chapel, or a long coach tour to Loch Ness and Glencoe in the Highlands.",
    },
    "amsterdam": {
        "duration": "Three days is ideal for Amsterdam: one for the Rijksmuseum, the Van Gogh Museum and "
                    "Vondelpark, one for the Anne Frank House and the Jordaan's canals, and one for a canal cruise "
                    "and markets or a day trip to Haarlem, Zaanse Schans or, in spring, Keukenhof's tulips.",
        "daytrips": "Easy day trips from Amsterdam are the windmills of Zaanse Schans, Haarlem (15 minutes by "
                    "train), the Keukenhof tulip gardens in spring, the cheese towns of Edam and Volendam, Utrecht's "
                    "canals, and The Hague with Delft.",
    },
    "prague": {
        "duration": "Two or three days covers Prague: a day for the Old Town Square, the astronomical clock and "
                    "Charles Bridge, a day for Prague Castle and Malá Strana, and a third for the Jewish Quarter "
                    "or a day trip to Kutná Hora or Český Krumlov.",
        "daytrips": "From Prague, take day trips to Kutná Hora and its bone chapel (about an hour), fairy-tale "
                    "Český Krumlov, Karlštejn Castle, the spa town of Karlovy Vary or the sandstone cliffs of "
                    "Bohemian Switzerland.",
    },
    "germany": {
        "daytrips": "From Munich, take day trips to Neuschwanstein Castle, Salzburg or the Bavarian Alps; from "
                    "Berlin, visit Potsdam's Sanssouci palace; and from Frankfurt, cruise the Rhine Valley past "
                    "castles to Rüdesheim.",
    },
    "switzerland": {
        "duration": "A week is ideal for Switzerland: two or three days around Interlaken and the Jungfrau region, "
                    "two in Zermatt for the Matterhorn and a day or two in Lucerne, with Zurich or Geneva at "
                    "either end. A Swiss Travel Pass covers trains, boats and buses and cuts mountain lift prices.",
        "daytrips": "From Zurich or Lucerne, take day trips up Mount Pilatus, Rigi or Titlis, to the Rhine Falls "
                    "near Schaffhausen or to Bern's old town; from Interlaken, ride the train up to the "
                    "Jungfraujoch.",
    },
    "croatia": {
        "duration": "Plan a week to ten days for Croatia: two or three days in Dubrovnik, three or four in Split "
                    "and on the island of Hvar, and a day at Plitvice Lakes on the way to Zagreb. Ferries and "
                    "catamarans connect the coast and islands in summer.",
    },
    "istanbul": {
        "duration": "Plan three or four days for Istanbul: a day in Sultanahmet for the Hagia Sophia, the Blue "
                    "Mosque and Topkapı Palace, a day for the Grand Bazaar and the Spice Market with a Bosphorus "
                    "cruise, and a day in Beyoğlu or on the Asian side in Kadıköy.",
        "daytrips": "From Istanbul, take a ferry to the car-free Princes' Islands, visit Bursa for Ottoman mosques "
                    "and Turkish baths, or head to the Black Sea village of Şile; Cappadocia and Ephesus are better "
                    "as overnight trips by plane.",
        "budget": "Istanbul is good value: mid-range hotels in Sultanahmet or Beyoğlu run about $60 to $150 a "
                  "night, kebabs and simit are cheap, and an Istanbulkart makes trams and ferries about a dollar a "
                  "ride. The big sights, like Topkapı Palace, charge foreign visitors steep entry fees.",
    },
    # ---- Asia and the Middle East ----
    "kyoto": {
        "duration": "Plan three or four days for Kyoto: a day for Fushimi Inari and southern Higashiyama, a day for "
                    "Kiyomizu-dera, Gion and the old lanes, a day for Arashiyama's bamboo grove and Kinkaku-ji, and "
                    "half a day in Nara for the deer and the giant Buddha.",
    },
    "tokyo": {
        "duration": "Four or five days is ideal for Tokyo: Shibuya and Harajuku, Asakusa's Senso-ji and the Skytree, "
                    "Shinjuku at night, the Tsukiji outer market and Ginza, and a day trip to Nikko, Kamakura or "
                    "Hakone for views of Mount Fuji. The trains make it easy to cover a lot each day.",
    },
    "thailand": {
        "duration": "Two weeks is ideal for a first trip to Thailand: three days in Bangkok, three or four in Chiang "
                    "Mai, then a week on the islands, like Phuket, Krabi and Koh Phi Phi on the Andaman side or Koh "
                    "Samui and Koh Tao in the Gulf. Cheap domestic flights save long bus days.",
        "daytrips": "From Bangkok, take day trips to the old capital of Ayutthaya, the floating markets of Damnoen "
                    "Saduak and Amphawa, Kanchanaburi's Bridge on the River Kwai and Erawan Falls, or the beaches "
                    "of Hua Hin.",
    },
    "vietnam": {
        "duration": "Plan two weeks to see Vietnam end to end: Hanoi and a Ha Long Bay cruise in the north, Hue and "
                    "Hoi An in the middle, and Ho Chi Minh City with the Mekong Delta in the south. Fly or take the "
                    "night train between regions; with ten days, pick two of the three.",
    },
    "bali": {
        "duration": "A week to ten days suits Bali: three or four days in Ubud for rice terraces, temples and yoga, a "
                    "few on the beaches of Seminyak, Canggu or Uluwatu, and a day or two on the Nusa or Gili "
                    "Islands. Traffic is slow, so stay in two or three bases rather than moving daily.",
    },
    "india": {
        "duration": "Two weeks makes a good first trip to India: the Golden Triangle of Delhi, Agra for the Taj Mahal "
                    "and Jaipur takes about a week, and the second can go to Udaipur and Jodhpur, Varanasi, or "
                    "Kerala's backwaters and beaches. Domestic flights and trains make long hops manageable.",
    },
    "china": {
        "duration": "Plan ten days to two weeks for a first trip to China: three or four days in Beijing for the "
                    "Great Wall and the Forbidden City, two in Xi'an for the Terracotta Warriors and three or four "
                    "in Shanghai, adding Guilin or Chengdu's pandas with more time. Bullet trains link them fast.",
        "budget": "China is fairly affordable outside big-city luxury hotels: plan on about $70 to $150 a day "
                  "mid-range, with metro rides under a dollar, noodle and dumpling meals for a few dollars, and "
                  "second-class bullet train tickets from Beijing to Shanghai for about $80.",
    },
    "korea": {
        "duration": "A week is ideal for South Korea: four or five days in Seoul for the palaces, Bukchon, Myeongdong "
                    "and a DMZ tour, then two or three in Busan for its beaches and markets, with a stop in "
                    "Gyeongju for royal tombs and temples on the KTX bullet train.",
        "budget": "South Korea is mid-priced: plan on about $100 to $180 a day with a mid-range hotel in Seoul, "
                  "cheap and excellent street food and barbecue, and a T-money card for subways and buses. The KTX "
                  "from Seoul to Busan costs about $45 one way.",
    },
    "singapore": {
        "duration": "Two or three days covers Singapore: Gardens by the Bay and Marina Bay Sands, Chinatown, Little "
                    "India and Kampong Glam with hawker-centre meals, and Sentosa or the zoo and Night Safari. It's "
                    "compact and the MRT is excellent, so it makes an easy stopover.",
        "daytrips": "From Singapore, cross to Malaysia's Johor Bahru for Legoland, take a ferry to Indonesia's Bintan "
                    "or Batam islands, or visit the old village of Pulau Ubin; Melaka in Malaysia makes a long but "
                    "rewarding day.",
    },
    "dubai": {
        "duration": "Three or four days is enough for Dubai: a day for the Burj Khalifa, Dubai Mall and the "
                    "fountains, a day in old Dubai for the souks and an abra ride, an evening desert safari, and a "
                    "beach day on Palm Jumeirah. Add a day trip to Abu Dhabi.",
        "daytrips": "From Dubai, the classic day trip is Abu Dhabi, about 90 minutes away, for the Sheikh Zayed "
                    "Grand Mosque and the Louvre Abu Dhabi, plus Hatta's mountains and dam, Sharjah's museums or a "
                    "desert safari.",
        "budget": "Dubai suits most budgets: mid-range hotels run about $100 to $200 a night outside the peak winter "
                  "months, the metro is cheap, and the Dubai Mall fountains and old souks are free. The big-ticket "
                  "items add up: the Burj Khalifa's top decks, desert safaris and beach clubs.",
    },
    # ---- Africa ----
    "egypt": {
        "duration": "A week to ten days suits Egypt: two or three days in Cairo for the Giza pyramids, the Grand "
                    "Egyptian Museum and Islamic Cairo, two days in Luxor for the temples and the Valley of the "
                    "Kings, and a three- or four-night Nile cruise to Aswan, with Abu Simbel as a day trip.",
        "daytrips": "From Cairo, visit the pyramids of Saqqara and Dahshur, the ruins of Memphis, and Alexandria on "
                    "the Mediterranean, about three hours away; Luxor and Aswan are better reached by a short "
                    "flight or the overnight train.",
        "budget": "Egypt is great value: mid-range hotels run about $40 to $100 a night, local meals cost a few "
                  "dollars, and a Nile cruise is about $100 to $300 per person a night with meals. Entry tickets "
                  "to the big sites, like the pyramids and Luxor's tombs, add up over a trip.",
    },
    "morocco": {
        "duration": "Plan a week to ten days for Morocco: two or three days in Marrakech, then over the Atlas "
                    "Mountains to the Sahara at Merzouga for a night in a desert camp, and on to the old medina of "
                    "Fez. With more time, add blue Chefchaouen or the coast at Essaouira.",
        "daytrips": "From Marrakech, take day trips to the Atlas Mountains and the Ourika Valley, the kasbah of Aït "
                    "Benhaddou, the Ouzoud waterfalls, or the seaside town of Essaouira, about three hours away.",
        "budget": "Morocco is affordable: riads in Marrakech or Fez run about $50 to $150 a night, tagine meals $5 "
                  "to $15, and a three-day Sahara tour from Marrakech about $100 to $300 per person. Bargain in the "
                  "souks, where the first price is often double.",
    },
    "south_africa": {
        "duration": "Plan ten days to two weeks for South Africa: four or five days in Cape Town and the Winelands, "
                    "three or four on safari in Kruger or a private reserve, and with more time the Garden Route "
                    "drive along the coast.",
        "daytrips": "From Cape Town, take day trips to the Cape of Good Hope and the penguins at Boulders Beach, the "
                    "Winelands of Stellenbosch and Franschhoek, Hermanus for whales from June to November, or "
                    "Robben Island by ferry.",
        "budget": "South Africa is good value for visitors: Cape Town guesthouses run about $70 to $150 a night, a "
                  "good dinner with wine $20 to $30 a person, and rental cars are cheap. Safaris are the big cost, "
                  "from about $150 a day self-driving in Kruger to $500 or more a night at private lodges.",
    },
    "safari": {
        "duration": "Plan at least three or four nights on safari, and five to seven if you can, split between two "
                    "areas, such as the Serengeti and Ngorongoro in Tanzania or the Masai Mara and Amboseli in "
                    "Kenya. A few beach days on Zanzibar make a good finish.",
    },
    # ---- the Americas ----
    "mexico": {
        "duration": "A week is plenty for one region of Mexico: Cancún, Tulum and the Riviera Maya with cenotes and "
                    "Chichén Itzá, or Mexico City with Teotihuacan and Oaxaca. With two weeks, combine Mexico City "
                    "and Oaxaca with a few beach days on the Yucatán.",
    },
    "cancun": {
        "daytrips": "From Cancún, take day trips to Chichén Itzá, Tulum's ruins above the sea, Isla Mujeres by ferry, "
                    "the cenotes around Valladolid, the Xcaret or Xel-Há parks, or Cozumel for snorkeling.",
    },
    "mexico_city": {
        "daytrips": "From Mexico City, visit the pyramids of Teotihuacan (about an hour away), the canals of "
                    "Xochimilco, colonial Puebla, the silver town of Taxco, or Cuernavaca and Tepoztlán.",
    },
    "costa_rica": {
        "duration": "Plan seven to ten days for Costa Rica: two or three days at Arenal for the volcano, hot springs "
                    "and hanging bridges, two in the Monteverde cloud forest, and three or four on the Pacific "
                    "coast at Manuel Antonio or Guanacaste. Roads are slow, so allow half a day between stops.",
    },
    "peru": {
        "duration": "Ten days to two weeks suits Peru: a day or two in Lima for the food, three or four days in Cusco "
                    "and the Sacred Valley to adjust to the altitude, a day for Machu Picchu, and time for Lake "
                    "Titicaca or the Amazon. Book Inca Trail permits months ahead if you want to hike in.",
    },
    "canada": {
        "duration": "Canada is huge, so pick a region: a week in the Rockies for Banff, Lake Louise and Jasper, a "
                    "week in the east for Toronto, Niagara Falls, Montreal and Quebec City, or a week on the west "
                    "coast for Vancouver, Whistler and Vancouver Island.",
        "daytrips": "From Vancouver, take day trips to Whistler on the Sea-to-Sky Highway or to Victoria by ferry; "
                    "from Toronto, Niagara Falls is about 90 minutes away, with Niagara-on-the-Lake's wineries "
                    "nearby.",
    },
    "alaska": {
        "duration": "Plan seven to ten days for Alaska: a cruise through the Inside Passage covers Juneau, Skagway "
                    "and Glacier Bay, while a land trip links Anchorage, the Kenai Peninsula and Denali by road or "
                    "the Alaska Railroad. Many people pair a seven-night cruise with three or four days on land.",
        "budget": "Alaska is pricey: a seven-night Inside Passage cruise often starts around $700 to $1,500 per "
                  "person, while a land trip runs about $200 to $400 a day with hotels, a car and meals, and "
                  "excursions like glacier flights cost $150 to $500 each. May and September cost less.",
    },
    "hawaii": {
        "duration": "A week is ideal for one Hawaiian island, and ten days to two weeks for two, such as Oahu and "
                    "Maui or Maui and the Big Island. Island-hopping takes a short flight, so give each island at "
                    "least four or five nights rather than trying to see them all.",
        "budget": "Hawaii is one of the pricier US trips: plan on about $250 to $400 a day per person with a "
                  "mid-range hotel or condo, a rental car and meals out, plus flights. Save with a condo kitchen, "
                  "plate lunches, free beaches and hikes, and travel in April, May, September or October.",
    },
    "maui": {
        "duration": "Four or five days is a good minimum for Maui: a day for the Road to Hana, a sunrise or sunset "
                    "at Haleakalā, a snorkel trip to Molokini, and beach days in Kaanapali or Wailea. A week lets "
                    "you slow down or add a day on Lanai.",
    },
    "disney_world": {
        "duration": "Plan four or five park days for Walt Disney World, one each for Magic Kingdom, EPCOT, Hollywood "
                    "Studios and Animal Kingdom, plus a rest or pool day; a week lets you add the water parks or "
                    "Universal. Multi-day tickets get much cheaper per day after the third day.",
        "budget": "A Walt Disney World trip for a family of four often runs $5,000 to $7,000 for five days: tickets "
                  "about $120 to $200 per person a day (less per day on longer tickets), on-site value resorts "
                  "from about $150 a night and food around $60 to $100 per person a day.",
    },
    "las_vegas": {
        "duration": "Three or four days is enough for Las Vegas: a night or two on the Strip for shows, casinos and "
                    "the Bellagio fountains, an evening on Fremont Street, and a day trip to the Hoover Dam, Red "
                    "Rock Canyon or the Grand Canyon.",
        "daytrips": "From Las Vegas, take day trips to the Hoover Dam (about 45 minutes), Red Rock Canyon, Valley of "
                    "Fire, or the Grand Canyon's West Rim and its Skywalk, about two and a half hours away; the South "
                    "Rim is a long day at about four and a half.",
        "budget": "Las Vegas can be cheap or not: Strip hotels run about $80 to $250 a night midweek but much more "
                  "on weekends, plus resort fees of $35 to $50 a night. Shows cost $60 to $200 and buffets $40 to "
                  "$80, while the Strip, the Bellagio fountains and Fremont Street are free.",
    },
    "san_francisco": {
        "duration": "Three days is ideal for San Francisco: a day for the Golden Gate Bridge, the Presidio and a "
                    "cable car ride, a day for Alcatraz and Fisherman's Wharf, and a day for the Mission, Chinatown "
                    "and North Beach, plus a fourth for Muir Woods, Sausalito or Napa.",
        "daytrips": "From San Francisco, take day trips to Muir Woods and Sausalito, the wine country of Napa and "
                    "Sonoma, Half Moon Bay, Monterey and Carmel, or Yosemite in a long day.",
        "budget": "San Francisco is expensive: hotels average about $200 to $350 a night, so plan on $300 or more a "
                  "day per person with meals and sights. Save with a Muni pass that covers the cable cars, free "
                  "sights like the Golden Gate Bridge and Golden Gate Park, and a hotel near BART.",
    },
    "los_angeles": {
        "daytrips": "From Los Angeles, take day trips to Santa Barbara, Malibu's beaches, Disneyland in Anaheim, "
                    "Joshua Tree, Palm Springs, or Catalina Island by ferry.",
        "budget": "Los Angeles costs about $200 to $350 a day per person with a mid-range hotel, a rental car "
                  "(about $50 to $90 a day plus parking) and meals. The beaches, Griffith Observatory and the "
                  "Getty Center are free, while theme parks cost $100 to $200 a ticket.",
    },
    "miami": {
        "daytrips": "From Miami, take day trips to the Everglades for an airboat ride, the Florida Keys and Key West "
                    "along the Overseas Highway (a long day), Fort Lauderdale, Palm Beach, or Biscayne National "
                    "Park for snorkeling.",
        "budget": "Miami runs about $200 to $350 a day per person in winter, when South Beach hotels peak, and "
                  "noticeably less from June to October. Beaches, Wynwood's murals and Little Havana are free or "
                  "cheap, while dinners and clubs in South Beach add up fast.",
    },
    "washington_dc": {
        "duration": "Plan three or four days for Washington, DC: a day on the National Mall for the Lincoln Memorial "
                    "and the monuments, a day or two in the free Smithsonian museums, and a day for the Capitol, the "
                    "Library of Congress and Georgetown. Book Capitol tours ahead.",
        "daytrips": "From Washington, DC, take day trips to Mount Vernon, Old Town Alexandria, Annapolis, Harpers "
                    "Ferry, Shenandoah National Park or Baltimore's Inner Harbor; Philadelphia is an easy train "
                    "ride too.",
        "budget": "Washington, DC can be surprisingly cheap once you're there, since the Smithsonian museums, the "
                  "National Zoo and the monuments are all free. Hotels are the main cost, about $180 to $300 a "
                  "night, so staying in Arlington or near a Metro stop saves money.",
    },
    "chicago": {
        "duration": "Three or four days is right for Chicago: Millennium Park and the Bean, the Art Institute, an "
                    "architecture boat tour on the river, Navy Pier and the lakefront, plus Wrigley Field or the "
                    "West Loop's restaurants. Summer and early fall are best for the lake.",
        "daytrips": "From Chicago, take day trips to Milwaukee, the Indiana Dunes, Frank Lloyd Wright's homes in "
                    "Oak Park, Starved Rock State Park, or Lake Geneva in Wisconsin.",
        "budget": "Chicago costs about $200 to $300 a day per person with a downtown hotel, meals and a sight or two. "
                  "Millennium Park, the Lincoln Park Zoo and the lakefront are free, a CTA day pass is $5, and the "
                  "Art Institute and an architecture boat tour are the best paid splurges.",
    },
    "new_orleans": {
        "duration": "Three or four days is ideal for New Orleans: the French Quarter and Jackson Square, jazz on "
                    "Frenchmen Street, the Garden District by the St. Charles streetcar, the National WWII Museum, "
                    "and a swamp tour or plantation visit outside town.",
        "daytrips": "From New Orleans, take a swamp tour in the bayou, visit the River Road plantations like Oak "
                    "Alley and the Whitney, or drive to Lafayette in Cajun country.",
        "budget": "New Orleans is moderately priced: French Quarter hotels run about $150 to $300 a night, but far "
                  "more during Mardi Gras and Jazz Fest. Po'boys and beignets are cheap, the streetcar is $1.25, "
                  "and live music on Frenchmen Street often costs just a drink.",
    },
    "yellowstone": {
        "duration": "Three days is a good minimum for Yellowstone: a day for Old Faithful and the geyser basins, a "
                    "day for Grand Prismatic Spring and the Grand Canyon of the Yellowstone, and a day for wildlife "
                    "in the Lamar or Hayden Valley. Four or five days lets you add Grand Teton next door.",
    },
    # ---- Oceania and islands ----
    "australia": {
        "duration": "Plan two to three weeks for Australia, since it's huge: four days in Sydney, three or four in "
                    "Melbourne with the Great Ocean Road, four or five around Cairns for the Great Barrier Reef, and "
                    "two or three at Uluru. With two weeks, pick three and fly between them.",
        "daytrips": "From Sydney, take day trips to the Blue Mountains and the Three Sisters, the Hunter Valley's "
                    "vineyards, Palm Beach and the northern beaches, the Royal National Park, or Port Stephens for "
                    "dolphins and sand dunes.",
    },
    "new_zealand": {
        "duration": "Two to three weeks is ideal for New Zealand: a week on the North Island for Auckland, Hobbiton, "
                    "Rotorua and Tongariro, and ten days to two weeks on the South Island for Queenstown, Milford "
                    "Sound, Wanaka and the glaciers. A rental car or campervan is the best way around.",
    },
    "iceland": {
        "daytrips": "From Reykjavík, the classic day trip is the Golden Circle: Þingvellir, the Geysir area and "
                    "Gullfoss. Also popular are the south coast's waterfalls and the black-sand beach at Vík, the "
                    "Snæfellsnes Peninsula, and the Blue Lagoon on the way to the airport.",
    },
    "caribbean": {
        "budget": "The Caribbean ranges widely: all-inclusives in the Dominican Republic or Jamaica can run about "
                  "$150 to $300 per person a night, while St. Barts, Turks and Caicos and the Virgin Islands are "
                  "among the priciest. Hurricane season, June to November, brings the lowest prices.",
    },
    "maldives": {
        "budget": "The Maldives is a splurge: overwater villas at good resorts usually run $700 to $2,000 or more a "
                  "night, plus seaplane transfers of $500 to $1,000 per person and pricey resort meals, so "
                  "all-inclusive deals often save money. Guesthouses on local islands cost under $100 a night.",
    },
}
